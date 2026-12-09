# 7. Security and privacy

Open the invoice tracker and picture two people using it. Mara is tracking three overdue invoices. Eli signs up to track his own. The product promise isn't just “both people can log in.” It's “each person can work with their own records without seeing or changing the other's.” If that promise fails, a polished dashboard can make the problem worse by making the app look trustworthy.

## Decide what needs protecting

A **threat model** is a short explanation of what could go wrong, what would be affected, and where you intend to prevent it. For the invoice tracker, start with client names, amounts, due dates, and the credentials used to operate the app. Follow those things through the browser, application, database, logs, backups and any tools you connect. A test account and a production account may have the same screens, but they shouldn't have access to the same data.

**Authentication** establishes which account is making a request. **Authorization** decides whether that account may take a particular action on a particular record. Being signed in doesn't make a person the owner of every invoice. Hiding an action in the interface helps users navigate; it doesn't enforce the rule. In a shared app, the check belongs at a trusted boundary, such as the application server or the managed data service's access policy. A foreign key that says the owner exists doesn't make that decision either.

Write the permission rule before asking the agent to build the feature:

| Who is acting? | Read Mara's invoice | Mark Mara's invoice paid |
|---|---|---|
| Mara, the owner | Allowed | Allowed |
| Eli, another signed-in user | Not allowed | Not allowed |
| Signed-out visitor | Not allowed | Not allowed |

This table covers only two operations. Creating an invoice has a separate rule: use the identity of the signed-in account as the owner. Listing invoices should produce just the records that account is permitted to see. If the design later adds downloading, deleting or sharing, revisit the table. Don't assume a new feature inherits every rule you wrote for old ones. Start with no access and grant it for a stated reason.

For an implementation in your own isolated practice app, turn the matrix into ordinary test cases with fake records. Check the allowed path as well as the denied ones. A blanket denial may protect a record but still break the app for its owner. On a denied write, a useful assertion is that the original record remains unchanged.

**Want to see how common mistakes happen?** Explore [common app security failures](common-app-security.md) for a beginner-friendly tour of unsafe access, input, uploads and configuration. Then return to this chapter.

## Keep the app's reach small

Validation and authorization answer different questions. “Is this a positive amount in a supported currency?” is about the input. “May this account change this invoice?” is about permission. You need both. Check input on the trusted side even when the form provides feedback, and keep data values separate from database commands by using parameterized queries or a library interface that binds values. Neither technique substitutes for checking ownership.

Use a maintained authentication library or provider instead of inventing password storage or account recovery. When choosing one, learn which tasks it handles and which still belong to your app. For example, the provider may verify who signed in, while your app still has to decide who can see the invoice. Publicly reachable apps also need encrypted connections and sensible limits on expensive actions. If the app begins handling sensitive records or payments, seek qualified review before going live rather than treating this chapter as a release checklist.

Add dependencies the same way you'd add a service: ask what job they do, verify the package and publisher against project documentation, and check who will maintain it. Let a lockfile record resolved versions where your ecosystem supports it, review changes to it, and treat scan findings as things to investigate. A clean scan doesn't prove the package is trustworthy or the app is safe.

If an AI feature reads documents or uses tools, the optional [AI-powered app guide](building-ai-apps.md) explores untrusted content, data access and action boundaries.

## Don't collect what you don't need

Version one can track an invoice without a client's address, tax ID or card details. Not collecting them means they can't accidentally appear in a screenshot, log, export or agent transcript from this app. For the fields you do keep, decide how long you need them and what deletion means for live records, exports, and backups. Don't promise immediate erasure from every backup unless you know how that works.

For a save failure, a timestamp, event type and request identifier may be enough to find the error. A copy of the complete form, browser request or session token is usually not needed. Before sharing diagnostic output, check it for personal information and secrets. Use invented client names and amounts in exercises, screenshots and agent sessions.

A **secret** is a credential or other value that must not be public, such as a service credential that can read many invoices. Keep it out of source control, browser code, logs and prompts. Some services also offer deliberately publishable identifiers or keys; use them in the browser only when the provider explicitly supports it and access is enforced separately. A value isn't safe to expose just because it has “public” in its variable name.

## If you expose a credential

Deleting a line from the current file doesn't invalidate a key already published. First stop the credential from working: revoke it or rotate it using the provider's instructions. Confirm the old one no longer works and move legitimate callers to the replacement through your approved secret store. Review available access records, then plan any history cleanup with the maintainers. Copies outside your control can persist. Do not copy the exposed value into an issue, pull request, screenshot or prompt while explaining what happened.

## Try it: Review a proposal before it exists

An agent proposes letting all signed-in users read invoices so it can build a demo rapidly. It also suggests logging each submitted form in full to simplify debugging. On paper, write a short review. What promises would those choices break? What narrower design would you approve and what evidence would you ask for?

<details>
<summary>Suggested review</summary>

Require the trusted access layer to allow reads only for the owner; checking sign-in by itself won't keep one person's invoices out of another person's list. In a practice app, verify owner success and that another test account cannot see the owner's record. Log a minimal error event and a safe request identifier rather than the whole form. Use invented records for the demo, and verify that the example log doesn't include client details or credentials. If the demo doesn't need shared accounts, a local-only mockup with fake data may be sufficient.

</details>

**Ask an agent:**

> Review this fictional invoice design without connecting to any service. State what the app stores, who should be able to act on it, where each rule is enforced, and what checks using invented records would support those claims. Point out information we can avoid collecting or logging. Don't request credentials, change permissions, or run checks against a live app.

### Check your understanding

1. Why isn't “Eli is signed in” enough to let him change Mara's invoice?
2. What would you check after a denied write besides the error message?
3. Why revoke or rotate a leaked key before treating cleanup as complete?

<details>
<summary>Compare your answers</summary>

Signing in tells you who Eli is, not what he can do. Verify the record is unchanged, and separately verify that its owner can perform the legitimate operation. Removing a line or rewriting a repository doesn't stop a still-valid key from working elsewhere.

</details>

**Sources and further reading:** [OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [input validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html), [logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) and [secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html). [GitHub's guide to removing sensitive data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) explains why credential rotation and history cleanup solve different problems.

**Optional:** [Compare authorization rules and where they can be enforced](authorization-options.md).

**Next:** [Prepare to release, respond and recover](08-release.md).
