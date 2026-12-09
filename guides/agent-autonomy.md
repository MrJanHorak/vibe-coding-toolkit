# Side path: How much responsibility should an agent have?

You ask for help with the yard. The grass is cut, but the lawnmower is still sitting outside and the empty trash bin has no new bag. The visible part of the job is done; the whole job isn't. Jan has seen the same thing with coding agents: a task can look finished while important checks or cleanup remain.

![A lawn is mowed, but the lawnmower remains outside beside an empty bin without a liner.](../assets/unfinished-chores.png)

*The lawn looks done. What else did the job include?*

Before giving an agent more responsibility, decide what "done" means, what it may access, and how you will check the result. The following ladder is a teaching aid, not a universal industry standard or a requirement to climb every rung.

This diagram is a map of possible responsibilities, not a required progression:

```mermaid
flowchart TD
    S["Suggest"] --> R["Research"]
    R --> P["Prepare"]
    P --> C["Act with confirmation"]
    C --> L["Act within limits"]
```

Permissions and verification apply at every step; the diagram does not imply that authority automatically increases.

| Step | A fictional park-guide task | What a person or trusted app checks |
|---|---|---|
| **Suggest** | Draft wording for a listing. | Read it against the real requirement and source. |
| **Research** | Find permitted park information and suggest an answer. | Inspect sources, access boundaries and uncertainty. |
| **Prepare** | Propose an edit to a park listing. | Review the change and its target before accepting it. |
| **Act with confirmation** | Prepare to publish a specific listing update. | Confirm the action and target; the app rechecks permission before it acts. |
| **Act within limits** | Make a preauthorized low-risk update within a defined scope. | Enforce permissions and limits, record actual outcomes, and review exceptions. |

The steps can overlap. An agent may make many decisions about how to investigate while having no permission to publish anything. Conversely, a simple workflow can still have dangerous permissions. **Decision-making freedom and access are different questions.**

Not sure what your agent can access? Try the [understand an agent's access prompt](../resources/quick-prompts.md#understand-an-agents-access), then check the actual settings.

## Set the boundary in the actual tools

"Don't publish" is a helpful instruction, but it does not remove a publishing credential. Use an isolated practice environment, narrow permissions and explicit approval controls where appropriate. For a real action, trusted code should verify the user's identity and authorization for the target record, validate inputs, handle retries, and check the actual outcome. Confirming a request does not replace those checks.

Increase responsibility only when you can explain what the agent may do, what happens when it fails, and how you will notice. Work with invented data and simulated tools first. An agent's "Done!" is a claim: check the resulting record or change, not only the message. For higher-impact work, include qualified human oversight and appropriate recovery.

## Try it: the missing trash bag

A park assistant proposes changing River Walk's description, but the user asked only to fix Maple Meadow's water information. The assistant says, "All done." What would you check before approving?

<details>
<summary>Compare your reasoning</summary>

Compare the requested park and change with the actual diff; ask why River Walk changed and set unrelated work aside. Check the source of the Maple Meadow information, verify the update and any expected checks, and confirm whether anything was actually published. If publication wasn't authorized, restrict that access rather than relying only on a sentence in the prompt.

</details>

**Ask an agent:**

> For [task], explain what you can read and change, what you plan to do, where you will pause for confirmation, and how we can verify the actual outcome. Do not perform the action yet. Flag any access or information you don't need.

**Further reading:** [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) � [OWASP: risks for LLM applications](https://genai.owasp.org/).

**Return to:** [AI app guide](building-ai-apps.md) � [Agent workflow](05-workflow.md) � [Park assistant eval](../examples/park-assistant-evals.md).

