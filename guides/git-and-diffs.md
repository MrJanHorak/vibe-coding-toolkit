# Side path: Git, branches and reviewing a diff

You ask an agent to change one sentence on your dog park page. It says “Done,” but how do you tell what actually changed? A **diff** is a comparison between two versions of files. It shows what was removed and added, along with some surrounding context. Think of it as comparing a marked-up recipe with the original: “changed the recipe” tells you less than seeing that someone replaced sugar with salt.

You do not need to understand an entire codebase to begin reviewing changes. Start with the requested outcome, the names of changed files and the behavior you can check. If you can't explain why a change is present, ask before accepting it.

## The words you'll encounter

| Term | Meaning |
|---|---|
| Repository (repo) | A project and its recorded version history. A local repository is on your computer; a remote is hosted elsewhere, for example on GitHub. |
| Git | Software that tracks snapshots of files. GitHub is one service that hosts Git repositories and adds tools for collaboration. |
| Commit | A snapshot of the changes you staged, with a message. It is not proof that the changes work. |
| Branch | A movable line of work that can diverge from another version. You can make a change without immediately changing the main branch. |
| Diff | The differences between two specified states. A local diff, a staged diff and a pull request diff can show different changes. |
| Pull request (PR) | A proposal to merge changes from one branch into another, with a place to review and discuss them. |
| Merge | Bringing changes from one branch into another; a PR isn't merged just because it was opened. |

## Read a small diff

The request was: “Make the fictional dog park notice more visible.” Here is an invented excerpt:

```diff
--- a/index.html
+++ b/index.html
@@ -8,3 +8,3 @@
 <main>
-  <p>These are fictional parks.</p>
+  <p><strong>Practice page:</strong> These parks are fictional.</p>
 </main>
```

| Side of the comparison | Notice in that version |
|---|---|
| Before (removed line) | `These are fictional parks.` |
| After (added line) | `Practice page: These parks are fictional.` |

The table shows the reader-facing wording; the diff above also shows the HTML tags used to emphasize part of it.

The `---` and `+++` headers identify the old and new sides of the comparison. The `@@` line identifies the location of the excerpt, sometimes called a *hunk*; the numbers refer to lines in the old and new versions. Lines beginning with `-` were removed; lines beginning with `+` were added; unchanged lines are context. These prefixes are display markers, not necessarily characters in the file. A visual editor may use colors or side-by-side panels instead. Don't depend on color alone.

This diff supports the agent's claim that the notice text changed. It doesn't establish that the text fits on a phone, that all three parks remain, or that the published site has the change. Open the page and check those separately.

> **Pause and think:** The notice changed in the diff above. What could you see in the browser to check the change, and what would remain unproven?

> **See a real diff:** [VS Code's source-control overview](https://code.visualstudio.com/docs/sourcecontrol/overview) includes a screenshot of staged files beside a comparison. Find the file list, the before side and the after side, then compare them with the example above. Colors and layouts vary; read the actual additions and removals.

![A VS Code comparison of two versions of the fictional park guide. The earlier wording is shown on the left and the changed wording on the right.](../assets/git-diff-park-guide.png)

**Read the comparison:**

1. The left side shows the earlier sentence.
2. The right side shows the working version.

The highlighted lines replace “Find a place to play” with “Find a dog-friendly place to play.” Extra blank lines also appear as additions, so inspect those too. Your editor may display changes differently.

## Review a change in five passes

1. **Remember the request.** What outcome is wanted, and what must remain unchanged?
2. **Look at the file list.** Do the files fit the request? A new dependency, permissions change or deleted file deserves an explanation. In GitHub, use the PR's **Files changed** view; in an editor, open its source-control view.
3. **Read each change in context.** What was removed or added? Ask the agent to explain unfamiliar parts, but compare its explanation with the actual diff.
4. **Consider missing work.** Does the change include the right behavior and checks? A diff can't show that an unmentioned feature works or a test covers the right case.
5. **Try the agreed checks.** Record actual results and anything you couldn't check. Review the final diff again after fixes.

You can ask: “Explain each changed file against my request. Point out unrelated changes, possible missing cases and what the tests actually assert. Don't edit anything yet.” The agent's explanation is a starting point for your review, not independent proof.

## A practical local workflow

Use an **existing practice repository** with a known-good commit. If you don't yet have one, the [first project](first-project.md) offers a starting point and [GitHub's Hello World](https://docs.github.com/en/get-started/start-your-journey/hello-world) demonstrates branches and PRs in a browser. Open your terminal in the project folder. Before changing branches, check for existing uncommitted work; don't discard or overwrite it.

1. Run `git status`. It reports the current branch and identifies staged, unstaged and untracked files. A “not a git repository” message means you're not inside an initialized repository; don't initialize an existing project blindly.
2. With a clean practice working tree, create a branch: `git switch -c improve-notice`. If that name already exists, choose another or inspect it first. Switching with existing changes can carry them along or be blocked.
3. Make the small edit and save the file. Run `git status` again, then `git diff` to see **unstaged changes to tracked files relative to the staging area**.
4. New **untracked** files do not appear in ordinary `git diff`. Open them and review their full contents. Git status identifies them.
5. After reviewing, stage only the intended file, for example `git add index.html`. Run `git diff --staged` to inspect the staged snapshot against the current commit. Check `git status` again: a file may have both staged and unstaged changes.
6. Run your agreed checks. If the staged changes are correct, `git commit -m "Clarify fictional park notice"` records the staged snapshot. It doesn't include unstaged edits or untracked files.
7. To collaborate on GitHub, push the branch and open a PR against the intended base branch using your GitHub interface or its instructions. Review **Files changed**, the base and head branches, checks and any feedback before merging. Pushing and opening a PR share your changes; neither automatically means the PR is merged.

The exact Git setup and sign-in depend on your system and remote. If a command produces an unfamiliar error, stop, read it and use [when you get stuck](when-stuck.md); don't paste credentials into chat. Read-only inspection commands do not publish work.

A PR diff compares branches, and its content can change if new commits are pushed or the base changes. Before approving or merging, make sure you're reviewing the intended current changes. A green check shows that a particular check passed; inspect what it actually tested.

## Getting back to a version that worked

A saved version only helps if you know how to get back to it. Practice this once while nothing important is broken.

Start by looking. These two commands don't change any files:

```text
git status
git log --oneline
```

`git status` tells you whether you have work that isn't committed yet. `git log --oneline` lists your commits, newest first, each with a short ID. If the list fills the screen, press **q** to leave it. Yours will have different IDs:

```text
c4d5e6f Remove a park
a1b2c3d Clarify fictional park notice
```

Then pick the row that matches what happened:

| What happened | Command | What it does |
|---|---|---|
| You staged a file by mistake | `git restore --staged index.html` | Unstages the file. Your edit stays in the file. |
| A commit broke something | `git revert --no-edit c4d5e6f` | Adds a new commit that undoes that one. The history stays, so you can change your mind. |
| You want one file as it was in an older commit | `git restore --source=a1b2c3d index.html` | Replaces your current copy with the older one. Review it with `git diff`, then commit it. |
| You haven't staged or committed an edit and want to throw it away | `git restore index.html` | Puts back the last saved version. **Git can't bring the discarded edit back.** |

If you're not sure which row you're in, commit your work or copy the whole folder first. Then a wrong guess costs you very little.

- **If a revert stops with a conflict**, later work touched the same lines. `git revert --abort` puts things back as they were before you started. Then ask for help with that one file.
- **Be careful with `git reset --hard` and `git clean`.** Both can permanently delete work you haven't committed. If an agent suggests either one, ask it exactly what would be lost and whether `git revert` would do the job.
- **Prefer buttons?** A merged pull request on GitHub usually has a **Revert** button that opens a new pull request undoing it.

Git brings back files. It doesn't bring back records in a database, and a published site doesn't change until you deploy again. [Chapter 8](08-release.md#plan-two-ways-back) covers both.

**Try it.** In a practice repository with your park page committed, delete River Walk and commit that change. Use `git log --oneline` to find the commit and revert it, then reload the page. Are all three parks back? Before you check, predict how many commits the log will show.

<details>
<summary>Check your prediction</summary>

All three parks return, and the log is two commits longer than when you started: one that removed River Walk and one that undid it. Reverting didn't erase the mistake. It recorded the repair.

</details>

## Try it: would you accept this change?

The request is “Improve the fictional notice.” The PR shows:

| File | Change |
|---|---|
| `index.html` | Adds a clearer notice; leaves the three listings. |
| `style.css` | Adjusts the notice spacing. |
| `auth.js` | Adds a login dependency and allows every signed-in user to edit listings. |
| `tests/notice` | Checks that a notice appears, but not its wording. |

What seems relevant? What needs an explanation or should be set aside? What could you check yourself?

<details>
<summary>Suggested review</summary>

The notice text and styling fit the request. The login and permission changes are unrelated to a static page and introduce a separate risk; ask for them to be removed or separately justified. The test only establishes that some notice appears. Check the actual wording, all three listings, a narrow viewport and any keyboard interactions. Confirm what the test actually runs before reporting it passed.

</details>

**Further reading:** [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow), [reviewing changes in pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests), [Git diff documentation](https://git-scm.com/docs/git-diff), and [Git's guide to reset, restore and revert](https://git-scm.com/docs/git#_reset_restore_and_revert).

**Return to:** [Agent workflow](05-workflow.md) · [First project](first-project.md) · [When you get stuck](when-stuck.md).
