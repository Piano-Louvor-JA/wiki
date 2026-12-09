---
guide_id: developer
locale: pt
version: 1.2.0
audience: [community, developer]
required_scopes: [documentation:read]
translation-of: developer@1.2.0
updated: 2026-12-08
---

# Guia do Desenvolvedor — Piano Context MCP

Contexto antes de código. Evidência antes de aprovação.

## O que é

O Piano Context MCP expõe o contexto organizacional e técnico canônico do ecossistema Piano Louvor JA para agentes de IA. 46 ferramentas somente-leitura cobrem produto, arquitetura, contratos de API, design system, qualidade, releases, roadmap, paridade e governança. Nunca substitui a aprovação humana e nunca expõe segredos. Este guia é a documentação canônica (v1.2.0); a fonte da verdade é a wiki e os PDFs publicados nas Releases da wiki.

## Instalação

O servidor fala o protocolo MCP Streamable HTTP em `https://piano.137.131.142.73.sslip.io/mcp`. Qualquer cliente MCP (Codex, Claude Code, VS Code, Cursor, conectores do ChatGPT) o descobre via metadata OAuth 2.1 (`/.well-known/oauth-protected-resource`). Os comandos por cliente estão no Guia de Instalação; o registro é dinâmico (`/register`) e a autorização usa PKCE S256.

## Autenticação (interina hoje, GitHub OAuth no futuro)

**Ativo hoje (interina):** OAuth 2.1 com identidade individual. Cada dev autentica com a própria conta; o servidor vincula o token a uma identidade server-side (`sub`) e resolve papéis a cada request. Papéis NUNCA vêm do cliente; perfis são concedidos pela equipe (via issue ou registro interno de perfis) e um PIN de consentimento pode emitir um `sub` provisório. **Planejado (não ativo):** identidade GitHub como IdP — as primitivas server-side existem, mas o fluxo HTTP `/authorize` completo ainda não foi implantado. Os guias marcam explicitamente qual estado está vivo e nunca prometem data. Para solicitar acesso, contate a equipe SOMENTE pelos e-mails organizacionais: admin@pianolouvorja.com.br / mantenedor@pianolouvorja.com.br. Token expirado/revogado → `401` — reautentique.

## Perfis e RBAC

A autorização é aplicada no servidor: `tools/list` é filtrado por perfil e cada `tools/call` é validado antes de executar.

| Profile | Tools visible | Scope |
|---|---|---|
| community | 6 | public information |
| developer | 32 | technical context |
| maintainer | 42 | + reviews, team |
| admin | 44 | + governance, delegation |
| devops | 34 | + observability, service health |
| admin+devops | 46 | cumulative |


Uma chamada negada retorna erro genérico (`-32001` `rbac.access_denied`) — o servidor não confirma a existência de tool fora do teu perfil.

## Primeiras consultas e prompts práticos

```
tools/call get_piano_product        → product overview
tools/call get_api_contracts        → API contracts (OpenAPI)
tools/call get_multiplatform_parity → web/app/apk/TV parity rule
tools/call get_context_freshness    → build_commit, schema, dataset revision
```


- Onboarding: "Explain the architecture, the repositories and the authorized contribution rules."
- Feature: "Identify contracts, affected platforms, SPECs, ADRs and acceptance criteria before coding."
- Bug: "Propose a reproducing test and a fix without parity regressions."
- UI: "Consult the authorized design tokens, components and breakpoints."
- Review: "Compare this diff with the SPEC and quality rules; cite evidence and limitations."


Os contratos são inglês canônico (GLOBAL-01); identificadores, paths, endpoints e commits nunca são traduzidos.

## Qualidade e SDD

Contribuições seguem Spec-Driven Development: SPEC congelada no vault → TDD (RED→GREEN) → PR com CI 100% → revisão independente → merge. Consulte o contexto e os repositórios afetados primeiro; leia as SPECs e ADRs relevantes e proponha uma SPEC antes de implementar se faltar uma. Documente evidências e abra um PR conforme as regras do projeto; o MCP não executa esses passos por você. Veja `get_docs_and_contribution` e `get_contribution_guidelines` para o checklist de PR.

## Resolução de problemas e referências

| Sintoma | Causa / correção |
|---|---|
| `401 unauthorized` | sem token/token expirado/revogado — reautentique |
| `403 forbidden` | solicite o acesso adequado; nunca contorne a autorização |
| `Tool not available` | tool fora dos escopos do teu perfil — solicite acesso; não tente variações |
| stale tool list | cache de metadata do cliente — reconecte |
| PT descriptions | metadata pré-v5 em cache — o servidor serve apenas inglês |

References: Piano Louvor JA — `https://pianolouvorja.com.br` · GitHub — `https://github.com/Piano-Louvor-JA` · Codex MCP — `https://developers.openai.com/learn/docs-mcp`. Reference tools: `get_piano_product`, `get_piano_architecture`, `get_piano_repos`, `get_api_contracts`, `get_feature_parity`, `get_design_tokens`, `get_quality_gates`, `get_acceptance_criteria`, `get_wiki_guides`, `get_contribution_guidelines`.
