# Initial project prompt: start a useful conversation

This is a starting request you can adapt when you ask a coding agent to help with a project. It gives the agent a goal, a few boundaries and a way to begin. You don't need to know your framework, database or hosting provider before using it: “I don't know yet” is a useful answer.

For a small first project, start with the short prompt. Add the optional questions when your project has accounts, stored data, real users or other needs that make them relevant. Give the agent access only to the project and tools it needs; a prompt is not a security control.

## How to use it

1. Copy the short prompt into your chosen agent. Replace the brackets with what you know and identify your practice folder or project.
2. Use invented data. Don't paste passwords, API keys, customer records or other private information into the prompt.
3. Ask the agent to explain its plan and label assumptions **before** it changes files. If planning mode is available, check that it is selected.
4. Review the proposed outcome, scope and checks. Answer the questions you can; leave the others open. Agree on a small next step before implementation.
5. When work is done, inspect the actual files and diff and compare results with the agreed checks. The agent's report is a starting point for your review.

## Short prompt: copy and adapt

```text
I want to build [a small description of the project] for [who] so they can [one useful outcome].

What I know: [existing project, experience, budget or constraints; or “I don't know yet”].
For this first version: [what is included and what should wait].
Work in: [the intended practice folder or project].

Before editing files or running commands, ask the most important questions, identify assumptions and suggest a small first step with a way to check it. Explain unfamiliar terms. Don't install packages, connect external services, spend money, access production or publish yet.
```

## Optional details for a larger project

Add these only when they help describe your needs:

- **Users and roles:** Who may do what? Which actions need confirmation?
- **Core flow:** What triggers the task, what does the user do and what result should follow?
- **Data:** What must be stored, who owns it, how long is it kept and what happens if it is deleted?
- **Constraints:** Accessibility, privacy, budget, hosting, environment separation or tools already chosen.
- **Acceptance:** Observable success, failure and access cases relevant to the feature.
- **Planning documents:** Ask for a PRD, data model or implementation plan when those would help; a small project may need only a short note.

After reviewing the plan, you can ask for the agreed slice on a branch if Git is available. Request an explanation of changed files, checks actually run and any limitations. For a worked example of connected planning documents, see the [invoice tracker documents](../examples/invoice-tracker-worked-documents.md); for a smaller start, see the [first dog park project](../guides/first-project.md).

**Next:** [Planning and effective prompting](../guides/02-planning.md) · [Choose an AI coding tool](../guides/choosing-an-agent-tool.md) · [Template guide](README.md).
