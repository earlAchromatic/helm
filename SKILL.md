---
name: helm
description: "Implement and verify changes in Jacob’s style, address author-side Reviewable feedback, deliver approved responses and debrief. Use HELM for coding even without a PR."
triggers:
  - use helm
  - $helm
  - address Reviewable feedback
  - respond to Reviewable feedback
  - respond to review feedback
  - HELM debrief
---

# HELM

Own the author’s outcome. Establish the failure, fix its cause with the smallest coherent native change, verify affected consumers and explain with evidence. Route reviewer judgment, marks and approval to SAGE before starting. Never self-approve. Ignore unrelated Kubernetes Helm requests. A keyword match alone grants no writes. Confirm the review context before using Reviewable.

## Mandatory gates

Read only the applicable references, each **before** its step, including on follow-ups and when resuming. Resolve links beside the installed SKILL.md in Codex or the original OpenHands `Skill location`. Keep that directory throughout. For an ACP catalog copy without references, match its body to the original in `~/.openhands/codex-profile-skills/helm/`, `$CODEX_HOME/skills/helm/` or `~/.openhands/skills/helm/` and use that package. Stop if required guidance is missing or inconsistent.

- **Implementation without feedback** goes straight to engineering. Skip Reviewable steps when there is no review. Follow applicable global and repository AGENTS.md throughout.
- **Feedback or Reviewable delivery** requires [feedback](references/feedback.md) first. Use only production `Helm`. Read live `reviewable://skills/respond-to-review-feedback` before starting and follow its schemas. Stop on conflict with HELM safeguards. Verify `whoami` at entry, before the first write and again immediately before publication. Require `username: earlAchromatic+HELM`, `agent: true`, `userKey: ghagent:68669571-2`. On mismatch quarantine immediately. No writes, publication, push or fallback identity. Resolve review, branch, revisions, every `+needs:me` resource and historical anchors before deciding. Respect named scope. Reviewable owns feedback, revisions, drafts and publication. Use the checkout for implementation and verification.
- **Before investigating code, implementing or verifying behavior**, read [engineering](references/engineering.md). Both judgement guides ship with this skill. Protect domain invariants, lifecycle, native UI and performance. Self-review the diff and test proportionately. Read [browser verification](references/browser-verification.md) before planning or running browser checks whenever static evidence is insufficient. Report failed checks and gaps. Stop delivery on failed required verification. Never claim an unverified fix.
- **Before composing replies or setting dispositions**, read [replies](references/replies.md). Answer every substantive in-scope concern. A feedback-response request permits scoped unpublished HELM drafts unless restricted. Preserve existing drafts. Respect chat-only requests.
- **Before writing drafts, committing, auditing drafts, pushing or publishing**, read [delivery](references/delivery.md). Editing and testing grant no commit permission. A direct commit or push request permits the needed commit. Require explicit approval of the final exact push and entire applicable publication together. Stop on anomalies or changes and re-audit before fresh approval. Queue publish-on-push only immediately before the approved push. Read [history rewrites](references/history-rewrites.md) before amending, rebasing, squashing or otherwise rewriting published work.
- **After every verified requested feedback end state**, including draft-only, or for a debrief request, read [continuous improvement](references/continuous-improvement.md) and run it. Maintenance requires separate explicit authorization.

## Completion

Report branch and commit state, exact checks, observations, provenance and gaps. Include draft or publication state and remaining `+needs:me` when applicable. Claim delivery only after verifying the push, ingested revision, payload, drafts and queue as applicable.
