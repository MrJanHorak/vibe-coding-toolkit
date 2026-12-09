# Design brief: how should using the app feel?

A design brief describes the experience people need, so you and an agent can make consistent choices about layout, styling and interaction. It is not only a collection of pretty colors. It also covers whether a person can read the page on a phone, use a keyboard and understand what happens when something fails.

Think of arranging a room: the paint matters, but so does whether a person can find the door and move around the furniture.

## How to use it

1. Copy the blank section into `DESIGN.md` in your project folder. Start with the people who will use the project and one task they need to complete.
2. Describe the feeling and practical needs in your own words. Link to reference screens only if they are useful and you may use them. Say what you want to learn from them instead of asking the agent to copy an entire site.
3. Mark decisions you haven't made **open**. A static page without forms may have no loading or submission state; record what applies.
4. Try the design at different widths and with a keyboard. Record which checks you actually performed. A responsive-looking screenshot isn't proof of accessibility.

## Words you may encounter

| Term | Meaning |
|---|---|
| Responsive layout / breakpoint | The layout adapts to available space. A breakpoint is a width or condition where a layout changes; choose one based on content rather than a list of device names. |
| Color token | A reusable name for a color choice, such as the color used for buttons. Contrast describes how easily content can be distinguished from its background. |
| Typography / spacing | Choices about readable text and the space around elements. |
| Component | A reusable piece of an interface, such as a park card or button. |
| Keyboard focus | The visible indication of which interactive element will receive keyboard input. |
| Empty, loading, error and success states | What people see when there is no content, work is underway, something fails or an action succeeds. |

For a practice page, use the [first dog park project](../guides/first-project.md) as the task and consult [CSS and mobile-first design](../guides/css-and-responsive-design.md) for a concrete exercise. You don't need a framework, fixed breakpoints or a full design system to begin.

## Blank brief: copy into your project

```markdown
# Design brief

- Audience / main task: [who uses it and what should they accomplish?]
- Desired feeling and references: [descriptive words, useful references and why]
- Layout at narrow and wider widths: [what should remain readable and usable?]
- Color and contrast: [known choices or open questions]
- Typography and spacing: [readability and spacing needs]
- Reusable components: [pieces used more than once, if any]
- Keyboard and focus: [interactive controls and visible focus, if any]
- Empty / loading / error / success: [which states apply and what should people see?]
- Mobile / assistive technology checks: [what will be checked and on which devices or tools?]
- Non-goals / open decisions: [what is out of scope or still undecided?]
```

This is a portable brief; tool-specific `DESIGN.md` formats may differ. Verify what your tool supports. **Check your draft:** Can someone follow the main task at a narrow width, identify applicable failure states and know what still needs testing?

**Next:** [CSS and mobile-first design](../guides/css-and-responsive-design.md) · [Browser developer tools](../guides/browser-developer-tools.md) · [Template guide](README.md).
