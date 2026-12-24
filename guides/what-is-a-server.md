# Side path: What is a server?

A **server** can mean a computer that provides a service, or software that receives requests and responds. When someone says “the server,” ask which they mean. It might be a machine in a data center, a virtual computer, a managed service, or a program running on your own laptop.

Your browser is often the **client**: it asks for something. A web server receives a request and sends back a response. Think of asking a library desk for a book: the desk receives your request and responds. For private records, the desk also needs to check who is allowed to see them. The analogy has limits: a server is software and equipment, not a person making judgment calls.

![A librarian hands a book to a visitor across a desk, with bookshelves behind them.](../assets/server-library-desk.webp)

*Like a library desk, a server receives requests and provides a response. The analogy helps us begin; a real server is software and equipment.*

## Follow two requests

**A public page:** Your browser asks for the dog park page. A web server or hosting service returns a stored HTML file. The browser displays it. The site may need no custom application backend or database, although hosting infrastructure still serves the files.

**A private invoice:** Your browser sends a request to an application service. Trusted server-side logic verifies identity, checks permission and validates the input; the application may read or write a database before responding. If a managed backend is used instead, its data API and correctly configured access policies can perform those duties. The browser can help with usability, but cannot be the only guard for private data.

```mermaid
flowchart LR
    Browser["Browser sends request"] --> Server["Server checks and responds"]
    Server --> Data["Database when needed"]
    Data --> Server
```

The diagram is a simplified shared-data example. A static page may only need the browser and file hosting. One machine or managed product can fulfill multiple roles; the boxes describe responsibilities, not necessarily separate computers. An API is a way systems communicate; a database stores and retrieves data. A server may offer an API and use a database, but those terms aren't interchangeable.

## Local, hosted and serverless

When a development server runs on your computer, an address such as `http://localhost:3000` reaches a service on that same computer. It can stop when you close the server program. A hosted production service runs in an environment others may reach if its networking and access settings allow it. See [localhost and deployment](localhost-and-deployment.md).

“Serverless” doesn't mean no computers or servers are involved. It usually means a provider manages more of the infrastructure and runs your code or service under its platform's model. You still need to understand permissions, limits, usage costs, failures, and how data is protected and recovered.

A local app can connect to a production database. A preview can also share production resources. Check the actual environment and credentials, rather than relying on a label, before running an action that can change records.

## Try it: who does what?

A fictional dog park directory starts as static HTML. Later it adds reviews that users can submit and view from another device.

1. Does the first version necessarily need a custom application server?
2. What responsibilities appear when people can submit and share reviews?
3. If the interface hides another user's Delete button, is that enough to protect the review?

<details>
<summary>Suggested reasoning</summary>

1. No. A static host can serve the page without your own custom backend.
2. The project needs a plan for storing and retrieving reviews, validating submissions, controlling access, dealing with abuse, and operating and recovering the service. Trusted server-side logic or an appropriately configured managed backend can implement the needed rules.
3. No. The user can send requests without using that button. Enforce and verify permissions in a trusted service or data policy.

</details>

**Further reading:** [MDN: What is a web server?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_web_server) and [MDN: Introduction to server-side programming](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/First_steps/Introduction).

[Follow a domain name through DNS and HTTPS](internet.md)

**Return to:** [Foundations](01-foundations.md) · [Frameworks and libraries](frameworks-and-libraries.md) · [Deployment options](deployment-options.md).
