# Research review

Source: Gemini Deep Research report “Vibe Coding Toolkit and Checklist,” supplied by Jan Horak. Editorial review: December 2026. This is a rewritten teaching resource, not a verbatim copy. Selected claims were checked against primary sources; the original report's 87 references were not individually audited.

| Original claim or theme | Editorial treatment |
|---|---|
| AI package hallucinations | Retained with peer-reviewed evidence: USENIX Security 2025 reports average rates of at least 5.2% for tested commercial models and 21.7% for tested open-source models. Not a current universal rate. |
| AI security failure percentages | Vendor benchmarks and deployed scans measure different populations. Omitted precise percentages, later updates and incident counts rather than generalizing. |
| June 2026 preprint 91% claim | Not independently established during this review; omitted. |
| Supabase RLS on every table | Clarified exposed schemas, grants, operation-specific policies and privileged-role bypass. |
| Never expose API keys | Clarified secret versus intentionally publishable keys. |
| Neon lacks auth | Removed blanket claim; product capabilities evolve. |
| Supabase universal default | Replaced with requirements-based options, including SQLite and no database. |
| ORM benchmarks and framework training corpus | Omitted unverified comparative performance/accuracy claims. |
| Vercel Hobby commercial restrictions | Confirmed against current official terms; omitted fixed price. |
| Free tiers, tool installs, version numbers | Omitted volatile figures; consult current official docs. |
| Context reset every 20 minutes, two strikes, monthly restores | Presented as heuristics; recovery cadence depends on risk. |
| Rules files and skills | Tool support and context overhead vary. Instructions are not security controls. |
| Hard spend caps | Not universally available; distinguish alerts, quotas and enforced caps. |

## Selected verification sources
- [USENIX Security 2025 package hallucinations](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen)
- [Supabase RLS](https://supabase.com/docs/guides/database/postgres/row-level-security)
- [Supabase secure API](https://supabase.com/docs/guides/api/securing-your-api)
- [OWASP object-level authorization](https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization/)
- [OWASP Top 10](https://top10.owasp.org/)
- [Vercel terms](https://vercel.com/legal/terms)
- [Neon agent provisioning and authentication](https://neon.com/claimable-neon)

Further reading links throughout the guides are learning recommendations, not claims that every linked page was independently reviewed. Recheck vendor-specific details before teaching or deployment.


## Learning and project instructions

[Anthropic's coding-skills experiment](https://www.anthropic.com/research/AI-assistance-coding-skills) found lower immediate quiz scores on average with AI assistance while developers learned an unfamiliar Python library. The interaction patterns were observational. We use hints and explanation exercises as teaching choices. The study doesn't establish that these prompts improve long-term retention.

Two preprints measured different outcomes. [Gloaguen and colleagues](https://arxiv.org/abs/2602.11988) observed added cost and often lower task success with context files. [A study of agent efficiency](https://arxiv.org/abs/2601.20404) found lower median runtime and output token usage in its setting. Check instructions against a real task before assuming a longer file helps.
