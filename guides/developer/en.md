---
guide_id: developer
locale: en
version: 1.2.0
audience: [community, developer]
required_scopes: [documentation:read]
updated: 2026-12-08
---

# Developer Guide — Piano Context MCP

Context before code. Evidence before approval.

## 1. What it is

The Piano Context MCP exposes the canonical organizational and technical context of the Piano Louvor JA ecosystem to AI agents. 46 read-only tools cover product, architecture, API contracts, design system, quality, releases, roadmap, parity and governance. It never replaces human approval and never exposes secrets. This guide is the canonical documentation (v1.2.0); the source of truth is the wiki and the PDFs published in the wiki Releases.

## 2. Installation

The server speaks the Streamable HTTP MCP protocol at `https://piano.137.131.142.73.sslip.io/mcp`. Any MCP client (Codex, Claude Code, VS Code, Cursor, ChatGPT connectors) discovers it via OAuth 2.1 protected-resource metadata (`/.well-known/oauth-protected-resource`). Client-by-client commands are in the Installation Guide; registration is dynamic (`/register`) and authorization uses PKCE S256.

## 3. Authentication (interim today, GitHub OAuth in the future)

**Live today (interim):** OAuth 2.1 with individual identity. Each developer authenticates with their own account; the server binds the token to a server-side identity (`sub`) and resolves roles on every request. Roles are NEVER taken from the client; profiles are granted by the team (issue or internal profile record) and a consent PIN may issue a provisional `sub`. **Planned (not live):** GitHub identity as IdP — server-side primitives exist, but the full HTTP `/authorize` flow is not deployed yet. The guides mark explicitly which state is live and never promise a date. To request access, contact the team through the organizational e-mails only: `admin@pianolouvorja.com.br` or `mantenedor@pianolouvorja.com.br`. Expired or revoked tokens are rejected with `401` — re-authenticate.

## 4. Profiles and RBAC

Authorization is enforced on the server: `tools/list` is filtered per profile and every `tools/call` is validated before execution.

| Profile | Tools visible | Scope |
|---|---|---|
| community | 6 | public information |
| developer | 32 | technical context |
| maintainer | 42 | + reviews, team |
| admin | 44 | + governance, delegation |
| devops | 34 | + observability, service health |
| admin+devops | 46 | cumulative |

A denied call returns a generic error (`-32001` `rbac.access_denied`) — the server does not confirm a tool exists for your profile.

## 5. First queries and practical prompts

```
tools/call get_piano_product        → product overview
tools/call get_api_contracts        → API contracts (OpenAPI)
tools/call get_multiplatform_parity → web/app/apk/TV parity rule
tools/call get_context_freshness    → build_commit, schema, dataset revision
```

Practical prompts for your agent:

- Onboarding: "Explain the architecture, the repositories and the authorized contribution rules."
- Feature: "Identify contracts, affected platforms, SPECs, ADRs and acceptance criteria before coding."
- Bug: "Propose a reproducing test and a fix without parity regressions."
- UI: "Consult the authorized design tokens, components and breakpoints."
- Review: "Compare this diff with the SPEC and quality rules; cite evidence and limitations."

Contracts are canonical English (GLOBAL-01); identifiers, paths, endpoints and commits are never translated.

## 6. Quality and SDD

Contributions follow Spec-Driven Development: SPEC frozen in the vault → TDD (RED→GREEN) → PR with CI 100% → independent review → merge. Consult context and affected repositories first; read the relevant SPECs and ADRs and propose a SPEC before implementation if one is missing. Document evidence and open a PR according to the project rules; the MCP does not perform these steps for you. See `get_docs_and_contribution` and `get_contribution_guidelines` for the PR checklist.

## 7. Troubleshooting and references

| Symptom | Cause / fix |
|---|---|
| `401 unauthorized` | no/expired/revoked token — re-authenticate |
| `403 forbidden` | request proper access; never bypass authorization |
| `Tool not available` | tool outside your profile's scopes — request access; do not retry variants |
| stale tool list | client metadata cache — reconnect |
| PT descriptions | pre-v5 cached metadata — the server serves English only |

References: Piano Louvor JA — `https://pianolouvorja.com.br` · GitHub — `https://github.com/Piano-Louvor-JA` · Codex MCP — `https://developers.openai.com/learn/docs-mcp`. Reference tools: `get_piano_product`, `get_piano_architecture`, `get_piano_repos`, `get_api_contracts`, `get_feature_parity`, `get_design_tokens`, `get_quality_gates`, `get_acceptance_criteria`, `get_wiki_guides`, `get_contribution_guidelines`.
