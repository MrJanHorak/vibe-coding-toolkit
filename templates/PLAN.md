# Implementation plan: what will we do next?

An implementation plan turns a goal into small pieces of work and records what has actually been checked. The PRD describes what the user needs; the plan helps you and your agent decide what to do next and how to tell whether it worked. A plan is a working note, not a promise that every future step is already known.

You don't need a grand construction schedule to hang a picture. You do need to know which wall, where the picture should go and whether the nail will hold.

## How to use it

1. Copy the blank section into `PLAN.md` in your project folder. Link to your PRD if you have one; a small project can describe its goal here.
2. Choose one small **slice**: a complete user outcome you can observe, such as displaying a fictional park listing. It might involve several files, but it should be small enough to review.
3. Write acceptance checks before asking an agent to implement it. A check can be a manual action or a verified command; don't invent a test command.
4. As work progresses, record actual results, changed files, unanswered questions and anything not tested. If data structures need to change, note any migration and recovery implications; otherwise mark them N/A.
5. Update the status honestly. A working-looking page, green message or agent's “done” does not establish that all agreed checks passed.

For the relationship between requirements and checks, see the [worked invoice verification checklist](../examples/invoice-tracker-worked-documents.md#verification-and-release-checklist). The [first dog park project](../guides/first-project.md) demonstrates a much shorter plan.

## Status words

- **Planned:** agreed or proposed work has not started.
- **In progress:** work is underway; record what remains.
- **Blocked:** a decision, access or failure prevents the next step; say what would unblock it.
- **Complete:** the agreed work and relevant checks are done, with results recorded. If something remains untested, say so and avoid implying full verification.

Your project may use different labels. What matters is that another reader can distinguish a plan from an observed result.

## Blank plan: copy into your project

```markdown
# Implementation plan

Goal / related PRD: [one outcome and a link if available]
Current branch / environment: [where this work is happening, or N/A]
Assumptions / dependencies: [known facts, unknowns, required decisions]

| Slice | User outcome | Acceptance checks | Status |
|---|---|---|---|
| 1 | [one observable end-to-end outcome] | [manual steps or verified commands] | Planned |

## Work log for each slice
- Changed files / PR: [paths or links, as applicable]
- Checks actually run and results: [observed outcomes; failures too]
- Not checked / open risks: [what remains unknown?]
- Data migration / recovery implications: [describe, N/A, or undecided]
- Next step / blocker: [what happens next and who can unblock it?]
```

**Check your draft:** Can someone identify the next small outcome, its checks and the difference between planned and completed work? See [when you get stuck](../guides/when-stuck.md) for a handoff when you need a fresh session.

**Next:** [Agent workflow](../guides/05-workflow.md) · [Template guide](README.md).
