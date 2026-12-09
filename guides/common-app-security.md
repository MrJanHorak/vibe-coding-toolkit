# Side path: Common app security failures, explained for builders

You ask an agent to build a community dog park guide. The page looks lovely. Visitors can sign in, leave reviews and upload photos. One afternoon you notice that a visitor can change another person's review, a private upload is visible to anyone with its link, and an API bill is growing faster than your puppy.

The code running and the page looking finished are good things to check. They don't tell you on their own whether access rules, data handling and operating limits work.

This side path introduces common mistakes, where the protection belongs and how to ask useful questions. You can do its exercises on paper. Use invented data and an isolated practice environment when testing. Only assess systems you own or have explicit permission to test; don't point scanners or experiments at someone else's site. A few checks do not prove an application secure. Seek experienced review as the stakes and sensitivity grow.

**Starting small?** For a static practice page with no accounts, submissions or private data, focus on what the page includes, its dependencies, and what you publish. Add the relevant checks when you introduce accounts, storage, uploads or AI.

![A builder admires a closed front door while a robot points to an open side gate.](../assets/security-side-gate.webp)

*The front door looks ready. Have we checked the other ways in?*

## First: understand who controls what

Imagine a door marked “Employees only.” The sign can guide a visitor, but someone still has to check whether the person opening the door is allowed inside.

The **frontend** runs in a user's browser or mobile app. The user can inspect or change what runs on their own device and can send requests without using your buttons. A **backend**, or a properly configured managed data service, can enforce rules at a trusted boundary before it returns protected records or performs an action.

```mermaid
flowchart TD
    Browser["Visitor's browser or app"] -->|Request| Check["Trusted access and input checks"]
    Check -->|Allowed request| Data["Protected records or action"]
    Data --> Check
    Check -->|Permitted response| Browser
```

The diagram is a simplified design, not proof that your application has these checks. Check the actual server code or managed-service policies for each path. Some privileged server credentials may bypass policies that apply to browser clients. See [authorization options](authorization-options.md).

**Vocabulary:** Authentication answers “Who is this?” Authorization asks “May this identity perform this action on this record?” Input validation asks whether a value has an acceptable shape or meaning. All three can matter for one request.

## 1. “I hid the edit button”

**Story.** Only Mara sees the Edit button on her invoice. Eli signs in and asks the service for Mara's invoice directly. The button being hidden doesn't prevent that request.

**Where to protect it.** Verify identity and enforce record-level permission at the trusted server or data service for every relevant read and write. Determine ownership from trusted identity and stored data, not a user-supplied owner field. Start with no access and grant it for a reason. Hiding buttons is still useful interface design.

**Try it safely.** On paper or in an isolated app with fictional accounts and records, check: Mara can read and edit her invoice; Eli and a signed-out visitor cannot; a denied edit leaves the invoice unchanged. Also check lists, downloads, deletes and uploads when present. A denied response alone doesn't prove no data was changed.

**What it doesn't prove.** Three checks cover those cases, not every route, role or record. Review each access path, including any server-side privileged client. See the [two-account example](07-security.md) and [OWASP authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html).

## 2. “The form won't let someone enter that”

A browser form can help a person correct an invalid amount, but a request can arrive without using that form. Validate inputs on the trusted side too: check expected type, length, format and business rules. Separately check whether the requester is allowed to perform the action.

**Database commands and SQL injection.** If an app constructs a database command by joining untrusted text into it, that text can be interpreted as part of the command. Use parameterized queries or a library interface that actually binds values, and follow its documentation. Some dynamic elements, such as a selected column name, may require a strict allowlist rather than a bound value. A parameterized query does not decide which invoices a user may see.

**Try it safely.** In your fictional invoice plan, write down what the trusted service should do for a nonnumeric amount, a negative amount and an authorized positive amount. Which cases should create no record? See [OWASP SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) and [input validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html).

## 3. “It's just a review”

**Story.** A visitor writes a review. The site later displays it to others. If the application treats untrusted content as executable page code instead of text, it may run in another visitor's browser. This is **cross-site scripting (XSS)**.

**Where to protect it.** Prefer your framework's safe text-rendering features and apply the right output encoding for the actual context. If a feature truly needs user-supplied HTML, use an appropriate maintained sanitizer and review its configuration. Avoid unsafe HTML insertion; a content security policy can add a layer but doesn't replace safe rendering.

**Try it safely.** On paper, compare showing a visitor's words as text with interpreting their words as page markup. Which choice is needed for an ordinary park review? Test only in an isolated practice environment with harmless test data.

**What it doesn't prove.** One safe-looking review doesn't cover every place data is rendered, such as links, attributes or stored content. Context matters. See [OWASP XSS prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html).

## 4. “The login provider handles security”

A maintained authentication provider can do important work, but your product still needs rules for who can access which records and actions. Learn what the provider checks and what the app or data service must enforce.

A **session** is how an application recognizes a user across requests after sign-in. Follow your framework or provider's current session guidance; use HTTPS, appropriate cookie protections where cookies are used, and a supported account-recovery flow. Don't build your own password storage or recovery system just to save setup time.

**CSRF**, or cross-site request forgery, can arise when a browser automatically sends a user's authentication information with a request prompted by another site. Protections depend on the session and framework; use the framework's appropriate CSRF protections and cookie settings. CORS is not an authorization system or a substitute for CSRF defenses. See [OWASP CSRF prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html).

**Try it safely.** Your fictional app lets Mara delete her own review. Write down who confirms the action, where the app checks ownership, and how you would verify the review was actually removed. What should happen if Eli asks to delete it?

## 5. “It's in an environment variable, so it's secret”

An **environment variable** is one way to provide configuration; it isn't a magic lock. If a build places a value into browser JavaScript or a mobile app bundle, people using the app may be able to read it. Never place a privileged database key or secret model API key in those bundles, a public repository, logs, screenshots or an agent prompt.

Some providers deliberately offer publishable client identifiers or keys. Use those only as documented, with separately enforced access rules. For server secrets, use an appropriate protected environment or secret manager, limit their permissions and check the provider's instructions.

**If a secret is exposed:** revoke or rotate it promptly through the provider, move legitimate callers to the replacement, review available access records, and coordinate cleanup. Removing the line or rewriting history alone does not invalidate a still-working credential. Don't paste the exposed value into an issue or chat. See [if you expose a credential](07-security.md#if-you-expose-a-credential).

## 6. “It worked in the preview”

A preview, managed database or file-storage service can work perfectly while being open to the wrong people. Configuration matters as much as the code your agent wrote.

**Check the real boundary:** Who can read, write, list or delete records and files? Are storage buckets public intentionally? Do preview and production have separate data and credentials? Are debug pages or detailed errors exposed? Does a privileged server client bypass a policy you expected to apply?

**Try it safely.** On paper, list the resources for the park guide: page files, reviews, uploaded photos and any admin actions. Which are intended to be public? Which need restrictions? In an isolated test environment, check the intended allowed and denied paths with fictional users and files. A hard-to-guess URL alone is not an access rule.

A managed service may offer access policies, but their behavior depends on configuration and the credentials used. Follow its current documentation and check both browser and server access. [OWASP security misconfiguration](https://top10.owasp.org/2025/A02_2025-Security_Misconfiguration/).

## 7. “People can upload a photo”

Uploads introduce more than a new button. Decide who may upload and view files, which types and sizes are needed, where files are stored, and how they are served. Validate on the trusted side; don't rely only on a filename extension or the content type supplied by the browser. Use safe generated names, appropriate size and rate limits, and consider scanning or other protections suited to the file type and risk.

**Try it safely.** For a fictional dog photo, write the intended allowed format, maximum size, owner, storage access and what a visitor sees if the upload fails. Before accepting real files, study the [OWASP file upload guidance](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) and your chosen platform's current guidance. A single file check is not complete upload security.

## 8. “The email or AI feature is free”

A public endpoint that sends email, performs searches or calls an AI model can be abused or used more heavily than expected. Decide who may use it, validate requests on the trusted side, and consider rate limits, timeouts, monitoring and spending limits. Check whether a provider's budget setting actually stops spending or only sends an alert.

For AI features, also think about what data leaves your app, whether retrieved content is authorized and how to verify an agent's actions. Follow the [AI app guide](building-ai-apps.md) and [AI checklist](../checklists/ai-feature.md) for prompt injection, retrieval and evaluation; a security instruction to the model is not a permission barrier.

## 9. “The agent added a package to fix it”

Dependencies and generated code can save time, and they become part of the product you maintain. Ask what job a package does, check its name and source against official documentation, review the changed dependency and lock files, and use appropriate update and scanning tools. A clean scan does not prove a package or application safe.

Limit the agent's real access and use a practice project with fictional data. Review changes to authentication, deployment configuration and permissions even when an agent says they were necessary. See [Git and diffs](git-and-diffs.md).

## If something goes wrong

Before launch, decide who can investigate an incident and how users can contact you. Keep useful, minimal logs without credentials or unnecessary personal information; restrict access to them. Record who maintains the service and how to pause a risky feature.

If you suspect exposed data or a compromised credential, contain the issue using your provider's guidance, preserve appropriate evidence without copying secrets into public channels, rotate affected credentials, investigate scope and seek qualified help as needed. Depending on the situation and jurisdiction, notification duties may apply. Rehearse restoring backups in an isolated environment; rolling back application code does not automatically restore data.

## Practice: review the park guide

A proposed release has these features:

- The browser hides the Delete button for reviews belonging to another user.
- The backend checks that a visitor is signed in, then accepts the review ID provided by the browser.
- Photo storage is public “for testing,” and the same storage is used for production.
- The agent reports, “Security tests passed,” but lists no checks.

Write down two concerns, where each needs to be addressed, and what evidence you would collect using fictional users and files. Then compare your answer.

<details>
<summary>Suggested review</summary>

Hiding Delete is not an ownership check. A trusted service or correctly configured data policy must check whether the authenticated user may delete that specific review. Test owner success, denial for another account and a signed-out user, and verify denied actions leave the record unchanged.

Public test storage shared with production can expose real files. Decide which files should be public, separate test and production resources, and verify access rules using invented files. Ask for the actual test commands or steps, results and limitations; the agent's statement alone is not evidence that these paths were checked.

</details>

## Ask an agent for a security conversation

> Help me map the security boundaries for [one feature] in [my practice project]. Identify entry points, data, who may do what, where the trusted checks are enforced, secrets and external services. Explain relevant risks in plain language and distinguish verified facts from assumptions. Suggest safe checks with invented users and records, including allowed and denied cases and what evidence each would show. Don't access production, change permissions, install tools, send data to services or run scans yet.

Review the real configuration and results yourself; ask for experienced help when you cannot assess a risk. See the [security checklist](../checklists/README.md#security).

## Further learning

- [OWASP Top 10:2025](https://top10.owasp.org/2025/) — an overview of major web application security risks.
- [OWASP XSS prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) · [SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) · [CSRF prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) · [File uploads](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) — detailed references; apply them to your stack.
- [PortSwigger Web Security Academy: getting started](https://portswigger.net/web-security/getting-started) — optional guided learning in deliberately designed training labs.

**Return to:** [Security and privacy](07-security.md) · [Authorization options](authorization-options.md) · [Release and recovery](08-release.md) · [Quick help](../resources/quick-help.md).
