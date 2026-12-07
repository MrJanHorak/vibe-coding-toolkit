# Worked example: personal invoice tracker

## Problem
A freelance designer needs to know which invoices are unpaid. Version one supports one owner per invoice; no payments, teams, customer portal or email automation.

## Plan
Start on paper: map the form, the rules, and the saved record. If implementing the shared version, choose an ordinary web stack with authentication and persistence, and verify login plus invoice creation and listing with two fake accounts. Add mark-as-paid and filtering only after the first slice is verified. For the paper exercises, no account, hosting or database is needed. See [architecture choices](../guides/03-stack.md) and [sample records](../guides/04-data.md).

## Data
User 1 → many invoices. Invoice: id, owner_id, client_name, amount_minor, currency, due_date, paid_at. Positive integer amount in minor units; USD only for this exercise; owner derived from verified identity. Overdue means unpaid and due date before today in the agreed business timezone.

## Acceptance matrix

Accounts A and B in the worked records are Mara and Eli, respectively, in [Chapter 7](../guides/07-security.md).

| Scenario | Expected |
|---|---|
| Signed-in A submits valid invoice | Saved and visible after reload |
| Negative amount | Rejected, no record created |
| A retries the same attempt, if the design promises safe retry | Only one record for that attempt |
| A deliberately makes a new attempt with the same invoice fields | A distinct invoice is allowed |
| B requests A's invoice | Denied or no disclosure |
| Signed-out visitor requests invoice | Denied |
| Past due and unpaid | Overdue label |
| Due today | Not overdue |
| App confirms the save failed before any write | No new record; explain failure and offer a retry when available |
| Save result is unknown because the confirmation was lost | Explain uncertainty and let A check the list before trying again; see [Chapter 8](../guides/08-release.md) |

## Independent or classroom exercise
First, draft the plan and schema on paper and explain where input is validated and who can read it. Check your reasoning against the worked rows in Chapter 4. If you also build a test app, implement on a branch, run checks, and use the PR to record the results. Demonstrate the two-account check in the isolated app and describe a recovery plan. Do not use real client information.

When you're ready to put the pieces together, try the [no-setup capstone](invoice-tracker-capstone.md) before opening its answer key.
