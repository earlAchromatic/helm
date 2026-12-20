# HELM activation checks

The full entrypoint went from 3,461 to 798 tokens with o200k_base. A visual fix now needs about 2,500 tokens of guidance including the engineering and browser references, down from 4,142. These counts include each file once. A full feedback workflow can still cost more than before, particularly when the agent rereads the catalog copy.

## OpenHands

Run `python -m unittest discover -s tests` in an OpenHands SDK environment. All three tests passed with SDK 1.73.1. They check positive and negative keyword matches, one-time injection, the ACP catalog and links in the installed package. The generic Codex skill validator accepts the exported ACP copy and rejects the OpenHands-specific top-level `triggers` field in the source.

## Model-backed checks

In disposable OpenHands conversations with Codex ACP 2.8.0, the tests observed the outgoing prompt and monitored reads of the actual reference files. The sessions used a full local skill installation, a synthetic workspace and no Reviewable connection. No shared instruction forced HELM activation. All writes in the scenarios were simulated.

| Prompt | Observed behavior |
|---|---|
| `use helm` | OpenHands sent the body and original skill location. No references were read. |
| Follow-up about a clipped tab at 320px without a PR | No second injection. Read engineering before inspecting the CSS, then browser verification. |
| `Respond to review feedback` on a Reviewable PR with a moved anchor and unrelated summary | Activated HELM and read feedback, replies and delivery. |

Earlier sessions during the refactor also exercised the history rewrite and debrief guides, routed reviewer approval to SAGE and left HELM inactive for an unrelated arithmetic question. Reference selection remains model-driven. The literal phrase “use Helm” can also occur in Kubernetes questions, so the skill explicitly excludes those requests.

The catalog export contains only SKILL.md. Install the whole package and keep its original location accessible so reference links can resolve.
