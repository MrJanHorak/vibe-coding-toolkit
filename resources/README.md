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

## More terms for the side paths

These short definitions are starting points. Follow the links when you need an example; you don't need to memorize the table before beginning.

| Term | Plain-language meaning |
|---|---|
| [Agent skill](../guides/skills-and-tools.md) | Reusable instructions and optional supporting files for a task |
| [Worktree](../guides/parallel-agents.md) | A working folder for a Git checkout |
| [Technical debt](../guides/technical-debt.md) | Extra effort a design choice can create later |
| Refactoring | Reorganizing code while preserving its visible behavior |
| Regression | Something that used to work breaks after a change |
| Autonomy | How much decision-making or action a system can perform within given boundaries. [Example](../guides/agent-autonomy.md) |
| Cross-site request forgery (CSRF) | An unwanted action prompted by another site when a browser sends authentication information automatically. [Example](../guides/common-app-security.md#4-the-login-provider-handles-security) |
| Cross-site scripting (XSS) | Untrusted content being treated as executable code in a user's browser. [Example](../guides/common-app-security.md#3-its-just-a-review) |
| SQL injection | Untrusted input being interpreted as part of a database command. [Example](../guides/common-app-security.md#2-the-form-wont-let-someone-enter-that) |
| Session | A way an application recognizes a user across requests after sign-in. [Example](../guides/common-app-security.md#4-the-login-provider-handles-security) |
| Chunk | A piece of a longer document used for retrieval; it should retain useful source details. [Example](../guides/retrieval-and-rag.md) |
| Context poisoning, distraction, confusion and clash | Patterns where incorrect, excessive, irrelevant or conflicting context can mislead an agent. [Example](../guides/agent-context.md) |
| Context window | The information a model can consider in a particular request, subject to the tool and model's limits. [Example](../guides/agent-context.md) |
| Embedding | A numerical representation used to compare content for similarity. [Example](../guides/retrieval-and-rag.md) |
| Hybrid search | Search that combines approaches, such as keyword and vector search. [Example](../guides/retrieval-and-rag.md) |
| Index | An organized structure that helps a system find information. [Example](../guides/retrieval-and-rag.md) |
| Keyword search | Search that matches words or terms in content. [Example](../guides/retrieval-and-rag.md) |
| Vector database | A system for storing and searching vectors, often with source metadata. [Example](../guides/retrieval-and-rag.md) |
| Agentic feature | A feature that can use tools or take multiple steps toward a goal, subject to the access it is given. [Example](../guides/building-ai-apps.md) |
| Backend | Application logic or services that handle work outside the user's interface, such as applying trusted access rules. [Example](../guides/01-foundations.md) |
| CSS | A language for styling and laying out web content. [Example](../guides/css-and-responsive-design.md) |
| Developer tools (DevTools) | Browser tools for inspecting a page, trying temporary changes and investigating problems. [Example](../guides/browser-developer-tools.md) |
| Eval | A repeatable evaluation using defined cases and criteria to examine AI behavior. [Example](../examples/park-assistant-evals.md) |
| Framework | A set of tools and conventions that helps organize an application. [Example](../guides/frameworks-and-libraries.md) |
| Frontend | The part of an application a person interacts with. [Example](../guides/01-foundations.md) |
| IDE | An integrated development environment: an application bringing together tools for working on software. [Example](../guides/editors-and-ides.md) |
| Library | Reusable code that helps a program perform a job. [Example](../guides/frameworks-and-libraries.md) |
| Localhost | An address referring to the device opening it; another person's localhost refers to their own device. [Example](../guides/localhost-and-deployment.md) |
| Model | An AI system used to generate or transform output from input; its answers need appropriate checks. [Example](../guides/building-ai-apps.md) |
| Responsive design | An approach that adapts an interface to available space and user needs. [Example](../guides/css-and-responsive-design.md) |
| Retrieval-augmented generation (RAG) | An approach that retrieves information and provides it to a model for a response. Retrieved information can still be wrong or inaccessible to a user. [Example](../guides/building-ai-apps.md) |
| Server | A computer providing a service or software that receives requests and responds. [Example](../guides/what-is-a-server.md) |
| Tool call | A request from an assistant or application to use a tool, such as a search or database operation; the app must enforce its permissions. [Example](../guides/building-ai-apps.md) |
| Untrusted content | Information such as a web page or document that should not automatically become an instruction for an agent. [Example](../guides/building-ai-apps.md) |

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
| Trace an AI request and run a small search offline | [Park API example](../guides/ai-api-example.md) — walkthrough and optional live request | After the AI app guide; no account needed for offline mode. |
| Explore four context failure patterns | [How Long Contexts Fail](https://www.dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html) — article | Alongside [agent context](../guides/agent-context.md); compare the claims with your own observations. |
| Understand retrieval and how it relates to generated answers | [Google Cloud: What is RAG?](https://cloud.google.com/use-cases/retrieval-augmented-generation) — introductory article | After the [AI app guide](../guides/building-ai-apps.md); check its assumptions against your own data and access rules. |
| Explore prompt injection and possible defenses | [OWASP prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) — technical reference | After the [AI app guide](../guides/building-ai-apps.md); use it as a deeper reference, not a guarantee of prevention. |
| Practice browser inspection | [MDN browser developer tools](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Tools_and_setup/What_are_browser_developer_tools) — guided reading | Alongside the [DevTools side path](../guides/browser-developer-tools.md). |
| Understand agent evals beyond the paper exercise | [Anthropic's guide](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — article | After the [agent evaluation exercise](../examples/invoice-tracker-agent-evals.md); compare the cases, trials and scoring approach. |

A tutorial can use a specific product without making it the only correct choice. Provider documentation is particularly helpful for current setup and limits; compare it with independent sources and your project's needs. Check accessibility and any account, privacy or cost conditions for your own circumstances.
