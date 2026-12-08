# Side path: Building and publishing a mobile app

When someone says “I want an app,” they may mean a website that works on a phone, or an app installed on a phone through an app store. Those can solve similar problems, but they have different build, testing and distribution steps. You don't need to choose the biggest option to begin exploring your idea.

## Choose a starting point

| Approach | How people use it | Consider |
|---|---|---|
| Responsive website | Open a URL in a browser on a phone, tablet or computer | Often the simplest way to test an idea and update it; browser capabilities and connectivity needs vary. |
| Progressive web app (PWA) | A website that can offer app-like features and, on supported browsers and devices, installation | Installation, offline behavior, notifications and platform support vary. Test the specific devices and features you need. |
| Cross-platform mobile app | Install an Android or iOS build; some code can be shared | React Native is one option. You still need platform-specific testing, builds and potentially native configuration. |
| Platform-specific native app | Install an app built primarily for one platform, such as Android or iOS | Useful when platform-specific requirements or existing expertise make it a good fit; supporting both platforms may mean separate work. |

“Mobile first” can describe designing for a narrow screen before expanding the layout; it does not automatically mean building an installable mobile app. See [CSS and mobile-first design](css-and-responsive-design.md).

## Where React Native and Expo fit

React Native lets you use React concepts to create native user interfaces for supported platforms. React for the web and React Native share concepts such as components, but native components and styling have important differences. Code and libraries are not automatically interchangeable.

Expo is a framework and set of tools for React Native. React Native's own [getting-started guide](https://reactnative.dev/docs/environment-setup) recommends using a framework such as Expo for new apps. Expo's optional hosted build and submission services are separate from its open-source framework; check current account requirements and costs. React Native can also be used without Expo's framework.

For a first experiment, try the [Expo tutorial](https://docs.expo.dev/tutorial/introduction/) with fictional data, or sketch the experience on paper. Expo Go can help with many early examples, but not every native module or configuration works in it; some features need a development build. Test the actual capability you plan to use.

## A phone app and its backend

An installed app may have **two things to release**: the app build on a device and a backend or data service that app calls. A calculator that works entirely offline might need no backend. A shared review app may need a hosted API, database, identity service and storage. Publishing the phone app doesn't automatically deploy those services or secure their data.

For an app with a backend, there are two related paths to keep track of:

```mermaid
flowchart TD
    Code["Your project"] --> App["Build the phone app"]
    Code --> Service["Deploy the backend"]
    App --> Store["Test and distribute the build"]
    Service --> Data["Protect and operate the data"]
```

A self-contained offline app may not need the backend path. Either way, test the actual version people will use.

A phone's `localhost` points to the phone itself, not your laptop. An Android emulator, iOS simulator, a physical phone and a cloud preview may each need different development addresses and networking. Follow the specific tool's current instructions; never assume a development address is appropriate for production. See [localhost and deployment](localhost-and-deployment.md).

## From practice to a store

### Prepare and test

1. **Decide your audience and platforms.** Test the important flows on representative devices and screen sizes. Consider accessibility, offline behavior, slow connections, permissions and what happens when the backend is unavailable.
2. **Prepare the app and service.** Identify the production API and data environment, verify authorization with separate test users where relevant, check backups and set up monitoring. Keep private credentials off devices and out of the app bundle: users can inspect distributed app code. If payments, personal data or health information are involved, seek the expertise the risk requires.
3. **Create a release build.** A build packages the app for a platform; **signing** associates it with a publishing identity. Android and iOS use different build formats and signing requirements. Protect signing credentials and recovery information. Follow current platform or build-provider instructions.
### Prepare for store review

4. **Create the appropriate developer accounts and listing.** Apple uses App Store Connect and Google uses Play Console. Review current identity verification, account eligibility, fees, store rules, privacy disclosures, permissions, screenshots, support details and any applicable payment requirements before committing to a launch. Terms and costs can change.
5. **Test with people before production.** Apple offers TestFlight, and Google Play offers testing tracks. They have their own enrollment, review and eligibility rules. Google Play currently applies additional closed-testing requirements to certain newer personal accounts; check the [current policy](https://support.google.com/googleplay/android-developer/answer/14151465) for your account.
### Release and look after it

6. **Submit, review, release and maintain.** Uploading a build is not the same as approval or public release. Track review feedback, confirm which build is available, monitor errors and backend costs, and plan how to handle updates and support.

You can distribute a test without publishing to everyone. Methods, platform restrictions and review requirements differ. A browser demo, an emulator and a store test answer different questions; record what you actually tested.

## What about Windows and Mac?

A Windows computer can develop and test many parts of an Android app. Building an iOS app locally with Apple's native toolchain requires macOS and Xcode; a hosted build service may build and submit an iOS app from Windows or Linux, subject to service, signing and Apple account requirements. Apple allows some personal-device testing without paid membership, but store distribution and TestFlight require the appropriate developer program membership. Check the current provider instructions before buying hardware or paying for a service.

## Try it: the dog park idea

Your first version lists three fictional parks. Later, people want to submit reviews and get notified when a park reopens. Which could you test first with a responsive site? What questions would you ask before choosing an installed app?

<details>
<summary>Suggested reasoning</summary>

A responsive site can test whether people find and understand listings on their phones. Before adding reviews, decide how data is stored, who can submit or remove content, and how to handle abuse. Before choosing an installed app for notifications, check the exact notification capabilities and limitations on the target devices, offline needs, cost and whether the audience will install it. A native app may fit, but the idea alone doesn't prove one is necessary.

</details>

**Official starting points:** [React Native](https://reactnative.dev/docs/environment-setup) · [Expo app-store submission](https://docs.expo.dev/deploy/submit-to-app-stores/) · [Apple developer membership](https://developer.apple.com/help/account/membership/programs-overview) · [Google Play testing requirements](https://support.google.com/googleplay/android-developer/answer/14151465).

**Return to:** [Frameworks and libraries](frameworks-and-libraries.md) · [Deployment options](deployment-options.md) · [Release and recovery](08-release.md).
