# 6. Testing, debugging and Git

The agent says, “Tests passed.” Before moving on, ask what could still be wrong. If the test checks that a Paid label appears, the app can pass while quietly replacing the original payment timestamp. That's not a reason to distrust every test. It's a reason to start with the requirement and read what the test actually checks.

A test has a setup, an action and an **assertion**: the specific result it expects. Good assertions would notice if the promised behavior disappeared. Use the criteria you wrote in [Chapter 2](02-planning.md), not just what the generated code happens to do.

## Match the check to the question

| Your question | A useful check | What it doesn't establish by itself |
|---|---|---|
| Which invoices should be overdue today? | A unit test of the date rule with a fixed business date and fake invoices | Whether the page loads or gets the right records |
| Does repeating Mark paid preserve the first timestamp? | An integration test using the real write path and an isolated test database | Whether a person can find and use the action |
| Can a user mark an invoice paid and see the result after reload? | An end-to-end test through the interface and test backend | Whether every error path or access rule is correct |
| Can I reach the action by keyboard and tell what happened? | Manual keyboard and focus checks; add automated checks where useful | Full accessibility or the correctness of the saved data |

Pick the smallest check that can fail for the problem you care about. One test near the business rule can cover many dates cheaply; one broader test can show that the pieces are connected. Neither replaces trying important workflows as a person. Keep normal, boundary, and failure cases visible. Passing the normal case only tells you about the normal case.

**Continuous integration (CI)** is a service that can run checks for commits or pull requests. A green check shows that the configured command reported success in that environment. Ask what ran, whether tests were skipped, and whether the result applies to this commit. A local pass can also differ from CI because test data, runtime versions or configuration differ. Keep these differences explicit rather than changing the code until one run happens to turn green.

New to inspecting a page or viewing browser errors? Follow the optional [browser developer tools guide](browser-developer-tools.md) for a practice walkthrough.

Building an AI feature inside your app? Try the [fictional park assistant eval](../examples/park-assistant-evals.md) to practice checking supported answers, missing information and actions.

## Is the whole job done?

![A freshly mown lawn with a lawnmower left outside and an empty trash bin near the door.](../assets/unfinished-chores.webp)

*The lawn looks great. Is the job finished?*

When I ask my kids to help around the house, the main part of a chore can be finished while a small but important part is left behind: the lawn is mowed but the mower is still outside, or the trash is taken out but the empty bin has no new bag. The job looked complete until someone checked what “done” actually meant.

Software can have the same kind of unfinished edges. A sign-in form may appear, while password reset hasn't been checked. An agent may report a completed feature when the main screen works but its error state hasn't been tested. Agree on a few observable checks before the work, including what happens when something fails, then inspect the results. Not every task needs every possible check; write down what matters for this one and what remains unverified.

An agent's “done” is a report to examine, not the end of the job. If the outcome matters, go and look at the outcome.

[Try five repairs with hints](debugging-playground.md) if you'd like something you can break without worrying about your own project.

## Debug from one observation

Suppose an invoice due today shows Overdue. Resist the urge to ask the agent to “fix dates everywhere.” First, record one safe example: the sample due date, the expected status, the status you saw, the environment, and the business time zone. You can usually reason about this without live data.

Look for the smallest observation that distinguishes two explanations. Is the due date already wrong when the browser receives it, or is a correct date getting the wrong label? In your local test app, the browser's Network panel can show a response, and its Console can show errors. If you share output, remove session identifiers, tokens and personal details. Use those observations to narrow the investigation, not as permission to edit unrelated areas.

If the date is correct, test the comparison with a known business date. For a rule that says *strictly before today*, the due-today case should fail if the code checks “on or before.” When practical, see the new test fail for the expected reason before applying the fix, then see it pass. A failing test that never got past setup does not prove it caught the bug. If you have tried several changes without learning anything, stop and inspect the diff before making another. Preserve uncommitted work; don't use a destructive reset as a shortcut.

Keep the [evidence quick reference](../resources/evidence-quick-reference.md) nearby when interpreting a check.

**Your turn.** A heading change appears in your editor but the browser still shows the old one. Name two possible causes before opening the hint.

<details>
<summary>One hint</summary>

Compare the folder paths in the editor and the browser. If they match, check whether the edit was saved, then reload. Change one thing at a time so you know which one helped.

</details>

## Try it: Write a check that could fail for the right reason

Use the fake records in [Chapter 4](04-data.md). Imagine the app reports INV-19 as overdue on June 15, 2026. You don't need an app: on paper, write one reproduction, a second case that would show a bad fix, and what you would ask an agent to report after checking both.

<details>
<summary>Suggested solution</summary>

Fix the business date at June 15. INV-19 is unpaid and due June 15, so it must not be overdue. INV-17 is unpaid and due June 14, so it must still be overdue; that catches a fix that simply stops showing the label. INV-18 is paid and must not be overdue. Ask for the tested commit, commands, results, and any untested paths. If no runnable app exists yet, record these as acceptance cases, not as passing tests.

</details>

**Ask an agent:**

> Reproduce the due-today result using invented records and a fixed business date. Show expected versus actual before editing. Propose the smallest check that distinguishes a bad comparison from a bad input date. If you run checks, report the exact command, pass/fail/skip status, relevant sanitized output, and anything you couldn't check. Don't change production data, unrelated files or test expectations to make the suite green.

### Check your understanding

1. A test passes after you disable the Overdue label entirely. What was it missing?
2. Is an agent's “looks good” summary equivalent to a passed automated check?
3. If you revert the code after a bad data write, what still needs investigating?

<details>
<summary>Compare your answers</summary>

It needed a case where the label must appear as well as a case where it must not. A summary is not a recorded command or result. A code revert doesn't reverse writes; investigate which records were affected and follow a separate recovery plan.

</details>

**Sources:** [Playwright best practices](https://playwright.dev/docs/best-practices) covers user-visible behavior and test isolation, [MDN's browser developer tools guide](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Tools_and_setup/What_are_browser_developer_tools) explains Console and Network, and [GitHub's status checks documentation](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/collaborating-on-repositories-with-code-quality-features/about-status-checks) explains checks associated with commits.

**Optional extension:** [Try a small agent eval](../examples/invoice-tracker-agent-evals.md). Instead of testing the app, judge whether an agent can distinguish useful evidence from a merely green check. [Anthropic's guide to agent evals](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) explains how tasks, trials and scoring fit together.

**Next:** [Protect data and limit what the app can do](07-security.md).
