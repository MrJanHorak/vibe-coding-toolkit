# 3. Choose tools and architecture

Suppose the agent recommends a web framework, a database, a hosted identity service and a background worker for your invoice tracker. Before you agree, ask what job each piece does. If you can't name the job, you won't know whether the piece is necessary or how to tell when it stops working.

A **stack** is the set of technologies you use. **Architecture** is how you divide responsibilities among them. Two apps can use the same stack and make different architecture choices: one might enforce invoice ownership in an application server, while the other relies on policies in a managed data service. Both still need to answer the same question: what stops one account from seeing another account's records?

If framework names are new to you, take the optional [frameworks and libraries side path](frameworks-and-libraries.md) for a beginner-friendly comparison of React, Next.js, Django and a static page.

## Choose for the next real requirement

| Next requirement | A reasonable place to start | What you still have to decide |
|---|---|---|
| See whether the form and list make sense | A paper mockup or a static page with invented invoices | How to tell testers that nothing is actually saved |
| Keep fake invoices across reloads on one device | A local version, using browser storage or a local app with a database file | How to explain device limits and whether the data can be exported |
| Let two users each see their own records on different devices | A managed backend with authentication and data access policies, or a small server with a database | Who enforces ownership; how you'll verify it and recover data |
| Send reminders reliably while nobody has the app open | A server-side scheduled job or managed scheduler, if reminders become a requirement | Retries, duplicate messages, consent, and who notices failure |

Those aren't four steps every project must take. If the job is a public portfolio, a static site might be the finished product. If the invoice tracker must work on a phone and a laptop, browser storage alone doesn't meet that requirement. A local database such as SQLite may still be useful in other designs, including some small server applications; don't assume that “local database file” means “client-side browser storage.”

## Follow the rule, not the branding

```mermaid
flowchart TD
    A["What must the next version do?"] --> B{"Share or protect records across users or devices?"}
    B -->|No| C["Start with static or local work"]
    B -->|Yes| D{"Can ordinary access policies express the rules?"}
    D -->|Yes| E["Consider a managed backend"]
    D -->|No or unclear| F["Consider server-side application logic"]
    E --> G["Show where access is enforced and verified"]
    F --> G
    G --> H["Check export, recovery and operating cost"]
```

For a practice project with invented records and no sharing requirement, start with static or local work. Local does not mean safe for real sensitive records; whoever can access that device or browser profile may be able to access the data. For a shared app, compare whether provider policies express the access rules clearly or whether server-side logic makes those rules easier to understand and maintain. In either case, check how you would verify those boundaries and leave the service later.

A **managed backend** runs infrastructure for you. It doesn't decide who should see an invoice. In one design, the browser talks to a managed data API and the service applies the access policies. In another, it talks to your application server, which authenticates the request and applies the business rules before accessing the database. Some applications use both. The important drawing isn't which logo goes on which box; it's where the trusted check happens and how you'll show that ordinary users are subject to it.

For a first version with a server, one deployable application with distinct areas for screens, rules and data access is often easier to understand than several separately deployed services. There's no prize for having more boxes. Every new service is another place to configure permissions, investigate errors and understand the bill. Add one when you can name a requirement it meets better than the existing design.

If the app itself will use a model or let an assistant use tools, the optional [AI-powered app side path](building-ai-apps.md) helps you plan its responsibilities and boundaries.

## Make the exit path part of the choice

[Try a small export and inspect the project's dependencies](before-you-commit.md) before settling on a provider.

A Git export can be useful, but it doesn't necessarily contain the database, user identities, uploaded files, hosting configuration or scheduled jobs. With any builder or backend, ask for a small exit rehearsal: can you export two invented invoices in a documented format and read them somewhere else? If an export includes an owner identifier, would it still identify that owner after moving to a different login service? An export doesn't need to make switching effortless. It should make the cost of switching visible.

Keep a short [architecture decision record](../templates/ARCHITECTURE.md). Write the deciding requirement, the alternative you considered, the drawback you accepted, and what would make you revisit it. For tools with paid plans, check current terms, quotas and whether advertised spending controls are alerts or enforced limits before connecting a billing account.

## Try it: Recommend less

A classmate wants an invoice tracker for two weeks of practice. They want to learn why amounts need validation, but don't need a phone, login, reminders or actual invoices. Six months later they may use it on a second device. Write a three-sentence decision for today and the condition that would make you change it.

<details>
<summary>Suggested reasoning</summary>

Start with a local app and invented invoices. That is enough to practice the form, validation and persistence without integrating login or hosting. If cross-device use becomes real, revisit persistence and access together; decide where ownership is enforced before sharing records. A static paper or browser mockup is also defensible if the exercise is only about explaining the form rules, not proving persistence.

</details>

**Ask an agent:**

> Compare a local-only design, a managed backend, and a small application server for this one requirement. For each, say what I would operate, where access rules would run, what I could verify with fake data, and what would be hard to take with me if I left. Recommend the smallest design that meets the requirement. Don't install anything, create an account, or choose a paid plan.

### Check your understanding

1. Why isn't “I can export the code” the same as “I can move the app”?
2. When is a local-only version no longer enough?
3. What work remains yours when a provider manages the database?

<details>
<summary>Compare your answers</summary>

Code export may omit data, identity, uploads and configuration. A local-only version stops meeting the requirement when people need shared or cross-device state. With a managed database, you're still responsible for the app's data model, access rules, verification, and knowing how to recover or export the records.

</details>

**Sources and further reading:** [MDN's introduction to server-side development](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/First_steps/Introduction), [SQLite's guidance on when to use it](https://www.sqlite.org/whentouse.html), and [Supabase's row-level security documentation](https://supabase.com/docs/guides/database/postgres/row-level-security) as one example of a managed data API's policy model.

**Optional:** [Compare deployment options by workload](deployment-options.md) and [write a scalability decision](scalability.md).

**Next:** [Decide what the app stores and what it calculates](04-data.md).
