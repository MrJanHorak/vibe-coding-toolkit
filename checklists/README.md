# Lifecycle checklists

Use these as evidence gates, not guarantees. Mark N/A with justification.

## Before coding
- [ ] Define user, problem, stakes, scope and non-goals.
- [ ] Approve requirements, acceptance criteria, data model and ownership.
- [ ] Choose stack, hosting terms, budget and exit path.
- [ ] Separate dev/staging and production; use synthetic data.
- [ ] Set agent permissions, Git branch strategy and review expectations.

## Each feature
- [ ] Work on a branch; agree on one vertical slice.
- [ ] Review plan, assumptions and new dependencies.
- [ ] Implement loading, empty, error and accessibility states.
- [ ] Run unit, integration and end-to-end checks as appropriate.
- [ ] Review diff and actual results; document failures and untested areas.
- [ ] Commit and submit PR; require checks before merge.

## Data changes
- [ ] Review keys, constraints, indexes and ownership.
- [ ] Test versioned migration with fixtures on dev.
- [ ] Verify ordinary-user policies, storage permissions and generated types.
- [ ] Confirm backup, recovery and migration compatibility.

## Security
- [ ] No private secrets in code, browser bundles, logs or prompts.
- [ ] Test access as owner, other account and anonymous user.
- [ ] Validate server inputs, parameterize queries, secure sessions and limit abuse.
- [ ] Verify dependencies; run secret, dependency and code scans.
- [ ] Run authorized staging runtime checks; triage results.
- [ ] Confirm privacy, retention, deletion and third-party data permissions.

## Release and maintenance
- [ ] Reproducible build, CI passing, staging smoke test.
- [ ] Mobile and keyboard testing; accessible error states.
- [ ] Hosting terms, budgets, alerts, environment credentials confirmed.
- [ ] Backup restoration rehearsed; rollback procedure documented.
- [ ] Assign owner for updates, monitoring, support and incidents.

