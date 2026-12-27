# Engineering judgement

Start with a concrete user outcome. What must remain true, which layer knows it, and who observes the result? When priorities compete, preserve the domain contract first, then correctness during transitions, then interaction quality and performance. Choose the simplest implementation that survives those checks.

## Find the owner

Trace a minimal valid input through the canonical model to its consumers. A safeguard in a caller only counts if every relevant path uses it. Fixing a shared parser may touch more lines and still be simpler than teaching each consumer the same exception.

For normalization, distinguish raw input, canonical identity and preserved display value. Check writes, reads, caches and external boundaries. A second conversion at a genuinely independent input can be necessary.

## Make complexity earn its keep

Try the existing primitive first. Ask which concrete failure, duplication or ambiguity a new helper, dependency, endpoint or return field removes. Start directly when the only argument is symmetry. Extract when it gives a rule one owner or makes accumulating cases easier to reason about. Prefer structured parsing when the input has a grammar.

Derive facts instead of synchronizing copies. Keep independent state when it represents something different, such as a pending edit or a historical snapshot. For each watcher, timer or cache, identify who invalidates it, when it stops and what happens if work completes late. Check the cost at realistic frequency and scale, including repeated reads and work for invisible content. An optimization that silently drops valid results needs a correctness path.

## Exercise the transition

Separate unknown, empty and populated when they imply different actions. A mounted collection can exist before records arrive. A partial record may contain real information worth preserving. Follow one transition through the final consumer, including stale callbacks after teardown or reconnect when relevant.

For identity or permission changes, vary actor, owner and access independently. Check the enforcing boundary, including stale credentials and untrusted input. For async changes, reverse completion order, consider early rejection and retry after partial success.

## Decide with evidence

Choose the smallest check that could disprove the claim. Cross the real boundary when isolation hides routing, persistence, generated code or rendering. Attribute supplied evidence and name what remains unknown. A preference alone is weak grounds to insist on a change. Explain what becomes easier, faster or safer and accept a justified tradeoff.

For visible interaction, layout or rendering work, read [frontend](frontend.md).
