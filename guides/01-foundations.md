# 1. Foundations and mental models

Imagine you ask an agent to build an invoice tracker. A minute later there's a form, a Save button and a green banner that says “Invoice saved.” It looks convincing. But does the invoice survive a reload? Could another account see it? What happens if the connection drops just as you click Save?

You don't need to know how to implement all of that yet. You do need to know that these are different questions, and that a polished screen answers none of them on its own. This is the difference between accepting plausible output and using an agent to help you build something reliable. The agent can propose changes and help check them. You decide what counts as good evidence.

## Who's getting the exercise?

When AI assistants started showing up in our bootcamps, I'd see a student get stuck, ask for a fix and be up and running again in no time. Sometimes I'd ask what had been wrong. They couldn't tell me. As the tools improved, I saw that happen more often.

I also saw a couple of students keep building with AI and gradually understand more of what they were doing. That's what I'd like for you.

Suppose I hired a personal trainer, took a seat on the bench and watched him lift all the weights. At the end of six weeks, which one of us do you think would be stronger?

![A robot trainer lifts the weights while the learner enjoys a shake on the bench.](../assets/trainer.webp)

There's no prize for spending two hours looking for a missing comma, either. When you hit a snag, try one small investigation before handing it over.

1. Say what you expected and what you actually saw.
2. Make a guess. What could you check without risking your work?
3. Try it. If you're still stuck, ask for [one hint at a time](../resources/quick-prompts.md#give-me-a-hint).
4. Once it works, close the chat. Can you explain what changed and how you'd recognize the problem next time?

**Choose the help you want.** Ask for a walkthrough when it's new, a hint when you're practicing, or a review after you've tried it yourself. You can switch halfway through.

[Read a little code and JSON with me](reading-code.md) if the punctuation is getting in the way.

## Follow one click through the system

In a typical web app, the **frontend** is the part the user interacts with. It collects the form values and displays a result. The **backend** handles the request and applies rules: does this person have permission, and are these values acceptable? A **database** gives the app somewhere to keep records beyond the life of a page. An **API** is an interface with agreed inputs and outputs; here the browser uses it to ask the app to create an invoice.

```mermaid
flowchart LR
    A["Browser: submit form"] --> B["API: receive request"]
    B --> C{"Signed in, allowed, and valid?"}
    C -->|No| D["Return an error; do not save"]
    C -->|Yes| E["Database: try to store invoice"]
    E --> F{"Write confirmed?"}
    F -->|Yes| G["Return success"]
    F -->|Known failure| H["Return an error"]
    D --> I["Browser: show the result"]
    G --> I
    H --> I
```

In words: the browser asks, the application checks, and the database attempts the write. Only after a confirmed write should this app say the invoice was saved. If the browser loses the response, the outcome may be unknown: a missing confirmation is not proof that nothing was written. That distinction matters when a retry could create a second invoice. We'll turn it into a requirement in [Chapter 2](02-planning.md).

The boxes are responsibilities, not a shopping list. One service can provide more than one, and some apps call a managed data API directly rather than running their own application server. In that case the provider's access rules must enforce what each user can do. A browser can provide a helpful early warning, but the rule protecting the data cannot depend on the browser being honest. A static portfolio, by contrast, might not need a database or any custom backend at all.

Want to understand what receives a request? Take the optional [what is a server?](what-is-a-server.md) side path, then return here.

**Want an explanation of your own project?** Try the [explain a concept or feature prompt](../resources/quick-prompts.md#explain-a-concept-or-feature).

## Know which copy you're looking at

**Local** usually means the copy running on your own computer. A **preview** is a separately reachable copy, often for review. **Production** is the one people rely on. These copies may look identical while having different settings, data, and consequences. Before an agent runs a command that changes records, have it identify the environment and make sure it's using test data and isolated credentials. A preview label does not guarantee isolation.

**Hosting** is how people reach the running app. **Git** records versions of source files so you can review or recover the code. If you restore yesterday's source files, yesterday's invoices do not automatically come back. Ask separately how you would recover code, configuration and data.

If local addresses and shared URLs are unfamiliar, the optional [localhost and deployment side path](localhost-and-deployment.md) explains why localhost on your device isn't the same place as localhost on someone else's.

For a quick comparison of observations and what they do—and don't—establish, see [what a check shows](../resources/evidence-quick-reference.md).

## Decide how much proof you need

A disposable demo with invented records is a good place to learn. If it forgets an invoice, the cost is a reset. If a business relies on it to know who hasn't paid, missing records can cost real money. Before inviting others in, learn who can see or change data, show that the important workflows work beyond your own account, and decide who responds when something goes wrong. If you can't assess a high-stakes decision involving sensitive records or payments, get qualified help before using real data.

An experiment can also be the *right* answer. If you don't yet know whether an invoice tracker solves a real problem, a paper mockup or a disposable test may answer that more cheaply than a hosted app. Use fake records and no production credentials either way.

## Try it: What does “saved” prove?

No software setup needed. Read these observations about an imaginary app: the green banner appears, the invoice remains after a refresh, and it appears in a new browser session signed in as the same fake user. For each observation, write down what it supports, what it doesn't establish, and one next check you'd want before relying on the app.

<details>
<summary>Suggested reasoning</summary>

The banner proves the interface displayed a message. The refresh is stronger, but the browser could still be reading from local storage. Seeing the invoice in a fresh session with no previous local data supports the idea that the app can retrieve it outside the original session. It still doesn't show that a different fake user is denied or that records can be recovered after data loss. For a real release, I'd ask for evidence of a successful server-side write and retrieval, then check access as a second test user.

</details>

**Ask an agent, without giving it write access:**

> Trace the paper design for submitting one fake invoice. Describe what each part receives, what it decides, and what the user sees if it fails. Tell me where you are stating a fact about the design and where you are making an assumption. Propose one check I can do myself. Don't write code or connect to a real service.

### Check your understanding

1. Why doesn't a green success banner establish that an invoice was written?
2. Which parts of the diagram would be unnecessary for a static portfolio?
3. What question would you ask before letting an agent run a command that changes stored data?

<details>
<summary>Compare your answers</summary>

1. Rendering a banner and writing a record are separate actions; the UI could show success without confirmation.
2. A static portfolio generally needs a browser and hosting to serve files, but no invoice API, write logic, or application database.
3. Which environment and credentials will the command use, and what records can it change? Use isolated test data while learning.

</details>

**Sources and further reading:** [MDN's overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) explains requests and responses; [MDN's guide to developer tools](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Tools_and_setup/What_are_browser_developer_tools) shows how to see them. [Simon Willison's discussion of vibe coding](https://simonwillison.net/2025/Mar/19/vibe-coding/) gives context for the term.

**Next:** [Turn an idea into a plan you can check](02-planning.md).
