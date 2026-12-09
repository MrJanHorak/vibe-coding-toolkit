# Lifecycle checklists

Use these as evidence gates, not guarantees. Choose the sections that fit your project, and mark items that do not apply as N/A with a reason. A checkbox is a reminder to find evidence, not proof by itself.

- **Static practice page:** start with scope, feature review, narrow-screen and keyboard checks. A database migration is N/A if there is no database.
- **App with accounts or stored data:** add the relevant data, security, release and recovery checks.
- **App with an AI feature:** use the [AI feature checklist](ai-feature.md) alongside the relevant lifecycle checks.

A small local practice project may not have a staging environment or CI. Record what you checked and what remains untested; apply stronger checks as the project and its risks grow.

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

For plain-language examples of the failures these checks address, see [common app security failures](../guides/common-app-security.md). Apply checks to an isolated environment with invented data and record what you actually verified.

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

