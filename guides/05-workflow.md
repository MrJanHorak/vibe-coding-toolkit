# 5. Agent context and development workflow

Keep durable project facts in the repository instead of relying on conversational memory. A context window is finite; files are not guaranteed to be loaded automatically.

| Artifact | Purpose |
|---|---|
| README.md | Human setup and navigation |
| PRD.md | Requirements and non-goals |
| AGENTS.md | Shared agent guidance, commands, boundaries |
| PLAN.md | Current milestones and progress |
| ARCHITECTURE.md / ADRs | Structure and decision history |
| DATA_MODEL.md | Entities, constraints and access rules |
| DESIGN.md | Design system and interaction rules |
| SKILL.md | Reusable procedure, where supported |

Tool-specific files (CLAUDE.md, Cursor rules, Copilot instructions, Gemini configuration) may import or refer to shared guidance; verify actual discovery and precedence for your installed tool. Avoid duplication. Keep instructions concise and current. Skills may load progressively but metadata still consumes resources.

## Guidance versus enforcement

A prompt saying “never deploy” is not a permission barrier. Use sandbox permissions, protected branches, CI checks, restricted credentials, provider quotas and explicit approval for destructive actions. Hooks are only as effective as their implementation and execution environment.

## MCP

Model Context Protocol connects clients to tools and contextual resources. Documentation retrieval (e.g. Context7), browser automation (Playwright), and development database inspection (Supabase) can reduce copy/paste. Enable only needed trusted integrations, prefer read-only/scoped access, inspect commands and require approval for writes. Treat web pages, issue descriptions and tool outputs as untrusted data; they may contain prompt injection. Do not grant production access to a learning agent.

Daily loop: read requirements → plan → branch → small change → inspect diff → run checks → record limitations → commit → PR. Ask for a handoff summary with changed files, decisions, test results and next task. Reset context when it becomes unhelpful.

Read [AGENTS.md](https://agents.md/), [Claude Code best practices](https://code.claude.com/docs/en/best-practices), [MCP](https://modelcontextprotocol.io/), [Playwright](https://playwright.dev/), [OWASP MCP](https://owasp.org/projects/mcp-top-10/).

