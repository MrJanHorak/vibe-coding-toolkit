# Worked documents: one invoice feature from brief to release

These are filled-out examples, not blank forms. Read them after the [capstone](invoice-tracker-capstone.md) if you want to make the release decision yourself first. They describe a fictional shared app. No app, accounts, hosting, or passing tests are implied. If you're adapting these for your own project, start with the [template guide](../templates/README.md).

## Product requirements document

Based on the [PRD template](../templates/PRD.md).

**Problem and outcome.** Mara tracks her freelance invoices on a laptop. When a client calls, she wants to look up an invoice on her phone and see the same saved details. Eli can use the same service, but each account sees only its own records. Success means Mara can create a valid invoice and find the same record as herself in a fresh session on another device.

**First slice.** Sign in, create one USD invoice, and list your own invoices. Marking an invoice paid comes after this slice. Sending reminders, collecting payments, and sharing accounts are out of scope. Use invented client names. For an invalid amount, explain what needs fixing; if the save outcome is unknown, say so and let the user check the list.

**Acceptance criteria**

| ID | Given / when / then |
|---|---|
| AC-1: Persistence | Given Mara has saved one valid invoice, when she signs in in a fresh session on another device or browser profile, then the list contains the same invoice ID, amount and due date. |
| AC-2: Ownership | Given Mara and Eli each have a test invoice, when each opens the list, then each sees their own invoice and not the other's. A signed-out visitor sees no invoice records. |
| AC-3: Retry | Given a write succeeded but the browser missed the confirmation, when Mara retries the same attempt, then exactly one record exists for that attempt. A separate, intentional submission with identical invoice details can create a different record. |
| AC-4: Invalid input | Given Mara submits an amount of zero, when the trusted side checks it, then no invoice is created and the form tells her the amount must be positive. |

**Open decision.** How long after a save should the app still recognize a retry of the same attempt? Until we choose the window and specify what happens after it expires, the team shouldn't claim that retries are safe indefinitely. The maintainer owns that decision. The prototype can demonstrate retry behavior inside a controlled test, but real release waits for a verified policy.

## Architecture decision record: use one application server

Based on the [architecture template](../templates/ARCHITECTURE.md).

**Status:** Proposed for the teaching design. **Decision:** Use one application server and a relational database. In this example the browser sends invoice details, the server verifies identity and ownership, and the database stores the record. The app builds the owner field from the verified account, not from a value the browser claims. The server returns confirmation only once it knows the write succeeded.

**Alternatives.** A browser-only prototype is fine to test the form but can't satisfy AC-1 across devices. A managed data API can also meet the brief if its policies express the same ownership rules and the team can verify them. The small server is a teaching choice: it makes the request path easy to point to. Its downside is that the maintainer must deploy and operate it. Revisit the choice if that work becomes harder than maintaining provider policies.

**Environments and exit.** Practice locally or in an isolated preview with invented records. The preview must not be able to write to production. Before release, open a test export elsewhere and verify that invoice IDs and ownership are represented. The ability to export code is not a data recovery plan.

## Data model: invoices and save attempts

Based on the [data model template](../templates/DATA_MODEL.md).

| Record | Fields and rules |
|---|---|
| Account | A stable account ID from verified identity. One account can own many invoices. |
| Invoice | Unique invoice ID; required owner ID; nonblank client name; positive integer amount in USD cents; due date; optional payment timestamp. A missing payment timestamp means payment hasn't been recorded. |
| Save attempt | Owner ID, attempt identifier, and the resulting invoice ID. The owner and attempt identifier together identify one attempt. Matching amounts and dates do not identify attempts. |

The design requires a uniqueness rule for the owner and attempt identifier, and a single transaction that records the attempt and its invoice together. This keeps two copies of the same attempt from each creating an invoice. That needs verification with overlapping retries, not just two clicks after one another. Keep the two identifiers distinct: the attempt ID is how the app recognizes a retry; the invoice ID is how users and tests refer to the saved record. An intentional new submission gets a fresh attempt ID. The data model doesn't itself authorize reads. Test the trusted access rule using the two accounts in [Chapter 7](../guides/07-security.md).

## Verification and release checklist

Based on the [implementation plan](../templates/PLAN.md) and [release checklist](../checklists/README.md).

| Requirement | Evidence to collect | Status in this fictional plan |
|---|---|---|
| AC-1 | Save fake data, sign in from a fresh session, and compare the saved ID and values. | Planned. A green banner is not enough. |
| AC-2 | Record what A, B and a signed-out visitor can see. Check the allowed path as well as the denied ones. | Planned. No privacy claim yet. |
| AC-3 | Check same-attempt retries yield one row, overlapping copies do not duplicate it, and deliberately separate saves receive different IDs. | Planned. Retry window still open. |
| AC-4 | Check the message, keep the entered values where appropriate, and verify no row was created. | Planned. |
| Release gate | Try the flow with a keyboard, verify preview isolation, and restore invented records into a separate test environment. Identify the owner of the release decision. | Not ready. No restore rehearsal or test evidence supplied. |

If someone adds a dashboard or a reminder service, ask which acceptance criterion it supports. If someone says the work is finished, pick a criterion and look for a concrete result. That's the point of keeping these documents connected. Next, try the [agent eval exercise](invoice-tracker-agent-evals.md) to see whether an AI reviewer makes the same distinction.

**Return to:** [Handbook](../README.md) · [Capstone](invoice-tracker-capstone.md)
