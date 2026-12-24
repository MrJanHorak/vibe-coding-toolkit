# Side path: Choose how to authorize access

Signing in answers “Who are you?” Authorization answers “May you do this to that record?” A managed login service or [OpenID Connect sign-in](https://openid.net/developers/how-connect-works/) can help establish identity. Neither tells your invoice tracker whether Eli can see Mara's invoice. Write that product rule before choosing where to enforce it.

## Choose a rule people can explain

| Situation | A reasonable starting rule | What to watch for |
|---|---|---|
| A public portfolio or handbook | Anyone may read the published material. Only maintainers can publish changes. | Public content does not mean public editing. The publishing service still needs a permission boundary. |
| A personal invoice tracker with multiple accounts | **Ownership:** the signed-in person may access their own records. | Check ownership for each operation. “Any signed-in user” is not an ownership check. |
| An internal tool with staff and managers | **Role-based access (RBAC):** a role grants specific actions, such as approve or view. | A manager may only manage one team's records; combine the role with a team-membership check. |
| A shared document or workspace | **Relationship-based access:** a person's relationship to the document or workspace determines access, such as owner, editor, or viewer. | Specify when access begins and ends. Decide what happens to existing access when someone leaves a team or a share is removed. |
| A workflow with several conditions | **Attribute-based access (ABAC):** decide using facts about the person, the record, or the situation, such as team membership and a record's status. | Complicated rules are easy to misunderstand. Write examples where only one condition changes and verify the outcome. |

These patterns are alternatives and building blocks, not levels you have to advance through. For the invoice tracker, ownership is enough. A new role only helps when it represents a real difference in what people should be able to do. [OWASP's authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) discusses these models, default denial, and checking permissions on every request.

## Decide which part of the system enforces it

**Application server.** The server receives a request, verifies identity, and checks whether the actor may perform the requested operation on the record. This suits projects whose rules are easier to express in application logic. Keep the policy in a consistent place and make sure new routes and actions use it. A button can reflect the policy, but it doesn't enforce it.

**Managed data API.** The browser can talk to a service that enforces access rules. In Supabase's Postgres model, [row-level security](https://supabase.com/docs/guides/database/postgres/row-level-security) can limit access to particular rows; grants and privileged roles still matter. In Firebase, [Cloud Firestore Security Rules](https://firebase.google.com/docs/firestore/security/get-started) govern requests from the supported client SDKs; server client libraries bypass those rules and rely on a separate access setup. Verify which identity and policy apply on each path. Don't put privileged credentials in the browser.

A project can use more than one boundary. The important part is to know which check protects the data when a request arrives. If you have object storage, exports, or background jobs, follow those paths separately before assuming a database policy covers them.

## If you're connecting another service

[OAuth 2.0](https://www.rfc-editor.org/rfc/rfc6749.html) is a framework for giving an application limited access to another service on someone's behalf. For example, an invoice app might request permission to read a user's calendar. That permission is separate from the rules that decide which invoices a signed-in user can see. Keep external access as narrow as the feature allows; if the invoice tracker doesn't need calendars, don't ask for calendar access.

## Try it: Write a small decision

A club wants members to view their team's schedule, coaches to edit schedules for their own teams, and former members to lose access. Write a three-row permission table and name the trusted check for each row. Which rule would be too broad?

<details>
<summary>Suggested reasoning</summary>

Require an active team relationship for reads. Require the coach role in the target team for edits. An inactive membership should grant neither. “Coaches can edit” is too broad without the target-team condition. An application server or a managed policy system can work if it can express those checks clearly. Verify an allowed coach edit, a different team's coach being denied, and a former member being denied with invented accounts in an isolated test project.

</details>

**Return to:** [Security and privacy](07-security.md) · [Choose a deployment platform](deployment-options.md)
