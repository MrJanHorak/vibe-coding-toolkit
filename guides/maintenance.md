# After launch: looking after your project

Getting the app onto the internet is a milestone, not the end of the project. A dependency will change, a hosting bill may rise, a contact address may stop working, or someone may report an issue you didn't anticipate. A small project doesn't need a full operations department. It does need a person who knows where to look and who can make a decision.

Make the rhythm fit the stakes. A private static practice page has fewer moving parts than a shared app storing records. The intervals below are starting suggestions, not guarantees. Put the checks on your calendar only if they fit your project and its risks.

![A builder tends a garden around a browser window and a young sprout, with tools and a notebook nearby.](../assets/maintaining-the-garden.webp)

*Launching is a beginning. A little care helps a project keep serving the people who use it.*

## Make a map while everything is working

Record the provider and account owner for your code repository, hosting, domain, database, email provider and any third-party APIs. Note which environment is production, who can access each service, where costs and alerts appear, and how to contact a responsible person. Don't put passwords, API keys, recovery codes or personal customer data in a public repository.

For each service write down what breaks if it stops, how you would notice, and where you would find its current recovery instructions. A database backup is different from a code commit. A deployment rollback can restore an older application build without correcting records already changed.

## A reasonable starting rhythm

| When | Ask and record |
|---|---|
| After a change | Which version is live? Did the important user journey work in the appropriate environment? What failed or remains untested? |
| Regularly, perhaps weekly | Are error reports or user messages arriving? Is the main flow working? Are usage and spending approaching a limit? An alert may warn without stopping charges. |
| Periodically, perhaps monthly | Review dependencies and security notices; check account access, domain renewal, service limits and documentation. Prioritize updates, test them, and have a way back. |
| On a schedule appropriate to the data | Check that backups exist, then practice restoring to an isolated environment. Record the date, scope, outcome and who is responsible. An untested backup is not proof of recovery. |

If an update fails, record the error and keep the change small enough to investigate. Avoid assuming that a bulk upgrade is safe merely because a tool suggests it. For sensitive or business-critical systems, decide on monitoring, incident response, data retention and qualified support before people rely on them.

## When somebody reports a problem

Acknowledge the report and gather the time, the action attempted, the result and an appropriate way to reproduce it. Don't ask them to send passwords, tokens or unnecessary private data. Assess whether the problem is ongoing and whether anyone's data may be at risk. Preserve relevant evidence securely, limit further damage, and involve someone qualified where necessary. Tell affected people what you know and what you are doing when appropriate; don't promise a recovery you haven't verified.

If a deployment caused the issue, an older build may stop further bad writes, but it won't automatically undo incorrect data. Assess the data separately and rehearse a correction or restore in isolation before applying it.

## Try it: the little dog park guide grows

Your static guide adds real user reviews. One morning the host's dashboard shows an increase in database use and a reader reports an inappropriate review. Write who will investigate each issue, where they will find the relevant information, and what action is available if no one is immediately available.

<details>
<summary>Suggested reasoning</summary>

Name an owner who checks usage and cost limits in the database and hosting dashboards and can pause expensive functionality if necessary. Name a moderator and a way to hide or remove a review under a stated policy. Decide how visitors can report abuse and what happens outside the owner's available hours. Don't assume an automated alert or an AI agent will handle either problem by itself.

</details>

**Next:** [Technical debt and refactoring](technical-debt.md) · [Release and recovery](08-release.md) · [Design for growth](scalability.md) · [When you get stuck](when-stuck.md).
