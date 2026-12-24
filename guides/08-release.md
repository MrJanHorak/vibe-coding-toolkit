# 8. Release, accessibility and recovery

Imagine it's the first morning after you invite people to use the invoice tracker. Mara saves an invoice. Her connection drops before she gets a reply, and she now has two choices: try again and risk a duplicate, or walk away and risk losing the record. Your job at release isn't just to make the app available. It's to decide what Mara should see and what you can do when the system stops behaving as expected.

Building an app for an app store? The [mobile publishing side path](mobile-apps-and-publishing.md) covers builds, testing tracks and store review.

## Make the important states understandable

**Put the mouse out of reach for a moment.** Open the [park shortlist](park-shortlist.md) and use Tab until you find Maple Meadow. Can you see which button has focus? Press Space once. Does the label now explain how to remove it? Try Shift+Tab to go back.

Zoom to 200% and repeat. Look for clipped labels and check text contrast with the browser's accessibility tools. If you have a screen reader, listen for the button's name and the status after adding a park. Could you tell what happened with your eyes closed? Record which checks you tried. Keyboard success alone doesn't answer the screen reader question.

[W3C's first accessibility checks](https://www.w3.org/WAI/test-evaluate/easy-checks/) walk you through more examples.

Start with the form and the invoice list. A list showing “No invoices yet” should mean it loaded and found none. If the app is still loading or couldn't reach its data, say that instead. While a save is in progress, make that visible. Keep the entered values where appropriate so a temporary failure doesn't force the user to type everything again. Don't display “Saved” unless you have confirmation.

Try the whole task with only a keyboard. Can you reach the fields and Save button in a sensible order? Can you see which control is focused? If the amount is invalid, does a clear message tell you what to fix without relying on a red border alone? Try a narrow viewport and zoom in; check whether information disappears or controls become unusable. If you have a screen reader available, check that field labels and status messages are understandable when spoken. A scanner can flag some problems, but a scan and these first checks together still don't establish WCAG conformance.

## A failed save is not an unknown save

If the application knows a write didn't happen, it can say “We couldn't save this invoice” and offer a retry. If it loses contact before hearing back, it should say “We couldn't confirm the save” and give the user a way to check the list before trying again. Checking the list helps the user recover, but it doesn't itself prevent duplicates. A temporarily stale list might not show a record that was already written.

If the product promises that a retry of the same attempt has only one effect, the trusted side needs to recognize the attempt. A common pattern gives the attempt its own identifier. A retry reuses that identifier; an intentionally new submission gets a fresh one. The trusted system must check and record the identifier in a way that also handles two copies arriving at the same time. Disabling the button can reduce accidental clicks, but it cannot enforce this on the server. Two invoices can have exactly the same fields and still be legitimate separate records.

| Situation | What the learner should check |
|---|---|
| The app knows the write failed | No invoice was created; explain the failure and offer a useful next step. |
| The write completed but the response was lost | The user isn't told “Saved” or “Definitely failed.” They can check the list. |
| A retry repeats the same attempt when the app promises safe retry | The record is created once, even if both copies reach the server. |
| The user deliberately submits a new invoice with identical fields | The new attempt can yield a distinct record with a distinct ID. |

## Give release a stopping rule

A **build** prepares the app to run or be served. A **deployment** puts that build in an environment. A **release** is the decision to let people depend on it. Some platforms combine the last two actions. Know which action exposes your change before you click it.

Practice with an isolated preview or staging setup and invented records. Check that the build comes from the intended commit, that the preview cannot write to production, and that your most important workflow still works. For a shared app, verify the ordinary-user rules from [Chapter 7](07-security.md). Confirm someone can see failures without logging sensitive payloads. Before using a billed service, check the current terms, what actually consumes quota, and whether a budget control is an enforced cap or only an alert. If you can't tell who can access the data, what the deployment will cost, or who will handle trouble, don't release to real users yet.

## Plan two ways back

**Rolling back code** typically means putting a known-good build back into service. It doesn't reverse records the newer build already wrote. If the release also changed the database schema, the older build may no longer work with the current database. That can mean choosing a forward fix rather than blindly rolling back.

A **restore** brings back data from a backup or other recovery point. Restoring to an earlier point can omit later valid writes. Before release, name who can make that decision and practice restoring invented records into a separate test environment. Check what is present after the restore and what's missing. A backup you can see in a dashboard isn't proof that you can get usable records out of it.

Once the app has users, decide who watches for failures, reviews dependencies, responds when somebody loses access, and handles requests to export or delete data. Write those responsibilities down even if every answer is “me.” In a small project, that one page can be more useful than an elaborate operations dashboard nobody checks.

Before inviting real users, the [readiness review prompt](../resources/quick-prompts.md#review-readiness-for-real-users) can help you organize evidence and outstanding checks.

## Try it: Decide what you would tell Mara

On paper, consider three cases: a save is known to have failed; the invoice was written but its confirmation was lost; and a new release saved the wrong due date for several invoices. For each, write the user-facing message or next step, the evidence you'd look for, and one action you would avoid.

<details>
<summary>Suggested reasoning</summary>

For the known failure, explain that the save didn't happen and offer a retry when available. Check that no row was created. For the lost confirmation, say the result couldn't be confirmed and let Mara check her invoice list. If the design promises safe retry, check the same attempt creates one row and a separate intentional submission can still create another. For the wrong dates, stop more bad writes, establish which records were affected, and choose a verified data correction or recovery plan. Do not assume rolling back the build repairs the already-saved dates.

</details>

**Ask an agent:**

> Review this release plan using only the documents and fake data I provide. Walk me through one keyboard-only task, one known save failure, one uncertain save, and one recovery drill. For each, distinguish the evidence we have from the evidence still missing. Give me a reason to postpone release if any critical check is missing. Don't deploy, change credentials, or connect a paid service.

### Check your understanding

1. Why should “No invoices yet” and “We couldn't load invoices” be different screens or messages?
2. Which identifier changes when the user deliberately submits a new invoice?
3. If you redeploy yesterday's build, what do you still need to find out about today's records?

<details>
<summary>Compare your answers</summary>

An empty list is a valid result; a load failure means the result isn't known. A deliberate submission gets a new attempt identifier, even if its fields match an earlier invoice. After a rollback, check what the newer code wrote, whether those records are correct, and whether the older code can read the current schema.

</details>

**Sources and further reading:** [W3C accessibility first checks](https://www.w3.org/WAI/test-evaluate/preliminary/) and [WCAG 2.2](https://www.w3.org/TR/WCAG22/); [Stripe's idempotent request documentation](https://docs.stripe.com/api/idempotent_requests) illustrates how one provider identifies attempts, not how every API works; [PostgreSQL backup and restore](https://www.postgresql.org/docs/current/backup.html) describes recovery options for one database. Before release, adapt the [toolkit checklists](../checklists/README.md) to the risks of your project.

**Optional:** [Compare deployment platforms by workload](deployment-options.md).

**Next:** [Try the capstone: Would you release this invoice tracker?](../examples/invoice-tracker-capstone.md) You can decide from the evidence on paper; you don't need a running app.
