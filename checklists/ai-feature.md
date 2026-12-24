# Checklist: An AI feature in your app

Use this optional checklist when your product uses a model, retrieval or an agent. Start with invented data and mark items N/A with a reason. Check evidence, not just the model's assurance. A checked box is not a guarantee of safety.

## Define the job and boundaries

- [ ] Describe the user, useful outcome, risks and what the feature must not do; compare a simpler non-AI approach.
- [ ] Identify permitted data and tools; enforce permissions in trusted application code and data services.
- [ ] For an action, validate the target and authorization, define confirmation and retry behavior, and inspect the actual result.
- [ ] Use invented test data and simulated tools while learning; plan appropriate human oversight for consequential uses.

## Information and retrieval

- [ ] Identify the source, owner and update process for the information the feature uses.
- [ ] Check retrieval separately from generation: include relevant, missing, stale and misleading sources in evaluation cases.
- [ ] Enforce access before retrieved content reaches the model; test using separate fictional users and records.
- [ ] Treat retrieved text as untrusted input; test prompt-injection attempts without exposing private data or real tools.
- [ ] Decide what users see when information is missing or the model, search or source is unavailable.

## Credentials, privacy and cost

- [ ] Keep API keys in a trusted server environment or secret manager, out of browser and mobile bundles, public repositories, prompts and logs.
- [ ] Check what goes to each provider, applicable privacy and retention terms, and what the app logs.
- [ ] Set appropriate limits, timeouts and budgets; verify whether a spending control is a hard limit or an alert.

## Evaluate and maintain
- [ ] Have I repeated the same cases before and after a change, identified failures that block release and tried a fallback if the old model disappears? [Practice the decision](../guides/building-ai-apps.md#it-worked-last-tuesday)

- [ ] Record representative cases with inputs, allowed source data, expected outcomes and scoring criteria.
- [ ] Check actual answers against sources and action claims against resulting state; include legitimate requests and missing-data cases.
- [ ] Record model, prompt, source and configuration versions, actual results and untested areas; repeat relevant cases after changes.
- [ ] Assign someone to review failures, refresh source data, monitor usage and respond to incidents.

Try the [park assistant evaluation](../examples/park-assistant-evals.md), [retrieval guide](../guides/retrieval-and-rag.md), and [autonomy guide](../guides/agent-autonomy.md). Return to the [lifecycle checklist](README.md).
