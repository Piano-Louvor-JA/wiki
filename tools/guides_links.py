#!/usr/bin/env python3
"""DOCS-01 G2: links — relativos/âncoras resolvem; domínios ∈ allowlist; zero URLs privadas.

- canonical_url do guia deve casar com o padrão
  https://github.com/Piano-Louvor-JA/wiki/blob/<ref>/guides/<guide>/<locale>.md
  (derivado no sync MCP; aqui validamos QUALQUER link do repo wiki que siga o padrão);
- pdf_url deve casar com
  https://github.com/Piano-Louvor-JA/wiki/releases/download/guides-v<version>/piano-mcp-<guide>-<locale>.pdf;
- domínios externos permitidos: pianolouvorja.com.br, github.com,
  developers.openai.com, piano.137.131.142.73.sslip.io (exceção FQDN ADR-D01-5);
- zero URLs privadas: 10.0.0.19, :8095, /home/, localhost, 31.97.*.
"""
import re
import sys
from pathlib import Path

WIKI = Path(__file__).resolve().parents[1]
ALLOW_DOMAINS = {"pianolouvorja.com.br", "github.com", "developers.openai.com",
                 "piano.137.131.142.73.sslip.io"}
PRIVATE = [r"10\.0\.0\.19", r":8095", r"/home/", r"localhost", r"31\.97\.[0-9]{1,3}\.[0-9]{1,3}"]
CANON_RX = re.compile(r"github\.com/Piano-Louvor-JA/wiki/blob/[0-9a-f]{7,40}/guides/[a-z]+/[a-z-]+\.md")
PDF_RX = re.compile(r"github\.com/Piano-Louvor-JA/wiki/releases/download/guides-v[0-9.]+/piano-mcp-[a-z]+-[a-z-]+\.pdf")
URL_RX = re.compile(r"https?://([^/\s)]+)")


def run_gate(base: Path) -> list:
    errors = []
    files = sorted((base / "guides").rglob("*.md"))
    for p in files:
        s = p.read_text(encoding="utf-8")
        for m in URL_RX.finditer(s):
            host = m.group(1).strip("`")
            if host not in ALLOW_DOMAINS:
                errors.append(f"{p.name}: domínio fora da allowlist: {host}")
        for pat in PRIVATE:
            if re.search(pat, s):
                errors.append(f"{p.name}: URL/valor privado detectado ({pat})")
        # links markdown relativos → resolvem no repo
        for m in re.finditer(r"\]\(([^)]+)\)", s):
            href = m.group(1)
            if href.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target = href.split("#")[0]
            if target and not (base / target).exists():
                errors.append(f"{p.name}: link relativo quebrado: {href}")
        # âncoras locais
        for m in re.finditer(r"\]\(#[^)]+\)", s):
            errors.append(f"{p.name}: âncora interna não suportada na paridade: {m.group(0)}")
    # padrões §3.3: qualquer link blob/ do wiki em guides/ deve casar CANON_RX
    for p in files:
        s = p.read_text(encoding="utf-8")
        for m in re.finditer(r"github\.com/Piano-Louvor-JA/wiki/\S+", s):
            u = m.group(0).rstrip(").`")
            if "/blob/" in u and not CANON_RX.search(u):
                errors.append(f"{p.name}: canonical_url fora do padrão §3.3: {u}")
            if "/releases/download/" in u and not PDF_RX.search(u):
                errors.append(f"{p.name}: pdf_url fora do padrão §3.3: {u}")
    return errors


if __name__ == "__main__":
    errs = run_gate(WIKI)
    for e in errs:
        print("ERRO:", e)
    print(f"links: {'OK' if not errs else 'FAIL'}")
    sys.exit(1 if errs else 0)
