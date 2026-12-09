# Side path: Your first few minutes in a terminal

A terminal is a place to give your computer text instructions. Think of it as asking a helper to work in a particular room: the **current folder** matters because a command like “open this file” needs to know where to look. You do not need to memorize a long list of commands to begin.

Use a practice folder you recognize. Don't paste passwords, keys, private records or unfamiliar commands into a terminal or a chat. Commands can make changes; before running one, understand what it will do and where.

## Get a practice copy

If you don't have this repository on your computer, open its GitHub page, choose **Code → Download ZIP**, and extract the ZIP in a location you can find. Open the extracted folder in your editor. If you already have a clone, use that instead. A ZIP is a snapshot rather than a Git history; you can still run the practice files without setting up Git.

## Open the terminal in your project

In VS Code, open the project **folder**, then choose **Terminal → New Terminal**. The terminal usually opens in that folder; check rather than assume. Other editors have similar options. Alternatively, open PowerShell on Windows or Terminal on macOS and navigate to the folder.

The prompt may look like `PS C:\\Projects\\park-guide>` in PowerShell or `your-computer park-guide %` on macOS. Those characters are the terminal's invitation to type. **Don't type the prompt itself.** Your path will be different.

## Find your place

| Task | Windows PowerShell | macOS Terminal (zsh) |
|---|---|---|
| Show the current folder | `Get-Location` | `pwd` |
| List items in it | `Get-ChildItem` | `ls` |
| Move into a named folder | `cd "park-guide"` | `cd "park-guide"` |
| Return to the parent folder | `cd ..` | `cd ..` |

These are examples, not paths you must have. To move to your actual project, type `cd ` followed by the path to **your** folder in quotes if it has spaces. You can often drag the folder from your file manager into the terminal after typing `cd `. Run the folder and list commands again to check where you landed. Don't copy someone else's path or assume a repository is in a particular location.

## Run a command and read what happened

If a lesson needs Node.js, `node --version` asks the installed program for its version. The AI API example needs a currently supported long-term support (LTS) version of Node.js. If the command reports that Node isn't recognized or found, check installation using the [official Node.js download page](https://nodejs.org/en/download) and its instructions for your system, then open a fresh terminal. Similarly, `git --version` checks for Git if a lesson needs it; consult [Git's official downloads](https://git-scm.com/downloads) if missing. Don't install software just because an unknown message says to.

A command normally finishes when the prompt returns. A server may keep running and show a local address instead; press **Ctrl+C** in that terminal to stop it. A question or sign-in prompt may be waiting for input. Read it before responding. If you see an error, keep the exact message and the command you ran, remove private information, and use [when you get stuck](when-stuck.md). A warning isn't necessarily a failure; check whether the command completed and what it reported.

**Try it:** Open a terminal in your practice folder, show its location and list its files. Can you identify your project file without changing anything? If not, stop and check the folder before continuing.

**Ask an agent:**

> I'm following [lesson and step] on [operating system]. I expected [result] but saw [sanitized error]. Explain the error in beginner-friendly language and give me one safe check at a time. Tell me what each check will show. Don't delete files, install software or access accounts without discussing it first.

**Return to:** [AI API example](ai-api-example.md) · [Editors and IDEs](editors-and-ides.md) · [First project](first-project.md).
