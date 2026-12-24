# Your learning journey: keep a small trail

You don't need to finish every side path to become a capable builder. Pick the next useful step, keep a little evidence of what you did, and come back when your project asks a new question. This is a self-check, not a grade.

```mermaid
flowchart TD
    A["What brought you here?"] --> B["I have an idea"]
    A --> C["I want to try building"]
    A --> D["Something broke"]
    A --> E["I want to share"]
    B --> F["Plan one outcome"]
    F --> G["Try the park page"]
    C --> G
    D --> H["Read the error and test a guess"]
    H --> I["Review and recover a change"]
    G --> I
    I --> J["Try your own project"]
    J --> K["Decide what is safe to share"]
    E --> K
```

[I have an idea](../guides/02-planning.md) · [I want to build](../guides/first-project.md) · [Something broke](../guides/when-stuck.md) · [I want to share](../guides/08-release.md)

In words: plan a small outcome, build or inspect the first page, review a change, optionally try the local shortlist, and decide whether sharing is appropriate. You can revisit earlier stops whenever you need them.

| When you're ready to... | Try this | Keep a small note |
|---|---|---|
| Explain one action through an app | [Foundations](../guides/01-foundations.md) | A sketch or paragraph: what each part does and what you don't yet know. |
| Decide what to build | [Planning](../guides/02-planning.md) | One user outcome, scope and an observable check. |
| Build or inspect a static page | [First project](../guides/first-project.md) | Which page and files you opened and what you checked. |
| Review and recover a change | The recovery drill in the first project; [Git and diffs](../guides/git-and-diffs.md) if useful | What changed, what failed and how you confirmed recovery. |
| Remember a choice on one device | [Park shortlist](../guides/park-shortlist.md) | What happened after reload, and what isn't shared. |
| Make a sharing decision | [Security](../guides/07-security.md), [release](../guides/08-release.md) and the [capstone](../examples/invoice-tracker-capstone.md) | Your decision, evidence and unanswered questions. |

You can stop locally, return to a lesson or adapt the pattern to your own idea. If you need a handoff, the [fresh-session prompt](quick-prompts.md#start-a-fresh-session) helps you separate verified results from unknowns.

## Put the tools down for a minute

Follow the example, work through the recovery drill with help, then try the fourth park yourself. Ask for a review after your attempt. Finally, teach someone what happens when you reload the shortlist.

Ready to choose your own problem? [Build something that matters to you](../guides/your-own-project.md). The [invoice tracker](../examples/invoice-tracker-capstone.md) is available if you'd prefer to practice the release decision on paper first.
