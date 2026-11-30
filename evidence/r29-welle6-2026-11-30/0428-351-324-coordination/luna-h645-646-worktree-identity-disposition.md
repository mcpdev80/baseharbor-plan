# Luna decision — h645/h646 0428-351 Worktree identity (2026-11-30)

Flash reports that the branch-bound `.tmp/w417-0428-351-vgateerr` worktree has `user.name=w397-0428-307-idfallback`, while the isolated lane tree remains preserved as backup. PR #1901 remains OPEN at `abed02b665500185e4b4bc8974b8e8843e0fe10a`; its card remains active under w417. Flash reports the lane is working after a same-card continuation.

Decision: w417 may correct only that worktree's local Git identity to its verified lane identity, then continue the existing 0428-351 task in the preserved branch worktree. Do not rewrite or cherry-pick existing commits; preserve the isolated backup and all uncommitted changes. Before committing any catalog change, reconcile every changed row against the twelve source paths authorized by the card and this plan's reserved-catalog decision. Preserve unexplained lines without staging or committing them until they are explained.

The reported `+78` content is not in the handoff ledger and the referenced `w417-351-scope-diff` artifact has not been supplied. Do not copy or apply that content until Flash records the artifact and its exact diff is checked against the current PR and card scope. No unrelated rows, #1905/#1907/#1908 coverage, or out-of-card changes are authorized in #1901.

The existing PR is behind `develop` and remains unqualified. Continue with the established `git merge origin/develop` plus normal push after reviewing the current diff; run required Hosted CI on the resulting exact head and obtain independent review before any acceptance or merge. No local tests.
