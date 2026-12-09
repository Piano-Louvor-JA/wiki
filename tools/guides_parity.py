#!/usr/bin/env python3
"""DOCS-01 G1+G6: paridade 15 idiomas × 2 guias + status de tradução derivado.

- 30 mds (2 guias × 15 locales); frontmatter §3.2 completo;
- contagem de seções (installation=4, developer=7) por locale;
- translation-of OBRIGATÓRIO nas 28 traduções, no formato <guide>@<version>;
- G6 (derivado, nunca manual): translation-of@version == versão do EN →
  up-to-date; ≠ → outdated; frontmatter ausente → unknown. Gate falha com
  qualquer outdated/unknown.
- teste conhecido-ruim (RED): --selftest injeta guia com translation-of
  desatualizado e espera FALHA (SPEC §6 prova de gate).
"""
import re
import sys
import tempfile
import os
from pathlib import Path

WIKI = Path(__file__).resolve().parents[1]
G = WIKI / "guides"
LOCALES = ["en", "pt", "es", "fr", "ru", "uk", "ja", "ko", "zh", "tr", "ar", "hi", "it", "nl", "pl"]
SECTIONS = {"installation": 4, "developer": 7}
FM_KEYS = ["guide_id", "locale", "version", "audience", "required_scopes", "updated"]
SCOPES_OK = {"documentation:read"}


def parse_fm(text: str):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fm = {}
    for ln in m.group(1).splitlines():
        if ":" in ln:
            k, v = ln.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm


def translation_status(fm, en_version):
    if fm is None or "translation-of" not in fm:
        return "unknown"
    m = re.match(r"^([a-z-]+)@([\d.]+)$", fm["translation-of"])
    if not m:
        return "unknown"
    return "up-to-date" if m.group(2) == en_version else "outdated"


def run_gate(base: Path) -> list:
    errors = []
    g = base / "guides"
    for guide, want in SECTIONS.items():
        for loc in LOCALES:
            p = g / guide / f"{loc}.md"
            if not p.exists():
                errors.append(f"missing {guide}/{loc}.md (G1)")
                continue
            text = p.read_text(encoding="utf-8")
            fm = parse_fm(text)
            if fm is None:
                errors.append(f"{guide}/{loc}.md: sem frontmatter §3.2 (G6 → unknown)")
                continue
            for k in FM_KEYS:
                if k not in fm:
                    errors.append(f"{guide}/{loc}.md: frontmatter sem {k}")
            if fm.get("guide_id") != guide or fm.get("locale") != loc:
                errors.append(f"{guide}/{loc}.md: guide_id/locale divergentes: {fm.get('guide_id')}/{fm.get('locale')}")
            if loc != "en" and "translation-of" not in fm:
                errors.append(f"{guide}/{loc}.md: translation-of ausente (G1)")
            scopes = set(re.findall(r"[a-z:]+", fm.get("required_scopes", "")))
            if not scopes or not scopes <= SCOPES_OK:
                errors.append(f"{guide}/{loc}.md: required_scopes inválido: {fm.get('required_scopes')}")
            n = sum(1 for ln in text.splitlines() if ln.startswith("## "))
            if n != want:
                errors.append(f"{guide}/{loc}.md: {n} seções (esperado {want})")
    # G6: versões — EN define a versão canônica; traduções devem casar
    for guide in SECTIONS:
        en = g / guide / "en.md"
        if not en.exists():
            continue
        fme = parse_fm(en.read_text(encoding="utf-8"))
        en_version = (fme or {}).get("version")
        for loc in LOCALES[1:]:
            p = g / guide / f"{loc}.md"
            if not p.exists():
                continue
            st = translation_status(parse_fm(p.read_text(encoding="utf-8")), en_version)
            if st != "up-to-date":
                errors.append(f"{guide}/{loc}.md: translation_status={st} (G6)")
    n_files = len(list(g.rglob("*.md")))
    if n_files != 30:
        errors.append(f"contagem: {n_files} mds (esperado 30)")
    return errors


def selftest():
    """RED: guia com translation-of desatualizado DEVE falhar (prova do gate)."""
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        (base / "guides").parent.mkdir(exist_ok=True)
        for guide in SECTIONS:
            (base / "guides" / guide).mkdir(parents=True)
            for loc in LOCALES:
                src = G / guide / "en.md"
                txt = src.read_text(encoding="utf-8")
                if loc != "en":
                    txt = txt.replace("guide_id: installation", "x")
                    txt = "---\nguide_id: " + guide + "\nlocale: " + loc + \
                          "\nversion: 1.1.0\naudience: [community]\n" + \
                          "required_scopes: [documentation:read]\n" + \
                          "translation-of: " + guide + "@1.1.0\nupdated: 2026-12-08\n---\n" + \
                          txt.split("\n---\n", 1)[1]
                (base / "guides" / guide / f"{loc}.md").write_text(txt, encoding="utf-8")
        errs = run_gate(base)
        bad = [e for e in errs if "translation_status=outdated" in e]
        if not bad:
            print("SELFTEST FALHOU: guia desatualizado não detectado")
            return 1
        print(f"SELFTEST OK: {len(bad)} casos conhecidos-ruim detectados")
        return 0


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    errs = run_gate(WIKI)
    for e in errs:
        print("ERRO:", e)
    print(f"parity: {'OK' if not errs else 'FAIL'}")
    sys.exit(1 if errs else 0)
