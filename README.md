# The Vibe Coding Toolkit

From idea to reliable software: a practical guide for people building with AI coding agents, including those with little programming experience.

**AI writes code; you own the decisions and outcomes.**

A powerful tool makes work possible, but you still need to choose the right tool and understand the job. A jackhammer might put a picture on a wall, but the wall might not appreciate it. Planning gives your tools a useful job to do.

![A person holds a jackhammer beside a small framed picture; a regular hammer rests nearby.](assets/jackhammer-picture.png)

*Choose the tool for the job—and make a plan before you put a hole in the wall.*

You don't have to become an expert engineer before you can build something useful. Starting small, asking questions, checking results and learning from mistakes can help you become a capable builder. As the impact of a project grows, so does your responsibility to seek the expertise and evidence it needs.

A prototype can be disposable. A product with real users, personal information or payments requires engineering discipline. This toolkit is tool-agnostic: use it with an app builder, AI editor or terminal agent.

**Need a quick answer?** Jump to [quick help](resources/quick-help.md), [reusable prompts](resources/quick-prompts.md), or the [checklists](checklists/README.md).

## Start here

**Choose your next step:**

- **New to this:** Read Chapters 1 and 2, then [build or inspect a static page](guides/first-project.md). You'll have a small page and a record of what you checked.
- **Already building:** Start with [when you get stuck](guides/when-stuck.md) or [quick help](resources/quick-help.md). You'll identify a focused next check.
- **Preparing for real users:** Work through [security](guides/07-security.md), [release](guides/08-release.md) and [maintenance](guides/maintenance.md). You'll make a release decision supported by evidence and open questions.

Use the [learning journey map](resources/learning-journey.md) to track your own progress; the longer directory below is there when you need it.


If you're learning on your own, begin with Chapters 1 and 2. You'll trace one click through a web app and turn an idea into a plan you can check. Both exercises work on paper; you don't need an agent, an account, or a paid service. Try each exercise before opening its suggested answer. If you already have a project, do the exercise once with the fake invoice tracker, then repeat it with a small feature from your own project.

Follow the chapters in order if you're new to the subject. Each one teaches a decision you'll make again in the capstone. The main path is paper-first; the templates and further reading are there when you need them, not homework to finish first.

1. [Foundations and mental models](guides/01-foundations.md)
2. [Planning and effective prompting](guides/02-planning.md)
3. [Choosing tools and architecture](guides/03-stack.md)
4. [Data modeling and databases](guides/04-data.md)
5. [Agent context and development workflow](guides/05-workflow.md)
6. [Testing, debugging and Git](guides/06-verification.md)
7. [Security and privacy](guides/07-security.md)
8. [Release, accessibility and recovery](guides/08-release.md)

## Choose your route

```mermaid
flowchart TD
    Start{"Where are you in your journey?"}
    Start -->|"New idea"| Learn["Start with foundations and planning"]
    Start -->|"Ready to try"| Build["Build the first practice project"]
    Start -->|"Already stuck"| Help["Investigate the problem"]
    Start -->|"Ready to share"| Release["Review release and maintenance"]
```

The paths below explain where each choice leads. You can move between them as your project changes.

Think of this toolkit as a choose-your-own-adventure learning journey. Start where you are, follow the path that answers your next question, and return whenever your project takes a new turn. As you practice, you'll build your own judgment and learn which tools and templates help you move forward.

- **New and learning solo:** work through Chapters 1 and 2, then try the [first practical project](guides/first-project.md). Return to the chapters as the project raises questions. The chapter exercises work on paper; the practical project needs a computer and editor, while publishing is optional.
- **Already building:** start with [when you get stuck](guides/when-stuck.md), then use the relevant chapter and checklist to examine one real feature. Use invented data while practicing.
- **Preparing for real users or a business:** work through the chapters, capstone, [release guidance](guides/08-release.md) and [maintenance guide](guides/maintenance.md). Seek qualified help for risks you cannot assess independently.

These routes build judgment and practical habits; they cannot guarantee security or substitute for every skill needed to operate a production service.

## Put it into practice

Choose the next question that fits your project. These are side paths you can visit as needed, not a list of prerequisites to complete before building.

### Start building

- [First practical project: a community dog park guide](guides/first-project.md) — plan and check a small page.
- [Next project: remember a park on one device](guides/park-shortlist.md) — practice a small interactive feature.
- [Your first few minutes in a terminal](guides/terminal-basics.md)
- [What is an IDE, and which editor should I use?](guides/editors-and-ides.md)
- [Choose and start an AI coding tool](guides/choosing-an-agent-tool.md)

### Understand the pieces

- [What is a server?](guides/what-is-a-server.md)
- [Compare frameworks and libraries](guides/frameworks-and-libraries.md) — understand React, Next.js, Django and other options.
- [Understand localhost, previews and deployment](guides/localhost-and-deployment.md)
- [CSS and mobile-first design](guides/css-and-responsive-design.md)
- [Build and publish a mobile app](guides/mobile-apps-and-publishing.md) — compare a mobile website, PWA and installed app.

### Build with AI in your app

- [Build an AI-powered or agentic app](guides/building-ai-apps.md) — plan a useful feature, its boundaries and checks.
- [How retrieval and RAG work](guides/retrieval-and-rag.md) — follow a question from search to answer.
- [Try a small AI API request](guides/ai-api-example.md) — explore offline first, then optionally call a model.
- [Decide how much responsibility an agent gets](guides/agent-autonomy.md) — define its boundaries and checks.
- [Evaluate a fictional park assistant](examples/park-assistant-evals.md) — practice scoring answers and actions with invented data.

### Plan and work with your agent

- [How to use the templates](templates/README.md) — choose a document and check whether your draft is useful.
- [Initial prompt](templates/INITIAL_PROMPT.md)
- [Product requirements](templates/PRD.md)
- [Agent instructions](templates/AGENTS.md)
- [Implementation plan](templates/PLAN.md)
- [Architecture and decisions](templates/ARCHITECTURE.md)
- [Data model](templates/DATA_MODEL.md)
- [Design brief](templates/DESIGN.md)
- [Set up AGENTS.md and troubleshoot context](guides/agent-context.md)

### Review and troubleshoot

- [Understand common app security failures](guides/common-app-security.md) — learn where checks belong and practice with fictional examples.
- [Learn Git and review a diff](guides/git-and-diffs.md)
- [Inspect a page with browser developer tools](guides/browser-developer-tools.md)
- [When you and the agent get stuck](guides/when-stuck.md)
- [Testing and debugging](guides/06-verification.md)

### Share and maintain

- [Choose a deployment platform](guides/deployment-options.md)
- [Build and publish a mobile app](guides/mobile-apps-and-publishing.md)
- [Release, accessibility and recovery](guides/08-release.md)
- [After launch: looking after your project](guides/maintenance.md)
- [Lifecycle checklists](checklists/README.md)

### Practice and reference

- [Worked example: invoice tracker](examples/invoice-tracker.md)
- [Capstone: Would you release this invoice tracker?](examples/invoice-tracker-capstone.md) — no setup required; includes an answer key.
- [What does this check actually show?](resources/evidence-quick-reference.md)
- [Learning journey and self-check](resources/learning-journey.md)
- [Glossary and learning resources](resources/README.md)
- [Research review and limitations](resources/research-review.md)

## Optional: go deeper

- [Choose an authorization approach](guides/authorization-options.md): work out who can do what and where to enforce it.
- [Choose a deployment platform](guides/deployment-options.md): compare static hosting, functions, services and workers based on what you’re shipping.
- [Design for growth without guessing](guides/scalability.md): find the first bottleneck and decide what the app should do when it gets busy.

- [Worked invoice tracker documents](examples/invoice-tracker-worked-documents.md): a filled-out PRD, architecture decision, data model, and verification and release checklist.
- [Evaluate an agent's review](examples/invoice-tracker-agent-evals.md): score how well an agent judges the evidence, or work the cases by hand. No setup required.

## The loop

Discover → Define → Design → Plan → Build → Verify → Release → Iterate.

Build one end-to-end feature at a time. Review the diff, run checks, and commit before moving on. If a check cannot run, record that limitation rather than claiming success.

See the [handbook development plan](PLAN.md) for what has been expanded and what still needs work.

## For educators

Use the capstone as a paper review in class or as a take-home exercise. Ask learners to defend their release decision before showing the answer key. If the class also builds an isolated test app, learners can demonstrate the two-account check there. Assess understanding and evidence, not just visual polish.

Adapted from a Gemini Deep Research report supplied by Jan Horak, with editorial corrections and selected primary-source checks. This is educational guidance, not a guarantee of application security. See the research review for scope.


## License and reuse

Learning material and original illustrations are offered under CC BY 4.0; the materials in the `templates/` folder are offered under MIT. See [LICENSES.md](LICENSES.md) for precise scope, attribution and exclusions, including screenshots and third-party material.
