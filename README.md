# The Vibe Coding Toolkit

Chances are you didn't get up this morning thinking, “You know what I'd really like to learn today? Database normalization.”

Perhaps you're the person who spends every Friday copying information from one spreadsheet to another. Or there's something you've wanted to build for your community for years, and for the first time you're thinking, “I might actually be able to do this.”

That's who I had in mind when I put this toolkit together. I'd love for you to build something useful, break it a time or two along the way, and have some idea how to put it back together when I'm nowhere around to help.

Welcome. I'm glad you're here.

— Jan Horak

**[Choose a starting point](#start-here)** · [See the journey](resources/learning-journey.md) · [Find a prompt](resources/quick-prompts.md)

**[Open the reading edition](https://mrjanhorak.github.io/vibe-coding-toolkit/)** for search, a starter download and easier reading on a phone.

A powerful tool makes work possible, but you still need to choose the right tool and understand the job. A jackhammer might put a picture on a wall, but the wall might not appreciate it. Planning gives your tools a useful job to do.

![A person holds a jackhammer beside a small framed picture; a regular hammer rests nearby.](assets/jackhammer-picture.webp)

*Choose the tool for the job—and make a plan before you put a hole in the wall.*

You don't have to become an expert engineer before you can build something useful. Starting small, asking questions, checking results and learning from mistakes can help you become a capable builder. As a project's impact grows, so does your responsibility to bring in the expertise it needs.

## Ground rules

Keep these in mind as you choose a path. Individual guides add specific precautions where they matter:

- **Practice with made-up data.** No real names, client records, passwords or payment details until you've worked through the security and release chapters.
- **Give agents only the access they need.** A practice folder, not your whole computer; no production passwords. Telling an agent "don't deploy" doesn't stop a tool that has deploy access.
- **Check the result, not the report.** "Done! All tests pass" is a claim. Look at what actually changed and try it yourself.
- **Tools change.** Product names, prices, free tiers and menus move often. When a guide names a tool, follow that tool's current official instructions.
- **This is a learning guide, not a guarantee.** If real people's data or money is involved and you can't judge the risk yourself, get experienced help.

## Start here

- **New and ready to try something?** Begin with the [first project](guides/first-project.md): plan and check a small, fictional dog park page. The project links to [tool choices](guides/choosing-an-agent-tool.md) when you need them; you can also start with the included files without an agent. From there, [read a little code](guides/reading-code.md), fix five things in the [park repair shop](guides/debugging-playground.md), make a page [remember a choice](guides/park-shortlist.md) and then [build your own idea](guides/your-own-project.md).
- **Prefer to understand the ideas first?** Read [foundations](guides/01-foundations.md) and [planning](guides/02-planning.md), then try the first project when you're ready.
- **Already building and stuck?** Start with [when you and the agent get stuck](guides/when-stuck.md) or [quick help](resources/quick-help.md).
- **Getting ready for real users?** Work through [security](guides/07-security.md), [release](guides/08-release.md) and [maintenance](guides/maintenance.md), then the [checklists](checklists/README.md).

**Want the checklists?** [Here they are](checklists/README.md): one for learning and prototyping, one for before real users or real data, and one for AI features. Each item links to the page that explains it. For quick answers, see [quick help](resources/quick-help.md) and [reusable prompts](resources/quick-prompts.md).

Use the [learning journey map](resources/learning-journey.md) to keep track of where you are. You can move between routes as your project changes.

## The chapters

1. [Foundations and mental models](guides/01-foundations.md)
2. [Planning and prompting](guides/02-planning.md)
3. [Choose tools and architecture](guides/03-stack.md)
4. [Data modeling and databases](guides/04-data.md)
5. [Agent context and development workflow](guides/05-workflow.md)
6. [Testing, debugging and Git](guides/06-verification.md)
7. [Security and privacy](guides/07-security.md)
8. [Release, accessibility and recovery](guides/08-release.md)

**Why two example apps?** The hands-on projects use a **dog park guide** because it is small enough to practice without accounts or a database. The chapters use an **invoice tracker** because it has accounts, money and stored records, which raise questions a static page never will. Most chapter exercises work on paper, so you can learn the ideas before your own project needs them. Try each exercise before opening its suggested answer.

## Everything in the toolkit

<details>
<summary>Show the full directory</summary>

### Start building

- [First practical project: a community dog park guide](guides/first-project.md): plan and check a small page.
- [Next project: remember a park on one device](guides/park-shortlist.md): practice a small interactive feature.
- [Build something that matters to you](guides/your-own-project.md): plan, build and demonstrate your own idea.
- [Choose and start an AI coding tool](guides/choosing-an-agent-tool.md)
- [Your first few minutes in a terminal](guides/terminal-basics.md)
- [What is an IDE, and which editor should I use?](guides/editors-and-ides.md)

### Understand the pieces

- [Read code and JSON](guides/reading-code.md)
- [Make sense of an error](guides/reading-errors.md)
- [Follow a domain name through DNS and HTTPS](guides/internet.md)
- [Test an idea and estimate a monthly bill](guides/project-costs.md)
- [Understand dependencies and try an export](guides/before-you-commit.md)
- [What is a server?](guides/what-is-a-server.md)
- [Compare frameworks and libraries](guides/frameworks-and-libraries.md): understand React, Next.js, Django and other options.
- [Understand localhost, previews and deployment](guides/localhost-and-deployment.md)
- [CSS and mobile-first design](guides/css-and-responsive-design.md)

### Build with AI in your app

- [Build an AI-powered or agentic app](guides/building-ai-apps.md): plan a useful feature, its boundaries and checks.
- [How retrieval and RAG work](guides/retrieval-and-rag.md): follow a question from search to answer.
- [Try a small AI API request](guides/ai-api-example.md): explore offline first, then optionally call a model.
- [Decide how much responsibility an agent gets](guides/agent-autonomy.md): define its boundaries and checks.
- [Evaluate a fictional park assistant](examples/park-assistant-evals.md): practice scoring answers and actions with invented data.

### Plan and work with your agent

- [Reusable prompts](resources/quick-prompts.md)
- [Skills, tools and MCP](guides/skills-and-tools.md)
- [Working with parallel agents](guides/parallel-agents.md)
- [How to use the templates](templates/README.md): choose a document and check whether your draft is useful.
- Templates: [initial prompt](templates/INITIAL_PROMPT.md), [product requirements](templates/PRD.md), [agent instructions](templates/AGENTS.md), [implementation plan](templates/PLAN.md), [architecture and decisions](templates/ARCHITECTURE.md), [data model](templates/DATA_MODEL.md), [design brief](templates/DESIGN.md)
- [Set up AGENTS.md and troubleshoot context](guides/agent-context.md)

### Review and troubleshoot

- [The park repair shop](guides/debugging-playground.md) gives you five broken features, hints and a way to check each repair.
- [It works. So why would I change it?](guides/technical-debt.md) Trace a video upload and decide what is safe to clean up.
- [When you and the agent get stuck](guides/when-stuck.md)
- [Quick help](resources/quick-help.md)
- [Learn Git and review a diff](guides/git-and-diffs.md)
- [Get back to a version that worked](guides/git-and-diffs.md#getting-back-to-a-version-that-worked)
- [Inspect a page with browser developer tools](guides/browser-developer-tools.md)
- [Understand common app security failures](guides/common-app-security.md): learn where checks belong and practice with fictional examples.
- [Testing and debugging](guides/06-verification.md)

### Share and maintain

- [Choose a deployment platform](guides/deployment-options.md): compare static hosting, functions, services and workers.
- [Build and publish a mobile app](guides/mobile-apps-and-publishing.md): compare a mobile website, PWA and installed app.
- [Release, accessibility and recovery](guides/08-release.md)
- [After launch: looking after your project](guides/maintenance.md)
- [Checklists](checklists/README.md)
- [Checklist for an AI feature](checklists/ai-feature.md)

### Go deeper (intermediate)

- [Choose an authorization approach](guides/authorization-options.md): work out who can do what and where to enforce it.
- [Design for growth without guessing](guides/scalability.md): find the first bottleneck and decide what the app should do when it gets busy.
- [Worked invoice tracker documents](examples/invoice-tracker-worked-documents.md): a filled-out PRD, architecture decision, data model, and verification and release checklist.
- [Evaluate an agent's review](examples/invoice-tracker-agent-evals.md): score how well an agent judges the evidence, or work the cases by hand.

### Practice and reference

- [Worked example: invoice tracker](examples/invoice-tracker.md)
- [Capstone: Would you release this invoice tracker?](examples/invoice-tracker-capstone.md): no setup required; includes an answer key.
- [What does this check actually show?](resources/evidence-quick-reference.md)
- [Learning journey and self-check](resources/learning-journey.md)
- [Glossary and learning resources](resources/README.md)
- [Research review and limitations](resources/research-review.md)

</details>

## The loop

Discover → Define → Design → Plan → Build → Verify → Release → Iterate.

Build one feature at a time, all the way through. Look at what changed, check that it works, and save a version before moving on. If you couldn't check something, write that down instead of assuming it's fine.

**Ready to try your own idea?** [Build something that matters to you](guides/your-own-project.md) and give a two-minute demonstration without the chat open.

## Did I lose you somewhere?

If you've read the same paragraph three times and you're still wondering what on earth I'm talking about, I'd like to know. [Tell me where you got stuck](https://github.com/MrJanHorak/vibe-coding-toolkit/issues/new/choose). A page title, what you expected and what happened will do nicely. GitHub issues are public and require an account. Leave out personal details and private project files.

## For educators

Give progressively less help. Model one change, practice one together, then ask learners to predict, try and explain the next change themselves.

Use the first project as a hands-on lab and the capstone as a paper review in class or as a take-home exercise. Ask learners to defend their release decision before showing the answer key. If the class also builds an isolated test app, learners can demonstrate the two-account check there. Assess understanding and evidence, not just visual polish.

## About this toolkit

Written and maintained by Jan Horak. I started from a Gemini Deep Research report, then rewrote, corrected and expanded it, checking claims against primary sources where I could. I used AI assistants along the way to help draft, edit and review the pages and code. The decisions are mine, and so are any mistakes still in here. See the [research review](resources/research-review.md) for scope and limitations, [CONTRIBUTING](CONTRIBUTING.md) to suggest changes, and the [development plan](PLAN.md) for what's in progress.

## License and reuse

Learning material and original illustrations are offered under CC BY 4.0. The `templates/` folder and the runnable code in `examples/` are offered under MIT. See [LICENSES.md](LICENSES.md) for the exact scope, attribution and exclusions, including screenshots and third-party material.
