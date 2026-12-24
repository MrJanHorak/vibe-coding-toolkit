# Side path: Give your agent a useful project memory

You're working on your dream project and have explained the same details to an agent three times. Where does the project live? How do you run it? Which database contains real data? Why shouldn't the agent add a login system to a static page? A short project instruction file gives those answers a consistent home.

Think of it as a note left for someone helping in your workshop. It can tell them where the tools are and what job is underway; it can't physically lock the power tools away. Use actual access controls for boundaries that matter.

## What is AGENTS.md?

`AGENTS.md` is a plain Markdown file that can describe project-specific guidance for coding agents. It normally lives at your project's root: the main folder containing the project README or other project files. It is not a secret store and shouldn't contain passwords, tokens, private keys or customer records.

Tools differ. Some discover `AGENTS.md` automatically; others support different filenames, require a setting or need you to provide the file explicitly. Instructions in subfolders and their precedence also depend on the tool and settings. Check the documentation for your tool, then ask it what it read. [AGENTS.md](https://agents.md/) explains the convention; [VS Code's custom instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference) is an example of tool-specific behavior.

The project's README is usually for people learning how to use and run it. An agent file highlights instructions for working on it; a plan tracks the current task. You can link to the other documents rather than copying all their contents into every file.

## Make a small first version

Create a file named exactly `AGENTS.md` at the project root using your editor. If a file already exists, read and improve it rather than replacing it. The [template](../templates/AGENTS.md) has prompts for a fuller project. Fill in only facts that are true for yours: don't invent test commands or refer to documents that don't exist.

For the fictional dog park page, a first version might be:

```markdown
# Project guidance

This is a fictional, static dog park directory for learning.
Read PLAN.md for the current goal.

- Keep this version free of accounts, forms, analytics and external services.
- Review index.html and its stylesheet before changing layout.
- Open index.html in a browser to check changes.
- Check all three listings, a narrow viewport and any keyboard focus.
- Report what you checked, what failed and what you could not check.
- Ask before adding dependencies, changing scope or publishing.
- Do not use real credentials or connect production services.
```

This example has no automated test command because none has been established. If you later add one, record the exact command and what it checks after you have verified it. Don't use a command from a template just because it looks official.

If you're unsure how to write the file, ask the agent to inspect the project first:

> Read the current project files without changing anything. Suggest a short AGENTS.md containing only verified setup and check steps, project boundaries, and links to existing documents. Label unknowns. Do not invent commands, include secrets, install anything, or create the file yet.

Review the proposal and correct it before saving. For the next task, tell the agent which folder you're in and ask it to identify the instructions it used, summarize the relevant boundaries, and name how it would check the change. Verify its answer against the file. A confident summary is useful evidence of what it reports reading, not proof it will follow every instruction.

## Did the instructions actually load?

Put a real, checkable rule in your practice project, such as “Keep the three original park names.” Start a fresh session in that folder and ask for a plan to update the descriptions. Compare the plan with the file, inspect the tool's instruction view where available, then review the actual change.

| Tool | Where I'd look first |
|---|---|
| [Codex](https://developers.openai.com/codex/guides/agents-md/) | Check the working directory and instructions from the repository root down to that folder. Look for a more specific override. |
| [Claude Code](https://code.claude.com/docs/en/memory) | Check `/memory`. Versions supporting direct `AGENTS.md` loading can prefer project `CLAUDE.md` or `CLAUDE.local.md` files higher up. Check the active files before copying rules. |
| [GitHub Copilot](https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot) | Look for `.github/copilot-instructions.md`. Check which file types your particular editor or agent supports. |

**Try a comparison.** In two separate practice copies, try the same planning request with a short rule and with your full project notes. Use fresh sessions and the same model. Which plan preserves the names? What did the extra notes help it do? One run is a clue. [Studies measuring cost, time and success have found different results](../resources/research-review.md#learning-and-project-instructions).

## Keep the right information in the right place

| Information | Useful home | Example |
|---|---|---|
| Stable project guidance | AGENTS.md or your tool's supported equivalent | The project is static; use the documented checks. |
| Current work and unresolved decisions | PLAN.md or a short task handoff | The mobile heading is clipped; the cause is unknown. |
| Requirements and design decisions | Linked project documents | Review submissions are out of scope until moderation is planned. |
| Secrets | A suitable secret manager or protected environment | A credential should never be pasted into a public instruction file. |

A file is not a permission barrier. A sentence saying “do not deploy” does not remove a tool's access to deploy. While learning, use isolated test data and limit credentials and permissions. Review all proposed commands, particularly ones that delete data, make external changes or cost money.

## When the agent seems to forget

1. **Check the basics.** Is the file named correctly, in the intended project, saved, and supported by this tool? Are you on the right branch and working folder? Ask which instructions the agent used.
2. **Look for conflicting or stale guidance.** Does another instruction file, the plan, or your current request say something different? Check your tool's precedence rules rather than assuming every tool combines them the same way.
3. **Make the request testable.** Replace “make it good” with an observable outcome, a small scope and a check. Ask the agent to report the evidence and unknowns.
4. **Inspect the environment.** A stale preview, wrong folder, failed test or actual bug may explain the behavior. A context problem is one possibility, not a diagnosis.
5. **Start a fresh session if useful.** Provide a short handoff with the task, branch, expected and actual behavior, attempted fixes, relevant files and current limits. Ask the new session to inspect before editing. See [when you get stuck](when-stuck.md) for a copyable handoff.

A different model can provide an independent perspective, but it can repeat the same assumptions. Compare its claims with your project and checks. Context summaries and persistent memory vary by product; never assume a new session either remembers everything or starts completely blank.

## Four ways context can lead us astray

A conversation can become a messy workbench: an old note sits beside the new plan, an incorrect measurement gets copied, and the tool you need is buried under unrelated projects. These names help describe different problems; they aren't a reliable diagnosis on their own.

![A builder and robot stand at a cluttered workbench with copied measurements, old notes, unrelated tools and two different blueprints.](../assets/context-workbench.webp)

*Copied measurements can represent poisoning; the pile of old notes, distraction; unrelated tools, confusion; and competing blueprints, a clash. The picture is an analogy, not a way to diagnose a specific failure.*

| Pattern | What you might notice | What to try |
|---|---|---|
| **Context poisoning** | An incorrect assumption enters the conversation or a saved note and is repeated as fact. | Check the claim against the project or another reliable source. Correct the error in saved files and summaries before using them again. |
| **Context distraction** | A long history appears to pull the agent toward old attempts instead of the current goal. | Make a short, checked handoff focused on the present task. Consider a fresh session; retain relevant evidence and unresolved questions. |
| **Context confusion** | Unrelated documents, tool descriptions or instructions influence the response or tool choice. | Narrow the task and supply only relevant sources and available tools, while keeping necessary constraints. |
| **Context clash** | Old and new instructions or sources disagree. | Identify the conflict, check the tool's precedence and which source applies, then update obsolete guidance. A newer date alone doesn't necessarily confer authority. |

A looping agent may also be dealing with an actual bug, the wrong folder, unclear requirements or a failed check. Investigate before deciding context is the cause. Summaries can preserve mistakes, and some tools retain memory or instructions across sessions, so inspect what is carried forward. Use sub-agents or separate runs only when your tool supports them and you can review their handoffs; more agents do not automatically solve a context problem.

**Try it:** A note says “The park site has a database,” but inspection shows only static files. An old plan asks for accounts; your current approved scope says no accounts. The agent keeps adding database code. Which notes need checking, and what would you tell a fresh session?

<details>
<summary>Compare your reasoning</summary>

The database claim could be poisoning and the two plans could clash. Inspect the actual files and any applicable instruction hierarchy first. Correct the inaccurate note and mark superseded plans clearly; don't delete useful history blindly. Give the next session the verified static-site scope, current task, relevant files and checks. Ask it to inspect before editing, then review what it actually changes.

</details>

**Further reading:** [Drew Breunig: How Long Contexts Fail](https://www.dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html) describes these four patterns and examples. Model behavior differs across tools, tasks and versions.

## Try it: spot the problem

An agent file for the static guide says, “Always run `npm test` before changing anything. Read DATABASE.md. Never deploy.” The folder has no package manifest or DATABASE.md, and the agent has access to a production hosting account.

What would you change?

<details>
<summary>Suggested reasoning</summary>

Remove or correct the nonexistent command and document reference; record the actual browser checks instead. Explain the scope and link the existing plan. Remove or restrict production hosting access rather than relying on “never deploy” as enforcement. Check that the tool discovers the corrected file and ask it to summarize what applies to the next task.

</details>

**Return to:** [Agent workflow](05-workflow.md) · [When you get stuck](when-stuck.md) · [First project](first-project.md).
