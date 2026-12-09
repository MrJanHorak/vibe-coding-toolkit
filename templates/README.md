# How to use the templates

A template is useful when it helps you make a decision, explain it to someone else, or check whether it worked. If every field is filled in but no one can tell what should happen when a save fails, the document isn't ready. If a short note answers the questions your next change raises, it may be enough.

Each template explains its purpose and includes a clearly marked section to copy. Follow its links to existing worked examples; you don't need to copy the explanatory text into your project. Mark an item N/A when it doesn't apply and leave unresolved decisions visible.

Start with one user and one action. For a small project, the problem, first change and checks can live in the same file. Split them up when the documents start answering different questions or changing at different speeds. Copy only what helps; the [filled-out invoice tracker documents](../examples/invoice-tracker-worked-documents.md) show how the pieces connect when the project needs several.

## Pick the document that answers your question

| If you're trying to decide… | Start with… | A good version lets someone… |
|---|---|---|
| What to ask an agent to do first | [Initial prompt](INITIAL_PROMPT.md) | Name the outcome, the files or systems in scope, what must stay unchanged, which actions need approval, and what evidence to bring back. |
| What the user needs the product to do | [Product requirements (PRD)](PRD.md) | Identify the user and first useful flow; say what is out of scope; check success or failure without guessing what you meant. |
| How the pieces fit together and why | [Architecture and decisions](ARCHITECTURE.md) | Trace one request, locate the trusted permission check, and explain why you chose this design over a plausible alternative. |
| What the app needs to remember, and who can use it | [Data model](DATA_MODEL.md) | Read a few invented records and tell which fields are required, how records are identified, who owns them, and which rules are enforced where. |
| What should appear when someone uses the app | [Design brief](DESIGN.md) | Walk through the task on a phone or keyboard, including empty, loading, error and success states. |
| What to build next and how to prove it works | [Implementation plan](PLAN.md) | Pick up the next small change, name how they'll check it, and tell what is planned, verified, or blocked. |
| What rules should carry across agent sessions | [Agent instructions](AGENTS.md) | Find the actual setup and check commands, the project's conventions, and the boundaries that apply to every task. Use tool permissions for limits that have to be enforced. |

The initial prompt is for starting a conversation. The PRD is where you record what you decided. The plan is where you track what you'll do and what actually happened. Link to the decision instead of repeating it in all three places. If you ask an agent to fill out a template, have it label assumptions and leave unresolved decisions visible rather than making them look settled.

## What good looks like in practice

**Too vague:** “Invoices should save reliably.”

**Useful:** “Given Mara has saved an invoice, when she signs in as the same account in a fresh browser profile, then the list includes the same invoice ID, amount and due date.”

The second version says what counts as success. Another person could try it and tell you whether it passed. A success banner alone doesn't meet it. In the [worked example](../examples/invoice-tracker-worked-documents.md), it becomes **AC-1** in the PRD. The architecture explains how the user's request reaches persistent storage, the data model identifies the saved fields, and the verification checklist says what to check. The requirement appears once; the rest of the documents show how to meet it.

**Too vague:** “Handle retries.”

**Useful:** “A repeat of the same save attempt must create only one invoice; a deliberate second submission may create another. Open question: how long should the app recognize the same attempt? The maintainer must decide before we promise safe retries to real users.”

It's fine to leave a decision open when it really is open. Say what depends on it and who needs to resolve it. Don't turn an unknown into a confident claim just to complete the form.

## Give your draft a two-minute review

Hand it to someone who hasn't heard your explanation, or reread it tomorrow as if you hadn't written it. Ask them to point to one intended outcome, one thing they should not build, one observable check, and one decision they should bring back to you rather than make alone. If they can't find an answer, add the missing sentence before adding another document.

If you use an agent for this review, give it the draft and ask:

> Point to the sentence that states the user outcome and the check that would show it worked. List two decisions you'd otherwise have to guess. For each, say whether it can wait or needs my answer before implementation. Don't rewrite the document or choose the answers for me.

**Next:** [Read the worked invoice tracker documents](../examples/invoice-tracker-worked-documents.md) or go back to the [handbook](../README.md).
