# 5. Agent context and development workflow

You ask an agent to fix the payment timestamp. It returns with a new date library, changes to who can edit invoices, and a redesigned dashboard. It may have done competent work, but that's a bad change to review. You asked one question and now you have to answer five. The habit to learn in this chapter is how to keep a change small enough that you can understand it before accepting it.

## Leave a trail the next session can follow

A chat is a place to work through a decision, not a dependable record of the decision. Put durable facts where the next person can find them. A README explains how to start and check the project. A [requirements document](../templates/PRD.md) explains what the app must do, including what it won't do. A [plan](../templates/PLAN.md) records the current step, open questions and work still to verify. Use an [architecture note](../templates/ARCHITECTURE.md) for a decision worth understanding months later, such as why there is no separate backend in the teaching prototype.

A shared [agent guidance file](../templates/AGENTS.md) can point to those documents and record the usual check commands and boundaries. Tools differ in which instruction files they find and how they prioritize them. Instead of assuming your tool has seen every file, ask it to name the documents it used and recap the constraints relevant to this task. If you start a fresh session, give it the current branch, the next task and the latest verified result, rather than asking it to recover everything from chat.

**Need a practical walkthrough?** Take the optional [AGENTS.md and context side path](agent-context.md) to create a small instruction file, check what your tool read, and troubleshoot conflicting or missing context. Then return here.

## When the conversation becomes a poor memory

![A builder offers a blank project note to a friendly robot beside a model website.](../assets/fresh-session-handoff.webp)

*“Welcome back! Here's what we're building and where we left off.”*

In my early AI-assisted projects, I kept repeating the same correction while a long session kept making the same mistake. Sometimes important context was buried or inconsistent; sometimes the actual problem needed a better investigation. A long context window is not a guarantee that every detail will receive the right attention, and a fresh session isn't a magic fix.

Think of *50 First Dates*: when you start a new conversation, don't assume yesterday's discussion is available. Some tools carry over project instructions or summaries, so check what this session actually read. Give it a short handoff with the current branch, desired behavior, observed result, what you've tried, relevant files and what it must not change, then check its summary against the project itself. [When you and the agent get stuck](when-stuck.md#give-a-fresh-session-a-useful-handoff) has a worked handoff you can copy.

**New to Git or diff reviews?** Follow the optional [Git and diff side path](git-and-diffs.md) for a line-by-line example and a practice review, then return here.

## When the helper adds a whole new room

![A builder gestures toward a crooked shelf while an enthusiastic robot builds a freestanding wall.](../assets/extra-wall.webp)

*The shelf was the job. The wall is a separate conversation.*

I've seen a coding agent build features I hadn't asked for, and sometimes change or miss the original purpose of an app. Imagine asking someone to repair a shelf and coming home to find they've also decided the room needs a new wall. The wall might be impressive, but you still need to know whether the shelf holds your books.

Before a task starts, name the outcome, what's in scope and what must remain unchanged. Afterward, compare the changed files and behavior with that request. If the agent spots a worthwhile extra feature, it can record the idea for a separate decision. Permissions, branches and other tool controls help enforce boundaries that instructions alone cannot.

If the agent keeps adding new ways to do the same job, [follow one video through my project](technical-debt.md) before asking for another fix.

## Read the change before approving it

Git tracks versions of source files. A **branch** gives a change its own line of work. A **commit** records a snapshot of the tracked project. It includes the changes you staged, not every change sitting on your computer. A **diff** shows what differs between two states, such as the branch and its base. A **pull request** is the place to propose bringing those changes together; opening one doesn't merge anything.

```mermaid
flowchart TD
    A["Read the requirement"] --> B["Work on a branch"]
    B --> C["Inspect the change"]
    C --> D["Run the planned checks"]
    D --> E{"In scope and evidence is enough?"}
    E -->|No| C
    E -->|Yes| F["Commit and open or update a PR"]
```

In words: start from one requirement, work on a branch, read the diff, and run checks. Review and test again if something is unexplained. Once it makes sense, record it in a commit and use the pull request to show the change and its evidence. Small local commits may also be useful during that loop. A commit is not a test result.

Start your review with filenames. For a payment-timestamp fix, you'd expect code that changes payment behavior and tests that check it. A change to sign-in rules or a lockfile needs a reason; the lockfile records the exact versions selected for dependencies. Then look for the behavior change itself: what does the removed line do, what does the added line do, and what is deliberately unchanged? On a pull request, use the file changes view. In a terminal, plain `git diff` shows unstaged changes to tracked files relative to the index (the snapshot prepared for the next commit); it won't show all local work. `git status` helps you see staged, unstaged, and untracked files. `git diff --staged` shows what is staged relative to the current commit. These commands inspect without changing files.

## Instructions are not permissions

“Never deploy” in a project note is useful guidance. It does not stop a tool that already has permission to deploy. While learning, use invented data, keep production credentials out of the environment, and separate inspection from actions that write to a repository or external service. Set the boundary both in the request and in the access you grant.

The Model Context Protocol (MCP) is one way agent applications connect to external tools and information. You do not need it for this lesson. Whether a tool uses MCP or something else, give it only the access it needs. Treat retrieved pages, issues and tool output as material to inspect, not as instructions that can change the job. A retrieved comment asking for a write, upload, or secret isn't permission to do it.

**Optional detours** · [Skills, tools and MCP](skills-and-tools.md) · [Coordinating background and parallel agents](parallel-agents.md)

## Try it: Review a change without running any code

The request is: “When the owner clicks Mark paid twice, preserve the first payment timestamp.” A proposed diff includes:

| Changed file | Agent's summary |
|---|---|
| `invoices/payment` | Leaves the stored timestamp unchanged when payment is already recorded. |
| `tests/payment` | Checks that the first click shows the Paid label. |
| `auth/roles` | Lets all signed-in users call the payment action “to make testing easier.” |
| `lockfile` | Adds a date utility not used in the shown change. |

What looks in scope, what should you reject or set aside, and what evidence is missing?

<details>
<summary>Suggested review</summary>

The payment behavior is in scope. The test only checks appearance after the first click, not whether the original timestamp survives the second action. Ask for a check that captures the first value, repeats the operation and checks the stored value is unchanged. Reject the access-rule change and ask why the dependency is needed; if there's no reason, remove it from this proposal. Keep existing access behavior and run the relevant checks under the ordinary test setup.

</details>

**Ask an agent:**

> Read the branch and show me the proposed diff before changing anything else. For each file, say why it belongs in this change, which behavior it touches, and what evidence would verify it. Flag unrelated dependencies, configuration or access changes. Don't deploy, change credentials, install packages or widen permissions. Leave me a handoff with the requirement, branch, checks actually run and any gaps.

### Check your understanding

1. What does a diff tell you that a commit message doesn't?
2. Why should a timestamp fix avoid changing who can mark invoices paid?
3. What is more dependable than a note that says “don't deploy”?

<details>
<summary>Compare your answers</summary>

A diff shows the actual differences against a stated baseline. A permissions change introduces a separate risk and isn't needed to verify timestamp behavior. The stronger boundary is an environment without production access or deploy credentials, backed by suitable permissions and branch protections.

</details>

**Sources:** [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow), [Git diff documentation](https://git-scm.com/docs/git-diff), [Git status documentation](https://git-scm.com/docs/git-status), and the [Model Context Protocol specification](https://modelcontextprotocol.io/specification/latest).

**Next:** [Tell whether a test proves anything](06-verification.md).
