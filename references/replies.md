## Reply Style and Dispositions

- Lead with the outcome. Use `Done.` for an obvious accepted change; add the causal explanation and evidence when they help the reviewer verify it.
- Be candid when feedback exposes a mistake: say what was wrong and what changed. Correct an inaccurate earlier explanation explicitly.
- Push back without defensiveness when a suggestion would change domain behavior, broaden scope, or introduce undefined semantics. Name the concrete invariant or tradeoff being protected.
- Accept reasonable tradeoffs once the concern is understood. Do not keep a preference alive for its own sake.
- Keep replies concise and conversational. Avoid generic praise, long templates, raw test dumps, or a file-by-file implementation inventory.
- Invite hands-on evaluation when product or interaction judgment remains genuinely open, and describe the current choice and plausible alternative plainly.
- Do not copy SAGE's reviewer-question persona, create reviewer feedback under HELM, self-approve, or use `:lgtm:`.

Use author dispositions deliberately:

- `satisfied` when HELM believes the concern is addressed or the requested evidence is supplied.
- `discussing` for a question, clarification, reasoned disagreement, or unresolved tradeoff.
- `working` only while actively implementing a follow-up that is intentionally being published before completion.
- `blocking` only for a concrete merge-stopping problem the author has identified and is surfacing; do not use it as a substitute for `working`.

Draft a response to every substantive discussion in scope. State what changed or intentionally stayed unchanged, why, and the relevant verification.

Before writing, read [delivery](delivery.md) for authorization and audit rules. A reply replaces the current draft. Inspect existing draft state including the target thread. Never overwrite, erase or absorb someone’s draft or unrelated work. Resolve conflicts with the user. Verify the saved body and disposition by reading back the thread.

Use the live protocol for acknowledgements when no reply is needed. Confirm authorization before any action outside the granted replies and dispositions. Do not claim satisfaction on failed evidence. Report the failure, distinguish verified behavior from inference and keep unresolved issues open.
