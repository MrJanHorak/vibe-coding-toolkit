# Product requirements: what are we trying to build?

A **product requirements document** (PRD) is a place to describe the problem, who has it, what your project should do and how you will recognize a useful result. Think of it as the note you leave with the person helping you build a shed: what needs to fit inside, who will use it, and whether it needs a ramp. The architecture explains how the pieces fit together; this document explains the outcome they need to support.

For a small practice page, a few sentences may be plenty. For an app with accounts, payments or private information, you'll need more careful requirements and review. You can start before you know every answer.

## How to use this template

1. Copy the blank section below into `PRD.md` in your project folder. Replace the bracketed prompts with your own notes.
2. Start with one user and one useful action. Describe what belongs in the first version and what can wait.
3. Add a check another person could try. Mark unresolved decisions **open** and give them an owner if needed. Use **N/A** when a heading doesn't apply.
4. Revisit the document when you learn something. Ask an agent to help identify missing questions, but check its assumptions and keep the decisions in your hands.

## What do the headings mean?

| Term | What to write |
|---|---|
| Problem and users | Who has a difficulty, and what are they trying to accomplish? |
| Outcome and success measure | What improvement would help, and how could you observe it? |
| Roles and permissions | Who may do what? A public static page may have no accounts or protected actions. |
| Scope and non-goals | What will this version do, and what are you deliberately leaving for later? |
| User story | A short statement of a user's goal and why it matters. |
| Core flow | What triggers the task, what does the person do, and what happens as a result? |
| Business rules and edge cases | Rules and less common situations, such as what happens when required information is missing. |
| Acceptance criteria | Specific, observable conditions that would show a requirement was met. |
| Data, privacy and constraints | What information is needed, how long it should be kept, and relevant accessibility, budget or hosting limits. Mark unknowns. |

For a complete worked example, follow the [invoice tracker PRD](../examples/invoice-tracker-worked-documents.md#product-requirements-document). Its acceptance criteria connect to the data model and verification checklist later on that page. The [first dog park project](../guides/first-project.md) shows how a short plan can be enough for a static practice page.

## Blank PRD: copy into your project

```markdown
# Product requirements

- Problem / target users: [who needs help with what?]
- Desired outcome / success measure: [what should improve and how will we observe it?]
- Roles and permissions: [who can do what, or N/A?]
- Scope / non-goals: [what is included now; what can wait?]
- User story: [as a ..., I want ..., so that ...]
- Core flow: [trigger → action → result]
- Rules and edge cases: [important rules, missing data or failure cases]
- Data and retention: [information needed, how long it is kept, or N/A]
- Accessibility, performance, privacy, budget and hosting constraints: [known needs or open questions]
- Acceptance criteria: [Given ..., when ..., then ...]
- Open questions / assumptions: [what needs a decision or verification?]
- Owner / approval: [who decides and when?]
```

**Check your draft:** Can you point to one intended user, a specific outcome, something out of scope and a check that would reveal whether the outcome happened? A polished screen or a “saved” message alone may not prove the underlying behavior.

**Next:** [Planning and effective prompting](../guides/02-planning.md) · [How to use the templates](README.md) · [Worked invoice tracker documents](../examples/invoice-tracker-worked-documents.md).
