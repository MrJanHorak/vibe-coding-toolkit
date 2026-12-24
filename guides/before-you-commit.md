# Side path: Before you get too comfortable

I have a habit of keeping the little Allen wrench that comes with a piece of furniture. Years later I have a drawer full of them and absolutely no idea which one goes with the bookcase.

When an agent adds a package, I'd like to know which bookcase it belongs to.

## What did we just install?

A **dependency** is something your project relies on. A package manager such as npm can fetch it and the other packages it needs. In a typical npm project, `package.json` declares what you asked for and `package-lock.json` records the resolved dependency tree. Commit the lockfile for your app so a teammate can reproduce the install with the same tool. Other ecosystems use different filenames.

Imagine we ask for alphabetical park listings and get a new sorting package, a large lockfile change and one line of application code. A long diff alone doesn't tell us the package is bad. Ask which feature needs it, whether the language already provides it and what the update will cost to maintain. Check the actual publisher and package name before running anything.

**Try it.** The agent suggests installing a framework to change the heading on your static page. Which existing file would you open first?

<details>
<summary>Where I'd start</summary>

Find the heading in `index.html`. For this job a text editor is quite sufficient. When you do need a package, keep the update separate from feature changes and repeat the affected checks.

</details>

## Can I take my work with me?

Picture your host changing its prices next month. Before building much more, try a small move while it's still inexpensive to change your mind.

1. Export a practice project. Check whether the download contains editable source, a finished page or only a link to the provider.
2. Try running it in a new folder using just your written instructions. Record missing services, settings and build tools. Keep credentials out of the export.
3. If there's a database, export fictional records and attachments. Import them into an empty test environment. Check counts, relationships, ownership and who can see what. Sign-in accounts may need a separate migration.
4. Keep the original available while you compare the two. Write down what you couldn't move and what that would cost you.

A copy of the shortlist's HTML won't bring along the choices stored in your browser. If that surprised you, [follow a choice](park-shortlist.md) before you trust an export.

[npm lockfiles](https://docs.npmjs.com/cli/v11/configuring-npm/package-lock-json) · [Package safety](common-app-security.md) · [Return to choosing tools](03-stack.md)
