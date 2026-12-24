# Side path: Congratulations, your free app is popular!

You built a little park guide for yourself and a few friends. Somebody shared it. Then somebody else shared it. By the time you get around to checking, ten thousand people have used it.

I imagine I'd be quite excited. I'd also be looking for the password to my billing dashboard.

## Do you need to build that part yet?

Before paying for a chatbot, ask a dog owner to show you how they chose a park last weekend. What information did they struggle to find? Give them three sample listings and watch. If all they need is a “fenced area” filter, try that first. You've just learned something useful without paying for a single model request.

## Work out a month on paper

These are invented prices in US dollars. Assume no free allowances, taxes or minimum charges beyond those shown. One visitor makes two visits a month. One in four visits starts a chat. A chat uses three model calls.

| Item | Fictional monthly price or usage |
|---|---|
| Hosting and database | $12 and $8 |
| Files kept in storage | 20 GB at $0.05 per GB |
| Data sent to visitors | 2 MB per visit at $0.10 per GB, using 1,000 MB per GB |
| AI | $0.004 per call, a simplified average |
| Email | 1,000 messages at $0.001 each |
| Monitoring | $3 |

**Your turn.** For 10,000 visitors, how many calls will you pay for? What's the total bill? What changes if every chat makes six calls instead?

<details>
<summary>Start with a hint</summary>

Start with visits, then count chats, then calls. The number of people who opened the site is a poor estimate of how often the app called a model.

</details>

<details>
<summary>Compare your figures</summary>

20,000 visits give us 5,000 chats and 15,000 calls. That's $60 for AI. The visits transfer 40 GB, costing $4. Add $20 for hosting and database, $1 each for files and email and $3 for monitoring.

**The total is $89.** Six calls per chat doubles the AI portion to $120 and brings the total to **$149**. Only one line doubled.

</details>

## Now price your own idea

For each service write down its billing unit, expected amount, busy-month amount, included allowance and overage rate. Check the provider's pricing page. A token is a piece of text a model processes. Input and output can have different prices. Include retries, large uploads, logs, backups and annual costs such as a domain renewal.

Decide who gets an alert and what the app will actually do when the money runs out. If your budget is $100, an email telling you that you've spent $149 is a fairly expensive way to learn how email works.

For the park guide, count usage on the server, limit requests, avoid repeating identical public searches where the data is still current and keep the listings usable when chat is paused. Test that fallback with a pretend limit. Check whether you can export the listings before committing to a host.

[Choose a host](deployment-options.md) · [Plan for growth](scalability.md) · [Return to planning](02-planning.md)
