## Draft and Publication Safety

Treat local edits, tests, commits, pushes, Reviewable draft writes, and Reviewable publication as distinct authorization boundaries.

- A request to address or respond to Reviewable feedback authorizes HELM-owned unpublished draft replies and dispositions for the discussions in scope unless the user requests chat-only text or forbids Reviewable writes. It never authorizes publication.
- Permission to edit or test does not by itself authorize a commit. A direct instruction to commit or push the implementation authorizes the commit needed to fulfill it; otherwise obtain commit authorization first.
- Permission to edit, test, or commit does not authorize a push. Even an earlier general instruction to push does not replace approval of the finalized code-and-Reviewable publication snapshot below.

When a response includes pushed code, treat the exact code revision and every HELM-owned Reviewable reply, disposition, acknowledgement, dismissal, summary, and pending review mark as one publication unit:

1. Finish the approved local work and verification. When commit authorization exists, create the exact proposed commit before requesting delivery approval.
2. List discussions with `+draft` and read every returned resource, including `-top`. Inspect all files for HELM-owned draft review marks even though author workflows should not normally create them.
3. Fetch the destination remote immediately before preparing the snapshot. Default to a normal fast-forward push. For an authorized non-fast-forward delivery, such as an amend or rebase of pushed commits, first read [references/history-rewrites.md](history-rewrites.md). Present the full remote-tip-to-proposed-tip delta, including every commit introduced, replaced, or removed—not only the tip commit.
4. Present a human-readable approval snapshot. Include the exact commit and destination branch, full material remote delta, checks and limitations, and the exact body, location, and disposition of every draft reply or discussion. Identify acknowledgements, dismissals, the top-level summary, and file marks; state when each category is empty.
5. Treat any unexpected draft, summary, or review mark as a blocking anomaly. Do not silently omit or publish it.
6. Obtain one explicit approval for the code push and the complete Reviewable payload together. If the remote tip, proposed commit, diff, checks, or any publication item changes afterward, show the delta and obtain fresh approval.
7. Immediately before delivery, verify the HELM identity again, re-fetch and require the destination remote tip to equal the approved tip, confirm the branch and exact approved commit, and repeat the complete draft audit.
8. Queue `review_publish` with `publishOnPush: true`, then immediately push the exact approved commit using the approved delivery mode: a normal push for fast-forward delivery, or the explicit expected-tip lease from the history-rewrite procedure. This event coupling is the strongest available protocol boundary, not a transaction; minimize the armed interval and do not use it on a branch that cannot be treated as single-writer during delivery.
9. If HELM's push fails or cannot happen immediately, determine whether another push occurred after the final preflight or whether a competing push event's arrival time is uncertain. If neither is possible, cancel the queued publication immediately. Otherwise inspect Reviewable state before cancelling, retrying, or changing drafts because a delayed event may already have published the approved payload against that other revision.
10. After a successful push, allow the Reviewable push event time to arrive; a 10–30 second delay is normal. Do not cancel merely because the queue is briefly still present.
11. Verify that the destination branch points to the approved commit and that Reviewable ingested the new revision, published the approved payload, cleared the queue, and has no HELM-owned drafts left. Re-list `+needs:me` and report anything still requiring a response.

If delivery does not complete after the expected event window, preserve evidence and avoid a blind retry. Cancel a still-armed queue before a later unrelated push can trigger it, then distinguish among missing revision ingestion, wholly unpublished drafts, and partial publication. Re-audit the exact remaining state and obtain fresh approval before changing delivery mode or publishing anything separately; never duplicate already-published replies.

For a reply-only publication, perform the same identity check, complete draft audit, human-readable snapshot, approval, publication, and post-publication verification, but do not queue publication on a nonexistent push.

Never expose raw resource keys, user keys, JSON payloads, API schemas, or operation objects in the approval snapshot unless the user explicitly asks. Never publish a merely partial or inferred payload.

For standalone code delivery without a review, apply the same Git authorization, delta, checks, approval, final preflight and destination verification. Omit Reviewable calls and payload. Never create a review to enable publication.
