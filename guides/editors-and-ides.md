# Side path: What is an IDE, and which editor should I use?

A **code editor** is a program for opening, editing and saving the text files that make up a project. An **integrated development environment (IDE)** brings several development tools together, often including a code editor, a way to run or debug a program, and project navigation. The distinction isn't always sharp: editors can gain many IDE-like features through extensions.

Think of a workshop: the project folder contains your materials, the editor is your workbench, the terminal lets you give the computer text commands, and the browser lets you try a website. An AI agent can help at the workbench, but it doesn't replace the need to know which project you're working on or whether the result works.

## What will I see?

- **File explorer:** folders and files in the open project. Opening a folder is different from opening one file.
- **Editor:** the area where you read or change a file. Save a change before expecting another tool to see it.
- **Terminal:** a text-based way to run commands. It normally has a current working directory; check that it is your practice project before running anything.
- **Source control:** a view of Git changes, commits and often a visual diff. It doesn't automatically make the project public or commit every edit.
- **Extensions or plugins:** optional add-ons for languages, formatting or agents. Install only what you need from trusted sources.
- **Agent or chat panel:** available in some tools or extensions. Depending on the mode and permissions, it may read files, propose edits or run commands.

A browser, a code editor, Git, an agent and a hosting service do different jobs. Some products combine several in one interface, which is convenient but can make the boundaries less obvious.

> **See the editor:** The [VS Code beginner tutorial](https://code.visualstudio.com/docs/editing/getting-started/editor-tutorial) shows the Explorer, editing area and integrated terminal. The screenshots are examples; your editor's layout and version may differ.

![VS Code showing a fictional park guide HTML file in its editing area, with the search panel open on the left.](../assets/vscode-editor-park-guide.png)

**A look around this editor:**

1. The open file tabs are above the editing area.
2. The large editing area shows the HTML for the selected file.
3. The left sidebar currently shows Search; it can also show other views, such as your project's files or source control.

Your editor and its extensions may look different.

## Which should I choose?

For a first local web project on Windows or macOS, **Visual Studio Code (VS Code)** is a reasonable general-purpose starting point: it has a file explorer, integrated terminal, source-control view and optional extensions. It is a code editor with development features; it is not the same product as the full Visual Studio IDE. Start with the [official VS Code tutorial](https://code.visualstudio.com/docs/editing/getting-started/editor-tutorial).

If you already use **Cursor** or **Google Antigravity**, either can be a sensible place to learn. If your workplace or course specifies a supported tool, use that environment and follow its data and account rules. A browser-based workspace can be useful when local installation isn't practical; check its privacy, export and cost settings. A specialized IDE may make sense for a particular language or mobile platform later.

You don't need to install multiple editors or every agent to follow this handbook. Pick a tool you can open, use to inspect and save files, and understand well enough to review changes. See [choose an AI coding tool](choosing-an-agent-tool.md) for specific agent options.

Need to find your project folder or understand a command? See [terminal basics](terminal-basics.md).

## Try it: find your workshop

1. Create a new, empty practice folder somewhere you can find again, such as a folder under Documents. Don't use a work repository or a folder containing unrelated private files.
2. Open that **folder** in your editor. Find its name in the file explorer. If prompted about trusting a workspace, read the explanation and trust only a folder whose contents you understand.
3. Create and save `hello.txt` containing “This is my practice project.” Close and reopen the file to check it saved where you expected.
4. Locate the integrated terminal and source-control view; you don't need to run anything yet. Git features require Git and an initialized repository.
5. Find the agent panel if you've installed or enabled one. Before allowing access, check which project it can see and what actions its current mode permits.

If you cannot see a feature, consult your tool's current help; menus move. For the [first project](first-project.md), you'll eventually create a page and open it in a browser. An editor showing a file doesn't by itself mean the app is running or available to anyone else.

## Check yourself

Your agent says it changed a file, but your browser still shows the old page. What two locations should you check?

<details>
<summary>Suggested reasoning</summary>

Check which project folder and file the agent edited and saved; then check which local address or file your browser is displaying. They could point to different copies, and a running server or browser may need refreshing. Check the actual evidence before assuming the change failed.

</details>

**Return to:** [Choose an AI coding tool](choosing-an-agent-tool.md) · [First project](first-project.md) · [Localhost and deployment](localhost-and-deployment.md).
