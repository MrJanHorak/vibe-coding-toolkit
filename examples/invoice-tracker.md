# Worked example: personal invoice tracker

## Problem
A freelance designer needs to know which invoices are unpaid. Version one supports one owner per invoice; no payments, teams, customer portal or email automation.

## Plan
Start on paper: map the form, the rules, and the saved record. If implementing the shared version, choose an ordinary web stack with authentication and persistence, and verify login plus invoice creation and listing with two fake accounts. Add mark-as-paid and filtering only after the first slice is verified. For the paper exercises, no account, hosting or database is needed. See [architecture choices](../guides/03-stack.md) and [sample records](../guides/04-data.md).

## Data
User 1 → many invoices. Invoice: id, owner_id, client_name, amount_minor, currency, due_date, paid_at. Positive integer amount in minor units; USD only for this exercise; owner derived from verified identity. Overdue means unpaid and due date before today in the agreed business timezone.

## Acceptance matrix

| Scenario | Expected |
|---|---|
| Signed-in A submits valid invoice | Saved and visible after reload |
| Negative amount | Rejected, no record created |
| A submits twice | Defined duplicate behavior, no accidental extra invoice |
| B requests A's invoice | Denied or no disclosure |
| Signed-out visitor requests invoice | Denied |
| Past due and unpaid | Overdue label |
| Due today | Not overdue |
| Database unavailable | Clear error, retry possible |

## Independent or classroom exercise
First, draft the plan and schema on paper and explain where input is validated and who can read it. Check your reasoning against the worked rows in Chapter 4. If you also build a test app, implement on a branch, run checks, and use the PR to record the results. Demonstrate the two-account check in the isolated app and describe a recovery plan. Do not use real client information.

