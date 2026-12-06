# 8. UI, deployment and maintenance

Design around user tasks, not visual decoration. Define loading, empty, success, error, disabled and offline states. Prevent duplicate submission at the server as well as in the UI when effects must be unique. Check mobile layouts, keyboard operation, focus, labels, contrast and screen-reader semantics. Aim for WCAG 2.2 AA where appropriate; automated scans cannot establish conformance alone.

Deploy from a reproducible build with environment-specific configuration. Preview must not use production write credentials. Verify hosting terms and pricing, HTTPS, domain configuration, database migrations, monitoring, alerts and a rollback plan. Test a staging release before exposing real users. Code rollback may require a separate data recovery or forward migration.

Plan for backups and restore drills, error monitoring without sensitive payloads, uptime, dependency updates, account recovery, user support, data deletion and service exit/export. Assign an owner and review cadence. Set budgets for infrastructure and AI usage, limit abuse, and test what happens when quotas are exhausted.

Before release, run the [checklists](../checklists/README.md). Read [WCAG](https://www.w3.org/WAI/standards-guidelines/wcag/), [Vercel Hobby terms](https://vercel.com/docs/plans/hobby), [MDN accessibility](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility).

