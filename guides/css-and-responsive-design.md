# Side path: CSS, styling libraries and mobile-first design

A page can work perfectly on a laptop and still make someone on a phone scroll sideways just to find the Save button. Styling is not only the color of a button; it affects whether a person can read, understand and use the app.

## What does CSS do?

On the web, **HTML** describes content and structure, **CSS** controls presentation and layout, and JavaScript can add behavior. A browser combines them to display the page. A style rule can say how large a heading is, how much space surrounds a card, or how elements arrange themselves.

A **responsive** design adapts to the available space and user needs. **Mobile first** commonly means starting with a layout that works at narrow widths, then enhancing it as more space becomes available. It doesn't mean ignoring larger screens, desktop users, keyboard users, or accessibility.

For a basic web page, this viewport setting belongs in the HTML `<head>`:

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

A small CSS example:

```css
/* One column is the default, including narrow screens. */
.parks {
  display: grid;
  gap: 1rem;
  grid-template-columns: 1fr;
}

/* Add a column when the viewport has enough space. */
@media (min-width: 40rem) {
  .parks {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
```

The **media query** applies its rule when the viewport is at least 40rem wide; that value is an example, not a universal phone/tablet boundary. Choose breakpoints where your content needs them. Flexbox and Grid can also adapt without a media query. CSS alone doesn't guarantee that a page is usable.

> **Pause and think:** If the cards fit a narrow screen, does that also mean the buttons can be used with a keyboard? What would you check separately?

## Do I need a styling library?

| Approach | What it provides | Trade-off |
|---|---|---|
| Plain CSS | Direct control with no additional styling library | You design and maintain the rules yourself; a good first project can be small. |
| Tailwind CSS | Utility classes that describe styles, with responsive variants | Quick composition for some teams; learn its conventions and keep class-heavy markup understandable. |
| Bootstrap | A CSS framework with layout tools and ready-made component styles | Useful starting patterns; customize them and verify behavior and accessibility for your design. |
| Component libraries | Reusable interface pieces, often for a specific UI framework | Check compatibility, accessibility, customization, dependency maintenance and what behavior you still need to test. |

A tool can supply a good starting point, but it doesn't choose readable words, guarantee accessibility, or make every interaction correct. Check its current setup and license, and avoid adding one just because an agent prefers it. Existing projects may already have a styling system; ask before adding another.

React Native uses JavaScript-based styling and native components rather than browser CSS stylesheets in the same way. It supports Flexbox with some differences from web defaults; consult [React Native's styling](https://reactnative.dev/docs/style) and [layout guide](https://reactnative.dev/docs/flexbox). Some libraries support multiple platforms, but do not assume web styles work unchanged in a native app.

Want to try a style change in your browser before editing the project? The [browser developer tools side path](browser-developer-tools.md) shows how to inspect a card and test a temporary change.

## Check the experience, not just the screenshot

Try your important task at a narrow width, a wider desktop width, and at browser zoom. Check on a real phone where possible. Can people read the text without horizontal scrolling? Are controls large and separated enough to use? Is keyboard focus visible, and can you reach and operate every control? Check meaningful images, labels, contrast, screen-reader use where possible, and error, loading and empty states. Automated tools help find some problems; they do not prove accessibility. Compare with [release and accessibility](08-release.md).

A browser's device emulator is useful for layout checks but doesn't fully replace testing on actual devices, browsers and assistive technologies.

For a broader review of your own page, try the [check a design prompt](../resources/quick-prompts.md#check-a-design).

## Try it: a crowded park card

Your three dog park cards look good on a laptop. On a narrow phone, the card extends beyond the screen and the button text is clipped. What should you ask the agent to inspect? How would you know it improved?

<details>
<summary>Suggested reasoning</summary>

Ask it to inspect the viewport setting, fixed widths, overflow and the actual card contents before changing code. State the expected behavior: no unintended horizontal scrolling, readable text and an operable button. Recheck a narrow and a wider viewport, keyboard focus and the real content after the change; try a real phone if available. Don't report a device test you didn't perform.

</details>

**Ask an agent:**

> Inspect this page for narrow-screen overflow. Identify the rules likely causing it and propose a small mobile-first change. Preserve the existing style and content. After a change, report the widths and interactions actually checked, plus anything you couldn't verify. Don't add a styling dependency without discussing it.

**Learn more:** [MDN responsive design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design) · [MDN media queries](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Media_queries) · [Tailwind responsive design](https://tailwindcss.com/docs/responsive-design) · [Bootstrap introduction](https://getbootstrap.com/docs/5.3/getting-started/introduction/).

**Return to:** [First project](first-project.md) · [Frameworks and libraries](frameworks-and-libraries.md) · [Mobile apps](mobile-apps-and-publishing.md).
