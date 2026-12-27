"""Run with python -m unittest discover -s tests in an OpenHands SDK environment."""

import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from openhands.sdk import AgentContext
from openhands.sdk.agent.acp_skills import render_skill_catalog, write_skill_files
from openhands.sdk.llm import Message, TextContent
from openhands.sdk.skills import Skill


class HelmTests(unittest.TestCase):
    def setUp(self):
        # OpenHands validates the install directory name independently of checkout name.
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.package = self.root / "helm"
        self.package.symlink_to(Path(__file__).resolve().parents[1], target_is_directory=True)
        self.skill = Skill.load(self.package / "SKILL.md")

    def test_author_triggers(self):
        for request in (
            "Use HELM!",
            "Please $helm",
            "Address Reviewable feedback",
            "Respond to Reviewable feedback",
            "Please respond to review feedback on my PR.",
            "HELM debrief",
        ):
            with self.subTest(request=request):
                self.assertTrue(self.skill.match_trigger(request))

    def test_unrelated_prompts(self):
        for request in (
            "review feedback", "review this PR", "approve this PR", "SAGE",
            "helm install", "reuse helm", "use helmets", "respond to review feedbacks",
        ):
            with self.subTest(request=request):
                self.assertIsNone(self.skill.match_trigger(request))

    def test_keyword_injection_and_reference_paths(self):
        context = AgentContext(skills=[self.skill])
        message = Message(role="user", content=[TextContent(text="use helm")])
        suffix, active = context.get_user_message_suffix(message, skip_skill_names=[])
        self.assertEqual(active, ["helm"])
        self.assertIn(self.skill.source, suffix.text)
        self.assertIn(self.skill.content, suffix.text)
        self.assertIsNone(context.get_user_message_suffix(message, skip_skill_names=active))

        locations = write_skill_files(self.root / "acp/skills", [self.skill])
        catalog = render_skill_catalog([self.skill], locations)
        self.assertIn(str(locations["helm"]), catalog)
        self.assertNotIn(self.skill.content, catalog)
        self.assertEqual(Skill.load(locations["helm"]).content.strip(), self.skill.content.strip())
        export = locations["helm"].read_text()
        for guide in (self.package / "references").rglob("*.md"):
            with self.subTest(guide=guide.relative_to(self.package)):
                body = guide.read_text().strip()
                self.assertNotIn(body, suffix.text)
                self.assertNotIn(body, export)

        links = set(re.findall(r"\]\((references/[^)]+)\)", self.skill.content))
        self.assertTrue(links)
        source = Path(self.skill.source).parent
        self.assertEqual({source / link for link in links}, set(source.glob("references/*.md")))
        for path in [source / "SKILL.md", *source.glob("references/*.md")]:
            text = path.read_text()
            for target in re.findall(r"\]\(([^)]+)\)", text):
                if "://" not in target:
                    self.assertTrue((path.parent / target).is_file(), (path.name, target))

    def test_self_contained_judgement(self):
        # Exercise a plain directory copy with no shared checkout or linked files.
        copy = self.root / "relocated" / "helm"
        shutil.copytree(self.package, copy, symlinks=True, ignore=shutil.ignore_patterns(".git"))
        skill = Skill.load(copy / "SKILL.md")
        refs = copy / "references"
        guide = (refs / "engineering.md").read_text()
        self.assertRegex((refs / "judgement/REVISION").read_text().strip(), r"^[0-9a-f]{40}$")
        for name in ("principles.md", "frontend.md"):
            link = "judgement/" + name
            self.assertIn(link, skill.resources.references)
            self.assertIn("](" + link + ")", guide)
            page = refs / link
            self.assertTrue(page.resolve().is_relative_to(copy.resolve()))
            body = page.read_text().strip()
            self.assertTrue(body)
            for target in re.findall(r"\]\(([^)]+)\)", body):
                if "://" not in target:
                    self.assertTrue((page.parent / target).is_file())

    def test_offline_install(self):
        target = self.root / "staged" / self.package.name
        cmd = [sys.executable, str(self.package / "scripts/install.py"), str(target)]
        subprocess.run(cmd, check=True, env={"PATH": ""})
        for name in ("REVISION", "principles.md", "frontend.md"):
            path = Path("references/judgement") / name
            self.assertEqual((target / path).read_bytes(), (self.package / path).read_bytes())
        (target / "SKILL.md").write_text("local edits")
        self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
        self.assertEqual((target / "SKILL.md").read_text(), "local edits")
