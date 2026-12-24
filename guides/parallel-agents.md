# Side path: Two helpers, one project

Suppose one helper renames River Walk while another writes a test that looks for River Walk. Both can finish their assignments and leave you with a failing test.

**Start with one editor and one reader.** Give both the same saved version. Ask one to improve the fictional descriptions and the other to list the checks a visitor would make. Keep the reviewer read-only. You can play both roles on paper.

| Before starting | When the work comes back |
|---|---|
| Record the starting commit or saved copy | Check which version each helper actually used |
| Agree on the names and IDs that must stay stable | Compare the files, including new files |
| Give each helper a separate task and a stopping point | Apply one change at a time and test the combined result |

If both need to edit, use independent practice copies or separate branches in separate working folders. A [Git worktree](https://git-scm.com/docs/git-worktree) lets you check out another branch in another folder. A shared database, paid API or deployment account can still affect both sessions. Use isolated test data and check background tasks, spending limits and how to stop each run before stepping away.

**Your call.** One helper changes the shortlist ID from `river` to `riverside`. The other improves the wording. The files merge cleanly. What might a returning visitor lose?

<details>
<summary>Check your prediction</summary>

The [shortlist code](../examples/park-shortlist/app.js) filters saved IDs against the current buttons. A saved `river` selection can disappear. Keep the ID stable for a wording change. Test by saving a choice before the update and reloading afterward in the same browser and origin.

</details>

**Return to** [Agent workflow](05-workflow.md) · [Review a diff](git-and-diffs.md)
