# Your first practical project: a community dog park guide

Perhaps you have an idea for a local dog park guide where people can leave reviews. That's a perfectly good dream project. It also contains several projects: a directory, user accounts, reviews, moderation, data storage and a way to keep the information current. For a first practice run, let's build the front door and learn how to look after it.

Our first version is a **static page**: a page served as files, with no account, database, review submission or live information. It lists three invented parks and tells visitors this is a practice example. You can apply the same loop to an event page, a hobby club or an internal work idea using fictional information. A public directory of real places needs a plan for accuracy and updates; user submissions add privacy, security and moderation responsibilities.

Need a place to write and save project files? See [what an editor or IDE is](editors-and-ides.md) for a beginner-friendly setup.

## Before you begin

You need a computer, a browser, a text editor or AI coding environment, and somewhere to keep a project folder. GitHub is useful for version history and review, but you can practice the page locally without an account. Publishing is optional and requires a hosting account. Interfaces and prices change; check a provider's current instructions and limits before connecting a repository.

The example uses plain HTML and CSS so opening the page needs no build tool or database. If you use an agent that can change files, choose a **new, empty practice folder**, not a work project. Do not give it production credentials, real customer data or deployment access. Tool permissions matter more than a sentence in a prompt.

**Following along without an agent?** [Get the starter files](#prefer-to-begin-without-an-agent) first. Put your plan in the copied folder, then skip the agent prompt in step 2.

## 1. Describe a small outcome

Write this in a note called `PLAN.md` in your practice folder, or adapt it to your project:

> A visitor can read a list of three fictional dog parks and find each park's name and short description on a phone or desktop. The page labels all details as fictional. This version does not collect reviews, use accounts, call outside services or save visitor data.
>
> Checks: all three names and descriptions appear; the page fits a narrow screen without horizontal scrolling; text can be read; links, if any, work. A keyboard user can see focus on each interactive control.
>
> Unknown: what information would real visitors need before trusting a listing?

This plan is short because the job is short. A bigger project may need a PRD, data model and release plan. Start with the [template guide](../templates/README.md) when a decision deserves a separate home.

Not sure which agent or editor to use? Take the optional [tool selection side path](choosing-an-agent-tool.md), then return here.

## 2. Ask for the first version

If you use an agent, give it the plan and the path to your empty practice folder. Ask it to explain the proposed files first. For example:

> Create a small static practice page in this folder using HTML and CSS. Follow PLAN.md. Use three invented dog parks and clearly label the content as fictional. No accounts, forms, analytics, external scripts or dependencies. Keep it readable on a phone and use semantic HTML. Do not publish, connect a service or change files outside this folder. Tell me the changed files and how to open and check the page.

A browser-only builder may have different controls or may not provide a traditional folder. Find its preview and export or source-view options first. If you cannot inspect or export a copy, note that limitation and use its version history to review the change. Never assume a preview is private; consult the provider's sharing settings.

If branches and diffs are new to you, the [Git and diff side path](git-and-diffs.md) walks through an example before you review your own change.

Need help making a page fit a phone? Explore [CSS and mobile-first design](css-and-responsive-design.md), then return to your checks.

To inspect your page and experiment with its appearance, try the optional [browser developer tools guide](browser-developer-tools.md).

### Prefer to begin without an agent?

The [starter HTML](../examples/park-page-starter/index.html) link shows you the code on GitHub. To see the actual page on your computer, follow these steps.

1. On the [toolkit home page](https://github.com/MrJanHorak/vibe-coding-toolkit), choose **Code** and then **Download ZIP**. Already have the repository? Skip to step 3.
2. In Downloads, right-click the ZIP and choose **Extract All** on Windows or double-click it on a Mac. Open the extracted folder.
3. Open `examples`. Copy the entire `park-page-starter` folder to Documents and name the copy `park-guide-practice`. Keep the original for comparison.
4. In your editor, choose **Open Folder** and select `park-guide-practice`. In your file manager, open that same folder's `index.html` with your browser.

You should see Maple Meadow, River Walk and Oak Grove. In the editor, change the text between `<h1>` and `</h1>`, save, then reload the browser. If the heading stays the same, check whether you opened two different copies. I've just given you two files with exactly the same name, after all.

Each `<article>` holds one park. Keep all three for the recovery exercise.

This is one possible implementation, not an answer you must copy over work you've already made. Keep your own files intact and compare the differences when useful.

## 3. See what actually changed

For a local page, locate `index.html` in the folder and open it in your browser. If the agent made a separate CSS file, it should be alongside it or in the location it describes. If the page opens without styling, check whether the stylesheet path points to an existing file; ask the agent to investigate instead of adding a framework.

Read the page against the plan. Resize the browser to a narrow window. Use Tab to move through any links or buttons: is focus visible? Try reading the content aloud or with your browser's accessibility tools. If there are no interactive controls, say that instead of claiming a keyboard interaction test passed.

Look at the files. You don't need to understand every line, but you should be able to ask why a file exists. A surprise login package or remote tracking script isn't part of the task. Ask about it before accepting it.

### Read one park, line by line

You're allowed to look under the hood. Here's one listing from the starter page, spread over four lines so it's easier to read. If an agent built yours, the tags may differ, but look for the same pattern.

```html
<article>
  <h2>Maple Meadow</h2>
  <p>A fenced play area and drinking water.</p>
</article>
```

| What you see | What it tells the browser |
|---|---|
| `<article>` | A self-contained item starts here. |
| `<h2>` … `</h2>` | This text is a heading, one level below the page title in `<h1>`. |
| `<p>` … `</p>` | This text is a paragraph. |
| `</article>` | The item ends here. The slash means “close.” |

Most tags come in pairs like this, one to open and one to close, with the content in between. The indentation is there for people; the browser doesn't need it. Near the top of the file, the line that starts with `article {` is **CSS**. It draws the border around every park, which is why one line can change all three cards.

**Predict first.** What would happen if you deleted `</h2>` after Maple Meadow? Write down your guess, try it, save and reload. Then undo the edit, save and reload again.

<details>
<summary>What you should see</summary>

The description becomes large and bold like the heading. Without the closing tag, the browser treats the paragraph as part of the heading. It doesn't show an error; it does its best and carries on. That's one reason to look at the page as well as the code.

</details>

Curious about the code that makes a page *do* something? [Read a little JavaScript and JSON](reading-code.md) after you finish this project.

If you're using Git, create a repository in the practice folder or create one on GitHub and follow its instructions to work on a branch. Check `git status`, then use your editor's source-control view or `git diff` and `git diff --staged` to review tracked changes. **New untracked files do not appear in ordinary `git diff`**: open them directly and check status. Commit only the files you have reviewed. A commit records a snapshot; it doesn't demonstrate that the page works. GitHub's [Hello World exercise](https://docs.github.com/en/get-started/start-your-journey/hello-world) walks through a browser-based branch and pull request if Git is new to you.

## 4. Make a change and practice recovery

Keep the notice that the listings are fictional. Add a separate paragraph below the heading yourself or ask your agent to add it. If the page already mentions hours, move that information into the new paragraph to avoid repeating it. Use the wording “This practice page does not show real park hours.” Reload and check that both notices and all three park names and descriptions are still visible. If something else changed, review the difference before saving.

Now practice going back. Keep this exercise in a **separate practice project**, with no unrelated files or real data. First save the checked version:

- **Using files on your computer:** copy the entire practice project folder and name the copy `park-guide-saved`. Keep it untouched as your backup.
- **Using an app builder:** name or save a version in its history and check that you can find it again.

Then try the drill:

1. **Break the practice version.** Remove one park and reload. Your check should find only two parks. If it does not, improve the check.
2. **Restore it.** For local files, make a *new copy* of `park-guide-saved` named `park-guide-recovered`, then open its `index.html`. In a builder, restore your named version in the practice project. Keep the saved copy or version available until you've checked the result.
3. **Check again.** Reload the recovered page and look for all three names and descriptions and both notices. Compare the result with your plan.

If you already use Git, a reviewed commit can be another recovery point. Check `git status` and review files before committing; use the [Git guide](git-and-diffs.md) to review exactly what changed and to [get back to a version that worked](git-and-diffs.md#getting-back-to-a-version-that-worked). Avoid commands that discard all changes unless you know exactly what they will affect.

Write down what failed, what you restored, and what passed afterward. Note anything you didn't check. This drill restores files for a static page. A saved code version doesn't restore data in an external database.

Wondering why a local file or localhost link won't open on a friend's device? Take the [localhost and deployment side path](localhost-and-deployment.md).

**Optional challenge after recovery.** In the recovered version, copy one whole `<article>` through its closing `</article>` and give it a new name and description. If your builder uses cards, duplicate one card. Can you show four different parks without changing your backup? Keep track of which version you intend to share.

## 5. Decide whether to share it

You can stop locally. If you choose to publish, compare static hosting options in the [deployment guide](deployment-options.md). Confirm the account, repository, branch and visibility before connecting anything; review the provider's build and publishing settings and potential costs. Never publish secrets or real private data. Open the published URL in a separate browser session and repeat your checks; a local result doesn't establish that the deployed version is current.

A public URL makes the example reachable, not verified or ready to collect data. Before adding reviews, ask who may submit them, what is stored, who can remove harmful content, and how the service will be funded and maintained. Work through [data](04-data.md), [security](07-security.md), and [release](08-release.md) before introducing those features.

## Check yourself

1. What does the local page demonstrate? What would you still need to check after publishing?
2. Where is your recovery point, and what does it contain?
3. Why would user-submitted reviews require more planning than a static list?

<details>
<summary>Suggested answers</summary>

1. It demonstrates what you actually checked in your local browser. It doesn't establish that a deployed copy uses the same files or works on other devices.
2. Name your commit, builder version or copy, and verify you can find it. It holds that saved code or files, not necessarily external data.
3. Reviews add storage, access, potentially personal data, moderation, abuse and ongoing maintenance. A polished form doesn't answer those questions.

</details>

**Next:** [Read a little code](reading-code.md), then try the [park repair shop](debugging-playground.md) and the [park shortlist](park-shortlist.md). You can also visit [when you get stuck](when-stuck.md) or return to [planning](02-planning.md).
