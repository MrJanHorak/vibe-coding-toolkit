# Glossary and further learning

| Term | Meaning |
|---|---|
| Acceptance criterion | An observable outcome that tells you whether a requirement was met |
| Assertion | A specific result a test expects to find |
| Branch | A distinct line of Git work |
| Diff | The actual differences between two versions or states |
| Idempotent retry | Repeating the same identified attempt has no additional effect; a deliberate new attempt can still create a new record |
| Rollback | Returning to an earlier build or configuration; not necessarily restoring stored records |
| Restore | Recovering data from an earlier backup or recovery point |
| API | Contract for communicating between systems |
| CRUD | Create, read, update, delete |
| AuthN / AuthZ | Identity verification / permission checks |
| RLS | PostgreSQL policies limiting row access |
| ORM | Application-to-database mapping library |
| Migration | Versioned schema change |
| CI | Automated checks on changes |
| PR | Proposed change for review |
| MVP | Smallest useful product to validate an idea |
| Vertical slice | One complete user outcome across layers |
| MCP | Protocol for connecting AI clients to tools/context |
| Prompt injection | Untrusted content attempting to redirect agent behavior |
| Secret | Confidential credential granting access |

## Learning path
1. [MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development) — web basics.
2. [The Odin Project](https://www.theodinproject.com/) — practical development.
3. [Learn Git Branching](https://learngitbranching.js.org/) — version control.
4. [SQLBolt](https://sqlbolt.com/) — interactive SQL.
5. [PostgreSQL](https://www.postgresql.org/docs/) — data design.
6. [GitHub Docs](https://docs.github.com/) — review and automation.
7. [OWASP Developer Guide](https://devguide.owasp.org/) — security.
8. [Playwright](https://playwright.dev/docs/intro) — browser testing.
9. [AGENTS.md](https://agents.md/) and [MCP](https://modelcontextprotocol.io/) — agent workflows.
10. [WCAG](https://www.w3.org/WAI/standards-guidelines/wcag/) — accessibility.
11. [Anthropic: Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — tasks, trials and graders; use with the [paper exercise](../examples/invoice-tracker-agent-evals.md).

## Choose a resource for the question in front of you

You don't need to finish every course. Choose one that helps with the task you have, then return to your project. Formats and provider requirements can change; check the current page before signing up or spending money.

| If you want to… | Resource and format | Where to use it |
|---|---|---|
| Learn how files, a browser and an editor fit together | [MDN Getting started](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started) — beginner reading and exercises | Before or during the [first project](../guides/first-project.md). |
| Watch an introduction to version control | [GitHub: A brief introduction to Git for beginners](https://www.youtube.com/watch?v=r8jQ9hVA2qs) — video | Before reviewing changes in Chapter 5. Check the video's available captions and current interface. |
| Practice GitHub's branch and review workflow | [GitHub Hello World](https://docs.github.com/en/get-started/start-your-journey/hello-world) — guided tutorial; GitHub account needed for hands-on steps | While learning to create a branch and pull request. |
| Practice SQL with small queries | [SQLBolt](https://sqlbolt.com/) — interactive lessons | After the invented records in Chapter 4; start with the first lesson. |
| Understand and check accessibility | [web.dev Learn Accessibility](https://web.dev/learn/accessibility/welcome) — course and reference | Alongside Chapter 8's keyboard and usability checks. |
| Understand agent evals beyond the paper exercise | [Anthropic's guide](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — article | After the [agent evaluation exercise](../examples/invoice-tracker-agent-evals.md); compare the cases, trials and scoring approach. |

A tutorial can use a specific product without making it the only correct choice. Provider documentation is particularly helpful for current setup and limits; compare it with independent sources and your project's needs. Check accessibility and any account, privacy or cost conditions for your own circumstances.
