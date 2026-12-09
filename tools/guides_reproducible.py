#!/usr/bin/env python3
"""DOCS-01 G4: PDFs reproduzíveis — duplo build sha256-idêntico com SOURCE_DATE_EPOCH fixo.

Builda cada PDF 2× (diretórios a/ e b/) com o mesmo SOURCE_DATE_EPOCH (passado
via env; default = mtime determinístico 0) e compara sha256. 30/30 idênticos.
"""
import hashlib
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_guides_pdf as B  # noqa: E402

WIKI = Path(__file__).resolve().parents[1]


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def run_gate(base: Path, workdir: Path) -> list:
    errors = []
    import re
    for guide in ("installation", "developer"):
        for loc in B.LOCALES:
            src = base / "guides" / guide / f"{loc}.md"
            if not src.is_file():
                errors.append(f"missing {guide}/{loc}.md")
                continue
            m = re.search(r"^updated:\s*(\S+)", src.read_text(encoding="utf-8"), re.M)
            updated = m.group(1) if m else "1970-01-01"
            ha, hb = [], []
            for sub in ("a", "b"):
                out = workdir / sub
                out.mkdir(parents=True, exist_ok=True)
                dst = out / f"piano-mcp-{guide}-{loc}.pdf"
                try:
                    B.build_pdf(src, dst, loc, updated)
                    (ha if sub == "a" else hb).append(sha(dst))
                except Exception as e:  # noqa: BLE001
                    errors.append(f"pdf {guide}/{loc} ({sub}): {e}")
                    (ha if sub == "a" else hb).append(None)
            if ha and hb and ha[-1] != hb[-1]:
                errors.append(f"{guide}/{loc}.pdf: duplo build divergiu ({ha[-1][:12]} ≠ {hb[-1][:12]})")
    return errors


if __name__ == "__main__":
    import tempfile
    epoch = os.environ.get("SOURCE_DATE_EPOCH", "0")
    os.environ["SOURCE_DATE_EPOCH"] = epoch
    with tempfile.TemporaryDirectory() as td:
        errs = run_gate(WIKI, Path(td))
    for e in errs:
        print("ERRO:", e)
    print(f"reproducible: {'OK' if not errs else 'FAIL'} (SOURCE_DATE_EPOCH=" + epoch + ")")
    sys.exit(1 if errs else 0)
