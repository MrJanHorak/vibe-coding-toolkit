# 2. Planning and prompting

Before coding, decide the problem, user, primary workflow, non-goals, data ownership, technology constraints, risk level, operating budget, deployment and exit path. Decide which services may receive user data and who maintains the app.

## Interview first

Ask the agent to interview you about ambiguities, then draft a one-page PRD. Review assumptions before implementation. Do not select frameworks purely because an agent suggests them. Ask for alternatives and trade-offs, including the option of not building a feature.

A useful specification contains:
- User story: As a [role], I want [action] so that [benefit].
- Business rules: what counts as valid, who may do it, and exceptions.
- Trigger → action → result, including empty, loading, failure and retry states.
- Acceptance criteria: observable pass/fail scenarios.
- Non-goals: what is explicitly excluded.

## Vertical slices

Instead of building all screens, then all endpoints, build one complete flow: create an invoice, persist it, display it, verify permission boundaries. Then add editing or search. Each slice must leave the app in a working state.

## Prompt pattern

Context + outcome + scope + constraints + relevant files + acceptance checks + approval boundaries.

Example: “Implement only invoice creation using the approved data model. Show the plan first. Reject invalid amounts on the server. Test a valid submission, invalid submission and unauthorized request. Do not change auth or dependencies without explaining why. Report actual commands and results.”

Use a new session when unrelated history causes confusion; provide the current PRD, plan, decisions and relevant files. Time spent planning is a heuristic, not a guarantee.

Use [PRD](../templates/PRD.md) and [initial prompt](../templates/INITIAL_PROMPT.md). Read [Supabase prompting guidance](https://supabase.com/blog/vibe-coding-best-practices-for-prompting).

