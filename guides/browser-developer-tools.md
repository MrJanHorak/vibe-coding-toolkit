# Side path: Use browser developer tools to explore a design

Imagine you are looking at your dog park page and one card is much wider than the screen. You could ask an agent to guess what is wrong, or you could point to the card and investigate what the browser is actually displaying. **Browser developer tools**, often called DevTools, let you inspect a page, try visual changes and observe how the browser responds.

Think of them as a magnifying glass and a sketchpad for a page. You can experiment with the version in your browser and decide what to change in the project. Looking at a page this way does not automatically change the version other people see.

## Before you start

Use a practice page you control with fictional information, such as the [first dog park project](first-project.md). You need a desktop browser; Chrome, Edge and Firefox have similar tools, although their panel names and layouts differ. A browser displaying a page can inspect it whether it was opened from a local file or served by a local server.

**Keep private information private.** Network requests, console messages, screenshots and browser storage can contain session cookies, tokens, private URLs or customer data. Use a practice session and redact sensitive details before sharing. Don't paste code into the Console just because a stranger or an agent asks you to; understand it first. Inspecting the client side does not grant permission to access another person's private data.

## Open the tools and find an element

1. Open your practice page in a desktop browser.
2. Right-click a visible heading or park card and select **Inspect** or **Inspect Element**. DevTools opens, usually beside or below the page, with the selected item highlighted.
3. Look for the **Elements** panel in Chrome or Edge, or **Inspector** in Firefox. It shows the browser's current page structure, called the **DOM**. The DOM can differ from the original HTML file because scripts can change the page after it loads.
4. Hover over different entries in the structure and notice which part of the page highlights. Select a heading, then find its CSS rules in the **Styles** or **Rules** area. You can also use the element-picker icon in DevTools to select an item directly from the page.

On Windows and Linux, `Ctrl+Shift+I` commonly opens DevTools; on a Mac, `Cmd+Option+I` commonly does. Right-clicking and choosing Inspect is a reliable starting point; browser settings and shortcuts can vary. You can close DevTools with its close button when finished.

> **See it in a real browser:** [Chrome's Inspect mode walkthrough](https://developer.chrome.com/docs/devtools/inspect-mode) shows an element highlighted on a page. Look for the selected element and the associated styles; the buttons and layout may differ in your browser.

![Chrome DevTools beside a fictional park guide, showing the page structure and CSS styles](../assets/browser-devtools-park-guide.png)

**Find your bearings:**

1. The practice page as it appears in the browser.
2. The Elements panel, showing the page structure (the DOM).
3. The Styles area, showing CSS for the selected body element.

Your browser may arrange these panels differently.

## Try a temporary design change

1. Select the practice heading and locate a visible rule for it in Styles or Rules. If there isn't an obvious rule, use the editable `element.style` area in Chrome or Edge (Firefox offers a similar element style area).
2. Add or edit a property such as `color: #245c53;`. Press Enter and watch the heading change. Try `font-size: 2rem;` or another small adjustment, then note what you observe.
3. Look for the source filename and line number shown beside a rule when available. They can help you locate the rule in your project. A struck-through rule may be overridden or inactive; inspect the active or computed value before assuming which rule controls the result.
4. Refresh the page. In the usual inspection workflow your temporary edits disappear. Some DevTools features can save or override local files, so check whether you deliberately enabled those capabilities.

**To keep a change**, update the appropriate source file in your editor, save it and reload the practice page. Review the diff and run your checks. If an agent helps, describe the selected element, the property, the value you tried and the observed result; ask it to find the appropriate source rule instead of assuming DevTools has saved your project.

> **A useful pause:** Before changing your source files, write down the element, CSS property, value and what you observed. That note is also useful if you ask an agent for help.

## Explore spacing with the box model

Select a park card and look for the **box model** diagram in the Styles, Computed or Layout area. A useful starting picture is: content in the middle, **padding** inside the border, and **margin** outside it. Borders, sizing rules and layout also influence the final result.

Try adjusting a padding value temporarily. Does the space between the card's text and its edge change? Try a margin and compare. If the card is too wide, inspect its width and its parent's layout; changing padding alone might not solve the overflow. Refresh to discard ordinary temporary experiments.

## Check a narrow screen

![Chrome DevTools device toolbar displaying a narrow preview of the fictional park page](../assets/browser-devtools-responsive.png)

**In this narrow-screen view:**

1. The device toolbar and its dimension controls sit above the preview.
2. The preview shows the page at the selected narrow width.
3. The Elements panel still shows the page structure.

This practice page lacks a viewport meta tag, so it appears scaled down: a useful clue to investigate, rather than a finished mobile design.

In Chrome or Edge, look for **Toggle device toolbar** in DevTools; in Firefox, use **Responsive Design Mode**. Set a narrow viewport and then a wider one. Resize between them and look for:

- Text or buttons clipped at the edge, or unintended horizontal scrolling.
- Content that overlaps, disappears, or becomes hard to read.
- Controls with enough room to use; visible keyboard focus and understandable labels.
- Empty, loading and error states as well as a successful screen.

The emulator is a helpful approximation, not proof of how the page works on every physical device. Browser zoom, operating-system settings, touch behavior and assistive technology still deserve appropriate testing. See [CSS and mobile-first design](css-and-responsive-design.md).

## If an interaction fails

The **Console** can show errors and diagnostic messages; the **Network** panel shows requests the browser observes. For a practice app, open Network before repeating a safe action and look at the request's status and timing. A failed request can narrow the investigation, but it does not by itself explain the root cause. Avoid repeating actions that could create records or send messages.

For example, “I clicked Save on a fake record and saw a failed request in this test session” is an observation. “The database is definitely broken” is a hypothesis that needs more evidence. Before sharing details, remove credentials, cookies, personal data and private URLs. Do not copy entire request headers or payloads into a public issue.

## Try it: improve the fictional park card

Pick a card in your local practice page. Inspect it, temporarily change one spacing or color value, and compare the result at narrow and wider widths. Write down:

1. Which element and rule did you inspect?
2. What temporary change did you try, and what did you actually observe?
3. Where would you make a lasting project change?
4. Which device, browser, accessibility or interaction checks remain untested?

<details>
<summary>One possible answer</summary>

“I inspected the park card's padding in Edge, tried a larger value and saw more space inside the card. I would find the corresponding CSS rule in the project, edit and save it, review the diff, then retest. I only used a desktop browser's narrow viewport; I have not checked a physical phone or screen reader.” Your actual outcome may differ.

</details>

**Ask an agent:**

> I inspected [element] in [browser] at [viewport]. I tried [property and value] and observed [result]. Please locate the relevant project styles, explain a small durable change and any side effects, and tell me what checks you would run. Don't add a styling dependency or change unrelated screens without asking.

**Further reading:** [MDN's DevTools overview](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Tools_and_setup/What_are_browser_developer_tools) · [Chrome: inspect an element](https://developer.chrome.com/docs/devtools/inspect-mode) · [Edge: viewing and changing CSS](https://learn.microsoft.com/en-us/microsoft-edge/devtools/css/) · [Chrome: device mode](https://developer.chrome.com/docs/devtools/device-mode).

**Return to:** [CSS and mobile-first design](css-and-responsive-design.md) · [First project](first-project.md) · [Testing and debugging](06-verification.md) · [When you get stuck](when-stuck.md).
