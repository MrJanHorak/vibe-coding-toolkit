# Data model: what information does the project need?

A data model describes the things your project needs to remember, the details about each one and the rules that connect them. A park listing might have a name and a description; a review might belong to a listing and an author. Your model helps you ask what happens to that information as the project grows.

A static practice page may simply keep three fictional descriptions in an HTML file. It does not need a database, user accounts or a migration just because this template mentions them. If you add visitor reviews or private information later, the questions become more involved.

## How to use it

1. Copy the blank section into `DATA_MODEL.md` in your project folder. Use two or three **invented records**, never real customer data or secrets.
2. Start with one thing you need to track (an **entity**) and the details you need about it (**fields**). Identify how you distinguish one record from another.
3. Describe any relationships and who may read or change the information. Record where access is actually enforced; a written rule alone does not enforce it.
4. Mark items **N/A** when they don't apply and **open** when you don't know. Record migration and recovery plans before changing a real database.
5. Check whether the model supports the user outcome and the acceptance checks. Ask an agent to flag gaps, but verify important claims against the implementation and test results.

[Chapter 4](../guides/04-data.md) walks through invented invoices. The [worked invoice data model](../examples/invoice-tracker-worked-documents.md#data-model-invoices-and-save-attempts) shows records, ownership and retry rules in more detail.

## Understand the prompts

| Term | What to consider |
|---|---|
| Entity, field and identifier | A thing you track, a detail about it, and a value that distinguishes one record from another. |
| Relationship / ownership | How records connect, and who should be allowed to read or change them. |
| Permission matrix | A small table showing which roles may perform which operations; also identify where the rule is enforced. |
| Retention / deletion / export | How long information is kept, how it is removed, and whether a usable copy can be retrieved. |
| Concurrency / transaction | What happens when operations overlap, and which related changes must succeed or fail together. Not every project needs these. |
| Derived value | Information calculated from other data, such as an overdue status based on an unpaid invoice and a date. |
| Migration / backup | A planned change to stored data or its structure, and a recoverable copy. A backup should be tested by restoring it in a safe environment. |
| Synthetic seed data | Invented sample records used to practice or test. |
| Authorization cases | Checks for allowed and denied access, including other accounts and signed-out users where applicable. |

## Blank data model: copy into your project

```markdown
# Data model

Goal / related requirement: [which user outcome needs this information?]
Entities / fields / identifiers: [what is tracked and how is each record identified?]
Invented sample records: [two or three fictional examples]
Relationships / ownership: [how are records connected and who owns them?]
Permissions and enforcement: [who can read or change what, and where is that checked?]
Required fields / rules: [what must be present and which rules are enforced where?]
Retention / deletion / export: [known needs, N/A or open]
Concurrency / transactions: [overlapping operations and related writes, if applicable]
Derived values: [calculations and their source fields, if applicable]
Migration / backup / recovery: [plan, N/A or open]
Authorization checks: [allowed and denied cases, if applicable]
Open questions / evidence: [what needs a decision or verification?]
```

**Check your draft:** Can you follow one invented record, identify who may use it and describe an applicable check? Don't claim privacy or recovery works until you've checked it.

**Next:** [Data modeling](../guides/04-data.md) · [Authorization options](../guides/authorization-options.md) · [Template guide](README.md).
