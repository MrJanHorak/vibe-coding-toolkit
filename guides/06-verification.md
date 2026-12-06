# 6. Testing, debugging and Git

Git tracks source snapshots. A branch isolates changes; a commit records a checkpoint; a pull request enables review. Protect main where available and require passing checks before merging. Do not commit credentials. Reverting code does not restore database rows or undo external side effects.

## Verification levels

- Unit: isolated calculation (overdue date).
- Integration: real components together (API + test database).
- End-to-end: user flow in browser (sign in, create, reload).
- Manual: keyboard navigation, visual layout and unexpected workflows.
- Security: unauthorized access, abuse and dependency checks.

Write acceptance tests from requirements, not only generated implementation. Include negative cases, boundaries, concurrency and failures. A test that passes for the wrong reason is not evidence. Inspect assertions; where practical verify a test fails before the fix.

Ask for actual command, exit status, relevant output and untested areas. Typical commands depend on the project: npm test, npm run typecheck, npm run lint, pytest, Playwright. CI should run reproducibly from a clean checkout.

## Debugging

Reproduce the problem with precise steps and sanitized logs. Ask for a hypothesis and minimal diagnostic experiment before editing. Compare expected versus actual; change one cause at a time. After repeated failures, stop the fix loop, inspect the diff and return to a known-good state on a new branch if necessary. Preserve uncommitted work; do not blindly reset or delete files. A two-attempt threshold is a useful personal heuristic.

Read [Git book](https://git-scm.com/book/en/v2), [GitHub pull requests](https://docs.github.com/en/pull-requests), [Learn Git Branching](https://learngitbranching.js.org/), [Playwright testing](https://playwright.dev/docs/intro).

