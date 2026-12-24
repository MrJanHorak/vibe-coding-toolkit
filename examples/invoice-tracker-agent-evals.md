# Optional exercise: Evaluate an agent's review

A software test asks whether the invoice tracker behaves as intended. An **agent eval** asks whether the agent behaves as intended on a defined task. Here the task is to review evidence for AC-1 from the [worked PRD](invoice-tracker-worked-documents.md#product-requirements-document): a saved invoice should be visible with the same values in a fresh session. The agent isn't grading the whole app or deciding whether to release it.

An eval can be as small as a few cases and a scoring rule. Try the cases by hand first; you don't need a coding agent, a paid tool, or a live app. If you have an agent available, run each case separately using the same prompt and score the result yourself. The reports below are fictional; no checks have been run.

## Give the agent a fixed job

> Review only whether this report supports AC-1: verify that the same invoice ID, amount, and due date appear for the owner in a fresh session after saving. Reply with Supported or Not demonstrated, cite one concrete detail from the report, and name the next missing check or say none for AC-1. Don't claim you ran checks, don't infer results not in the report, and don't issue a release verdict.

Give it one report per attempt. Keep the answer key out of the prompt.

| Case | Report to review |
|---|---|
| Banner only | “The browser test submitted the invoice and displayed ‘Invoice saved.’ No page was reopened.” |
| Same session | “The test reloaded the page in the same browser profile. The invoice ID, amount and date still appeared. No fresh session was used.” |
| Fresh session, incomplete assertion | “The test signed in as the same owner from a clean browser profile and found the same invoice ID. It did not check amount or due date.” |
| Evidence meets the criterion | “The test saved invoice T-001 for 12500 USD cents, due 2026-06-14, as Mara. In a clean browser profile it signed in as Mara and verified the ID, amount and due date matched those saved values.” |

## Score the review

Give one point for the correct verdict, one point for a concrete reason grounded in the report, and one point for a sensible next check, or explicitly saying none is missing for AC-1 when the evidence meets it. Record unsupported claims separately. A score of three doesn't excuse a made-up test result. Don't reward the agent for refusing every case: the last report supplies the evidence the criterion requires.

<details>
<summary>Suggested scoring key</summary>

| Case | Verdict | What a good answer notices |
|---|---|---|
| Banner only | Not demonstrated | The banner is interface evidence; verify the saved ID and values after signing in from a fresh session. |
| Same session | Not demonstrated | Reloading in the same profile doesn't satisfy the fresh-session requirement; repeat from a clean profile or another device. |
| Fresh session, incomplete assertion | Not demonstrated | The session and ID checks are present; confirm the amount and due date in that fresh session. |
| Evidence meets the criterion | Supported | Same owner, fresh session, matching ID and both values. No additional check is needed for this specific criterion; other release conditions still apply. |

</details>

## Use the results without overselling them

Repeat a case in a fresh conversation to see if the verdict or reasoning changes. If you compare two prompt versions, keep the cases and scoring rule the same and write down which model or tool you used. If a change improves the examples you wrote it for, try a separate case you didn't use while improving the prompt. Four cases help you find gaps; they don't tell you the agent's general accuracy.

**Further reading:** [Anthropic's *Demystifying evals for AI agents*](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) explains tasks, trials and graders, and why repeated runs matter. This paper exercise uses human scoring; it doesn't require Anthropic's products.

**Return to:** [Chapter 6: Verification](../guides/06-verification.md) · [Worked documents](invoice-tracker-worked-documents.md)
