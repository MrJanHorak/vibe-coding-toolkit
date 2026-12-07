# 4. Data modeling and databases

Two invoices show $125.00, due June 14. They happen to share an amount and a date. They aren't necessarily the same invoice. And if one has been paid, changing the other by mistake is worse than showing the wrong color on a screen. A data model is how you give the app enough information to tell the two apart and keep its promises as the project grows.

## Give each fact a home

An **entity** is something the app tracks, such as a user or an invoice. An **attribute** is something you know about it, such as its due date. A **relationship** says how two entities are connected. In this example, a user can own many invoices, but an invoice has one owner. Below is a teaching model, not a complete database schema.

| Field | What it means | Rule for this version |
|---|---|---|
| `id` | Which invoice this is | A unique, required identifier (the primary key). |
| `owner_id` | Whose invoice it is | Required; references a known user ID (a foreign key). Set it from verified identity when a user creates an invoice. |
| `client_name` | Who was billed | Required and nonblank after trimming. Use invented names in practice. |
| `amount_minor` | Amount in the currency's smallest supported unit | A positive integer. For USD, 12500 means $125.00. |
| `currency` | What the number is denominated in | Use USD only for this lesson. Don't assume every currency has two decimal digits. |
| `due_date` | The calendar date agreed with the client | A date with no time attached. |
| `paid_at` | When payment was recorded | A timestamp, or empty when no payment has been recorded. |

A **constraint** is a rule the database can enforce even when a write doesn't come from your usual form. For example, a positive-amount check plus a requirement that the field is not null prevents the database from accepting missing or negative amounts. The form can explain the mistake early, but the constraint is what keeps bad data out if another part of the app forgets to check.

A foreign key can establish that the referenced owner exists. It cannot establish that the signed-in person is that owner. That requires an **authorization** rule at a trusted boundary. Likewise, using an ORM, a tool that maps program objects to database operations, makes some code easier to write but doesn't automatically enforce ownership.

## Store the facts you can't reconstruct

If an unpaid invoice is due today, this tracker doesn't call it overdue. It becomes overdue when the date in the chosen business time zone is later than the due date. A paid invoice is no longer overdue under this definition, even if it was paid late. That's a different question you could answer later by comparing payment and due dates under an explicit rule.

Compute the current overdue label from the due date, payment record, and business date. If you store a separate `overdue` flag without a plan to update it, an unpaid invoice can remain “not overdue” forever simply because nobody edited the row at midnight. Store the date and payment fact; calculate the label when you need it.

| Invoice | Owner | Amount (USD minor units) | Due date | Paid at |
|---|---|---:|---|---|
| INV-17 | A | 12500 | 2026-06-14 | — |
| INV-18 | A | 12500 | 2026-06-14 | 2026-06-14T18:00:00Z |
| INV-19 | B | 4850 | 2026-06-15 | — |

The identifiers here are invented labels; a real schema could use UUIDs or another appropriate identifier. For the exercise, the business clock says June 15, 2026. A dash means no payment has been recorded.

## Choose how the app will read the data

A relational database such as PostgreSQL is a natural option for the invoice example because ownership and constraints are central. SQLite can fit a local app or some small single-server apps. A document database groups values into documents rather than relational rows; it can work for this app too, but you still have to design for the queries you actually need, such as “list this owner's unpaid invoices, ordered by due date.” Pick a database based on those needs and what you can operate, not which name the agent suggests first.

If the browser uses a managed data API, check the provider's grants and access rules for each relevant operation. In Supabase's Postgres model, for example, row-level policies can govern which rows are visible and which new or changed rows are allowed; grants also matter, and privileged keys can bypass these checks. Don't give a browser privileged credentials. Check the rules in an isolated project with ordinary test accounts. App-specific defensive practices continue in [Chapter 7](07-security.md).

## Change schemas like you change code

A **migration** is a recorded change to the structure or rules of a database. Adding a required field to a table with ten existing rows raises a question: where do those ten values come from? If you don't know, inventing an owner or amount to make the migration succeed can be worse than leaving the app unchanged.

Before applying something like a new required field, try it on representative fake records, decide how to handle missing values, and plan what to do if the change fails. Returning to yesterday's code doesn't undo a data migration. If the records matter, test recovery separately. A database **transaction** groups operations that should succeed or fail together; it doesn't replace backups or independently resolve a retry that reaches the app twice.

## Try it: Review the rows and the rules

Using the table above, determine which invoices A can see and which invoice is overdue. Then sketch what should happen for three new records: a zero amount; a missing owner; and a signed-in A submitting a new invoice while claiming B as owner. You do not need a database to make these decisions.

<details>
<summary>Suggested solution</summary>

A sees INV-17 and INV-18. INV-17 is overdue: the business date is after its due date and it has no payment record. INV-18 is paid. INV-19 is B's; it is due today, not overdue.

Reject the zero amount and the missing owner. A protected create operation can accept only invoice details and derive the owner from A's verified identity; it must never accept B as owner merely because the request says so. A schema could otherwise accept B as a valid foreign key even when A should not be allowed to create B's records. An implementation may explicitly reject an unexpected owner field rather than ignore it; either approach must prevent an unauthorized assignment.

</details>

**Ask an agent:**

> Review this fake invoice model. For each rule, tell me whether it belongs in the user interface, trusted application or access policy, database constraint, or more than one place. Give me a fake example that distinguishes those layers. Show the result of the three sample rows for the stated business date. Do not connect to a real database or write a migration.

### Check your understanding

- Would two matching amounts and due dates be enough evidence to delete a “duplicate”?
- What additional rule does a database need if a positive-amount check alone still permits a null amount?
- What should change when the business date moves from June 14 to June 15 without anyone editing an invoice?

<details>
<summary>Compare your answers</summary>

No: invoices need their own identity, and a repeat submission should have a defined rule. The amount also needs to be non-null. The calculated label may change for an unpaid invoice due June 14; the stored due date and payment record should not change.

</details>

**Sources and further reading:** [PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) explains primary keys, foreign keys, checks, and why a check is not a substitute for `NOT NULL`. [PostgreSQL transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html) introduces all-or-nothing groups of operations. [Stripe's currency reference](https://docs.stripe.com/currencies) gives examples of minor-unit differences; use your own supported-currency rules rather than assuming a payment provider's API conventions are universal. See [SQLite's use cases](https://www.sqlite.org/whentouse.html) and [Supabase's row-level security documentation](https://supabase.com/docs/guides/database/postgres/row-level-security) for the architecture examples.

**Next:** [Give the agent context and review a small change](05-workflow.md).
