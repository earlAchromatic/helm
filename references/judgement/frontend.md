# Frontend judgement

Start with what the user must still recognize or do when space or time runs out. With two long paths sharing a prefix, can someone still tell which file they are choosing? Check narrow widths, loading, overflow and scrollbar appearance. Look for a disabled-looking active control, a jumping target, a clipped menu or a flash on first paint. Inspect keyboard focus, hover, selection, contrast and overlay placement as relevant.

Try native layout, overflow, validation, focus and scrolling before introducing measurement or synchronized state. If CSS can express the constraint, let the browser maintain it. If behavior depends on information CSS cannot expose, choose the narrowest suitable API. For example, observe an element's size to resize a canvas backing store. Check initial render, feedback loops and disconnection.

Keep styles near the owner. Check the final selector term, matching scope and effects on neighboring components. Follow a frequent interaction on a large view. Count repeated queries, reactive invalidations and forced layout reads after writes. Prefer stable layout and compositor-friendly animation. Pause expensive work offscreen when resumption preserves correctness.
