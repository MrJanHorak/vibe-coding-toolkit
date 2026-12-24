# Side path: Design for growth without guessing

Your photo tool works when you try it once. Then someone posts it in a busy group chat. The homepage still loads, but a render that took seconds now takes minutes, and people hit Submit again because they don't know what happened. Before buying a bigger server, find out which part is falling behind. More people visiting and more jobs finishing are not the same thing.

**Capacity** is how much work the current system can handle while still meeting an agreed standard. **Scalability** is how well you can increase that capacity without losing reliability or making the cost unacceptable. “Scales to thousands of users” is not a useful design claim unless you know what those users do, how often they do it, and how long they'll wait.

## Name the workload and the first bottleneck

Write down the most important action, a normal rate and a plausible burst, and what users should see when the service is busy. For a portfolio, serving static files from a content delivery network (CDN) may be enough. In a shared invoice tracker, the bottleneck might be slow data lookups or exhausted database connections. In a realtime game, it might be open connections or coordination between game servers. For media rendering, measure job duration, queue depth and how long the oldest job has waited.

Make a small table of measurements before changing the architecture:

| Signal | Question it helps answer |
|---|---|
| Work arriving | How many requests, connections, or jobs reached the service? Was the spike brief or sustained? |
| Time people wait | Are most requests fast while a few are very slow? Track more than an average; e.g., the 95th percentile is the time at or below which about 95% of observed requests finished. |
| Failures and refusals | Are requests failing, being refused because capacity is full, or being retried? Don't treat missing results as successes. |
| What is nearing its limit | Is the pressure on CPU, memory, database connections, an external API quota, or the job backlog? Watch cost alongside these signals. |

Start by measuring a representative workflow in an isolated environment with invented data and a modest, agreed ceiling. Increase the workload in small steps and stop at the agreed error, wait-time or spending limit. Record the workload, environment, measured results, and what differs from production. A local run is evidence about that setup, not a promise about launch traffic. Test only against isolated environments you control and components explicitly approved for that test.

## Let the evidence choose the change

- **Slow or repeated reads:** look at the actual query and how much data the browser receives. Smaller pages and an index for a measured slow lookup can help. Cache public content first if it makes sense. A cache avoids repeating some work, but private results need correct access isolation and a plan for stale data.
- **Heavy work that can wait:** put a bounded queue between incoming requests and workers. A queue absorbs some bursts; it doesn't create extra processing capacity. Show “queued,” give people progress, and define what happens when the queue is full. Verify that restarting or retrying a job doesn't duplicate an effect the user expected once.
- **More simultaneous web requests:** adding resources to one server or running more copies can help if the web tier is the bottleneck. More copies don't fix a shared database that's already full. Before adding copies, decide which state needs to be shared and keep the total database connections and external requests within safe limits.
- **More demand than you can safely serve:** keep the critical flow available if you can. Pause an expensive optional feature, limit how much new work you accept, or clearly refuse new jobs for now. Avoid telling everyone to retry immediately. Know which controls limit cost and which only alert you.

A managed platform's autoscaler follows its own signals and limits. It doesn't know your release target or make the database and other services expand with it. [Cloud Run's autoscaling documentation](https://docs.cloud.google.com/run/docs/about-instance-autoscaling) is one example of why you should check what the platform actually measures.

## Try it: The five-minute burst

A worker pool finishes 10 invented render jobs per minute. For five minutes, 20 jobs per minute arrive. Start with an empty queue and assume a steady processing rate, no retries, and no variation between jobs. After the five minutes, assume new arrivals stop. Roughly how many jobs are waiting or still being processed? How long will it take to finish them? What would you do if new users need a result in two minutes?

<details>
<summary>Suggested reasoning</summary>

About 100 jobs arrive and 50 finish, so about 50 are unfinished. With no new arrivals it takes about five more minutes at 10 per minute. Real work will vary, so measure actual queue wait rather than promising five minutes. If two minutes matters, keep a shorter queue, offer a clearly delayed option or decline new work you can't finish in time. Add worker capacity only after checking that the worker pool is the limit and that the storage, database and budget can support more workers. Sending users back to the Submit button would make the problem worse.

</details>

An architecture decision can be that small: write the workload, the acceptable wait, the measurement that would justify a change, and what the app does when it reaches the limit. Don't start with a rewrite for a traffic spike that hasn't happened.

**Sources:** [Google SRE on monitoring](https://sre.google/sre-book/monitoring-distributed-systems/) and [handling overload](https://sre.google/sre-book/handling-overload/); [Microsoft's queue-based load leveling pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling).

**Return to:** [Choose a deployment platform](deployment-options.md) · [Architecture and tools](03-stack.md) · [Release and recovery](08-release.md)
