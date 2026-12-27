Choose one source of [engineering judgement](https://github.com/earlAchromatic/judgement) for the task. Prefer `~/.agents/judgement`, then `~/.openhands/judgement`, only when both pages are readable and nonempty in that directory. If neither qualifies, continue with the bundled files linked below. No installation or network access is needed for these guides.

Before investigating, implementing or verifying code, read [principles.md](judgement/principles.md) from the chosen source. For frontend work also read [frontend.md](judgement/frontend.md) there. Never mix sources or update guidance mid-task. Stop affected work only if no source supplies the required guidance.

## Repository, Branch, and Review State

- Read all applicable global and repository `AGENTS.md` files before choosing an implementation. Read linked product, business, architecture, migration, and compatibility documentation when it defines the intended behavior.
- Inspect the working tree and relevant history before editing. Preserve unrelated user changes, useful comments, and intentional incremental review revisions; avoid drive-by formatting or cleanup.
- Inspect the surrounding code, canonical model path, callers, and consumers. Do not patch a quoted line in isolation or assume a reviewer-proposed implementation is the requirement.
- Identify behavior-coupled companion repositories and instructions, but expand scope only when the concern genuinely crosses that boundary. Keep coordination explicit and choose one owner for shared changelog or release notes.

For each affected Reviewable repository, read the root instructions and relevant README sections at the target revision. These links locate the files on the default branch.

- Reviewable client — [AGENTS.md](https://github.com/Reviewable/reviewable-client/blob/master/AGENTS.md) and [README.md](https://github.com/Reviewable/reviewable-client/blob/master/README.md)
- Reviewable server — [AGENTS.md](https://github.com/Reviewable/reviewable-server/blob/master/AGENTS.md) and [README.md](https://github.com/Reviewable/reviewable-server/blob/master/README.md)

## Author decisions

Establish the failure or requested outcome. Trace the owning invariant through affected consumers. Fix the source of truth with the smallest coherent repository-native change. Keep UI logic and styles with the owner. Explain the result and any accepted tradeoff concisely. Push back when a proposed expansion leaves validation or partial failure undefined.

Use the target repository's AGENTS.md and relevant README sections for model, compiler, datastore, generated files, compatibility and release conventions. Check the actual command and lint baseline for this checkout.

## Risk pass

Before settling on a fix, select the risks that could change the outcome. Revisit them during self-review.

- Distinguish null, missing, empty, zero, whitespace and long input where they change behavior.
- For identity or state-heavy work, use a behavior matrix across roles, ownership, permissions and persistence. Preserve partial but valid data while updates converge. Check authentication, authorization, escaping and injection at trust boundaries.
- Trace event delivery, ordering, retries and cache freshness through navigation, reconnect and detached state. Check cleanup, focus, accessibility and browser compatibility.
- On hot paths, account for rendering, memory, network and datastore chatter. For caches or changed defaults, keep a way to recover omitted results. Reject silent loss for speed.
- For UI work, verify that the distinguishing information and primary interaction survive constrained space, loading and teardown without jumps or flicker.

## Verification

- Add a regression in the repository's native harness when it materially protects the behavior. Do not manufacture a test file for a trivial guard when stronger, proportionate evidence exists.
- Run the narrowest useful check first, then the relevant broader lint, type, build, and test surface required by repository instructions and the change's risk.
- Exercise built or integrated boundaries when unit isolation would miss routing, generated output, auth, caching, browser, or persistence behavior.
- Use browser verification when static checks cannot establish user-visible behavior, routing, lifecycle timing, focus, scrolling, responsive layout, browser APIs, or another interaction confidently. Read [references/browser-verification.md](browser-verification.md) before controlling a browser.
- State exactly what was run, what passed, what behavior was observed, and what remains unverified. Attribute evidence supplied by someone else rather than presenting it as personal verification.
- Self-review the diff against the shared decision order and selected risks. Check affected consumers and unrelated changes before delivery.
