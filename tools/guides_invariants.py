#!/usr/bin/env python3
"""DOCS-01 G3 (port do repo MCP): invariantes — identificadores byte-idênticos nos 30 mds.

Comandos por cliente + URL real + `tools/call` + nomes de tools byte-idênticos
entre idiomas; `401` e `-32001` preservados (GLOBAL-01).
"""
import sys
from pathlib import Path

WIKI = Path(__file__).resolve().parents[1]
INVARIANTS = [
    "https://piano.137.131.142.73.sslip.io/mcp",
    "tools/call", "tools/list", "401", "-32001", "rbac.access_denied",
    "get_piano_product", "get_api_contracts", "get_contribution_guidelines",
    "get_context_freshness", "get_wiki_guides", "documentation:read",
]
# comandos de cliente (G3): presentes em TODOS os installation/*.md
CLIENT_CMDS = ["codex mcp add piano", "claude mcp add --transport http piano"]


def run_gate(base: Path) -> list:
    errors = []
    g = base / "guides"
    for p in sorted(g.rglob("*.md")):
        s = p.read_text(encoding="utf-8")
        guide = p.parent.name
        for inv in INVARIANTS:
            if guide == "installation" and inv in ("rbac.access_denied", "get_contribution_guidelines", "get_piano_product", "get_api_contracts", "get_wiki_guides"):
                continue  # invariantes específicos do developer não exigidos no installation
            if inv not in s:
                errors.append(f"{p.parent.name}/{p.name}: invariante ausente {inv}")
    for p in sorted((g / "installation").glob("*.md")):
        s = p.read_text(encoding="utf-8")
        for cmd in CLIENT_CMDS:
            if cmd not in s:
                errors.append(f"installation/{p.name}: comando de cliente ausente: {cmd}")
    return errors


if __name__ == "__main__":
    errs = run_gate(WIKI)
    for e in errs:
        print("ERRO:", e)
    print(f"invariants: {'OK' if not errs else 'FAIL'}")
    sys.exit(1 if errs else 0)
