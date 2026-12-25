# Side path: Reading code when you wouldn't know how to write it

If I handed you a recipe in German, I could probably help you through it. If I handed you a recipe in English and you had never cooked before, we might still have to have a little conversation about what on earth it means to fold in the eggs.

Code has that same problem. You can read every word on the screen and still have no idea what the instructions ask the computer to do. Let's start with a question you can answer as a human. Should this park appear in our guide?

## Start at the bottom

```js
const park = { name: "River Walk", listed: true };

function labelFor(place) {
  if (place.listed) {
    return place.name;
  }
  return "Listing unavailable";
}

const heading = labelFor(park);
```

Find `labelFor(park)` on the last line. That's where we ask a **function**, a named set of instructions, to do its job. Follow the name up to the instructions. Inside them, `place` is the local name for the park we handed over.

| What you see | What I'd ask |
|---|---|
| `const park` | What value did we give this name? |
| `place.listed` | Which piece of information are we looking up? |
| `if` | Which way will we go if that's true? |
| `return` | What answer goes back to the caller? |
| `const heading` | Where do we keep that answer? |

The function stops at the first return it reaches. Here, `heading` holds “River Walk”. Nothing has put that on the screen yet. If you see `import` in another file, some of the recipe lives elsewhere. Follow the named import and its path before asking the agent to write another copy.

**Try it.** Set `listed` to `false` in your head. Which line supplies the answer now? Does that remove the park from the database?

<details>
<summary>Trace my answer</summary>

The condition fails, so we skip the first return and get “Listing unavailable”. We haven't changed any stored record. We haven't even connected to a database. A label also can't keep private information out of a visitor's browser.

</details>

## What the two computers send each other

Imagine the server sends this text. **JSON** is a format for writing down data so another program can read it.

```json
{
  "parks": [
    { "name": "River Walk", "listed": true, "benches": 2 },
    { "name": "Oak Grove", "listed": false, "benches": null }
  ]
}
```

The braces group named values into an **object**. The square brackets hold a list, called an **array**. JSON uses double quotes for names and text. Numbers and the values `true`, `false` and `null` go without quotes. In this example we've agreed that `null` means nobody has counted the benches yet.

Once JavaScript has parsed that text into an object called `data`, `data.parks[0].name` gives you River Walk. Counting starts at zero, because apparently we needed one more thing to remember.

**Before you peek**, what does `data.parks[1].benches` give you? Would you tell a visitor there's nowhere to sit?

<details>
<summary>Check your answer</summary>

You get `null`. Zero would be an actual count. And `"false"` is text, which JavaScript treats as true in a simple condition because the string isn't empty. Check the type of the value as well as its spelling.

</details>

[MDN on JSON](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/JSON) · [Read a real API example](ai-api-example.md) · [Read an error](reading-errors.md) · [Return to foundations](01-foundations.md)

**Next:** [Fix five things in the park repair shop](debugging-playground.md).
