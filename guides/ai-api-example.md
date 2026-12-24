# Side path: Follow an AI request through a small program

You've seen a chatbot answer a question. What does the application actually send? Let's open the hood of a tiny fictional park assistant. You don't need an API account to read or run the first part.

**What you'll learn:** where the question, instructions, retrieved descriptions, model response and API key fit. The example uses JavaScript in a local terminal and a currently supported long-term support (LTS) version of Node.js. It is a teaching script, not a public web server.

[New to JSON? Follow a park listing first.](reading-code.md#what-the-two-computers-send-each-other)

## First, read the request

Imagine the visitor asks, "Which park has drinking water?" The application first finds a matching fictional description, then prepares two pieces:

```text
Instructions: Answer only from the provided park descriptions.
              If the information is missing, say you do not know.

Input: Question: Which park has drinking water?
       Park descriptions: Maple Meadow has a fenced play area and drinking water.
```

The instructions express the app's intent. The input supplies the particular question and retrieved data. Neither guarantees the answer will be accurate or prevents prompt injection; the app must still control access and check results. The model has not automatically read every file in your project.

## Run the search without an account

You need a copy of this repository and Node.js 20 or newer. New to finding a folder or running a command? Start with [terminal basics](terminal-basics.md). Open a terminal in the **repository root**, the folder containing its README. If you haven't used a terminal, your editor can open one; check the folder before typing. Run:

```bash
node examples/ai-park-demo/park-demo.mjs
node examples/ai-park-demo/park-demo.mjs "Where are shaded benches?"
node examples/ai-park-demo/park-demo.mjs "Where can I sit in the shade?"
```

The script prints the retrieved descriptions and the prepared request. **It does not call a model or use a key unless you add `--live`.** With the default question it should find Maple Meadow. The search compares exact words, so "shade" will not match "shaded": a useful example of retrieval missing relevant information. A match score is a count of shared words, not a confidence score.

Open [the script](../examples/ai-park-demo/park-demo.mjs). Find the fictional `parks` list, the small word-matching search, the `instructions`, and the `input`. The search ranks overlapping words, selects up to two matches and returns none when there are no matches. It does not create embeddings, build a persistent index or use a vector database. Search ties are sorted by name. It is intentionally limited; a production search needs appropriate evaluation and data handling.

### Compare two offline searches

![Cropped terminal output showing River Walk retrieved for the question about shaded benches, with three numbered labels.](../assets/park-search-match.png)

![Cropped terminal output showing no match for the question about sitting in the shade, with three numbered labels.](../assets/park-search-no-match.png)

The numbers mean the same thing in both images:

1. **Retrieved descriptions:** the first search finds River Walk; the second finds none.
2. **Question:** the words supplied to this search.
3. **Park descriptions:** the information prepared for the model. In the second image there is no matching description to supply.

Both examples ran offline; neither image shows a generated answer. The screenshots are cropped to remove the local file path; use the commands above from your own copy of the repository.


Here is an abbreviated transcript from the same script. You can compare it with your own output:

```text
Question: Where are shaded benches?
Retrieved descriptions: River Walk (score 2)

Question: Where can I sit in the shade?
Retrieved descriptions: none
```

The first query shares the words “shaded” and “benches” with the River Walk description. The second uses “shade” instead of “shaded,” so this intentionally simple search misses it. Scores are matching-word counts, not a measure of truth. Neither run calls a model.

## Optional: call a real model

This example uses the **OpenAI Responses API** as one concrete example, not a recommendation that it is the only provider. Follow the [current OpenAI quickstart](https://developers.openai.com/api/docs/quickstart) to create an API account and key, check your available model and current charges, and review the [API pricing](https://developers.openai.com/api/docs/pricing). A ChatGPT subscription and API billing are separate arrangements. A request sends the fictional question and retrieved descriptions to the provider and may incur charges.

Keep the key private: don't put it in the script, a repository, a browser or mobile bundle, a screenshot, or a chat. The commands below prompt you for the key without putting the key itself into the command text. Use a private terminal, and never enter a real key while screen-sharing. Choose a model available to your API account.

**Windows PowerShell:** Run these one at a time in the terminal at the repository root. When prompted, paste your key privately; the entry is masked. Replace only the model placeholder with a model available to you.

```powershell
$secureKey = Read-Host 'API key (input hidden)' -AsSecureString
$env:OPENAI_API_KEY = [System.Net.NetworkCredential]::new('', $secureKey).Password
$env:OPENAI_MODEL = 'YOUR_AVAILABLE_MODEL'
node examples/ai-park-demo/park-demo.mjs --live "Which park has drinking water?"
```

**macOS Terminal (zsh or bash):** Run these one at a time. When prompted, paste the key privately and press Enter; it will not be echoed. Replace the model placeholder.

```bash
printf 'API key (input hidden): '
read -rs OPENAI_API_KEY
export OPENAI_API_KEY
export OPENAI_MODEL='YOUR_AVAILABLE_MODEL'
node examples/ai-park-demo/park-demo.mjs --live "Which park has drinking water?"
```

The hidden prompt avoids placing the key in the typed command and ordinary shell command history, but the key still exists in the process environment and memory; this is not a secret manager. Avoid shared or recorded terminal sessions. Environment variables apply to this terminal and its child processes. Close the terminal when finished; revoke or rotate a key that was exposed. For a deployed web app, make model requests from trusted server-side code with a protected secret manager or environment; apply authentication, rate limits and authorization appropriate to the app.

In the script, `fetch` sends a JSON request to the provider's API. The authorization header carries the key; `model` selects the model, `instructions` describes the job, and `input` contains the question and search results. The program prints text returned in the response. A timeout, missing key or unsuccessful HTTP status produces an error instead of pretending there was an answer.

**What to expect:** the offline portion should retrieve Maple Meadow. A live answer might say Maple Meadow has drinking water, but wording and results can vary. Compare the answer with the displayed source; don't treat a fluent response as proof. Try a question about a swimming pool and see whether the answer admits the information is missing.

If the script reports missing settings, check both variable names in the same terminal. An HTTP 401 may indicate an invalid key; 429 can indicate a rate or quota limit; model access and billing can also affect requests. Check provider documentation for the actual error. Do not paste keys or full headers into an issue or a chat.

## Try it: evaluate the two halves

For "Where can I sit in the shade?", did the search select River Walk? If it didn't, does the model have enough information to answer? Try "Which park has a swimming pool?" Does the answer acknowledge the gap? Keep the retrieved descriptions, actual answer and any limitations in your notes; a single success doesn't prove reliability. Use the [park eval](../examples/park-assistant-evals.md) for more cases.

**Return to:** [How retrieval works](retrieval-and-rag.md) · [Build an AI app](building-ai-apps.md) · [Security and privacy](07-security.md).

