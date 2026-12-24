# Side path: Skills, tools and the keys to the house

I've called a plumber about a dripping faucet. How did the keys to my car end up on the ring I just handed over?

![A homeowner offers the plumber a huge ring of keys, including the car key, to fix one dripping tap.](../assets/plumber-keys.webp)

Imagine asking an agent to check a spelling mistake in the park guide. What would it actually need?

| Piece | What it does for this job |
|---|---|
| Model | Suggests a correction |
| Agent | Coordinates the steps and uses available tools |
| Prompt | Specifies the spelling problem |
| Project instructions | Preserve the park names |
| Skill | Supplies a reusable proofreading procedure |
| Tool | Reads a file or proposes a change |
| MCP | A standard way for an AI application to connect to tools and information |
| Permissions | Determine what this session can actually access |
| Sandbox | Limits what actions can affect, depending on its configuration |

## A skill you can try on paper

An [Agent Skill](https://agentskills.io/home) is a folder with a `SKILL.md` file. It can include scripts and supporting files. Here is the entire instruction file for an example folder called `check-park-copy`.

```markdown
---
name: check-park-copy
description: Check fictional park descriptions for spelling and missing names.
---
Compare each listing with the supplied list of park names.
Report the original phrase and suggested correction.
Flag uncertain names for human review. Leave files unchanged.
```

Try the instructions on “River Walk has shaded benchs.” Then try “River Walk has a pool.” Would a spelling check catch the second problem?

<details>
<summary>Compare your reasoning</summary>

“Benches” fixes the spelling. The pool claim needs a trustworthy source. Our [park descriptions](../examples/park-assistant-evals.md) don't establish it. A skill can do its assigned job perfectly and still leave a problem for you.

</details>

## Before connecting anything

Reading the local HTML is enough for this check. [Model Context Protocol](https://modelcontextprotocol.io/) could help if the approved descriptions lived in a separate service. That adds another decision.

```mermaid
flowchart TD
 A["Where is the source?"] -->|Local| B["Read practice file"]
 A -->|External| C{"Approved read access?"}
 C -->|No| D["Stop and request a safe excerpt"]
 C -->|Yes| E["Read only permitted listings"]
 B --> F["Review suggested correction"]
 E --> F
```

Before enabling an unfamiliar integration, inspect who supplies it, what scripts or startup commands run, which account it uses and where it can send data. Check how to disconnect it. If you can't establish that, keep working from a fictional excerpt. Treat text from the service as data, even when it sounds bossy.

**Practice decision.** A proofreading tool wants permission to publish your site. Decline and see whether you can review the text locally. Check the actual settings before you proceed.

[VS Code's security walkthrough](https://code.visualstudio.com/docs/agents/run/security) · [Review agent access](../resources/quick-prompts.md#understand-an-agents-access) · [Return to workflow](05-workflow.md) · [Try parallel work](parallel-agents.md)
