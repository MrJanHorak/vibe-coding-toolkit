# What does this check actually show?

A check is a flashlight, not a floodlight. It illuminates something specific. Write down what you observed, which version and environment you used, and what you still don't know. A test failure is information too.

| Observation | What it supports | What it doesn't establish by itself |
|---|---|---|
| A green “Saved” message appeared. | The interface displayed that message. | A record was stored or can be recovered. |
| A record appeared after refresh. | That environment showed it after refresh. | It came from a server, is private, or can be restored. |
| A test passed. | That test reported a pass in that run. | Every requirement or failure path is covered. |
| A deployed URL opens. | Something is reachable at that address. | It is the intended version, safe for users or working on every device. |
| A backup appears in a dashboard. | A backup is reported as present. | Its contents can be restored and used. |
| An agent says “Done.” | The agent reported completion. | The requested behavior, checks or actions actually occurred. |

**Try it:** Choose one observation from your own fictional practice project. Write a claim it supports and one reasonable next check. Compare with [what “saved” proves](../guides/01-foundations.md#try-it-what-does-saved-prove), [testing and debugging](../guides/06-verification.md) and the [capstone](../examples/invoice-tracker-capstone.md).

An actual result is more useful than a confident summary. If you couldn't run a check, record that limitation.
