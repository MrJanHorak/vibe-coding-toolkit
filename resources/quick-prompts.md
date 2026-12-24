# Reusable prompts for common moments

Think of these prompts as a toolbox: choose the one that fits the job, adjust it, and put the rest back on the shelf. They are starting points, not magic spells. Replace the brackets with what you know; “I don't know yet” is a useful answer. Tell the agent what you want to understand or decide before it takes action.

Check the selected project, tool permissions and proposed actions. Don't paste credentials, private records or customer data. A prompt gives guidance; actual permissions enforce boundaries. Review the agent's output and check important claims against your project and evidence.

## Find the prompt you need

- **I'm starting:** [Get a hint](#give-me-a-hint) · [Try a challenge](#challenge-me) · [Explain a concept or feature](#explain-a-concept-or-feature) · [Learn from code](#learn-from-a-small-part-of-the-code) · [Define and check a feature](#define-and-check-a-feature)
- **I'm building:** [Add a local feature](#add-a-feature-to-a-static-project) · [Plan a small change](#plan-a-small-change) · [Check a design](#check-a-design) · [Review a diff](#review-a-diff)
- **I'm cleaning up:** [Trace a workflow](#trace-a-workflow) · [Investigate unused code](#investigate-unused-code) · [Review responsibilities](#review-responsibilities) · [Refactor safely](#refactor-safely)
- **I'm stuck:** [Read a stack trace](../guides/reading-errors.md) · [Get help with setup](#get-help-with-setup) · [Investigate a problem](#investigate-a-problem) · [Start a fresh session](#start-a-fresh-session)
- **I'm checking security:** [Map security boundaries](../guides/common-app-security.md#ask-an-agent-for-a-security-conversation) — use fictional data and inspect actual controls.
- **I'm preparing to share:** [Estimate costs](#estimate-a-busy-month) · [Choose where to publish](#choose-where-to-publish) · [Review readiness for real users](#review-readiness-for-real-users)
- **I'm adding AI:** [Compare models](#compare-two-models) · [Inspect an AI answer and its sources](#inspect-an-ai-answer-and-its-sources) · [Understand an agent's access](#understand-an-agents-access) · [Evaluate an AI feature](#evaluate-an-ai-feature)

## I'm starting

### Give me a hint

> I'm learning [task]. I expected [result], observed [what happened] and tried [attempt]. Ask me one question about what I think is happening, then wait. Give one hint at a time if needed. Leave my files alone. After I solve it, ask me to explain the cause and how I'd check the fix.

### Challenge me

> Give me one small exercise using [concept] in my practice copy. Tell me what success looks like and wait for my attempt. Leave out the solution. When I return, ask me for my reasoning, review my work and suggest one case I missed.

[Choosing how much help to ask for](../guides/01-foundations.md#whos-getting-the-exercise)

### Explain a concept or feature

> I'm learning how this project works. Explain what happens when [user action] occurs, using the relevant files you can inspect. Define unfamiliar terms in plain language and distinguish what you verified from what you are assuming. Give me one small thing I can check myself. Don't edit files or run commands yet.

For a concept rather than an existing project, replace the user action with the term and ask for an everyday example. [Foundations](../guides/01-foundations.md)

**What filling it in can look like:**

> I'm learning how my fictional dog park page works. Explain what happens when a visitor opens the page, using the files you can inspect. Define unfamiliar terms in plain language, separate verified facts from assumptions, and suggest one thing I can check myself. Don't edit files or run commands yet.

The example is intentionally small. If the agent can't access your files, tell it that and provide a safe excerpt or ask it to describe the idea rather than pretending it inspected them.

### Learn from a small part of the code

> Explain the smallest part of this project involved when I [action]. Point to the relevant files and walk through what happens in plain language. Define unfamiliar terms, distinguish what you verified from assumptions, and give me one safe change I can try myself. Don't edit anything yet.

Compare the explanation with the actual files. [First project](../guides/first-project.md)

### Define and check a feature

> Help me turn [idea] into one small outcome for [user]. Describe the trigger, action and expected result; identify what is in scope and what should wait. Suggest observable checks for success and relevant failure or missing-data cases. Label assumptions and questions for me. Don't edit files, install anything or connect services yet.

Review the checks yourself. A specific result is easier to verify than “make it work.” [Planning](../guides/02-planning.md) · [PRD template](../templates/PRD.md)

## I'm building

### Add a feature to a static project

> My current project is [what it actually does]. I want to add [one feature]. Explain the smallest version I could try locally, what information it would remember, and what would be lost or unavailable on another device. Identify which security and storage decisions become necessary if I later share it with other users. Don't add accounts, install packages or connect services yet.

[Park shortlist](../guides/park-shortlist.md) · [Data modeling](../guides/04-data.md)


### Plan a small change

> Help me plan [one observable outcome] for [user]. The current project is [verified facts]. In scope: [scope]. Leave unchanged: [boundaries]. Identify assumptions, relevant files, a small implementation plan and checks. Do not edit files, install packages, connect services or publish yet.

Compare the plan with your actual project. [Planning and templates](../templates/README.md)

### Check a design

> Inspect [page or screen] for [main task] at a narrow and a wider viewport, using only tools and access available to you. Identify likely layout, readability and keyboard-focus issues, and applicable empty, loading or error states. Preserve [style and content]. Propose small improvements before editing; don't add dependencies. Report what you actually checked and what remains untested.

A screenshot or narrow preview alone doesn't establish keyboard or assistive-technology usability. For a more targeted styling prompt, see [CSS and mobile-first design](../guides/css-and-responsive-design.md).

### Review a diff

> Review the current diff against [request]. List changed and untracked files, explain why each belongs, flag unrelated dependencies or permission changes, and describe evidence for the requested behavior. Report unknowns. Do not edit or deploy.

Open the diff and untracked files yourself; the explanation is not proof. [Review a diff](../guides/git-and-diffs.md)

### Trace a workflow

> Trace [action] from the interface to its final result. Cite actual files, endpoints, functions and storage. Draw a Mermaid diagram. Distinguish what the code suggests from what you've seen run. List checks I could do safely. Don't edit or run anything.

### Investigate unused code

> Look for potentially unused [functions, routes or packages]. For each candidate, show evidence, uncertainty and possible indirect callers including scheduled jobs, dynamic imports and external clients. What would rule out removal? Don't delete or modify anything.

### Review responsibilities

> Which parts of [feature] mix unrelated jobs or repeat the same logic? Show one concrete maintenance problem that causes. Suggest the smallest independently testable improvement and its tradeoffs. Leave files unchanged.

### Refactor safely

> For [component], document current behavior and gaps in the tests. Propose one small reorganization that preserves behavior, with before-and-after checks and a way back. Wait for my review before editing.

[Work through the video example](../guides/technical-debt.md)

## I'm stuck

### Get help with setup

> I'm following [lesson and step] on [operating system]. I expected [result] but saw [sanitized error]. Explain the error in beginner-friendly language and give me one safe check at a time. Tell me what each check will show. Don't delete files, install software or access accounts without discussing it first.

[Terminal basics](../guides/terminal-basics.md) · [When you get stuck](../guides/when-stuck.md)


### Investigate a problem

> In [environment], I expected [result] but observed [actual result and safe error text]. I already tried [attempts]. Inspect the relevant files and suggest how to distinguish possible causes. Do not modify files or run commands that change data yet.

Remove secrets and private information from error text. [When stuck](../guides/when-stuck.md)

### Start a fresh session

> We are working in [project and branch] on [current goal]. Verified facts: [facts and evidence]. Expected: [result]. Observed: [result]. Attempts and results: [short list]. Relevant files: [paths]. Open questions: [unknowns]. Boundaries: [what must not change and permission limits]. Inspect the current state and summarize before editing.

Check the handoff against the project; a summary can carry old mistakes forward. [Agent context](../guides/agent-context.md)

## I'm preparing to share

### Estimate a busy month

> For [project], help me count usage per visit, expected monthly visitors, peak traffic, retries and stored data. Use [my pricing notes] and label unknown costs. Show the arithmetic for an ordinary month and a busy one. Which controls actually stop spending? Don't activate any services.

[Practice with fictional prices](../guides/project-costs.md)

### Choose where to publish

> Help me compare ways to publish [project]. It currently uses [what I know about the frontend, server and data]. Explain what needs to be hosted, possible costs, how configuration and secrets should be handled, and how I could update, recover or move the project later. Label unknowns and ask me for missing decisions. Don't create accounts, connect services, deploy or spend money yet.

Check the provider's current terms and your project's actual needs before choosing. [Deployment options](../guides/deployment-options.md) · [Localhost and deployment](../guides/localhost-and-deployment.md)

### Review readiness for real users

> Review [project or release plan] against [intended audience and feature]. Using the evidence available, identify relevant gaps in functionality, access, privacy, accessibility, deployment, recovery and maintenance. Distinguish checks actually performed from assumptions or checks still needed. Identify reasons to postpone release and the next checks I can make with invented data. Don't deploy, change credentials or connect external services.

This review helps you decide what to investigate; it cannot guarantee readiness or security. Apply the checks that fit your project. [Release guidance](../guides/08-release.md) · [Lifecycle checklist](../checklists/README.md)

## I'm adding AI

### Inspect an AI answer and its sources

> For [AI feature and question], help me examine which permitted sources or passages were actually retrieved and what was sent to the model, if that evidence is available. Compare the answer with those sources and identify unsupported claims, missing or stale information and limits of the evidence. If access, logs or sources aren't available, say what remains unknown. Use invented data; don't expose credentials or private records, connect services or change the system yet.

Retrieval and the final answer are separate things to evaluate. A source link alone doesn't establish that a claim is correct. [Retrieval and RAG](../guides/retrieval-and-rag.md) · [Park assistant eval](../examples/park-assistant-evals.md)

### Understand an agent's access

> For [task] in [tool or environment], tell me what files, data and actions you can access, which actions require approval if known, and what you cannot verify. Explain the difference between my instructions and the permissions actually enforced by the tool. Propose the minimum access needed and how I can verify an action's outcome. Don't perform the action or change permissions yet.

An agent's report about its own access may be incomplete. Check the tool's settings and actual permissions yourself. [Agent autonomy](../guides/agent-autonomy.md) · [Agent instructions](../guides/agent-context.md)

### Evaluate an AI feature

> Help me design evaluation cases for [feature] using invented data. Include a normal supported question, missing or stale information, unauthorized access, prompt injection, and any allowed action. For each, specify the source, expected behavior, how to judge retrieval and answer separately, and what actual state to inspect. Do not connect services or run actions.

Review the cases yourself and record actual results. [Park assistant eval](../examples/park-assistant-evals.md) · [AI checklist](../checklists/ai-feature.md)

### Compare two models

> Using these fictional test results [paste results], compare the old and new versions against [release rules]. Separate retrieval errors from answer errors where the evidence allows. Flag missing checks, suggest a fallback and name one new case. Don't call any services or change the deployment.

[Practice with the park assistant](../guides/building-ai-apps.md#it-worked-last-tuesday)

## Keep exploring

These prompts are a starting point. The lessons include more focused examples, such as [choosing a stack](../guides/03-stack.md), [reviewing access rules](../guides/07-security.md), and [using browser DevTools](../guides/browser-developer-tools.md). Adapt the prompt to your current question, then compare the response with what you can actually observe.

**Return to:** [Quick help](quick-help.md) · [Template guide](../templates/README.md) · [Handbook](../README.md).
