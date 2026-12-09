#!/usr/bin/env python3
"""DOCS-01 G5 (port do repo MCP + sanitização B8): conteúdo restrito — blocklist zero matches.

Blocklist: PINs, /etc/, roles.json, audit.jsonl, 10.0.0.19, :8095, /home/ubuntu,
tokens (ghp_/gho_/github_pat/sk-), nomes pessoais (B8), emails pessoais.
EXCEÇÃO EXPLÍCITA (ADR-D01-5): FQDN público piano.137.131.142.73.sslip.io.
Roda NO CI (não manual — lição B3/B5). --selftest = prova RED: guia com PIN
DEVE falhar.
"""
import re
import sys
import tempfile
from pathlib import Path

WIKI = Path(__file__).resolve().parents[1]
FQDN = "piano.137.131.142.73.sslip.io"
FORBIDDEN = [
    r"PIN[:=]\s*[0-9]{4,}", r"/etc/", r"roles\.json", r"audit\.jsonl",
    r"10\.0\.0\.19", r":8095", r"/home/ubuntu", r"/home/rafael",
    r"ghp_[A-Za-z0-9]{36}", r"gho_[A-Za-z0-9]{36}",
    r"github_pat_[A-Za-z0-9_]{22,}", r"sk-[A-Za-z0-9]{20,}",
    r"BEGIN (RSA |EC )?PRIVATE KEY",
    r"rafael[\s_-]?zendron", r"ezequias[\s_-]?(rodrigues|fonseca)", r"rafaelejosi",
    r"rafael\.zendron[0-9]*@gmail\.com", r"ezequiasfonseca@gmail\.com",
    r"Piano@2026",
]


def run_gate(base: Path) -> list:
    errors = []
    for p in sorted((base / "guides").rglob("*.md")):
        s = p.read_text(encoding="utf-8")
        for pat in FORBIDDEN:
            for m in re.finditer(pat, s, re.IGNORECASE):
                errors.append(f"{p.parent.name}/{p.name}: blocklist match: {pat} → {m.group(0)!r}")
    return errors


def selftest():
    """RED: guia com PIN/roles.json DEVE falhar (prova do gate)."""
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        (base / "guides" / "developer").mkdir(parents=True)
        (base / "guides" / "developer" / "en.md").write_text(
            "contact roles.json PIN=1234 /etc/piano-mcp/env", encoding="utf-8")
        errs = run_gate(base)
        if len(errs) < 3:
            print("SELFTEST FALHOU: casos conhecidos-ruim não detectados")
            return 1
        print(f"SELFTEST OK: {len(errs)} casos conhecidos-ruim detectados")
        return 0


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    errs = run_gate(WIKI)
    for e in errs:
        print("ERRO:", e)
    print(f"leak: {'OK' if not errs else 'FAIL'}")
    sys.exit(1 if errs else 0)
