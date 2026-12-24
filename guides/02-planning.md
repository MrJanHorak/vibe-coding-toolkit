# 2. Planning and prompting

“Build me an invoice tracker” sounds like a task. It's actually a bundle of decisions. Do you need to send invoices or just remember who owes you money? Do you issue invoices in several currencies? Can you make a correction after you mark one paid? If you don't decide, the agent will, often without telling you which answers it assumed.

Start with a person and one useful outcome: *A freelance designer wants to see which invoices still need follow-up without opening a spreadsheet and checking every row.* That's enough to discuss a first version. Sending reminders and accepting payments can stay out of scope. Non-goals give you a reason to reject additions that might be useful someday but make this version harder to finish and verify.

[Try validating the idea and estimating a busy month](project-costs.md) before committing to a paid service.

## Build one thing all the way through

A **vertical slice** is a narrow action that works through all the parts it needs. In the [invoice tracker](../examples/invoice-tracker.md), a signed-in test user can create one invoice and find it again after reloading. The slice needs a form, a trusted place to apply the rules, a way to save data, and a way to view the result. It does not need a dashboard with charts, a settings area, or a payment integration.

Building all the screens first can feel faster because there is more to see. It also delays the discovery that the screens disagree with the data model or that you're not sure who is allowed to see a record. A working slice forces those decisions while there is still little to change.

A short [product requirements document](../templates/PRD.md) can hold the user, workflow, rules, and non-goals. Keep open questions visible. If a decision affects access, data loss, money, or what success means, don't bury it in a long prompt or let the agent silently choose.

```mermaid
flowchart TD
    A["Name one user outcome"] --> B{"Can you tell if it worked?"}
    B -->|No| C["Write an observable check"]
    C --> B
    B -->|Yes| D{"Could a wrong assumption harm someone or their data?"}
    D -->|Yes| E["Resolve the rule or use a fake-data experiment"]
    D -->|No| F["Record a reversible default"]
    E --> G["Choose the smallest useful slice"]
    F --> G
    G --> H["Ask for a plan and checks before edits"]
```

If the outcome isn't observable yet, write a check. Then resolve important uncertainties or learn with a safe experiment. Small reversible decisions can be recorded as defaults. Only then ask for the smallest slice and its checks.

**Have an idea but aren't sure how to check it?** Use the [define and check a feature prompt](../resources/quick-prompts.md#define-and-check-a-feature).

## Write the checks before the code

An **acceptance criterion** is an observable result that tells you whether a requirement was met. “Handle bad amounts gracefully” is a wish, not a check. “Given a signed-in test user, when they submit an invoice with a negative amount, then no invoice is created and the form explains that the amount must be positive” gives you two things to verify. You can use Given/When/Then in plain English; you don't need a test framework to start.

| Situation | What you should be able to observe |
|---|---|
| A signed-in test user submits a valid invoice | The invoice appears in their list and is still there after reload. |
| That user submits a negative amount | The form explains the problem and no new invoice is created. |
| A second test account opens its own invoice list | It doesn't see the first user's invoice. This list check is not a substitute for checking each protected operation. |
| The app can't tell whether a save completed | It does not claim success or encourage an immediate blind retry. The user can check the list before trying again. |

The last case is easy to overlook. The server may have saved the invoice before the response was lost. Checking the list helps the user recover, but it doesn't itself prevent duplicates. If repeating a request must have only one effect, specify that separately and verify it; disabling the button is not a server-side guarantee. For a first paper design, recording the uncertainty and the decision still needed is useful progress.

## Give the agent a job you can review

> Plan one feature: a signed-in test user can enter a positive invoice amount and find the saved invoice after reload. Read the current requirements and data model if available. Use fake data only. List the decisions you think are settled, the assumptions that could change the plan, and the smallest set of files you expect to touch. For each acceptance criterion, say how I can verify it and what evidence you would collect. Stop before editing. Don't introduce a new service or change access rules without bringing the decision back to me.

The same pattern works with a chat assistant, a visual builder, or a terminal agent. The important part isn't the wording; it's the pause between a proposed plan and permission to execute it. If the plan doesn't say how you would notice a wrong result, ask for that before asking for code.

## Try it: Rewrite a request that sounds simple

Take “Let me mark an invoice as paid and make the app handle errors nicely.” On paper, write one user outcome, two non-goals and three observable checks. Include a repeated click or a failure you can't resolve from the UI alone. Compare your draft before you ask an agent to critique it.

<details>
<summary>One possible answer</summary>

**Outcome:** A signed-in owner can record that an invoice was paid and confirm the status later. **Non-goals:** No payment collection and no receipt emails.

1. Mark an unpaid test invoice as paid, reload and verify that it remains paid.
2. Repeat the action and confirm that the original payment timestamp does not change. Treat a repeated mark-as-paid action as a no-op, not a second payment.
3. When the application knows the update failed, show an error without a success banner. If the result is unknown, tell the user to reopen the invoice to check its status before trying again.

A follow-up question is whether owners can correct a mistaken mark. That decision affects the data and the interface, so it belongs in the plan rather than inside an implementation prompt.

</details>

### Check your understanding

- If the agent proposes three dashboard views before the first invoice can be saved, what would you move out of the slice?
- Can changing a label count as evidence that the underlying data changed? What else would you check?
- What decision would you insist on making yourself before the agent touches data access?

<details>
<summary>Compare your answers</summary>

Keep the simplest create-and-list flow; move optional views out. A change to a label is evidence only about the screen, so verify persistence and the saved value. Decide who may read or change which records and test those rules with ordinary test accounts rather than only an administrator.

</details>

**Source:** [Cucumber's Gherkin reference](https://cucumber.io/docs/gherkin/reference/) documents the behavior-focused Given/When/Then structure. The examples here are plain-language planning exercises, not executable specifications.

**Next:** [Choose tools that fit the job](03-stack.md).
