# Architecture and decisions

An **architecture document** is a map of how the main pieces of your project fit together and why you chose them. It can help you and your coding agent answer questions such as: Where does a visitor's request go? Where is information stored? Who checks whether someone is allowed to see it?

Think about planning a small shed. Before choosing the color of the door, you might sketch where the shed will sit, how you will reach it, and whether it needs electricity. You don't need an architect's entire blueprint to store a lawnmower. A few useful notes can help you avoid discovering later that there is no door big enough to get it back out.

This template is a **starting point**, not a form you must complete perfectly. A static practice page may need only a few sentences. A project with accounts, payments, private information or an AI feature needs more careful decisions and checks.

## How to use this page

1. **Copy the blank template** below into an `ARCHITECTURE.md` file in your project folder. On GitHub, you can copy the raw Markdown; in an editor, create the file and paste it there.
2. Start with **one thing a user does**, such as opening a page or saving an invoice. Trace what happens from the user's action to the result.
3. Fill in what you know. Write **“not applicable”** when a piece isn't needed, and **“undecided”** or **“not verified”** when you don't know yet. Don't add a database, login or other service just to fill a heading.
4. Record at least one decision and a reasonable alternative. Explain what you gain, what you give up and what might cause you to revisit it.
5. Update the map when the project changes. If an agent helps, check its claims against the actual files and settings; its description is not proof that the design has been implemented or tested.

You can write in ordinary sentences, make a small diagram, or do both. The important part is that you can follow the path and identify the unanswered questions. For a larger example, read the [worked invoice tracker architecture decision](../examples/invoice-tracker-worked-documents.md#architecture-decision-record-use-one-application-server).

## See a small example first

Imagine your first fictional dog park guide is a static page: visitors read three invented park descriptions. There are no accounts, forms, databases or AI features.

**One visitor action:** Someone opens the page in a browser.

```mermaid
flowchart LR
    Visitor["Visitor's browser"] -->|Requests page| Host["Static file host"]
    Host -->|Returns HTML and CSS| Visitor
```

**Example notes:**

- **Pieces and flow:** The browser requests the page and its stylesheet from a static host. The host returns those files and the browser displays them. During local practice, the learner can open the files directly; no public host is needed yet.
- **Data and access:** The fictional descriptions are written in the page files and are public if published. There are no accounts, visitor submissions or private records in this version. We have not implemented or tested a publishing setup yet.
- **Decision:** Start with HTML and CSS. A framework is another option, but for three static listings it would add a setup step we don't currently need.
- **Revisit:** If we decide to accept reviews, we must plan storage, permissions, moderation and privacy before adding them.

This is enough to map that small version. It would **not** be enough for a shared invoice tracker: there we would need to explain identity, ownership, persistent storage, environment separation and recovery. The [worked invoice example](../examples/invoice-tracker-worked-documents.md#architecture-decision-record-use-one-application-server) shows one proposed approach.

## What do these headings mean?

You don't need to memorize the terms. Use the questions as prompts and follow the links when your project needs more detail.

| Heading | What to write or ask |
|---|---|
| **System context** | Who uses the project and what are the main pieces? For example, a browser, a server, a database or an external service. Include only pieces that exist or are being considered. |
| **Request flow and trust boundaries** | Follow one action from start to finish. Where does information cross from a user's device into a system you control or a third-party service? Which trusted server or data service verifies permissions before accessing protected records? |
| **Stack and versions** | Which languages, frameworks, services or major versions have you actually chosen? Mark undecided items; don't invent a version. |
| **Authentication and authorization** | Authentication asks **who are you?** Authorization asks **what may you do?** If the project has protected data or actions, record where each is checked and link to relevant rules. Mark N/A for a public static page with no protected actions. See [authorization options](../guides/authorization-options.md). |
| **Environment separation** | Where do you build and test, and where does the live version run? Can a practice or preview environment accidentally access production data or credentials? A static page run only on your computer may not yet have a production environment. |
| **Deployment and recovery** | How will the project get to its intended users? What would you do if a release fails or stored data is lost? A code rollback and restoring data are different actions. Mark unknown steps and [explore deployment](../guides/deployment-options.md) when needed. |
| **Data and sensitive information** | What information moves between the pieces, where is it stored, and who should see it? Note secrets and personal information without putting their values in this document. |
| **Cost and exit path** | What could cost money as usage grows? If a service changes price or closes, can you retrieve your code and data in a usable form? Record unknowns rather than guessing. |

A **trust boundary** is a point where information or a request moves between parties or systems with different levels of trust. For example, a browser can ask to view an invoice, but a trusted service must verify the signed-in user's permission before returning a protected record. A note in this document or an agent prompt does not enforce that rule. A properly configured managed data service may enforce the rule instead of a separate application server; document and verify whichever boundary your design actually uses.

## Blank template: copy this into your project

The prompts in brackets are reminders, not answers. Remove or replace them as you learn. Link to your PRD, plan or data model instead of copying the same detail into every document.

```markdown
# Architecture and decisions

**Project / version:** [name and the part of the project this describes]
**Status / last reviewed:** [proposed, implemented, or needs review; date]
**Related documents:** [links to PRD, plan or data model if they exist]

## One user action
- User and goal: [who is trying to do what?]
- Request flow: [what happens, from the action to the result?]
- Open questions / evidence: [what is uncertain or still needs checking?]

## Main pieces and boundaries
- System context: [users, client, server, data store, external services as applicable]
- Trust boundaries / permission checks: [where does data cross a boundary and where are access rules enforced?]
- Stack and versions: [known choices; mark undecided]
- Authentication / authorization: [who signs in, who can do what, and where is that enforced? Or N/A]

## Operation and information
- Environments: [local, test, preview, production; how are they separated?]
- Deployment and recovery: [how is it shared, rolled back and, if needed, data restored?]
- Data and sensitive information: [what moves and where; never include secret values]
- Cost / exit path: [likely costs and how to retrieve code and data; unknowns]

## Decision record
- Date and status: [proposed, accepted, superseded or under review]
- Problem: [what decision is needed and why?]
- Alternatives: [at least one reasonable alternative, including a simpler option]
- Decision and rationale: [what did you choose and why for this project?]
- Consequences: [what do you gain and give up?]
- Revisit when: [what change or evidence would make you reconsider?]
- Open questions / evidence: [what has not been decided, implemented or verified?]
```

Copy the **decision record** section again for another meaningful choice, or keep separate records and link them here. The goal is to preserve the reasoning, not create paperwork for every small detail.

## Ask an agent for a first draft

If you're unsure where to start, ask an agent to inspect before proposing changes:

> Read the current project files without changing anything. Help me map one user action from start to finish. Identify the main pieces, where data travels, and where protected access is actually enforced, if applicable. Separate facts you can point to from assumptions and open questions. Suggest one decision and a reasonable alternative using the architecture template. Do not invent services, versions, tests or deployment settings, install anything, access external accounts, or edit files yet.

Compare the draft with your project. Ask the agent to point to a file or setting for each claim; verify important access and recovery behavior with appropriate tests. An agent can help draw the map, but you decide whether the map matches the building.

## Check your draft

- Can I follow one user action from beginning to end?
- Can I tell what is implemented, proposed, unknown or not applicable?
- If there is protected data or an action, can I identify where permission is actually enforced and how I will check it?
- Does at least one decision explain an alternative, a tradeoff and when to revisit it?
- Are secrets and private records left out?

**Next:** [Choose tools and architecture](../guides/03-stack.md) · [How to use the templates](README.md) · [Worked invoice tracker documents](../examples/invoice-tracker-worked-documents.md).
