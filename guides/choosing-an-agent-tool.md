# Side path: Choose and start an AI coding tool

You don't need to install every tool in this guide. Choose one place to start, practice a small change, and learn how to inspect what happened. Later you can try another tool if you want a second perspective or a workflow better suited to your project.

A **model** generates responses. A **coding agent** combines a model with an interface and tools that may read files, suggest edits or run commands. An **editor** is where you work with files; an **extension** adds features to one. A **CLI** (command-line interface) runs in a terminal, where you type commands. The same agent may be offered in several places. Their access, settings and pricing can differ.

## Choose a starting point

**Not sure? Pick the starting experience that feels comfortable:** a browser app builder can get you to a preview with little setup; an editor lets you work with files on your own computer. If you would rather explore without choosing an agent or creating an account, try the [starter page](first-project.md#prefer-to-begin-without-an-agent). You can change paths later.

| Your situation | A reasonable place to begin | Consider |
|---|---|---|
| You prefer a visual editor with files and changes visible | Cursor, Google Antigravity, or VS Code with a supported coding extension such as GitHub Copilot or Claude Code | You'll choose a project folder and should learn where the change review and terminal are. |
| You prefer a dedicated app or browser experience | Explore Codex, Claude Code or GitHub Copilot's available app or web options | Check whether work happens locally or remotely, what repository access is requested and how to review the resulting changes. |
| You already like a terminal | Try the CLI for Codex, Claude Code, Cursor or GitHub Copilot | Learn the working directory and permission prompts; terminal use is optional for the main handbook. |
| You've never coded and want to see an app quickly | A browser app builder such as Lovable, Bolt, v0 or Replit Agent | Find its preview, version history and export or code view first. Confirm what you can inspect, download and deploy before relying on it. |

These are starting points, not rankings. Tool availability, platform support, subscriptions, free allowances, model choices, privacy terms and limits change. A product subscription and API billing are not automatically the same thing. Before signing in or enabling an integration, check the provider's current documentation, your organization's rules, what data is sent, and any usage or billing limits.

New to editors and IDEs? Start with [what an IDE is and which editor to choose](editors-and-ides.md), then return here.

## First session: common steps

1. Create a new practice folder or use a practice repository with invented data. Know its location. Don't select a parent folder containing unrelated private projects.
2. Install or open **one** tool from its official source. Sign in as directed and check the account and plan before accepting charges.
3. Open or select the practice folder or repository. A cloud agent may need repository authorization and may work on a remote copy. Check which environment and files it can access.
4. Find its permission or approval settings and its change-review view. Start with the least access that lets you learn; don't connect production credentials. Instructions such as “don't deploy” do not revoke access.
5. Ask for an explanation before an edit. For example:

> Inspect this practice project and tell me which folder or repository and files you can see. Summarize what the app does, which instructions you found, and how you would verify a small text change. Do not edit files, run commands, install packages or access external services yet.

6. Compare the answer with the real project. If the wrong folder or repository is open, correct that first. Then try the [first project](first-project.md) and review the change with the [Git and diff guide](git-and-diffs.md).

An agent may still make mistakes or misunderstand instructions. Check actual permissions and review proposed actions. If you don't understand an action that can change files or external services, pause and ask it to explain.

> **See an agent's work:** [VS Code's agents-window guide](https://code.visualstudio.com/docs/agents/run/agents-window) shows a numbered example of the session list, conversation, files and changes. Your chosen tool may arrange these differently. Use it to find the project, proposed edits and review controls before accepting a change.

![A VS Code Copilot session and suggested edits for a fictional park guide. The comparison shows an added paragraph, with Keep and Undo controls in the chat panel.](../assets/agent-review-park-guide.png)

**Follow this Copilot example:**

1. The original file appears on the left side of the comparison.
2. The working version on the right includes the added paragraph.
3. The chat panel contains the request and the agent's response.
4. The session offers **Keep** and **Undo** controls near the bottom of the chat panel.

Read the actual change and check the result before deciding; other tools and modes may apply changes or present review controls differently.

## Pick a tool and follow its current setup

The steps below are a map; use each provider's live instructions for installation and sign-in. Don't follow an installation command from a random search result or paste a credential into a chat. Buttons and menus can move.

### OpenAI Codex

Codex has app, editor, cloud and terminal experiences. Start with the [Codex learning collection](https://developers.openai.com/learn/codex) for the current app and editor introductions. Open the app or supported editor extension, sign in, select your practice project and use the common first-session prompt above. Check whether you're working on your machine or in a remote environment before granting access.

For the terminal route, follow the provider's current Codex CLI installation instructions linked from the learning collection, open a terminal **in the practice project**, and start `codex`. The separate OpenAI API CLI is a different tool; don't assume its `openai` command starts the coding agent. Confirm current Windows support and any setup prerequisites in the official documentation.

### Claude Code

[Claude Code's overview](https://code.claude.com/docs/en/overview) explains the terminal, editor, desktop and web options, and the [quickstart](https://code.claude.com/docs/en/quickstart) walks through a first task. For a visual start, follow the desktop or editor setup in the overview, select the practice project and use the common prompt above.

For the CLI, follow the installation instructions for your operating system, open a terminal in the practice folder and start `claude`; sign in as prompted. Windows instructions differ between PowerShell and Command Prompt. Check the provider's current requirements and your selected authentication and billing method.

### Cursor

Cursor is an editor with coding-agent features. Download it from [Cursor's official site](https://cursor.com/download), open your practice folder, sign in if prompted and use the agent interface to send the common prompt. Locate the proposed changes view before accepting an edit.

Cursor also offers a terminal agent. Use the CLI instructions and supported-platform information available from Cursor's official site; setup can change, so check the current documentation rather than assuming an editor install also installs the CLI. Confirm the working directory and permissions before asking it to edit.

### Google Antigravity

Google Antigravity is an agent-oriented development platform with editor and other interfaces. Use Google's [getting-started guide](https://antigravity.google/docs/getting-started/) to select an available interface, install it from the official source and open your practice project. Start with one agent and the common inspection prompt above. Check the current permissions and review view before allowing file changes or commands.

If you prefer a guided lesson, Google also provides a [getting-started codelab](https://codelabs.developers.google.com/getting-started-agy-ide). Availability, account eligibility, limits and pricing can vary; check current terms.

### Browser app builders: Lovable, Bolt and v0

You can use these through a browser to describe an app, view a preview and ask for changes. The service may run code or store project data remotely, and account requirements, free allowances and export options vary. Start from the official sites ([Lovable](https://lovable.dev/), [Bolt](https://bolt.new/), [v0](https://v0.app/)) and use the same first prompt and practice task as everyone else.

Before you rely on one, find three things: the **version history** (so you can go back), the **code view or export** (so you can see what was built and take it with you), and the **sharing settings** (so you know whether your preview is public). Check the free allowance and what happens when you run out. If you add a database or sign-in, everything in [Chapter 7](07-security.md) still applies.

### Replit Agent

Replit offers a browser-based workspace and agent. Its [documentation](https://docs.replit.com/) is a starting point for creating a practice project without first setting up a local editor. Check where the workspace runs, project visibility, usage charges, export options and preview access before sharing anything. Use the same small task and review process as for the other tools.

### GitHub Copilot

For a browser-first route, GitHub's [Copilot on GitHub quickstart](https://docs.github.com/en/copilot/get-started/quickstart-for-using-github-copilot-on-github-com) covers asking questions and reviewing a proposed change in a repository you can access. For an editor route, follow [GitHub's agent-mode instructions](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-agent-mode?tool=vscode); open a practice folder in a supported editor and check the selected mode.

For the terminal, use the [Copilot CLI quickstart](https://docs.github.com/en/copilot/get-started/cli-quickstart). Follow its prerequisites and sign-in, then start the CLI from your practice directory as instructed. Availability and organization policies may differ.

## A good first comparison

Try the same small, invented task with two tools only if that helps you decide. Compare whether each correctly identifies the folder and boundaries, explains its proposed changes, makes the requested edit and reports checks accurately. Model or tool differences may be useful for planning, review or design, but neither a second opinion nor a polished preview proves correctness.

**Return to:** [First practical project](first-project.md) · [Agent instructions and context](agent-context.md) · [Review a diff](git-and-diffs.md) · [When you get stuck](when-stuck.md).
