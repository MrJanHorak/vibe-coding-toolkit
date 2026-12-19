# Your first practical project: a community dog park guide

Perhaps you have an idea for a local dog park guide where people can leave reviews. That's a perfectly good dream project. It also contains several projects: a directory, user accounts, reviews, moderation, data storage and a way to keep the information current. For a first practice run, let's build the front door and learn how to look after it.

Our first version is a **static page**: a page served as files, with no account, database, review submission or live information. It lists three invented parks and tells visitors this is a practice example. You can apply the same loop to an event page, a hobby club or an internal work idea using fictional information. A public directory of real places needs a plan for accuracy and updates; user submissions add privacy, security and moderation responsibilities.

Need a place to write and save project files? See [what an editor or IDE is](editors-and-ides.md) for a beginner-friendly setup.

## Before you begin

You need a computer, a browser, a text editor or AI coding environment, and somewhere to keep a project folder. GitHub is useful for version history and review, but you can practice the page locally without an account. Publishing is optional and requires a hosting account. Interfaces and prices change; check a provider's current instructions and limits before connecting a repository.

The example uses plain HTML and CSS so opening the page needs no build tool or database. If you use an agent that can change files, choose a **new, empty practice folder**, not a work project. Do not give it production credentials, real customer data or deployment access. Tool permissions matter more than a sentence in a prompt.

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

Open the [fictional starter HTML](../examples/park-page-starter/index.html). To use it, download or clone the repository, then use your file manager to copy `examples/park-page-starter` into a separate practice folder. Open the copy's `index.html` in a browser and in your editor. The `<h1>` marks the main heading; each `<article>` contains one park. Change the heading text, save, reload and observe the result. Keep all three parks for the recovery drill in Step 4.

This is one possible implementation, not an answer you must copy over work you've already made. Keep your own files intact and compare the differences when useful.

## 3. See what actually changed

For a local page, locate `index.html` in the folder and open it in your browser. If the agent made a separate CSS file, it should be alongside it or in the location it describes. If the page opens without styling, check whether the stylesheet path points to an existing file; ask the agent to investigate instead of adding a framework.

Read the page against the plan. Resize the browser to a narrow window. Use Tab to move through any links or buttons: is focus visible? Try reading the content aloud or with your browser's accessibility tools. If there are no interactive controls, say that instead of claiming a keyboard interaction test passed.

Look at the files. You don't need to understand every line, but you should be able to ask why a file exists. A surprise login package or remote tracking script isn't part of the task. Ask about it before accepting it.

If you're using Git, create a repository in the practice folder or create one on GitHub and follow its instructions to work on a branch. Check `git status`, then use your editor's source-control view or `git diff` and `git diff --staged` to review tracked changes. **New untracked files do not appear in ordinary `git diff`**: open them directly and check status. Commit only the files you have reviewed. A commit records a snapshot; it doesn't demonstrate that the page works. GitHub's [Hello World exercise](https://docs.github.com/en/get-started/start-your-journey/hello-world) walks through a browser-based branch and pull request if Git is new to you.

## 4. Make a change and practice recovery

Keep the notice that the listings are fictional. Put the hours warning in its own paragraph under the main heading: “This practice page does not show real park hours.”

- **If you used an agent:** ask it to add that paragraph, or separate the warning if it already appears as part of the fictional notice.
- **If you copied the starter:** the first paragraph already mentions hours. Replace it with two paragraphs: `<p>This is a practice page. These parks are invented.</p>` and `<p>This practice page does not show real park hours.</p>`.

Save and reload. Confirm you can see the two notices and the same three park names and descriptions. If something else changed, review the difference before making your backup.

Now practice going back. Keep this exercise in a **separate practice project**, with no unrelated files or real data. First save the checked version:

- **Using files on your computer:** copy the entire practice project folder and name the copy `park-guide-saved`. Keep it untouched as your backup.
- **Using an app builder:** name or save a version in its history and check that you can find it again.

Then try the drill:

1. **Break the practice version.** Remove one park and reload. Your check should find only two parks. If it does not, improve the check.
2. **Restore it.** For local files, make a *new copy* of `park-guide-saved` named `park-guide-recovered`, then open its `index.html`. In a builder, restore your named version in the practice project. Keep the saved copy or version available until you've checked the result.
3. **Check again.** Reload the recovered page and look for all three names and descriptions and both notices. Compare the result with your plan.

If you already use Git, a reviewed commit can be another recovery point. Check `git status` and review files before committing; use the [Git guide](git-and-diffs.md) to understand how to restore a specific file. Avoid commands that discard all changes unless you know exactly what they will affect.

Write down what failed, what you restored, and what passed afterward. Note anything you didn't check. This drill restores files for a static page. A saved code version doesn't restore data in an external database.

Once you've verified the recovery, try adding a fourth invented park as a separate change. Update your expected park count so your check reflects what the page should now do.

Wondering why a local file or localhost link won't open on a friend's device? Take the [localhost and deployment side path](localhost-and-deployment.md).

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

**Next:** Try the optional [park shortlist](park-shortlist.md) to remember one choice in your browser, visit [when you get stuck](when-stuck.md), or return to [planning](02-planning.md).
