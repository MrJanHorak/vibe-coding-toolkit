# Side path: It works. So why would I change it?

I stretched myself on a project that sent video from a browser to a Python backend, tuned the audio to a particular instrument note and used the GPU for rendering. I had plenty to learn.

Fortunately, I had an AI coding agent helping me.

Unfortunately, I had an AI coding agent helping me.

As the files grew, the agent added new endpoints and skipped older ones. An **endpoint** is an address where the backend accepts a request. I had to follow the upload from the browser to figure out which address it actually called and which code still did the work.

The project works today. I still have dead code to sort through and responsibilities to untangle. I suspect the long sessions contributed, but I can't establish that from the code. I do know I let the tool guide me for too long.

![A beautiful video plays on one side of the screen. Behind it, a cheerful robot adds another cord to a tangle of machinery.](../assets/video-tangle.webp)

*Good news! It works! Please don't ask me how.*

That time I spent tracing my own application is one way you pay **technical debt**. A shortcut today can make tomorrow's change harder. Sometimes it's worth taking. Write down what you borrowed and when you'll revisit it.

## Follow one video

Here's a simplified investigation you can do on paper. The names are invented.

```mermaid
flowchart TD
    A["Upload a sample clip"] --> B["Browser sends /render"]
    B --> C["Python tunes audio"]
    C --> D["GPU renders video"]
    D --> E["Preview plays"]
    F["Older /convert endpoint"] -.-> G["Another tuning function"]
    H["Older client or scheduled job?"] -.-> F
```

Suppose you watched the upload in the browser's [Network panel](browser-developer-tools.md) and matched it to a test run on the server. You saw the solid path. **Can you delete the dotted one?**

<details>
<summary>What I'd check before reaching for the delete key</summary>

That run tells me which path one upload took. I'd search for callers, check route registration, scheduled jobs and supported older clients, and ask who still depends on it. I'd look for usage in permitted records without collecting private clips. If I couldn't account for outside callers, I'd mark it **unknown**. Dead code is code that can no longer run or serve a purpose. A quiet afternoon is weak evidence.

</details>

## Give each part a job

**Separation of concerns** means organizing work so a change to one responsibility needn't disturb unrelated ones. In one application, the pieces might look like this.

| If I want to change… | I'd look in… | A check I'd keep |
|---|---|---|
| The progress message | Browser interface | A failed job never shows “Ready” |
| Which clips are accepted | Server validation | Unsupported input stops before rendering |
| How a note is tuned | Audio processing | A known test clip reaches the target pitch |
| How the result is rendered | Rendering code | The output plays with sound in sync |

Those can be functions in one project. You don't need four servers. Remember the jackhammer.

**Refactoring** means improving how the code is organized while preserving observable behavior. Save a working version, record what happens, make one small change, [review the diff](git-and-diffs.md) and repeat the same checks. Give a new feature its own turn.

## Try it on the park shortlist

Open [app.js](../examples/park-shortlist/app.js). Find the code that names a park, updates button labels and saves choices. Suppose every button needs different wording. Where would you start? What would you leave alone?

<details>
<summary>Compare your answer</summary>

Start with `updateButtons` and check the initial HTML labels too. Keep the storage key and park IDs stable. Try adding, reloading and removing a park. Changing the wording is a visible feature change. Extracting the existing wording into a helper while keeping every label identical would be a refactor. Only do that if it makes the code easier to follow.

</details>

**Try a prompt** · [Trace a workflow](../resources/quick-prompts.md#trace-a-workflow) · [Investigate unused code](../resources/quick-prompts.md#investigate-unused-code) · [Review responsibilities](../resources/quick-prompts.md#review-responsibilities) · [Refactor safely](../resources/quick-prompts.md#refactor-safely)

**Return to** [Workflow](05-workflow.md) · [Maintenance](maintenance.md) · [Context troubleshooting](agent-context.md)
