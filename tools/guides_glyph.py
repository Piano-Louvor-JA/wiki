#!/usr/bin/env python3
"""DOCS-01 G7: renderização CJK/RTL — pdftotext de cada PDF contém a sentinela do idioma.

Cobertura de glifos + presença de texto (NÃO layout visual RTL — inspeção
visual final é humana, antes da tag). Sentinela = tagline do locale, definida
em tools/fixtures/guides_sentinels.json. 15/15 locales × 2 guias.
--selftest = prova RED: sentinela ausente deve falhar.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_guides_pdf as B  # noqa: E402

WIKI = Path(__file__).resolve().parents[1]
SENTINELS = json.loads((WIKI / "tools" / "fixtures" / "guides_sentinels.json").read_text(encoding="utf-8"))


def pdf_text(pdf: Path) -> str:
    r = subprocess.run(["pdftotext", str(pdf), "-"], check=True, capture_output=True)
    return r.stdout.decode("utf-8", "replace")


# pdftotext reverte a ordem de palavras em RTL (ar) e normaliza apóstrofos
# tipográficos ('->’). O gate G7 valida COBERTURA DE GLIFOS (todos os tokens
# da sentinela renderizados no PDF), não a ordem visual — layout final é
# inspeção humana. Comparação = multiset de tokens normalizados.
import re as _re


def _tokens(s: str) -> list:
    s = s.replace("’", "'").replace("‘", "'")
    s = _re.sub(r"[^\w\s\u0600-\u06FF\u0400-\u04FF\u3040-\u30FF\uAC00-\uD7AF]", " ", s)
    return [t for t in s.split() if t]


def _has_sentinel(sentinel: str, text: str) -> bool:
    want = _tokens(sentinel)
    if not want:
        return False
    have = _tokens(text)
    # todos os tokens da sentinela presentes (contagem) no texto extraído
    from collections import Counter
    return not (Counter(want) - Counter(have))


def run_gate(base: Path, pdfdir: Path) -> list:
    errors = []
    for guide in ("installation", "developer"):
        for loc in B.LOCALES:
            pdf = pdfdir / f"piano-mcp-{guide}-{loc}.pdf"
            if not pdf.is_file():
                errors.append(f"missing pdf {guide}/{loc}")
                continue
            if not _has_sentinel(SENTINELS.get(loc, ""), pdf_text(pdf)):
                errors.append(f"{guide}/{loc}.pdf: sentinela ausente: {SENTINELS.get(loc)!r}")
    return errors


def selftest():
    """RED: PDF cujo texto não contém a sentinela DEVE falhar."""
    with tempfile.TemporaryDirectory() as td:
        d = Path(td)
        # gera um pdf do EN mas valida como se fosse pt → sentinela pt ausente
        src = WIKI / "guides" / "developer" / "en.md"
        B.build_pdf(src, d / "piano-mcp-developer-pt.pdf", "en", "2026-12-08")
        errs = run_gate(WIKI, d)
        bad = [e for e in errs if "sentinela ausente" in e and "pt" in e]
        if not bad:
            print("SELFTEST FALHOU: sentinela ausente não detectada")
            return 1
        print("SELFTEST OK: caso conhecido-ruim detectado")
        return 0


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    pdfdir = Path(sys.argv[1]) if len(sys.argv) > 1 else WIKI / "dist" / "guides"
    errs = run_gate(WIKI, pdfdir)
    for e in errs:
        print("ERRO:", e)
    print(f"glyph: {'OK' if not errs else 'FAIL'}")
    sys.exit(1 if errs else 0)
