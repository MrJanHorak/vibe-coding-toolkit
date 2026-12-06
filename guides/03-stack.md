# 3. Choose tools and architecture

Choose based on requirements, team skills, deployment, portability, data sensitivity, maintenance and cost. No framework guarantees better AI output. Prefer a small mainstream stack with documented versions and a clear exit path.

| Task | Possible starting point | Why / caveat |
|---|---|---|
| Static portfolio or docs | HTML/CSS/JS or Astro | No application database needed; dynamic features add risk |
| Web app with accounts | Next.js or SvelteKit + PostgreSQL | Integrated server/client patterns; learn server boundaries |
| CRUD internal tool | Django, Rails or Laravel | Integrated ORM and conventions; admin interfaces still need permissions |
| Python data app | Streamlit; FastAPI for a separate API if needed | Rapid data UI; evaluate multi-user state and auth |
| Mobile app | Expo/React Native or Flutter | Shared code; native permissions and store policies still apply |
| Realtime app | Firebase or Supabase | Managed sync; carefully test rules and query costs |

## Agent tools

App builders (Lovable, Bolt, Base44, Replit, v0) can accelerate demos. Check export, Git sync, runtime limitations and billing before committing. AI editors (Cursor, Windsurf, Copilot) help inspect diffs; terminal agents (Claude Code, Codex, Gemini CLI) support repo workflows and automated checks. Features vary: inspect actual documentation and permissions.

## Architecture

Start with a modular monolith unless a genuine constraint requires independent services. Separate UI, domain rules, data access and external integrations. Avoid premature microservices, duplicate sources of truth and unnecessary dependencies. Use an architecture decision record to document alternatives and trade-offs.

Draw the request path and trust boundaries. Decide where validation, authorization, logging and rate limits happen. Keep private secrets server-side. Check hosting terms, quotas, data residency and portability; free plans change.

Docs: [Astro](https://docs.astro.build/), [Next.js](https://nextjs.org/docs), [Django](https://docs.djangoproject.com/), [FastAPI](https://fastapi.tiangolo.com/), [Expo](https://docs.expo.dev/), [Firebase](https://firebase.google.com/docs).

