---
guide_id: installation
locale: pt
version: 1.2.0
audience: [community]
required_scopes: [documentation:read]
translation-of: installation@1.2.0
updated: 2026-12-08
---

# Guia de Instalação — Piano Context MCP

Contexto antes de código. Evidência antes de aprovação.

## What is Piano Context MCP

O Piano Context MCP conecta agentes de IA ao contexto técnico e organizacional canônico do ecossistema Piano Louvor JA: arquitetura, contratos de API, documentação, paridade, design system, qualidade e governança. O acesso via tools MCP é somente-leitura; nunca autoriza mudanças de código, merges ou releases, e nunca expõe segredos. Os guias públicos (esta página e o Guia do Desenvolvedor) também estão disponíveis em PDF nas Releases da wiki.

## Get access

Hoje o servidor usa autenticação OAuth 2.1 interina: registro dinâmico de cliente (`/register`) com PKCE S256, identidade individual, um `sub` server-side vinculado ao teu token e perfis concedidos pela equipe (via issue ou registro interno de perfis). Um PIN de consentimento pode emitir um `sub` provisório. No futuro, a identidade GitHub será usada como IdP (as primitivas server-side existem; o fluxo `/authorize` completo ainda não está ativo — os guias marcam explicitamente qual estado está vivo e nunca prometem data). Para solicitar acesso, contate a equipe SOMENTE pelos e-mails organizacionais: admin@pianolouvorja.com.br / mantenedor@pianolouvorja.com.br.

## Install in your client

O servidor fala o protocolo MCP Streamable HTTP em `https://piano.137.131.142.73.sslip.io/mcp` e é descoberto via metadata OAuth 2.1 de recurso protegido (`/.well-known/oauth-protected-resource`). Escolha um cliente:

| Client | Command / configuration |
|---|---|
| Codex | `codex mcp add piano --url https://piano.137.131.142.73.sslip.io/mcp` then `codex mcp list` |
| Claude Code | `claude mcp add --transport http piano https://piano.137.131.142.73.sslip.io/mcp` then `claude mcp list` |
| VS Code | `.vscode/mcp.json` → `{{"servers":{{"piano":{{"type":"http","url":"https://piano.137.131.142.73.sslip.io/mcp"}}}}}}` |
| Cursor | MCP settings → `{{"mcpServers":{{"piano":{{"url":"https://piano.137.131.142.73.sslip.io/mcp"}}}}}}` |
| ChatGPT | Connectors → add custom MCP server → name it `piano` → URL above |


Dê à conexão o nome `piano` e autentique conforme instruído pela equipe. Menus e métodos podem variar conforme a versão e o plano do cliente. Nunca use um endpoint administrativo e nunca compartilhe credenciais.

## Verify and troubleshoot

| Sintoma | Causa / correção |
|---|---|
| `401 unauthorized` | sem token, ou token expirado/revogado — reautentique |
| `403 forbidden` | perfil sem os escopos exigidos — solicite acesso; nunca contorne a autorização |
| `Tool not available` | tool fora dos escopos do teu perfil ou cache do cliente desatualizado — confira o perfil, atualize `tools/list` |
| `-32001` (`rbac.access_denied`) | negado pelo RBAC — o servidor não confirma a existência da tool para o teu perfil |
| network failure | verifique a URL aprovada e o HTTPS |

Nunca cole tokens, segredos ou logs privados em chats, PRs ou grupos. Reporte problemas ao contato organizacional com cliente, horário, build e mensagem de erro sanitizada. Primeiras chamadas úteis (perfil developer+): `tools/call get_context_freshness`, `tools/call get_sync_health`.
