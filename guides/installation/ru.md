---
guide_id: installation
locale: ru
version: 1.2.0
audience: [community]
required_scopes: [documentation:read]
translation-of: installation@1.2.0
updated: 2026-12-08
---

# Руководство по установке — Piano Context MCP

Сначала контекст, потом код. Сначала доказательства, потом одобрение.

## Что такое Piano Context MCP?

Piano Context MCP connects AI agents to the canonical technical and organizational context of the Piano Louvor JA ecosystem: architecture, API contracts, documentation, parity, design system, quality and governance. Access via MCP tools is read-only; it never authorizes code changes, merges or releases, and never exposes secrets. The public guides (this page and the Developer Guide) are also available as PDFs in the wiki Releases.

## Получение доступа

Today the server uses interim OAuth 2.1 authentication: dynamic client registration (`/register`) with PKCE S256, individual identity, a server-side `sub` bound to your token, and profiles granted by the team (requested via issue or the internal profile record). A consent PIN may issue a provisional `sub`. In the future, GitHub identity will be used as the IdP (server-side primitives already exist; the full `/authorize` flow is not live yet — the guides mark explicitly which state is live and never promise a date). To request access, contact the team through the organizational e-mails only: `admin@pianolouvorja.com.br` or `mantenedor@pianolouvorja.com.br`.

## Установка в вашем клиенте

The server speaks the Streamable HTTP MCP protocol at `https://piano.137.131.142.73.sslip.io/mcp` and is discovered via OAuth 2.1 protected-resource metadata (`/.well-known/oauth-protected-resource`). Pick one client:

| Client | Command / configuration |
|---|---|
| Codex | `codex mcp add piano --url https://piano.137.131.142.73.sslip.io/mcp` then `codex mcp list` |
| Claude Code | `claude mcp add --transport http piano https://piano.137.131.142.73.sslip.io/mcp` then `claude mcp list` |
| VS Code | `.vscode/mcp.json` → `{{"servers":{{"piano":{{"type":"http","url":"https://piano.137.131.142.73.sslip.io/mcp"}}}}}}` |
| Cursor | MCP settings → `{{"mcpServers":{{"piano":{{"url":"https://piano.137.131.142.73.sslip.io/mcp"}}}}}}` |
| ChatGPT | Connectors → add custom MCP server → name it `piano` → URL above |


Name the connection `piano` and authenticate as instructed by the team. Menus and methods may vary by client version and plan. Never use an administrative endpoint and never share credentials.

## Проверка и устранение неполадок

| Symptom | Cause / fix |
|---|---|
| `401 unauthorized` | no token, or expired/revoked token — re-authenticate |
| `403 forbidden` | profile without the required scopes — request proper access; never bypass authorization |
| `Tool not available` | tool outside your profile's scopes or stale client cache — check profile, refresh `tools/list` |
| `-32001` (`rbac.access_denied`) | denied by RBAC — the server does not confirm the tool exists for your profile |
| network failure | verify the approved URL and HTTPS |

Never paste tokens, secrets or private logs in chats, PRs or groups. Report issues to the organizational contact with client, time, build and a sanitized error message. Useful first calls (developer+ profile): `tools/call get_context_freshness`, `tools/call get_sync_health`.
