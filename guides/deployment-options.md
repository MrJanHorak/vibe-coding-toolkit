# Side path: Choose a deployment platform for the job

Start with what needs to keep running, not the name of the host. A portfolio might need only files served to a browser. A multiplayer game may need an open connection. A media render might take longer than a browser should wait for a response. These are different jobs, even if they all start with a web page.

New to the difference between a local app, a preview and a deployed site? Start with [localhost and deployment](localhost-and-deployment.md), then return here to compare hosting choices.

Building an installable phone app? Take the [mobile apps and publishing side path](mobile-apps-and-publishing.md) for builds, store testing, and the difference between distributing the app and hosting its backend.

## Match the workload

| What you're shipping | What to look for | Examples to investigate |
|---|---|---|
| A portfolio, handbook, or static demo | Static hosting. Build or publish files; no per-user server code is needed. | [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages) for compatible static projects. Read restrictions before using it for a commercial app. |
| A site with short requests, such as a contact form or an invoice API with quick operations | Hosted functions or a managed web app. Put durable data in an appropriate separate store and check request and runtime limits. | [Netlify Functions](https://docs.netlify.com/build/functions/overview/) and [Vercel Functions](https://vercel.com/docs/functions/limitations). |
| An application server or realtime game you want to run as a web service | A managed web service or container host that supports your runtime and connection pattern. Check reconnects, idle behavior and how shared state works if you run more than one instance. | [Render web services](https://render.com/docs/web-services) and its [WebSocket guidance](https://render.com/docs/websocket); [Cloud Run services](https://docs.cloud.google.com/run/docs/overview/what-is-cloud-run) are another container option. |
| Video processing, bulk imports, or other work that should finish after the browser leaves | Run it as a bounded job or hand it to a worker; return a job ID and show progress separately. Decide what happens on failure or retry. | [Render background workers](https://render.com/docs/background-workers) and [Cloud Run jobs](https://docs.cloud.google.com/run/docs/execute/jobs). If measuring shows you need a GPU, check compatible regions, quotas and billing. [Cloud Run GPU documentation](https://docs.cloud.google.com/run/docs/configuring/services/gpu) illustrates those constraints for one service type. |
| A project that genuinely needs operating-system control | A VM or other infrastructure you manage. Choose it only if someone can patch it, configure the network, monitor it, and rehearse recovery. | Compare the ongoing work, not only the monthly instance price. A managed host may meet the real requirement with less administration. |

Providers overlap. A row is a starting point, not a promise that a plan supports your exact workload or that a feature is free. Hosting, authentication, and a database can be separate choices; check where the authorization rule actually runs before committing to a combination.

## Eliminate poor fits before comparing prices

First, write down the longest time an operation may take, whether it needs an open connection, and which state must survive a restart. Next, check the runtime and regional limits in current official documentation. Then find out what drives cost for your workload: requests, runtime, data transfer, database usage, or allocated resources. Know whether a budget control merely alerts you or actually stops spending. Don't connect billing just to experiment if you can test the decision locally.

Before release, verify a preview cannot write to production, check the important workflow, and make sure you can see errors without logging sensitive values. Decide who can roll back a build and how you'd recover data separately. The [release chapter](08-release.md) gives a fuller walkthrough.

If you expect a traffic spike, see [Design for growth without guessing](scalability.md) for what to measure and how to choose between a queue, more capacity, or accepting less work.

**Want help comparing these options for your project?** Use the [choose where to publish prompt](../resources/quick-prompts.md#choose-where-to-publish). Check current provider terms before deciding.

## Try it: Same website, two jobs

A web page accepts an invented clip and requests a render that can take several minutes. What would you compare before deciding where to deploy it? What would you measure before choosing GPU hosting?

<details>
<summary>Suggested reasoning</summary>

Treat the interactive page and render job as different workloads. Compare a static or small web front end plus a separate worker against a single managed service that can reliably run the job within documented limits. Plan where test inputs and outputs live, how the user sees progress, and what happens if a job runs twice. Benchmark representative clips on available hardware before spending anything. Compare end-to-end wait time, peak memory, and cost for a realistic number of renders rather than assuming a GPU will be necessary or cheaper.

</details>

[Estimate your monthly bill](project-costs.md) · [Connect a domain](internet.md)

**Return to:** [Architecture](03-stack.md) · [Release and recovery](08-release.md) · [Authorization options](authorization-options.md)
