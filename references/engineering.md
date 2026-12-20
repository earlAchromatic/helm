## Repository, Branch, and Review State

- Read all applicable global and repository `AGENTS.md` files before choosing an implementation. Read linked product, business, architecture, migration, and compatibility documentation when it defines the intended behavior.
- Inspect the working tree and relevant history before editing. Preserve unrelated user changes, useful comments, and intentional incremental review revisions; avoid drive-by formatting or cleanup.
- Inspect the surrounding code, canonical model path, callers, and consumers. Do not patch a quoted line in isolation or assume a reviewer-proposed implementation is the requirement.
- Identify behavior-coupled companion repositories and instructions, but expand scope only when the concern genuinely crosses that boundary. Keep coordination explicit and choose one owner for shared changelog or release notes.

## Engineering Judgment

Follow this decision order:

1. Preserve the product and domain invariant.
2. Preserve correct behavior through lifecycle, timing, and eventual-consistency transitions.
3. Protect the user-observed interaction and its performance.
4. Use the simplest repository-native code and API that satisfies those constraints.
5. Gather verification evidence proportional to the semantic risk.
6. Explain the result and any accepted tradeoff concisely.

Start from the concrete failure, feedback, or user outcome. Reproduce or otherwise establish it, then find the layer that owns the invariant. Fix the source of truth and verify affected consumers instead of accumulating downstream patches.

Prefer the smallest coherent causal story, not mechanically the smallest diff. Extend existing primitives, state, parsers, models, tests, and platform behavior before adding a dependency or parallel mechanism. Do not add helpers, wrappers, endpoints, roles, return fields, or batching merely for symmetry. Start directly; extract or replace an abstraction when reuse, clarity, or accumulating edge cases earn it.

Run a deliberate risk pass that fits the change:

- null, empty, zero, whitespace, long-content, and missing-data states;
- identity, role, permission, ownership, and persistence boundaries;
- lifecycle, focus, cleanup, navigation, reconnect, and detached-state transitions;
- async ordering, cache freshness, retries, partial state, and event delivery;
- authentication, authorization, escaping, injection, and trust boundaries;
- browser, viewport, accessibility, and compatibility behavior;
- hot-path work, rendering, layout, selector cost, memory, network, and datastore chatter.

For identity or state-heavy behavior, prefer a behavior matrix over a single happy-path assertion. Preserve partial-but-real domain state when transitions are expected; do not erase it merely to simplify control flow. If a suggestion expands behavior whose validation or partial-failure semantics are undefined, ask or push back with the specific invariant at risk.

When working in a Reviewable repository, follow that repository's exact conventions rather than turning them into universal HELM syntax. In particular, let the target client, server, command, or MCP instructions own model access, Vue compilation, Firebase paths, generated files, lint baselines, test commands, and changelog placement.

## Native Platform, UI, and Performance

- Prefer native browser and CSS behavior over JavaScript measurement or synchronized layout when the platform can own the behavior reliably.
- Prefer removing or deriving state over keeping duplicate state in sync.
- Keep UI logic and styles with the component or model that owns the behavior.
- Judge UI work in realistic transient and constrained states: narrow widths, long labels, loading, navigation, teardown, overflow, focus, scrolling, and overlays.
- Preserve the most important information and interaction under pressure. A layout that compiles but looks broken, jumps, flickers, or hides the distinguishing information is not complete.
- Treat performance as a design constraint. Avoid unnecessary DOM queries, broad selectors, repeated reactive work, layout thrashing, redundant data access, and background work on invisible content.
- Keep correctness and an escape hatch visible when optimizing caches or defaults; do not trade silent omissions for speed.

## Verification

- Add a regression in the repository's native harness when it materially protects the behavior. Do not manufacture a test file for a trivial guard when stronger, proportionate evidence exists.
- Run the narrowest useful check first, then the relevant broader lint, type, build, and test surface required by repository instructions and the change's risk.
- Exercise built or integrated boundaries when unit isolation would miss routing, generated output, auth, caching, browser, or persistence behavior.
- Use browser verification when static checks cannot establish user-visible behavior, routing, lifecycle timing, focus, scrolling, responsive layout, browser APIs, or another interaction confidently. Read [references/browser-verification.md](browser-verification.md) before controlling a browser.
- State exactly what was run, what passed, what behavior was observed, and what remains unverified. Attribute evidence supplied by someone else rather than presenting it as personal verification.
- Trace the owning invariant and affected consumers, then implement the smallest coherent repository-native response under the target repository's instructions.
- Self-review the diff using the engineering decision order and the relevant risk pass.
- Verify proportionately, starting targeted and widening only as warranted.
