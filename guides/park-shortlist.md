# Practice project: Remember a park on one device

You've built or examined a fictional dog park page. Let's add one small behavior: a person can select a park and see that choice again after reloading the same browser.

This is a practice project with **invented data**. It uses browser storage on one device. It has no accounts, server database, reviews, public sharing or syncing. People who can access that browser profile may be able to see or change its stored data. Don't put sensitive information in it.

## What you need

A copy of this repository, a text editor, a desktop browser and a currently supported long-term support (LTS) version of Node.js. The tiny included server uses Node's built-in modules; it doesn't need a package install, account or external service. Need help opening a terminal in the folder? See [terminal basics](terminal-basics.md).

In your file manager, open your local copy of the repository, open `examples`, and copy the `park-shortlist` folder to a separate practice location such as Documents. Open **that copied folder** in your editor. Keep the original unchanged so you have a reference. In the terminal, confirm you are in the copied folder, then run:

```text
node server.mjs
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) on the **same computer**. This local address is not a public sharing link. Leave the terminal open while using the page; press Ctrl+C in it to stop the server. If port 8000 is in use, stop and find the existing service or adjust the practice server's port after understanding the change. Never stop an unfamiliar process blindly.

## Follow one choice

**Before you click**, predict what will happen on reload, after restarting the server and on a different device. Come back to your guesses after step 6.

1. Read the page and confirm the three parks are fictional.
2. Select **Add Maple Meadow to shortlist**. The button changes to **Remove Maple Meadow from shortlist**, and the status line says Maple Meadow was added.
3. Reload the page. Does Maple Meadow still show as selected?
4. Remove it, reload and check that it stays removed.
5. Tab to a button and check that focus is visible; use Enter or Space to operate it. Try a narrow window too.
6. Stop the server, restart it and reload the page in the same browser profile. What still appears?

If storage is unavailable or saving fails, the page reports that the change is only for the current visit. An error message or persistent selection is evidence of what happened in this browser, not proof of sync or privacy.

## Look behind the button

Open `index.html`, `style.css` and `app.js` in your editor. HTML describes the content and buttons, CSS styles them, and JavaScript reacts to a click. The script reads selected identifiers from `localStorage`, updates the button, and tries to write the selection back. The script also catches storage failures and displays a status message.

```mermaid
flowchart TD
    Click["Select a park"] --> UI["Update the button"]
    UI --> Store["Try browser storage"]
    Store --> Result["Show saved or unable to save"]
```

Browser storage belongs to a browser profile and origin. A different browser, profile, port, device, private session or cleared site data may show a different or empty shortlist. Some browsing modes remove data when the session ends. A local file URL can behave differently from a local server; this exercise uses the server for a consistent origin. The server serves the page; it does **not** store the shortlist.

## Try a small change

Add a fourth invented park in the HTML by copying one of the existing list items and giving its button a new `data-park` value. Before reloading, predict whether the JavaScript will need to change. (Hint: look at how `parkName` finds the name for each button.) Then check your prediction. Review what changed, test adding and removing the new park, and recheck an original park. If an agent helps, ask it to explain the code and propose the change before editing.

> My fictional shortlist currently remembers choices in one browser. Help me add [invented park] and explain which files and checks need to change. Keep storage local, preserve the existing three parks and accessibility behavior, and don't add accounts, packages or external services. Explain your plan before editing.

**Record your result:** What did you change? Which checks did you actually run? What happens on another browser profile? If you didn't test it, say so.

**Explain it to a friend.** Why can restarting the server leave your choice intact? Point to the lines in `app.js` that save and read it. Then explain why sending a friend the page wouldn't send them your list.

## What would change for sharing?

For one person's local shortlist, browser storage may be enough. If someone wants the same selection across devices, or different people need separate private choices, decide how identity, persistent shared storage, access rules, recovery, cost and maintenance will work. A database by itself doesn't enforce the right permissions. Work through [architecture](03-stack.md), [data](04-data.md) and [security](07-security.md) before introducing real accounts or private information.

**Check yourself:** Does a changed button prove the choice survives reload? Does a successful reload prove another account cannot see the data? Why doesn't a local URL work on a friend's device?

<details>
<summary>Suggested reasoning</summary>

A button change shows the interface updated; reload tests whether this browser restored the saved choice. It does not show cross-account privacy or sync. The local address refers to the device opening it. We have not built accounts or a shared database in this exercise.

</details>

**Further reading:** [MDN: localStorage](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage) explains browser storage and its limitations. The [Node.js HTTP documentation](https://nodejs.org/api/http.html) describes the server API used by this practice example.

**Next:** [Build something that matters to you](your-own-project.md).

**Return to:** [First practical project](first-project.md) · [Localhost and deployment](localhost-and-deployment.md) · [When you get stuck](when-stuck.md).
