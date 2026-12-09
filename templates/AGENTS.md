# Agent instructions: a note for the next helper

An agent instruction file gives a coding agent durable guidance about a project: what it is, where to find the current plan, how to check changes and which boundaries matter. Think of it as a note left on a workbench for the next person helping. The note can describe which tools to use; it can't physically lock the shed.

Different tools discover different instruction files and may apply different precedence rules. Check your tool's documentation and see the [AGENTS.md walkthrough](../guides/agent-context.md) for a worked static-project example and troubleshooting steps.

## How to use this template

1. Read your project's existing instructions first. If an `AGENTS.md` already exists, improve it carefully rather than replacing it.
2. Copy the **blank project instructions** below into an `AGENTS.md` file at your project root only if your tool supports that convention. Some tools use another filename or setup.
3. Replace prompts with facts you have verified. List only files that exist and setup, run or test commands that you know apply. A static page may need a browser check rather than `npm test`.
4. Remove irrelevant lines. Mark genuine unknowns for a person to resolve; don't leave placeholder commands for an agent to run.
5. Ask the agent which instructions it found and compare its answer with the file. Revisit the instructions when the project changes.

**Keep secrets out.** Instructions are guidance, not a permission barrier. A line saying “do not deploy” cannot remove existing production access. Use tool permissions, isolated environments and appropriate controls to enforce boundaries.

## Blank project instructions: copy and adapt

Copy only the following block into your own instruction file. Remove bracketed prompts and any lines that don't apply.

```markdown
# Project instructions

## Project and scope
- Purpose: [what this project does and who it serves]
- Read: [existing project documents relevant to the task]
- Current boundaries: [what must stay unchanged or requires a decision]

## Working and checking
- Setup / run: [verified commands, or describe the actual manual process]
- Checks: [verified test or review steps; note if there are no automated tests]
- Workflow: [branch and review approach that applies to this project]
- Use documentation for the versions actually installed.

## Access and changes
- Do not include secrets or private records in instructions or reports.
- [Project-specific approval boundaries for dependencies, scope, external costs and destructive actions.]
- Report changed files, checks actually run, failures and limitations; do not invent results.
- Update the plan or decision records when relevant.
```

**Check your draft:** Are the named files real, the commands verified, and the instructions appropriate for this project? Are critical access limits enforced by actual permissions? For protected behavior, define appropriate allowed and denied checks in your plan; not every static page has accounts or unauthorized-access tests.

**Next:** [Set up AGENTS.md and troubleshoot context](../guides/agent-context.md) · [Agent workflow](../guides/05-workflow.md) · [Template guide](README.md).
