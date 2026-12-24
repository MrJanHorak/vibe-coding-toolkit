# When you and the agent get stuck

You asked for a small fix. The agent changed three files, said it was done, and the bug is still there. You explained it again; it made a different change, and now the screen looks wrong too. This is a frustrating place to be, but it is also a useful moment to slow down. More words in the same conversation don't automatically give either of you better evidence.

Before changing anything else, preserve the current state if it is useful and identify a known-good version. Don't run reset, delete, migration or deployment commands until you know what they affect. If real people are experiencing harm or data is being exposed, stop the affected feature or seek qualified help while you investigate.

Need to inspect a layout or find a browser error? The [browser developer tools guide](browser-developer-tools.md) shows where to look and what to avoid sharing.

[Start with the first useful line of an error](reading-errors.md) if the message itself is the blocker.

## Start with one observation

Write a short report:

- **Expected:** what should happen for one specific action?
- **Observed:** what did you see, including the exact error with secrets and personal information removed?
- **Where:** local, preview or production; browser or device; which account type?
- **Reproduction:** numbered steps using invented data where possible.
- **Evidence:** what was actually checked, including the time or version if relevant?
- **Recent changes:** what changed since it last worked, if known? “Unknown” is a valid answer.

An error message can contain credentials, tokens, private URLs or customer information. Remove these before sharing logs or screenshots. If a secret was exposed, follow the [credential exposure guidance](07-security.md#if-you-expose-a-credential), rather than treating redaction alone as a fix.

## A short fictional investigation

A learner changes the dog park page. The agent reports, “Fixed the mobile layout.” On a phone, the page still scrolls sideways.

**Learner:** “At a narrow screen width, I can scroll horizontally. The park card extends past the screen. Expected: no horizontal scrolling. Please inspect the current CSS and explain your hypothesis before editing.”

**Agent:** “The card has a fixed minimum width. I propose removing it.”

The learner reviews the proposed change. The card now fits, but the heading is clipped. They don't mark the issue solved just because the original symptom improved: they ask the agent to check both conditions. After the next change, they reload and check a narrow and a wider viewport. They record which browser and widths they used, and that they haven't tested a physical phone.

Another root cause could produce the same symptom. The point is to connect a hypothesis to an observation and a check that could disprove it.

## Choose a useful next step

| What you see | First questions and next action |
|---|---|
| Agent says “fixed,” but nothing changed | Are you looking at the same folder, branch, URL and version it changed? Reload and reproduce once; inspect the diff and the evidence it reports. |
| Local works; deployed site doesn't | Compare the deployed commit, build logs, environment settings and service configuration without sharing secrets. A successful local test doesn't prove a deployment is current. |
| A build fails | Find the first meaningful error and command that produced it; include surrounding redacted lines. Ask whether it predates the change. Avoid blindly installing or upgrading packages. |
| Sign-in works for one person | Use separate test accounts and compare their roles and the exact failing step. Don't loosen access rules just to make the error disappear. |
| Fixes keep causing new failures | Stop the editing loop. Compare with a known-good version, isolate one symptom, and request a hypothesis and a small check before another change. |
| The agent appears to ignore earlier decisions | Ask it to list the instructions and current evidence it used. Check the source files and plan; the conversation may have become too long, incomplete or contradictory. |

## Give a fresh session a useful handoff

A fresh session can be like the film *50 First Dates*: don't assume the new conversation remembers the important parts of yesterday. Some tools do carry project instructions or memory across sessions, and some summarize earlier context; verify what your particular tool actually receives.

Long or contradictory context can contribute to repeated mistakes, but it isn't the only possible explanation. The problem might be a wrong assumption, stale deployment, incomplete test, actual code defect or something else. A fresh chat is an experiment, not a diagnosis.

Save a short handoff outside the chat:

> **Goal:** Fix the horizontal scroll on the practice page.
>
> **Where:** Branch or version: [name]; local folder: [path]. Do not publish or access production.
>
> **Expected / observed:** [one example of each].
>
> **Verified:** [checks actually run and their results].
>
> **Changes already tried:** [what changed and what happened].
>
> **Relevant files:** [names] and project notes to read.
>
> **Unknowns and boundaries:** [what is not yet known; actions that need your decision].
>
> Inspect first. Tell me what you found, distinguish facts from hypotheses, and propose the smallest safe check. Do not change files yet.

Ask the new session to identify the project and documents it read. Compare its answer with the real files and the result you can reproduce. A second model can offer another perspective on a plan or review, but shared assumptions and confident mistakes can occur across models. Independent evidence is still needed. Remove sensitive data before sending anything to another service, and check its privacy terms.

## Look beyond the immediate fix

In my early AI-assisted projects, I found that an attractive frontend could hide repeated functions and overloaded components. Those are review signals, not proof that every long component needs a rewrite. Ask the agent to map responsibilities and identify concrete duplication, its impact, and a small candidate for improvement. In React, shared hooks may be appropriate for reusable stateful behavior; ordinary shared functions may suit other cases. Review the trade-off and test behavior before and after a targeted change.

**Try it:** An agent has “fixed” a bug twice and a third attempt proposes changing sign-in permissions. Write an expected result, one observation, one question about the current version and a boundary for the next investigation.

<details>
<summary>One possible answer</summary>

“Expected: only the owner can edit a listing. Observed: the owner's Save fails with a red error in the isolated test. Which branch and environment did you inspect? Identify the failed request and propose a check. Do not widen permissions or change production.” The exact cause is still unknown.

</details>

**Next:** [Testing and debugging](06-verification.md) · [Agent workflow](05-workflow.md) · [Maintaining your project](maintenance.md).
