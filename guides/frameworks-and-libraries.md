# Side path: Frameworks, libraries and choosing a stack

You describe your dream app to an agent and it suggests React, Next.js, Django and a database. Are all of those required? Are they alternatives? Before you say yes, ask what job each piece would do.

Think of building a shed. You could cut every board yourself, use a kit with parts you assemble, or follow a larger construction system with a prescribed layout. All can work. A kit can save effort and make some choices for you, but you still need to understand the shed you are trying to build—and read the instructions before asking a jackhammer to help with the windows.

## First, the vocabulary

- A **programming language**, such as JavaScript or Python, is used to write instructions for a computer. HTML describes a web page's content and structure; CSS describes its presentation.
- A **library** is reusable code you can call to help with a particular job. **React** is a JavaScript library for building user interfaces from components—reusable pieces such as a search box or listing card.
- A **framework** provides conventions and tools for organizing a larger application. **Next.js** is a React framework; it uses React and adds capabilities such as routing and server-side features. **Django** is a Python web framework with tools for building server-side applications.
- A **runtime** executes code. A browser runs JavaScript in the browser; Node.js is one runtime for running JavaScript outside the browser. Python code needs a Python runtime.
- A **database** stores and retrieves data; a framework isn't automatically the same thing as its database. Hosting is where an app or its services run or are served. See [what is a server?](what-is-a-server.md).

These categories overlap in practice. A framework can include libraries, and products use the terms differently. Focus on the responsibility rather than winning a vocabulary contest.

## How the named choices fit

| Choice | Main role | A reasonable use | What you still need to decide |
|---|---|---|---|
| Plain HTML, CSS and JavaScript | Page structure, styling and optional behavior in a browser | A small static park directory or first experiment | Whether it needs persistence, access controls or more complex interactions later |
| React | JavaScript library for building user interfaces | An interactive interface with reusable components and changing state | How pages are served, where data lives, and where trusted access checks occur |
| React Native | Framework for building native interfaces using React concepts | A mobile app for Android and/or iOS | Device capabilities, platform-specific testing, build and release steps |
| Next.js | React framework for web applications | A React project that benefits from its routing, rendering or server-side capabilities | Which features need a server at runtime, how to deploy and secure them, and what the platform costs |
| Django | Python web framework, commonly used for server-side applications | A data-driven app where Python and its built-in application tools are a good fit | Data model, authorization, deployment, production configuration and which interface approach to use |

For an installable phone app, [React Native](https://reactnative.dev/docs/environment-setup) is another option; it shares React concepts, but its native components and styling differ from the web. The React Native documentation recommends considering a framework such as Expo for new projects. See [mobile apps and publishing](mobile-apps-and-publishing.md) before choosing a distribution route.

React and Next.js are not either/or: Next.js uses React. Django can render HTML itself; it can also provide an API to a separate frontend such as React, but a separate frontend adds integration work and is not mandatory. A Next.js app and a Django app are alternative approaches for some needs; they can also work together if there is a specific reason. None of these choices automatically makes an application secure or ready for real users.

Other valid options include Vue or Svelte for interfaces, and Express or Flask for server applications. You don't need to learn them all. The best starting point depends on the work, your existing experience and the support you can get—not a universal winner.

## Match the project to the job

**A public event page:** Plain HTML and CSS could be enough. There's no need to add a database just to display a schedule. If the event information changes, someone still needs a way to update and republish it.

**An interactive dog park filter:** If the list is small and fictional, browser-side JavaScript may be enough. React becomes worth considering if reusable interactive parts and state make the interface easier for *you* to maintain. A filter alone doesn't prove you need a backend.

**An invoice tracker with separate accounts:** Both a Django application and a Next.js-based application could be part of a suitable design. Start by writing down how identity is verified, where ownership is enforced, how data is stored, and how recovery works. Compare the language and deployment model you can support. A React interface by itself doesn't establish those protections.

These are examples, not mandatory stacks. Start with one small user outcome, compare one or two plausible approaches, and write down why your choice fits. A hosted backend can also provide data and identity services; its policies and configuration still need review.

## Questions to ask before agreeing to a recommendation

1. What specific need does each technology meet? Which pieces can we leave out for this first version?
2. Which language and runtime does it use, and what must I learn or install?
3. What runs in a browser, on a server or in a managed service? Where is sensitive access enforced?
4. How will I run it locally, test it, deploy it and understand failures?
5. What are the hosting requirements, current costs, export options and ongoing updates?
6. If I already have a project, what is the cost and risk of changing its stack?

Ask an agent to make the options concrete:

> For my [small user outcome], compare plain HTML/CSS/JavaScript, a React-based approach and a Python/Django approach where relevant. Identify what each part would do, the smallest useful first version, where access and data would live, and the learning and maintenance trade-offs. Label assumptions. Don't install packages or choose a paid service.

## Try it: choose less first

You want to show three fictional dog parks with their names and descriptions. There are no accounts, reviews, saved preferences or live data. Would you start with Django, a Next.js app or a static page? Name one reason and a requirement that might cause you to reconsider.

<details>
<summary>Suggested reasoning</summary>

A static page is a reasonable starting point: it meets the described need with few moving parts. A reader might still choose another approach to practice a particular framework. If people later submit reviews, revisit storage, access, moderation and deployment before adding that feature. Adding React, Next.js or Django does not by itself solve those questions.

</details>

**Learn more:** [React's quick start](https://react.dev/learn), [Next.js documentation](https://nextjs.org/docs), [Django's tutorial](https://docs.djangoproject.com/en/stable/intro/tutorial01/), and [MDN's server-side introduction](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/First_steps/Introduction). Product details and versions change; use the documentation matching the version you actually choose.

**Related:** [CSS and mobile-first design](css-and-responsive-design.md) · [Mobile apps and publishing](mobile-apps-and-publishing.md).

**Return to:** [Choose tools and architecture](03-stack.md) · [What is a server?](what-is-a-server.md) · [First project](first-project.md).
