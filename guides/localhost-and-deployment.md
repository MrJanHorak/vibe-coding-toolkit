# Side path: Localhost, previews and deployment

You've built a page, opened it on your laptop and proudly send a friend `http://localhost:3000`. They click it and see an error—or something completely different. You haven't necessarily broken anything. **Localhost means “this device”**: on your laptop it points back to your laptop; on your friend's phone it points back to their phone.

This is a very understandable mistake. The link looks like a web address because it is one. What matters is *where that address points from the device opening it*.


## What stays where?

```mermaid
flowchart TD
    Local["Local project files"] --> Browser["Browser on your device"]
    Published["Published site files"] --> Visitors["Visitors' browsers"]
    Published --> Data["Separate stored data, if used"]
```

The browser on your device can show your local files. Publishing puts a chosen version somewhere visitors can reach; changing your local files doesn't automatically update it unless your deployment process does so. A separate data store may hold user records and is not necessarily included in either set of files. This is a simplified map; some sites have no database, and a published application may have several services.

## Picture the difference

```mermaid
flowchart TD
    A["Your computer: localhost"] --> B["Your locally running app"]
    C["Friend's device: localhost"] --> D["Their own device"]
    E["Both browsers"] --> F["A shared hosted address"]
```

The first two arrows point to different devices. A shared hosted address can be reached from both devices only when the app is deployed and its network and access settings allow them in.

> **Pause and think:** If you open `localhost:3000` on your phone, which device is “local”? Try answering before continuing.

## Read the address

In `http://localhost:3000`:

- `http://` describes how the browser communicates with a web server.
- `localhost` names the same device that opens the link. `127.0.0.1` is a common IPv4 loopback address that also points to that device.
- `:3000` is a **port**: a number identifying a particular service on that device. A different project may use another port.

A browser can show a local HTML file directly using a `file://` address, as in the static dog park exercise. Other projects need a local development server: a program that stays running, serves the app and prints an address. The editor displays the files; the server provides the running app; the browser displays what it receives.

When the local server stops, that local address usually stops serving the app. A local app might still connect to a remote database or API: **local code does not guarantee local data**. Check your environment settings and credentials before testing actions that write records.

If you're wondering what a server actually does, explore [what is a server?](what-is-a-server.md), then return here.

## Three places you might see your app

| Place | What it means | Who can see it? |
|---|---|---|
| Local | Code runs on your own computer, perhaps at localhost. | Usually only that device through localhost. A separate local-network address or tunnel may deliberately expose it; check the configuration. |
| Preview | A review copy provided by a hosting service or browser workspace. | Depends on the provider's actual sharing and access settings. A preview is not automatically private or isolated from real data. |
| Production | The version intended for people to use. | Depends on its access controls; a deployed site can be public or private. |

A **deployment** puts an application version into an environment where it can run or be served. Hosting provides the service that makes it available. A public deployment can have a shareable internet address, but deploying alone doesn't make it safe, accurate, or ready for real users. A GitHub repository stores and shares files; it is not automatically a running website.

## Try it without publishing

1. Open a simple `index.html` file from your practice project in a browser. Look at the address. It may start with `file://`; that path identifies a file on your computer.
2. If your project already has a documented development command, run only that verified command from the right folder, then open the address it prints. Don't invent a command or install a package just for this exercise. If you have no server, the local file is enough for this step.
3. Write down what you see: the address, the project or folder you intended to open, and whether a server is running. Do not send private file paths, credentials or sensitive screenshots to others.
4. Imagine opening that same `localhost` address on someone else's device. It points to their device, not yours. A copied `file://` path likewise refers to their filesystem.

For a real collaboration test, use a preview or deployed URL only after checking who can access it, whether its data and credentials are isolated, and whether the content is appropriate to share. Some products provide temporary tunnels or local-network sharing; these intentionally expose a service and require their own access and security decisions.

## From local to shareable

For the fictional dog park page, choose a static host using the [deployment options guide](deployment-options.md). Check the provider's current instructions and costs. Decide which repository and branch will be deployed; use fictional information and avoid secrets. Follow the host's setup to publish, then open the resulting provider URL in a separate browser session and verify the actual contents. If possible ask a trusted person to try it.

If the live site is old or broken, compare the deployed commit or version, build logs and environment settings with your local project. A successful local page doesn't prove the latest deployment succeeded; a public URL does not prove that the correct version or database is in use.

**Try it:** Your friend says `http://localhost:3000` doesn't work. What would you tell them, and what would you verify before sharing an alternative?

<details>
<summary>Suggested answer</summary>

“Localhost points to your own device, so that link doesn't reach the app running on mine.” If I want to share a preview or deployment, I'll first check its URL, access settings, content, version and data isolation, then test it from a separate session. I won't assume that a preview is private or uses a separate database.

</details>

**Further reading:** [MDN: setting up a local testing server](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Tools_and_setup/set_up_a_local_testing_server) and [MDN: installing basic software](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup/Installing_software).

**Return to:** [Foundations](01-foundations.md) · [First project](first-project.md) · [Deployment choices](deployment-options.md) · [When you get stuck](when-stuck.md).
