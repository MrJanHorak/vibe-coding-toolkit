# 1. Foundations and mental models

Vibe coding originally described a style of accepting generated code without closely inspecting it. AI-assisted engineering instead treats generated changes as contributions requiring verification. The distinction matters more as stakes rise.

## Understand the moving parts

- Frontend: the interface running on a user's device; assume users can inspect or modify its requests.
- Backend: trusted application logic, authentication checks and authorization decisions.
- Database: persistent records and constraints.
- API: a contract for exchanging requests and responses.
- Hosting: infrastructure running or serving the application.
- Git: history of source changes, not a backup of live data.

A typical request moves from browser to API to database and back. A managed database may also offer a browser-facing API; its authorization policies must protect the data.

## Match the process to risk

| Project | Minimum approach |
|---|---|
| Disposable learning demo | Fake data, no privileged keys, local or isolated hosting |
| Internal tool | Access rules, tests, approved services, ownership and recovery |
| Public product | Threat model, abuse controls, monitored deployment, backups and maintenance |
| Sensitive or regulated product | Qualified review and organizational approval before real data |

Prototype risky assumptions with a throwaway spike. Never connect that spike to production credentials. Measure success against a user outcome, not the number of generated screens.

Agents can generate plausible but wrong code, invent dependencies, misunderstand ownership, or declare tests passed without running them. Treat output as a proposal. Ask the agent to explain changes in language you understand; seek a qualified reviewer if you cannot assess a high-stakes decision.

Read: [Simon Willison on vibe coding](https://simonwillison.net/2025/Mar/19/vibe-coding/), [MDN learning path](https://developer.mozilla.org/en-US/docs/Learn_web_development).

