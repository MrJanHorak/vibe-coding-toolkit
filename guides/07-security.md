# 7. Security and privacy

Threat model: identify valuable data, who may access it, trust boundaries, likely misuse and mitigations. Authentication proves identity; authorization decides allowed actions. Hiding a button is not access control.

## Minimum controls

- Validate inputs at trusted boundaries and use parameterized database queries.
- Check access to every protected object and operation; deny by default.
- Use maintained authentication libraries/providers; secure sessions and password reset flows.
- Keep secrets out of Git, logs, prompts and client bundles. Public keys explicitly designed for browser use are not secrets, but must be backed by access controls.
- Use HTTPS, appropriate cookie settings, CSRF defenses where relevant and narrow CORS policies. CORS is not authentication.
- Rate-limit expensive and sensitive actions; configure spend controls and alerts. Alerts are not hard caps.
- Minimize personal data, define retention and deletion, use synthetic test data; consult applicable organizational/privacy requirements.
- Verify dependencies against official sources and publisher history; pin resolved versions with lockfiles. Audit findings require triage. Package existence alone does not establish safety.

If a secret leaks, revoke/rotate it promptly, review access logs and remove it from exposed history as appropriate. Do not assume deleting a file fixes exposure.

## Two-account authorization exercise

On your own isolated test app, create data as A. Attempt to read, modify and delete A's records as B and as a signed-out visitor, using normal UI and API tests. Expect denial or no disclosure and verify data is unchanged. Repeat for file storage and admin operations.

Use static analysis, dependency scanning, secret scanning and authorized runtime testing in staging. None guarantees security. Obtain expert review before handling sensitive records or payments; prefer established payment providers rather than storing card data.

Read [OWASP Top 10](https://top10.owasp.org/), [API Security](https://owasp.org/projects/api-security-project), [OWASP cheat sheets](https://cheatsheetseries.owasp.org/), [NIST SSDF](https://csrc.nist.gov/Projects/ssdf), [USENIX package hallucination study](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen).

