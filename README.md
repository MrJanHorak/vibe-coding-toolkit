# The Vibe Coding Toolkit

From idea to reliable software: a practical guide for people building with AI coding agents, including those with little programming experience.

**AI writes code; you own the decisions and outcomes.**

A prototype can be disposable. A product with real users, personal information or payments requires engineering discipline. This toolkit is tool-agnostic: use it with an app builder, AI editor or terminal agent.

## Start here

If you're learning on your own, begin with Chapters 1 and 2. You'll trace one click through a web app and turn an idea into a plan you can check. Both exercises work on paper; you don't need an agent, an account, or a paid service. Try each exercise before opening its suggested answer. If you already have a project, do the exercise once with the fake invoice tracker, then repeat it with a small feature from your own project.

The numbered chapters give you one route through the material. Some are still short reference guides while the self-paced lessons are being expanded.

1. [Foundations and mental models](guides/01-foundations.md)
2. [Planning and effective prompting](guides/02-planning.md)
3. [Choosing tools and architecture](guides/03-stack.md)
4. [Data modeling and databases](guides/04-data.md)
5. [Agent context and development workflow](guides/05-workflow.md)
6. [Testing, debugging and Git](guides/06-verification.md)
7. [Security and privacy](guides/07-security.md)
8. [UI, deployment and maintenance](guides/08-release.md)

## Put it into practice

- [Lifecycle checklists](checklists/README.md)
- [Initial prompt](templates/INITIAL_PROMPT.md)
- [Product requirements](templates/PRD.md)
- [Agent instructions](templates/AGENTS.md)
- [Implementation plan](templates/PLAN.md)
- [Architecture and decisions](templates/ARCHITECTURE.md)
- [Data model](templates/DATA_MODEL.md)
- [Design brief](templates/DESIGN.md)
- [Worked example: invoice tracker](examples/invoice-tracker.md)
- [Capstone: Would you release this invoice tracker?](examples/invoice-tracker-capstone.md) (no setup required; includes an answer key)
- [Glossary and learning resources](resources/README.md)
- [Research review and limitations](resources/research-review.md)

## The loop

Discover → Define → Design → Plan → Build → Verify → Release → Iterate.

Build one end-to-end feature at a time. Review the diff, run checks, and commit before moving on. If a check cannot run, record that limitation rather than claiming success.

See the [handbook development plan](PLAN.md) for what has been expanded and what still needs work.

## For educators

Use the invoice example as a classroom exercise. Ask learners to explain the data model, demonstrate a two-account authorization test, review a pull request, and describe recovery before deploying. Assess understanding and evidence, not just visual polish.

Adapted from a Gemini Deep Research report supplied by Jan Horak, with editorial corrections and selected primary-source checks. This is educational guidance, not a guarantee of application security. See the research review for scope.

