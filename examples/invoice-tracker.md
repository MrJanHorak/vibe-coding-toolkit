# Worked example: personal invoice tracker

## Problem
A freelance designer needs to know which invoices are unpaid. Version one supports one owner per invoice; no payments, teams, customer portal or email automation.

## Plan
Choose an ordinary web stack with managed authentication and relational persistence. Begin with login and invoice creation/listing. Build with fake users and data. Add mark-as-paid and filtering only after the first slice is verified.

## Data
User 1 → many invoices. Invoice: id, owner_id, client_name, amount_minor, currency, due_date, paid_at. Positive amount; supported currency; owner derived from verified identity. Overdue means unpaid and due date before today in the agreed business timezone.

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

## Classroom exercise
Ask the agent for a plan and schema, review the permission matrix, implement a branch, run tests and open a PR. Explain where data is validated and who can read it. Demonstrate the two-account test and a recovery plan. Do not deploy real client information for this exercise.

