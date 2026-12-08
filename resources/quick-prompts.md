# Reusable prompts for common moments

Copy a prompt into your chosen tool and replace the brackets with your own details. Check which folder and permissions the tool has first. Do not paste credentials, private records or customer data. A prompt gives guidance; actual permissions enforce boundaries.

## Plan a small change

> Help me plan [one observable outcome] for [user]. The current project is [verified facts]. In scope: [scope]. Leave unchanged: [boundaries]. Identify assumptions, relevant files, a small implementation plan and checks. Do not edit files, install packages, connect services or publish yet.

Compare the plan with your actual project. [Planning and templates](../templates/README.md)

## Review a diff

> Review the current diff against [request]. List changed and untracked files, explain why each belongs, flag unrelated dependencies or permission changes, and describe evidence for the requested behavior. Report unknowns. Do not edit or deploy.

Open the diff and untracked files yourself; the explanation is not proof. [Review a diff](../guides/git-and-diffs.md)

## Investigate a problem

> In [environment], I expected [result] but observed [actual result and safe error text]. I already tried [attempts]. Inspect the relevant files and suggest how to distinguish possible causes. Do not modify files or run commands that change data yet.

Remove secrets and private information from error text. [When stuck](../guides/when-stuck.md)

## Start a fresh session

> We are working in [project and branch] on [current goal]. Verified facts: [facts and evidence]. Expected: [result]. Observed: [result]. Attempts and results: [short list]. Relevant files: [paths]. Open questions: [unknowns]. Boundaries: [what must not change and permission limits]. Inspect the current state and summarize before editing.

Check the handoff against the project; a summary can carry old mistakes forward. [Agent context](../guides/agent-context.md)

## Evaluate an AI feature

> Help me design evaluation cases for [feature] using invented data. Include a normal supported question, missing or stale information, unauthorized access, prompt injection, and any allowed action. For each, specify the source, expected behavior, how to judge retrieval and answer separately, and what actual state to inspect. Do not connect services or run actions.

Review the cases yourself and record actual results. [Park assistant eval](../examples/park-assistant-evals.md) · [AI checklist](../checklists/ai-feature.md)
