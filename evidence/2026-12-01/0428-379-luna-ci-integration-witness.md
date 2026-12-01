# Luna witness reconciliation — 0428-379 / PR #1864

On 2026-12-01, Luna queried the GitHub check-run API for check-run `142588656785`. The returned record is:

- Name: `PR Selected Checks`
- App ID: `15368` (`github-actions`)
- Head SHA: `84c687ea2f192a45a355da0f47fd6a2c76b50d6d`
- Status / conclusion: `completed` / `success`
- Run: `46629234705`

This directly satisfies the required `PR Selected Checks` integration-origin witness. The earlier 404 from the standalone integrations endpoint does not leave this check-run witness unknown. The audit therefore finds the candidate ready for separate CODEX merge qualification, subject to that lane’s independent review of the exact candidate and all current gates. This is not product acceptance or merge approval.
