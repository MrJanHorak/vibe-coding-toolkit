# Capstone: Would you release this invoice tracker?

You're helping Mara, a freelance designer who wants to know which invoices need follow-up. Eli, another designer, wants to use the same app on his own account. The prototype looks good, and an agent has opened a pull request. Shall they start using it with real invoices?

Make that decision from the evidence below. You don't need to install software, create an account, or use an AI tool. Use paper or a blank document. If an agent helps, write your own decision first and use it to challenge your reasoning.

## The brief

This is a shared app, not a local mockup. Each designer should be able to sign in, create an invoice record, and see their own records on another device. They can mark an invoice paid. This version does not send reminders, collect payments or share invoices between accounts. Use invented client names. The exercise uses USD only.

The agreed business date is June 15, 2026. A record is overdue if it's unpaid and its due date is strictly before that date. Mara is account A and Eli is account B. Here are the test records from [Chapter 4](../guides/04-data.md):

| Invoice | Owner | Amount in USD cents | Due date | Paid at |
|---|---|---:|---|---|
| INV-17 | A (Mara) | 12500 | 2026-06-14 | Not paid |
| INV-18 | A (Mara) | 12500 | 2026-06-14 | 2026-06-14T18:00:00Z |
| INV-19 | B (Eli) | 4850 | 2026-06-15 | Not paid |

## The handoff you received

> “The invoice form is ready. The browser test is green: it clicks Save and checks for the ‘Invoice saved’ banner. We haven't tested reload or a fresh browser session. To speed up the preview, we relaxed the invoice read rule to allow any signed-in account. The form shows the same ‘Save failed. Try again’ message for every interruption. A new date dependency appears in the change, but the handoff doesn't say why. We have backups enabled; we haven't tried restoring one.”

Treat the handoff as a report, not independent proof. Below are three additional observations from a fictional test run. Each row describes a different attempt with invented data:

| Test observation | What the reviewer saw |
|---|---|
| Known failure | The isolated test data store rejected the write, and the record count did not change. |
| Lost confirmation | The test data store recorded one new invoice, but the browser never received the response. |
| Same attempt repeated | Repeating the previous attempt produced a second record. No deliberate second invoice had been requested. |

## Your review

1. **Write a brief another person could build from.** Name the user outcome, the smallest end-to-end slice, and two things out of scope. Sketch where the browser sends the request, where ownership is enforced, and where the record is stored. Choose either a managed data service with access policies or a small server with a database. Explain one trade-off and why browser storage alone doesn't meet this brief. See [foundations](../guides/01-foundations.md), [planning](../guides/02-planning.md), and [architecture](../guides/03-stack.md).
2. **Work the records by hand.** List what each account should see and which invoice is overdue. Explain why INV-17 and INV-18 should both exist. State what should happen when a signed-out visitor tries to view invoices and what should stay unchanged if Eli tries to mark Mara's invoice paid in an isolated test. See [data modeling](../guides/04-data.md) and [security](../guides/07-security.md).
3. **Review the pull request.** Separate what the green test establishes from what it leaves unknown. Ask for one check that would prove persistence and one that would distinguish an overdue bug from a “fix” that hides the label everywhere. Decide what to do about the unexplained dependency and the relaxed read policy. See [workflow](../guides/05-workflow.md) and [verification](../guides/06-verification.md).
4. **Decide what the user sees when a save goes wrong.** Write two messages: one for a confirmed failed write, one for a lost confirmation. The shared app should make a retry of the same attempt safe. Write one acceptance check for repeating an attempt and another for two intentional submissions with identical fields. Include one keyboard-only check of the form. See [release and recovery](../guides/08-release.md).
5. **Make the release call.** Write three or four sentences: release or hold, what would change your mind, and how you'd respond if a later deployment saved incorrect dates before anyone noticed. Name who would decide whether to correct records or restore data. Don't assume a code rollback is a data repair.

If you use an agent for feedback, give it only your paper artifacts:

> Review my release note against the brief and the supplied evidence. Identify one conclusion that the evidence does not support, one requirement I missed, and one alternative design that would still satisfy the brief. Don't implement, run commands, or change my release decision for me.

## Answer key

<details>
<summary>Open after writing your own review</summary>

**1. Brief and design.** Mara can sign in, create an invoice and find it later on another device. The first slice is create and list; reminders and payment collection can wait. A browser sends invoice details to a trusted API. For a small server, it obtains ownership from the verified identity, validates the record, then writes to the database. A managed API can also work if its policies enforce ownership on every relevant operation; the trade-off is learning and verifying provider-specific rules versus operating the server. A single browser profile's storage is not shared account persistence.

**2. Records and access.** Mara should see INV-17 and INV-18. Eli should see INV-19. Only INV-17 is overdue: the other June 14 invoice is paid, and June 15 is today. Matching amounts and due dates are not evidence of duplicate invoices; the records have different identifiers and payment facts. A signed-out visitor gets no invoice data. If Eli's attempted write is denied, both Mara's record and its payment timestamp stay unchanged. Separately check Mara can perform the legitimate action.

**3. Evidence and scope.** The green test supports only that the banner appeared in that run. Create a fake invoice, open a fresh session on another browser profile or device as the same account, and verify the saved identifier and values. Scope the overdue checks to a fixed business date: due today must not be overdue, an unpaid invoice due yesterday must be overdue, and a paid past-due invoice must not be overdue. Reject the relaxed read rule and verify ordinary-user isolation. Ask what the dependency buys, how it was verified and whether the change can work without it. A green check is not justification for broadening access.

**4. Save states and accessibility.** For the known failure: “We couldn't save this invoice. Your entries are still here. Try again when the service is available.” For the lost confirmation: “We couldn't confirm the save. Check your invoice list before trying again.” Don't call an unconfirmed save a definite failure. Under the required safe-retry behavior, repeat the same identified attempt and check there is one record, even if requests overlap. Start a deliberate second attempt with the same fields and check that it can create a second record with its own invoice ID. A keyboard-only user should be able to reach Save, find the focused control, and recover from an invalid amount with an understandable message.

**5. Release and recovery.** Hold: access is broader than agreed, persistence isn't demonstrated, and the test observed a duplicate. Reconsider after confirming owner-only access, durable saves and safe retry, plus basic usability and a restore rehearsal in an isolated environment. If wrong dates have already been written, stop further bad writes, establish the affected records, and have the maintainer responsible for the data approve a tested correction or recovery plan. An older build doesn't repair those records, and an older data backup might omit valid later writes.

</details>

## Self-assessment

Your design can differ from the answer key. You're ready to move on if you can point to what enforces access, name what the green test did and didn't prove, tell the two save outcomes apart, and defend your release decision using facts rather than confidence. If those answers aren't clear yet, revisit the linked chapter rather than asking an agent for a verdict.

**Ready to build?** [Choose your own project](../guides/your-own-project.md)

**Return to:** [Handbook](../README.md) · [Invoice tracker reference](invoice-tracker.md)
