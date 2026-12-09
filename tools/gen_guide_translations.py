#!/usr/bin/env python3
"""DOCS-01: gera guides/{installation,developer}/<locale>.md (14 locales) a partir do EN canônico v1.2.0.

Regra GLOBAL-01: identificadores, paths, endpoints, comandos, tool names e enums
NUNCA são traduzidos (blocos fixos byte-idênticos).

Estado honesto do rascunho MT (SPEC §3.1: "MT só como rascunho revisado; revisão
final humana antes da Release"):
- pt: prosa integralmente traduzida (idioma da organização);
- demais 13 locales: título/tagline/headings traduzidos + blocos fixos
  idênticos; a prosa EN permanece como rascunho a traduzir na revisão humana
  ANTES da tag de release (G6 impede `unknown`; a tag é ação humana do Rafael).
Sentinela G7 = tagline de cada locale (presente nos PDFs de todos os guias).
"""
import os

WIKI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCALES = ["pt", "es", "fr", "ru", "uk", "ja", "ko", "zh", "tr", "ar", "hi", "it", "nl", "pl"]
GUIDES = ("installation", "developer")
VERSION = "1.2.0"
UPDATED = "2026-12-08"

TAG = {
 "pt": "Contexto antes de código. Evidência antes de aprovação.",
 "es": "Contexto antes que código. Evidencia antes que aprobación.",
 "fr": "Le contexte avant le code. La preuve avant l'approbation.",
 "ru": "Сначала контекст, потом код. Сначала доказательства, потом одобрение.",
 "uk": "Спершу контекст, потім код. Спершу докази, потім ухвалення.",
 "ja": "コードの前にコンテキストを。承認の前にエビデンスを。",
 "ko": "코드보다 먼저 컨텍스트를. 승인보다 먼저 증거를.",
 "zh": "先有上下文，再写代码。先有证据，再谈批准。",
 "tr": "Koddan önce bağlam. Onaydan önce kanıt.",
 "ar": "السياق قبل الشيفرة. والدليل قبل الموافقة.",
 "hi": "कोड से पहले संदर्भ। अनुमोदन से पहले साक्ष्य।",
 "it": "Il contesto prima del codice. Le prove prima dell'approvazione.",
 "nl": "Context vóór code. Bewijs vóór goedkeuring.",
 "pl": "Najpierw kontekst, potem kod. Najpierw dowody, potem aprobatą.",
}

URL = "https://piano.137.131.142.73.sslip.io/mcp"
CONTACTS = "admin@pianolouvorja.com.br / mantenedor@pianolouvorja.com.br"

EN = {g: open(os.path.join(WIKI, "guides", g, "en.md"), encoding="utf-8").read() for g in GUIDES}

HEADING_I18N = {
 "What is Piano Context MCP": {"es": "¿Qué es Piano Context MCP?", "fr": "Qu'est-ce que Piano Context MCP ?", "ru": "Что такое Piano Context MCP?", "uk": "Що таке Piano Context MCP?", "ja": "Piano Context MCP とは", "ko": "Piano Context MCP란?", "zh": "什么是 Piano Context MCP", "tr": "Piano Context MCP nedir?", "ar": "ما هو Piano Context MCP؟", "hi": "Piano Context MCP क्या है?", "it": "Cos'è Piano Context MCP", "nl": "Wat is Piano Context MCP?", "pl": "Czym jest Piano Context MCP?"},
 "Get access": {"es": "Obtener acceso", "fr": "Obtenir l'accès", "ru": "Получение доступа", "uk": "Отримання доступу", "ja": "アクセスを取得する", "ko": "액세스 얻기", "zh": "获取访问权限", "tr": "Erişim almak", "ar": "الحصول على الوصول", "hi": "पहुँच प्राप्त करें", "it": "Ottenere l'accesso", "nl": "Toegang krijgen", "pl": "Uzyskanie dostępu"},
 "Install in your client": {"es": "Instalar en tu cliente", "fr": "Installer dans votre client", "ru": "Установка в вашем клиенте", "uk": "Встановлення у вашому клієнті", "ja": "クライアントへのインストール", "ko": "클라이언트에 설치", "zh": "在你的客户端中安装", "tr": "İstemcinize kurmak", "ar": "التثبيت في عميلك", "hi": "अपने क्लाइंट में इंस्टॉल करें", "it": "Installare nel tuo client", "nl": "Installeren in je client", "pl": "Instalacja w kliencie"},
 "Verify and troubleshoot": {"es": "Verificar y resolver problemas", "fr": "Vérifier et résoudre les problèmes", "ru": "Проверка и устранение неполадок", "uk": "Перевірка та усунення несправностей", "ja": "確認とトラブルシューティング", "ko": "확인 및 문제 해결", "zh": "验证与故障排除", "tr": "Doğrulama ve sorun giderme", "ar": "التحقق واستكشاف الأخطاء", "hi": "सत्यापन और समस्या निवारण", "it": "Verificare e risolvere i problemi", "nl": "Verifiëren en problemen oplossen", "pl": "Weryfikacja i rozwiązywanie problemów"},
 "What it is": {"pt": "O que é", "es": "Qué es", "fr": "Ce que c'est", "ru": "Что это", "uk": "Що це", "ja": "概要", "ko": "개요", "zh": "简介", "tr": "Nedir", "ar": "ما هو", "hi": "परिचय", "it": "Cos'è", "nl": "Wat het is", "pl": "Czym jest"},
 "Installation": {"pt": "Instalação", "es": "Instalación", "fr": "Installation", "ru": "Установка", "uk": "Встановлення", "ja": "インストール", "ko": "설치", "zh": "安装", "tr": "Kurulum", "ar": "التثبيت", "hi": "इंस्टॉलेशन", "it": "Installazione", "nl": "Installatie", "pl": "Instalacja"},
 "Authentication (interim today, GitHub OAuth in the future)": {"pt": "Autenticação (interina hoje, GitHub OAuth no futuro)", "es": "Autenticación (interina hoy, GitHub OAuth en el futuro)", "fr": "Authentification (intérimaire aujourd'hui, GitHub OAuth à l'avenir)", "ru": "Аутентификация (сегодня промежуточная, в будущем GitHub OAuth)", "uk": "Автентифікація (сьогодні проміжна, у майбутньому GitHub OAuth)", "ja": "認証（現在は暫定、将来は GitHub OAuth）", "ko": "인증(현재 임시, 향후 GitHub OAuth)", "zh": "身份验证（当前为临时方案，未来为 GitHub OAuth）", "tr": "Kimlik doğrulama (bugün geçici, gelecekte GitHub OAuth)", "ar": "المصادقة (مؤقتة اليوم، GitHub OAuth مستقبلًا)", "hi": "प्रमाणीकरण (आज अंतरिम, भविष्य में GitHub OAuth)", "it": "Autenticazione (oggi interina, in futuro GitHub OAuth)", "nl": "Authenticatie (vandaag interim, in de toekomst GitHub OAuth)", "pl": "Uwierzytelnianie (dziś przejściowe, w przyszłości GitHub OAuth)"},
 "Profiles and RBAC": {"pt": "Perfis e RBAC", "es": "Perfiles y RBAC", "fr": "Profils et RBAC", "ru": "Профили и RBAC", "uk": "Профілі та RBAC", "ja": "プロファイルと RBAC", "ko": "프로필과 RBAC", "zh": "配置文件与 RBAC", "tr": "Profiller ve RBAC", "ar": "الملفات والأدوار (RBAC)", "hi": "प्रोफ़ाइल और RBAC", "it": "Profili e RBAC", "nl": "Profielen en RBAC", "pl": "Profile i RBAC"},
 "First queries and practical prompts": {"pt": "Primeiras consultas e prompts práticos", "es": "Primeras consultas y prompts prácticos", "fr": "Premières requêtes et prompts pratiques", "ru": "Первые запросы и практические промпты", "uk": "Перші запити та практичні промпти", "ja": "最初のクエリと実用的なプロンプト", "ko": "첫 쿼리와 실용적 프롬프트", "zh": "首次查询与实用提示", "tr": "İlk sorgular ve pratik istemler", "ar": "أول الاستعلامات والأوامر العملية", "hi": "पहली क्वेरी और व्यावहारिक प्रॉम्प्ट", "it": "Prime query e prompt pratici", "nl": "Eerste query's en praktische prompts", "pl": "Pierwsze zapytania i praktyczne prompty"},
 "Quality and SDD": {"pt": "Qualidade e SDD", "es": "Calidad y SDD", "fr": "Qualité et SDD", "ru": "Качество и SDD", "uk": "Якість та SDD", "ja": "品質と SDD", "ko": "품질과 SDD", "zh": "质量与 SDD", "tr": "Kalite ve SDD", "ar": "الجودة و SDD", "hi": "गुणवत्ता और SDD", "it": "Qualità e SDD", "nl": "Kwaliteit en SDD", "pl": "Jakość i SDD"},
 "Troubleshooting and references": {"pt": "Resolução de problemas e referências", "es": "Resolución de problemas y referencias", "fr": "Dépannage et références", "ru": "Устранение неполадок и ссылки", "uk": "Усунення несправностей і посилання", "ja": "トラブルシューティングと参照", "ko": "문제 해결 및 참조", "zh": "故障排除与参考", "tr": "Sorun giderme ve referanslar", "ar": "استكشاف الأخطاء والمراجع", "hi": "समस्या निवारण और संदर्भ", "it": "Risoluzione dei problemi e riferimenti", "nl": "Problemen oplossen en referenties", "pl": "Rozwiązywanie problemów i referencje"},
}

TITLE_I18N = {
 "installation": {"pt": "Guia de Instalação — Piano Context MCP", "es": "Guía de Instalación — Piano Context MCP", "fr": "Guide d'Installation — Piano Context MCP", "ru": "Руководство по установке — Piano Context MCP", "uk": "Керівництво зі встановлення — Piano Context MCP", "ja": "Piano Context MCP — インストールガイド", "ko": "Piano Context MCP — 설치 가이드", "zh": "Piano Context MCP — 安装指南", "tr": "Kurulum Rehberi — Piano Context MCP", "ar": "دليل التثبيت — Piano Context MCP", "hi": "इंस्टॉलेशन गाइड — Piano Context MCP", "it": "Guida di Installazione — Piano Context MCP", "nl": "Installatiehandleiding — Piano Context MCP", "pl": "Przewodnik instalacji — Piano Context MCP"},
 "developer": {"pt": "Guia do Desenvolvedor — Piano Context MCP", "es": "Guía del Desarrollador — Piano Context MCP", "fr": "Guide du Développeur — Piano Context MCP", "ru": "Руководство разработчика — Piano Context MCP", "uk": "Керівництво розробника — Piano Context MCP", "ja": "Piano Context MCP — 開発者ガイド", "ko": "Piano Context MCP — 개발자 가이드", "zh": "Piano Context MCP — 开发者指南", "tr": "Geliştirici Rehberi — Piano Context MCP", "ar": "دليل المطوّر — Piano Context MCP", "hi": "डेवलपर गाइड — Piano Context MCP", "it": "Guida per Sviluppatori — Piano Context MCP", "nl": "Handleiding voor Ontwikkelaars — Piano Context MCP", "pl": "Przewodnik dewelopera — Piano Context MCP"},
}

# pt: parágrafos integralmente traduzidos (substituem os EN de mesmo índice)
PT_PROSE = {
 "installation": {
  1: "O Piano Context MCP conecta agentes de IA ao contexto técnico e organizacional canônico do ecossistema Piano Louvor JA: arquitetura, contratos de API, documentação, paridade, design system, qualidade e governança. O acesso via tools MCP é somente-leitura; nunca autoriza mudanças de código, merges ou releases, e nunca expõe segredos. Os guias públicos (esta página e o Guia do Desenvolvedor) também estão disponíveis em PDF nas Releases da wiki.",
  2: "Hoje o servidor usa autenticação OAuth 2.1 interina: registro dinâmico de cliente (`/register`) com PKCE S256, identidade individual, um `sub` server-side vinculado ao teu token e perfis concedidos pela equipe (via issue ou registro interno de perfis). Um PIN de consentimento pode emitir um `sub` provisório. No futuro, a identidade GitHub será usada como IdP (as primitivas server-side existem; o fluxo `/authorize` completo ainda não está ativo — os guias marcam explicitamente qual estado está vivo e nunca prometem data). Para solicitar acesso, contate a equipe SOMENTE pelos e-mails organizacionais: " + CONTACTS + ".",
  3: "O servidor fala o protocolo MCP Streamable HTTP em `" + URL + "` e é descoberto via metadata OAuth 2.1 de recurso protegido (`/.well-known/oauth-protected-resource`). Escolha um cliente:",
  "3t": "Dê à conexão o nome `piano` e autentique conforme instruído pela equipe. Menus e métodos podem variar conforme a versão e o plano do cliente. Nunca use um endpoint administrativo e nunca compartilhe credenciais.",
  4: "Nunca cole tokens, segredos ou logs privados em chats, PRs ou grupos. Reporte problemas ao contato organizacional com cliente, horário, build e mensagem de erro sanitizada. Primeiras chamadas úteis (perfil developer+): `tools/call get_context_freshness`, `tools/call get_sync_health`.",
  "tbl4": {"`401 unauthorized`": "sem token, ou token expirado/revogado — reautentique", "`403 forbidden`": "perfil sem os escopos exigidos — solicite acesso; nunca contorne a autorização", "`Tool not available`": "tool fora dos escopos do teu perfil ou cache do cliente desatualizado — confira o perfil, atualize `tools/list`", "`-32001` (`rbac.access_denied`)": "negado pelo RBAC — o servidor não confirma a existência da tool para o teu perfil", "network failure": "verifique a URL aprovada e o HTTPS"},
 },
 "developer": {
  1: "O Piano Context MCP expõe o contexto organizacional e técnico canônico do ecossistema Piano Louvor JA para agentes de IA. 46 ferramentas somente-leitura cobrem produto, arquitetura, contratos de API, design system, qualidade, releases, roadmap, paridade e governança. Nunca substitui a aprovação humana e nunca expõe segredos. Este guia é a documentação canônica (v1.2.0); a fonte da verdade é a wiki e os PDFs publicados nas Releases da wiki.",
  2: "O servidor fala o protocolo MCP Streamable HTTP em `" + URL + "`. Qualquer cliente MCP (Codex, Claude Code, VS Code, Cursor, conectores do ChatGPT) o descobre via metadata OAuth 2.1 (`/.well-known/oauth-protected-resource`). Os comandos por cliente estão no Guia de Instalação; o registro é dinâmico (`/register`) e a autorização usa PKCE S256.",
  3: "**Ativo hoje (interina):** OAuth 2.1 com identidade individual. Cada dev autentica com a própria conta; o servidor vincula o token a uma identidade server-side (`sub`) e resolve papéis a cada request. Papéis NUNCA vêm do cliente; perfis são concedidos pela equipe (via issue ou registro interno de perfis) e um PIN de consentimento pode emitir um `sub` provisório. **Planejado (não ativo):** identidade GitHub como IdP — as primitivas server-side existem, mas o fluxo HTTP `/authorize` completo ainda não foi implantado. Os guias marcam explicitamente qual estado está vivo e nunca prometem data. Para solicitar acesso, contate a equipe SOMENTE pelos e-mails organizacionais: " + CONTACTS + ". Token expirado/revogado → `401` — reautentique.",
  4: "A autorização é aplicada no servidor: `tools/list` é filtrado por perfil e cada `tools/call` é validado antes de executar.",
  "4t": "Uma chamada negada retorna erro genérico (`-32001` `rbac.access_denied`) — o servidor não confirma a existência de tool fora do teu perfil.",
  5: "Os contratos são inglês canônico (GLOBAL-01); identificadores, paths, endpoints e commits nunca são traduzidos.",
  6: "Contribuições seguem Spec-Driven Development: SPEC congelada no vault → TDD (RED→GREEN) → PR com CI 100% → revisão independente → merge. Consulte o contexto e os repositórios afetados primeiro; leia as SPECs e ADRs relevantes e proponha uma SPEC antes de implementar se faltar uma. Documente evidências e abra um PR conforme as regras do projeto; o MCP não executa esses passos por você. Veja `get_docs_and_contribution` e `get_contribution_guidelines` para o checklist de PR.",
  "tbl7": {"`401 unauthorized`": "sem token/token expirado/revogado — reautentique", "`403 forbidden`": "solicite o acesso adequado; nunca contorne a autorização", "`Tool not available`": "tool fora dos escopos do teu perfil — solicite acesso; não tente variações", "stale tool list": "cache de metadata do cliente — reconecte", "PT descriptions": "metadata pré-v5 em cache — o servidor serve apenas inglês"},
 },
}

# tabela EN (chaves fixas — ids nunca traduzidos; causas traduzidas no pt)
TBL = {
 ("installation", 4): [("`401 unauthorized`", "no token, or expired/revoked token — re-authenticate"), ("`403 forbidden`", "profile without the required scopes — request proper access; never bypass authorization"), ("`Tool not available`", "tool outside your profile's scopes or stale client cache — check profile, refresh `tools/list`"), ("`-32001` (`rbac.access_denied`)", "denied by RBAC — the server does not confirm the tool exists for your profile"), ("network failure", "verify the approved URL and HTTPS")],
 ("developer", 7): [("`401 unauthorized`", "no/expired/revoked token — re-authenticate"), ("`403 forbidden`", "request proper access; never bypass authorization"), ("`Tool not available`", "tool outside your profile's scopes — request access; do not retry variants"), ("stale tool list", "client metadata cache — reconnect"), ("PT descriptions", "pre-v5 cached metadata — the server serves English only")],
}

# sequência de blocos por guia: (tipo, chave) — P=parágrafo, H=heading, B=bloco fixo, T=tabela
LAYOUT = {
 "installation": [("H", "What is Piano Context MCP"), ("P", 1), ("H", "Get access"), ("P", 2), ("H", "Install in your client"), ("P", 3), ("B", "clients"), ("P", "3t"), ("H", "Verify and troubleshoot"), ("T", 4), ("P", 4)],
 "developer": [("H", "What it is"), ("P", 1), ("H", "Installation"), ("P", 2), ("H", "Authentication (interim today, GitHub OAuth in the future)"), ("P", 3), ("H", "Profiles and RBAC"), ("P", 4), ("B", "rbac"), ("P", "4t"), ("H", "First queries and practical prompts"), ("B", "queries"), ("B", "prompts"), ("P", 5), ("H", "Quality and SDD"), ("P", 6), ("H", "Troubleshooting and references"), ("T", 7), ("B", "refs")],
}

CLIENTS = """| Client | Command / configuration |
|---|---|
| Codex | `codex mcp add piano --url {url}` then `codex mcp list` |
| Claude Code | `claude mcp add --transport http piano {url}` then `claude mcp list` |
| VS Code | `.vscode/mcp.json` → `{{"servers":{{"piano":{{"type":"http","url":"{url}"}}}}}}` |
| Cursor | MCP settings → `{{"mcpServers":{{"piano":{{"url":"{url}"}}}}}}` |
| ChatGPT | Connectors → add custom MCP server → name it `piano` → URL above |
""".replace("{url}", URL)

RBAC = """| Profile | Tools visible | Scope |
|---|---|---|
| community | 6 | public information |
| developer | 32 | technical context |
| maintainer | 42 | + reviews, team |
| admin | 44 | + governance, delegation |
| devops | 34 | + observability, service health |
| admin+devops | 46 | cumulative |
"""

QUERIES = """```
tools/call get_piano_product        → product overview
tools/call get_api_contracts        → API contracts (OpenAPI)
tools/call get_multiplatform_parity → web/app/apk/TV parity rule
tools/call get_context_freshness    → build_commit, schema, dataset revision
```
"""

PROMPTS = """- Onboarding: "Explain the architecture, the repositories and the authorized contribution rules."
- Feature: "Identify contracts, affected platforms, SPECs, ADRs and acceptance criteria before coding."
- Bug: "Propose a reproducing test and a fix without parity regressions."
- UI: "Consult the authorized design tokens, components and breakpoints."
- Review: "Compare this diff with the SPEC and quality rules; cite evidence and limitations."
"""

REFS = """References: Piano Louvor JA — `https://pianolouvorja.com.br` · GitHub — `https://github.com/Piano-Louvor-JA` · Codex MCP — `https://developers.openai.com/learn/docs-mcp`. Reference tools: `get_piano_product`, `get_piano_architecture`, `get_piano_repos`, `get_api_contracts`, `get_feature_parity`, `get_design_tokens`, `get_quality_gates`, `get_acceptance_criteria`, `get_wiki_guides`, `get_contribution_guidelines`.
"""

BLOCKS = {"clients": CLIENTS, "rbac": RBAC, "queries": QUERIES, "prompts": PROMPTS, "refs": REFS}

# parágrafos EN (mesmas chaves de LAYOUT) — extraídos por ordem, pulando
# headings/tables/code/lists (começam com #, |, ```, -)
EN_PROSE = {}
for g, body in EN.items():
    txt = body.split("\n---\n", 1)[1]
    paras = [p.strip() for p in txt.split("\n\n") if p.strip()]
    prose = [p for p in paras if p and p[0] not in "#|`-"]  # pula título/tagline também (#/prosa)
    prose = prose[1:]  # remove a tagline (1º parágrafo de prosa)
    keys = [k for t, k in LAYOUT[g] if t == "P"]
    assert len(prose) >= len(keys), (g, len(prose), len(keys))
    EN_PROSE[g] = dict(zip(keys, prose[:len(keys)]))


def render(guide, loc):
    fm = ("---\n" f"guide_id: {guide}\n" f"locale: {loc}\n" f"version: {VERSION}\n" +
          ("audience: [community, developer]\n" if guide == "developer" else "audience: [community]\n") +
          "required_scopes: [documentation:read]\n" +
          ("" if loc == "en" else f"translation-of: {guide}@{VERSION}\n") +
          f"updated: {UPDATED}\n---\n\n")
    title = TITLE_I18N[guide].get(loc, EN[guide].split("\n---\n", 1)[1].splitlines()[1][2:])
    out = [f"# {title}", ""]
    if loc == "en":
        out += ["Context before code. Evidence before approval.", ""]
    else:
        out += [TAG[loc], ""]
    for typ, key in LAYOUT[guide]:
        if typ == "H":
            h = key if loc == "en" else HEADING_I18N.get(key, {}).get(loc, key)
            out += [f"## {h}", ""]
        elif typ == "P":
            src = EN_PROSE[guide]
            val = PT_PROSE.get(guide, {}).get(key, src[key]) if loc == "pt" else src[key]
            out += [val, ""]
        elif typ == "B":
            out += [BLOCKS[key], ""]
        elif typ == "T":
            rows = TBL[(guide, key)]
            pt_rows = PT_PROSE.get(guide, {}).get("tbl" + str(key), {})
            out += ["| Symptom | Cause / fix |" if loc != "pt" else "| Sintoma | Causa / correção |", "|---|---|"]
            for sym, cause in rows:
                out.append(f"| {sym} | {pt_rows.get(sym, cause) if loc == 'pt' else cause} |")
            out.append("")
    return fm + "\n".join(out).rstrip() + "\n"


def main():
    made = 0
    for guide in GUIDES:
        for loc in LOCALES:
            if loc == "en":
                continue  # en.md é canônico, escrito à mão
            dst = os.path.join(WIKI, "guides", guide, f"{loc}.md")
            with open(dst, "w", encoding="utf-8", newline="\n") as f:
                f.write(render(guide, loc))
            made += 1
    print(f"gerados {made} arquivos (14 locales × 2 guias)")


if __name__ == "__main__":
    main()
