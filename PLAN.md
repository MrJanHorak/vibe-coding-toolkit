# Self-paced handbook: editorial plan

## Current editorial priorities

The main chapters now have optional guides for beginner tools, AI applications, retrieval and common security failures. The learning journey adds a static starter, a local-storage shortlist and terminal basics. Keep examples aligned, prompts linked from their lessons, and references current. Practice projects use fictional data; passing their checks does not establish production readiness.

The review notes below record earlier work and may refer to a past review stage. Before the next release, review the new practice projects with a beginner, check rendering and accessibility, and confirm license scope and attribution in [LICENSES.md](LICENSES.md).

The handbook teaches readers to make and verify software decisions with help from agents. It should work for someone studying alone, with no paid tools and no live personal data. Terms should be introduced when they explain something the reader can see or decide.

## Review status

The eight-chapter beginner path and paper capstone are ready for maintainer review. Checked the chapter sequence, relative links, exercise and answer-key consistency, and the four Mermaid previews in GitHub (Chapters 1, 2, 3 and 5). This was a documentation and paper-exercise review; no live app was deployed or tested.

## Progress

| Chapter | Current status | Next editorial move |
|---|---|---|
| 1. Foundations | Expanded for independent study | Request-flow diagram rendered and checked. |
| 2. Planning | Expanded for independent study | Carry the acceptance criteria and uncertain-save example into the worked project. |
| 3. Stack | Expanded for independent study | Architecture diagram rendered and checked; further worked alternatives are optional. |
| 4. Data | Expanded for independent study | Carry the sample record rules into verification and the capstone; keep the distinction between schema rules and access policy explicit. |
| 5. Workflow | Expanded for independent study | Carry the sample diff and narrowly scoped agent permissions into the capstone. |
| 6. Verification | Expanded for independent study | Optional follow-up: turn the due-date paper lab into an offline runnable exercise. |
| 7. Security | Expanded for independent study | Carry the permissions matrix and privacy review into the capstone; keep practice offline or isolated. |
| 8. Release | Expanded for independent study | Carry the accessibility, safe-retry and recovery checks into the no-cost capstone. |

The first pass starts with a single question: what does “Invoice saved” actually prove? Chapters 1 and 2 follow it from the browser to the data store and then back into planning. Keep the same example through the remaining chapters unless a different example is needed for a specific idea. The starter example now links to the architecture choices and fake invoice records. The eight chapters, README, and capstone are in place. The first review pass clarified the self-paced entry point, added worked pointers to the requirements, architecture and data templates, and extended the glossary. The no-cost capstone and answer key are now linked from the README and invoice example. It asks readers to review a green but insufficient test, reason through access and uncertain-save cases, and make a release decision. A paper walkthrough confirmed that the earlier lessons cover the capstone's decisions on persistence, access, retries, keyboard use and recovery; Chapter 8 now links directly to the capstone. The four rendered diagrams have now been checked in GitHub.

## Research log

- [W3C accessibility first checks](https://www.w3.org/WAI/test-evaluate/preliminary/) and [WCAG 2.2](https://www.w3.org/TR/WCAG22/) inform the first-pass keyboard, focus and labeling checks; a preliminary check is not a conformance claim. [Stripe's retry guidance](https://docs.stripe.com/api/idempotent_requests) provides a concrete example of retrying an identified attempt; the lesson does not prescribe a provider. [PostgreSQL backup and restore](https://www.postgresql.org/docs/current/backup.html) informs the distinction between restoring data and rolling back code.
- The worked example now distinguishes a known failed write from missing confirmation, treats same-attempt retries separately from deliberately identical invoices, and maps student-facing account letters to narrative names. Carry these checks into the capstone.

- [OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) supports deny-by-default and operation-level checks. The teaching matrix keeps identity, object ownership and record validity separate, and asks for positive as well as negative test evidence.
- [OWASP input validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html), [logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) and [secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) support trusted-side validation, minimal diagnostics, and keeping secrets out of shared output. [GitHub's sensitive data guide](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) puts revocation or rotation before history cleanup for exposed credentials.

- [Git diff](https://git-scm.com/docs/git-diff), [Git status](https://git-scm.com/docs/git-status) and [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow) support the staged/unstaged distinctions and review workflow. A summary is not a diff; a diff is not a test result.
- [Playwright best practices](https://playwright.dev/docs/best-practices) supports user-visible checks and isolation. [GitHub status checks](https://docs.github.com/en/pull-requests/reference/status-checks) distinguishes reported check results for commits from broader release readiness. The three worked date cases were checked independently: the correct comparison passes all three, an inclusive comparison fails the due-today case, and hiding the label fails the overdue case.
- [The MCP specification](https://modelcontextprotocol.io/specification/latest) defines the tool and context interface. Repository guidance remains separate from enforceable permissions.

- Revisited the original *Vibe Coding Toolkit and Checklist* as a map of topics. Keep benchmark percentages out of lessons unless the original study and its scope support a specific teaching point; cite primary sources rather than publishing the research draft.
- [SQLite's suitability guide](https://www.sqlite.org/whentouse.html) supports a local or small server option without implying it fits every deployment. [Supabase's policy documentation](https://supabase.com/docs/guides/database/postgres/row-level-security) illustrates a managed data API, table grants, row rules and privileged bypass.
- [PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) distinguish row validity, required values and foreign keys; these do not establish caller permissions. [PostgreSQL transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html) explain grouped operations. [Stripe's currency documentation](https://docs.stripe.com/currencies) gives counterexamples to a universal two-decimal assumption; its API conventions are not the handbook's accounting rules.

- [MDN: Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) supports separating the client request, server response, and app-specific storage decisions. A success banner is not independent proof of persistence.
- [MDN: Browser developer tools](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Tools_and_setup/What_are_browser_developer_tools) documents the Network inspector and console. These can provide observations, not access to the server's private state by themselves.
- [Cucumber: Gherkin reference](https://cucumber.io/docs/gherkin/reference/) documents Given/When/Then as context, action, and observable result. No test framework is required for the handbook's paper exercise.
- [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow) documents branches, commits and PRs; continue with the Git project documentation when expanding Chapters 5–6. Keep application data recovery distinct from source recovery.
- [GitHub diagram support](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams) and [Mermaid flowchart syntax](https://mermaid.js.org/syntax/flowchart.html) support the diagram format. Keep a plain-text equivalent alongside every teaching diagram.
- [Research review](resources/research-review.md) records the source report's limitations. Verify version-specific provider behavior, recommendations, and prices against current primary documentation before publishing any claim about them.

## Capstone review notes

The answer key distinguishes what the supplied handoff claims from what the observed results show. The release exercise requires safe retry for this specific product, without treating identical invoice fields as evidence of duplication. The capstone is a paper exercise, not a claim that the fictional app or its restore procedure has been tested. The Android article's review-capacity insight informed the option to critique a bounded change; Android tooling and multi-agent orchestration are not prerequisites.

## Optional intermediate extension

Added a worked set of invoice documents (PRD, architecture decision, data model, and verification/release checklist) and a paper eval of an agent's evidence review. Each uses the existing invoice example and leaves the core reading path intact. [Anthropic's agent eval guide](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) supports the distinction among task, trial and scoring; the four fictional reports illustrate those concepts without requiring a tool or claiming benchmark results. A runnable local lab remains optional follow-up work.

## Template guidance

Added a short guide beside the templates. It explains when to use each document, how to judge the result, and how the worked example traces a requirement to evidence. Keep the guidance separate from the copyable forms.

## Authorization and deployment extensions

Two optional guides cover common access models, where policies run, and how to match deployment models to workloads. They use fictional cases and verified links to OWASP, standards documentation and official provider docs. Provider examples are not endorsements or pricing promises. Keep links and provider-specific details current before using them to make a deployment decision.

## Scalability extension

Added a short lesson on defining workload and capacity, measuring bottlenecks, choosing a bounded response to overload, and checking cost. The queue calculation is a paper model, not benchmark evidence. Links to Google SRE, Microsoft and Cloud Run document the underlying practices and one provider example.

## Solo-builder learning path

The first-project guide now asks learners to make a distinct change, catch a missing listing in a separate practice copy, and verify recovery with the same check. Reviewed the sequence on paper for both a local folder and a browser-based builder. The builder route requires a private copy with version history; otherwise, use the paper walkthrough. A first-time learner walkthrough at narrow and wide widths remains to be done.

## Before calling a section ready

1. Read it as a beginner: can you explain what could fail, how you'd notice, and what to do next without asking an agent for the answer?
2. Check claims against primary sources and make the supporting links easy to find. Label teaching simplifications and distinguish a provider example from a general rule.
3. Try the exercise as written. Include a suggested answer and a way to assess a different valid answer. Use synthetic data, not production credentials or services.
4. Check relative links and the GitHub-rendered diagrams. Keep examples consistent across chapters, the glossary and the capstone. For runnable examples, report what actually ran and any limitations.
5. Keep changes reviewable on a handbook feature branch. Update this plan with what was learned, the next coherent unit and any unresolved decision. Do not merge or publish on the default branch without maintainer review.

## Independent learning review

The starter, recovery drill and fourth-park extension now share one sequence. Learners can request hints, trace an unfamiliar workflow, review agent access, compare models and demonstrate a project of their own.

Each quarter, check official instruction-file and permissions documentation, skills and MCP guidance, provider retirements and the example scripts. Record changes that affect a learner's next action in the research review. Ask a first-time reader where they paused, what they could explain unaided and whether they recovered their own work.
