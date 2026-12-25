# Side path: What is all that red writing?

The first time a whole screen turns red it's tempting to copy the lot into a chat and hope for the best. Give me a minute before you do that. Somewhere in that small novel is usually a fairly useful clue.

Imagine you clicked **Show next park** and got this in the [browser console](browser-developer-tools.md).

```text
TypeError: Cannot read properties of undefined (reading 'name')
    at showPark (app.js:12:23)
    at nextPark (app.js:27:3)
```

The first line tells us JavaScript tried to read `name` from a missing value. The lines below it form a **stack trace**, a record of which functions led us here. Start with the first location in your own code. Open `app.js` and go to line 12, column 23. The column counts characters from the left, including the spaces that indent the line. The next line tells you who called `showPark`.

Suppose line 12 reads `return parks[index].name;`, indented by two spaces. Column 23 is where `name` begins, the piece JavaScript was trying to read. There are three parks. It works until you ask for the one after Oak Grove.

**Stop here.** Which two values would you inspect? What should the button do at the end of the list?

<details>
<summary>Give me a hint</summary>

The first park is number zero. What is the last valid index?

</details>

<details>
<summary>Walk through the diagnosis</summary>

Compare `index` with `parks.length`. If they're both 3, you've walked past positions 0, 1 and 2. Decide whether the last button should be disabled or wrap to the beginning. Check the first and last parks and try an empty list too. Hiding the error by returning a blank heading would leave the visitor wondering where the park went.

</details>

## When the answer is a number

In the Network panel, select the request that failed. An HTTP status is the server's response to that request. Read its message too.

| Status | First thing I'd check |
|---|---|
| 200 OK | Does the response actually contain what the page expected? |
| 400 Bad Request | Did I send the expected names and types? |
| 401 Unauthorized | Is the sign-in missing or no longer valid? |
| 403 Forbidden | Is this account allowed to perform that action? |
| 404 Not Found | Does the requested address match the file or route? |
| 429 Too Many Requests | Pause and check the service limits and any retry instructions. |
| 500 Internal Server Error | Find the matching server log entry if you have access. |

A request that never reached a server may have no HTTP status at all. Write down the action, the earliest relevant error and what you tried. Remove credentials, private paths and personal details before sharing an excerpt.

> I expected [outcome]. After [action] I saw [sanitized error]. Walk me through the first relevant line and ask me to predict one value I can inspect. Wait for my observation before suggesting a fix.

[MDN status reference](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status) · [Return to troubleshooting](when-stuck.md)
