# Side path: Where did my website go?

You bought a domain name, typed it into the browser and got a very nice page telling you that your domain name is available for parking. You were rather hoping to show people a dog park.

Buying the address is only part of the job. Let's follow a visitor who types `https://parks.example/river`. That's a made-up address for this exercise.

| Part | Its job |
|---|---|
| `https` | Ask for a web resource over a protected connection |
| `parks.example` | The domain name the browser needs to locate |
| `/river` | The path identifying the resource on that site |

1. **DNS** helps the browser find the network address for the name. A previous answer may already be cached.
2. **HTTPS** uses TLS to protect the connection and check the server's identity for that name. A secure connection can still deliver an inaccurate park description.
3. The browser sends an **HTTP request** for the path. The hosting service sends back a status and usually some content.
4. The browser reads the HTML and may make more requests for styles, pictures and data. One can fail while the others succeed.

## Find the part that needs attention

The hosting provider's address shows your new site. Your domain shows a parking page. Would you ask the agent to rewrite the homepage?

<details>
<summary>What I'd check first</summary>

I'd check that the custom domain is attached to the right project and compare its DNS records with the host's instructions. Check the exact name, including whether you used `www`. Leave unrelated records alone, particularly the ones handling email.

If the home page works but only the picture is missing, use the [Network panel](browser-developer-tools.md) and check the image request's path, capitalization and [status](reading-errors.md). Changing DNS won't repair a misspelled filename.

</details>

[MDN on how the web works](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works) · [Localhost and deployment](localhost-and-deployment.md) · [Return to servers](what-is-a-server.md)
