# Checklists

Pick the checklist that matches what's at stake:

1. **[Learning or prototyping](#1-learning-or-prototyping):** fake data, just you, nothing important depends on it. Start here.
2. **[Before real users or real data](#2-before-real-users-or-real-data):** other people will rely on it, or it holds personal information or money.
3. **[An AI feature in your app](ai-feature.md):** your app calls a model, searches documents for it, or lets an agent act.
4. **[Full lifecycle reference](#3-full-lifecycle-reference):** the condensed version, for when you know the vocabulary.

Each item is a question you should be able to answer "yes" to, with a link to the page that explains it. If an item doesn't apply, write down why and move on. Ticking a box means you went and looked, not that the app is guaranteed safe.

---

## 1. Learning or prototyping

### Before you start
- [ ] Can I say in one sentence who this is for and what it helps them do? → [Planning](../guides/02-planning.md)
- [ ] Have I written down two or three things this version will **not** do? → [Planning](../guides/02-planning.md)
- [ ] Am I using only made-up data (no real names, emails, client records or passwords)? → [Foundations](../guides/01-foundations.md#decide-how-much-proof-you-need)
- [ ] Is the agent working in a practice folder, without access to my other projects or any production passwords? → [Choose a tool](../guides/choosing-an-agent-tool.md#first-session-common-steps)
- [ ] Did I ask the agent to explain its plan before it started building? → [Planning](../guides/02-planning.md#give-the-agent-a-job-you-can-review)

### Every time I ask for a change
- [ ] Am I asking for **one** change, not five? → [Workflow](../guides/05-workflow.md#when-the-helper-adds-a-whole-new-room)
- [ ] Did I save a version I can go back to (a Git commit or a named version in my builder) before the change? → [First project](../guides/first-project.md#4-make-a-change-and-practice-recovery), [Getting back with Git](../guides/git-and-diffs.md#getting-back-to-a-version-that-worked)
- [ ] After the change, did I try it myself instead of trusting "Done!"? → [Is the whole job done?](../guides/06-verification.md#is-the-whole-job-done)
- [ ] Do I know which files changed, and does each one make sense for what I asked? → [Git and diffs](../guides/git-and-diffs.md#review-a-change-in-five-passes)
- [ ] Did it add packages, services or permission changes I didn't ask for? If so, do I know why? → [Workflow](../guides/05-workflow.md#instructions-are-not-permissions)
- [ ] Have I rechecked the important things that this change might have affected, and noted anything I have not checked?

### Try to break it
- [ ] If I reload the page, is my data still there (if it's supposed to be)? → [What does "saved" prove?](../guides/01-foundations.md#try-it-what-does-saved-prove)
- [ ] If I enter nonsense (a negative number, an empty field, a very long value), does it respond sensibly? → [Write the checks first](../guides/02-planning.md#write-the-checks-before-the-code)
- [ ] Does the page fit a narrow phone-sized window without sideways scrolling? → [CSS and mobile-first design](../guides/css-and-responsive-design.md)
- [ ] Can I reach and use every button and link with only the keyboard, and see where I am? → [Release](../guides/08-release.md#make-the-important-states-understandable)

### Housekeeping
- [ ] Are my code, screenshots and chats free of passwords and API keys, and have I cancelled and replaced any that slipped in? → [If you expose a credential](../guides/07-security.md#if-you-expose-a-credential)
- [ ] Are my decisions written in a file (a plan, README or AGENTS.md), not just in the chat? → [Agent context](../guides/agent-context.md)

---

## 2. Before real users or real data

Do everything in Checklist 1 first. Then:

### Plan
- [ ] Have I written down what data the app stores, who owns it, and who may see or change it? → [Data](../guides/04-data.md), [Security](../guides/07-security.md#decide-what-needs-protecting)
- [ ] For each rule like "only the owner can edit," do I know **where** it's enforced: on the server or in the database's access rules, not just by hiding a button? → [Common security failures](../guides/common-app-security.md#1-i-hid-the-edit-button), [Authorization options](../guides/authorization-options.md)
- [ ] Am I collecting only the data I actually need? → [Security](../guides/07-security.md#dont-collect-what-you-dont-need)
- [ ] Do I know what hosting and services will cost, and whether a budget limit actually stops spending or only sends an email? → [Common security failures](../guides/common-app-security.md#8-the-email-or-ai-feature-is-free)
- [ ] Could I export my data and move to another service if I had to? → [Choosing tools](../guides/03-stack.md#make-the-exit-path-part-of-the-choice)

### Keep test and real apart
- [ ] Is there a test copy that uses fake data and **cannot** touch the real database? → [Know which copy you're looking at](../guides/01-foundations.md#know-which-copy-youre-looking-at)
- [ ] Does the agent's environment lack production passwords and deploy access, rather than just being told "don't deploy"? → [Instructions are not permissions](../guides/05-workflow.md#instructions-are-not-permissions)
- [ ] Is my work on a branch and reviewed before it's merged? → [Git and diffs](../guides/git-and-diffs.md)

### Prove it works
- [ ] Using **two** ordinary test accounts, have I confirmed that neither can see or change the other's data, and that each can still use their own? → [Security](../guides/07-security.md#decide-what-needs-protecting)
- [ ] Does a signed-out visitor get nothing they shouldn't? → [Security](../guides/07-security.md)
- [ ] Is every input checked on the server, not only in the form? → [Common security failures](../guides/common-app-security.md#2-the-form-wont-let-someone-enter-that)
- [ ] Do my tests check the real outcome (data saved, access denied, correct value), not just that a banner appeared? → [Match the check to the question](../guides/06-verification.md#match-the-check-to-the-question)
- [ ] When a save fails, does the user see a clear message? When the result is unknown, does the app avoid claiming either success or failure? → [Release](../guides/08-release.md#a-failed-save-is-not-an-unknown-save)
- [ ] Are loading, empty and error states clearly different from each other? → [Release](../guides/08-release.md#make-the-important-states-understandable)
- [ ] If people can upload files, have I limited who, what types and how big? → [Common security failures](../guides/common-app-security.md#7-people-can-upload-a-photo)

### Secrets and packages
- [ ] Are secret keys kept out of the code, the browser, the logs and the chat? → [Common security failures](../guides/common-app-security.md#5-its-in-an-environment-variable-so-its-secret)
- [ ] Do I know what each added package is for, and have I run a dependency and secret scan? → [Common security failures](../guides/common-app-security.md#9-the-agent-added-a-package-to-fix-it)
- [ ] Do logs avoid recording personal data and full form contents? → [Security](../guides/07-security.md#dont-collect-what-you-dont-need)

### Before release
- [ ] Have I actually **restored** a backup into a test copy, not just confirmed backups are "on"? → [Plan two ways back](../guides/08-release.md#plan-two-ways-back)
- [ ] Do I know how to roll back the code, and do I understand that rolling back code doesn't undo bad data? → [Plan two ways back](../guides/08-release.md#plan-two-ways-back)
- [ ] Have I decided what would make me stop or delay the release? → [Give release a stopping rule](../guides/08-release.md#give-release-a-stopping-rule)
- [ ] Is it written down who handles updates, support, data-deletion requests and incidents, even if the answer is "me"? → [Maintenance](../guides/maintenance.md#make-a-map-while-everything-is-working)
- [ ] If this handles sensitive records or payments, has someone qualified reviewed it? → [Security](../guides/07-security.md#keep-the-apps-reach-small)

---

## 3. Full lifecycle reference

The condensed version of everything above, for readers who know the vocabulary. Unfamiliar term? Check the [glossary](../resources/README.md).

A small local practice project may not have a staging environment or CI. Record what you checked and what remains untested, and apply stronger checks as the project and its risks grow.

### Before coding
- [ ] Define user, problem, stakes, scope and non-goals.
- [ ] Approve requirements, acceptance criteria, data model and ownership.
- [ ] Choose stack, hosting terms, budget and exit path.
- [ ] Separate dev/staging and production; use synthetic data.
- [ ] Set agent permissions, Git branch strategy and review expectations.

### Each feature
- [ ] Work on a branch; agree on one vertical slice.
- [ ] Review plan, assumptions and new dependencies.
- [ ] Implement loading, empty, error and accessibility states.
- [ ] Run unit, integration and end-to-end checks as appropriate.
- [ ] Review diff and actual results; document failures and untested areas.
- [ ] Commit and submit PR; require checks before merge.

### Data changes
- [ ] Review keys, constraints, indexes and ownership.
- [ ] Test versioned migrations with fixtures on dev.
- [ ] Verify ordinary-user policies, storage permissions and generated types (code generated from the database schema).
- [ ] Confirm backup, recovery and migration compatibility.

### Security
- [ ] No private secrets in code, browser bundles, logs or prompts.
- [ ] Test access as owner, other account and anonymous user.
- [ ] Validate server inputs, parameterize queries (keep user values separate from database commands), secure sessions and limit abuse.
- [ ] Verify dependencies; run secret, dependency and code scans.
- [ ] Run authorized runtime checks against staging; triage results.
- [ ] Confirm privacy, retention, deletion and third-party data permissions.

### Release and maintenance
- [ ] Repeatable build (the documented source, dependencies, tools and settings let you build it again), CI passing, staging smoke test.
- [ ] Mobile and keyboard testing; accessible error states.
- [ ] Hosting terms, budgets, alerts and environment credentials confirmed.
- [ ] Backup restoration rehearsed; rollback procedure documented.
- [ ] Owner assigned for updates, monitoring, support and incidents.
