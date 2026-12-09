#!/usr/bin/env python3
"""DOCS-01: build dos 30 PDFs públicos (pandoc/xelatex — ADR-D01-3, pipeline provado do repo MCP).

Nome dos assets: piano-mcp-<guide>-<locale>.pdf (padrão §3.3 pdf_url).
Reprodutível: SOURCE_DATE_EPOCH fixo (passado pelo CI) + data de capa fixa
(usa a data `updated` do frontmatter, não a data corrente).
"""
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

WIKI = Path(__file__).resolve().parents[1]
GUIDES = WIKI / "guides"
OUT = Path(os.environ.get("GUIDES_PDF_OUT", WIKI / "dist" / "guides"))
LOCALES = ["en", "pt", "es", "fr", "ru", "uk", "ja", "ko", "zh", "tr", "ar", "hi", "it", "nl", "pl"]
FONTS = {"ja": "Noto Serif CJK SC", "ko": "Noto Serif CJK SC", "zh": "Noto Serif CJK SC",
         "ar": "FreeSerif", "hi": "FreeSerif", "ru": "FreeSerif", "uk": "FreeSerif"}


def _pdf_string(data: bytes, i: int):
    """Parse de uma PDF string em data[i] — '(' literal (com escapes/octal) ou '<' hex.
    Retorna (bytes, índice_apos)."""
    if data[i:i + 1] == b"(":
        j, depth, out = i + 1, 1, bytearray()
        while j < len(data):
            c = data[j:j + 1]
            if c == b"\\":
                nxt = data[j + 1:j + 2]
                if nxt and nxt.isdigit():
                    k, oct_ = j + 1, b""
                    while k < len(data) and len(oct_) < 3 and data[k:k + 1].isdigit():
                        oct_ += data[k:k + 1]
                        k += 1
                    out.append(int(oct_, 8) & 0xFF)
                    j = k
                    continue
                out.extend({b"n": b"\n", b"r": b"\r", b"t": b"\t", b"b": b"\b", b"f": b"\f"}.get(nxt, nxt))
                j += 2
                continue
            if c == b")":
                depth -= 1
                if depth == 0:
                    return bytes(out), j + 1
                out += c
            else:
                if c == b"(":
                    depth += 1
                out += c
            j += 1
        return bytes(out), j
    j = data.index(b">", i)
    h = data[i + 1:j]
    if len(h) % 2:
        h += b"0"
    return bytes.fromhex(h.decode()), j + 1


def _deterministic_id(data: bytes) -> bytes:
    """G4: xelatex gera /ID aleatório — em forma hex (<...><...>) OU literal
    escapada ((\\272...)(\\272...)). Ambas são normalizadas para a forma hex com
    valor = sha256 do PDF com o /ID zerado, tornando o build byte-reprodutível
    dado SOURCE_DATE_EPOCH. /ID vive no trailer (fim do arquivo) ou no dict do
    xref-stream (último objeto): nenhuma table de offsets depende do seu tamanho."""
    idx = data.find(b"/ID[")
    if idx < 0:
        return data
    i = idx + 4
    ida, i = _pdf_string(data, i)
    idb, i = _pdf_string(data, i)
    if i >= len(data) or data[i:i + 1] != b"]" or ida != idb:
        return data
    end = i + 1
    zeroed = data[:idx] + b"/ID[]" + data[end:]
    det = hashlib.sha256(zeroed).hexdigest()[:32].encode()
    return data[:idx] + b"/ID[<" + det + b"><" + det + b">]" + data[end:]


def build_pdf(src: Path, dst: Path, lang: str, updated: str) -> None:
    cmd = ["pandoc", str(src), "-o", str(dst), "--pdf-engine=xelatex", "--toc",
           "-V", "geometry:margin=2cm",
           "-V", f"date={updated}"]  # data de capa fixa (não a corrente)
    if lang in FONTS:
        cmd += ["-V", f"mainfont={FONTS[lang]}"]
    env = dict(os.environ)
    env.setdefault("SOURCE_DATE_EPOCH", "0")  # reprodutibilidade (CI fixa do commit)
    subprocess.run(cmd, check=True, capture_output=True, env=env)
    dst.write_bytes(_deterministic_id(dst.read_bytes()))


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    check_only = "--check" in sys.argv
    errors, made = [], 0
    for guide in ("installation", "developer"):
        for loc in LOCALES:
            src = GUIDES / guide / f"{loc}.md"
            if not src.is_file():
                errors.append(f"missing guides/{guide}/{loc}.md")
                continue
            m = re.search(r"^updated:\s*(\S+)", src.read_text(encoding="utf-8"), re.M)
            updated = m.group(1) if m else "1970-01-01"
            if check_only:
                made += 1
                continue
            dst = OUT / f"piano-mcp-{guide}-{loc}.pdf"
            try:
                build_pdf(src, dst, loc, updated)
                made += 1
                print(f"ok {dst.name} {dst.stat().st_size}B")
            except subprocess.CalledProcessError as e:
                errors.append(f"pdf {guide}/{loc}: {e.stderr.decode()[:200]}")
    total = 30 if not check_only else 30
    print(f"\nPDFs: {made}/{total} | erros: {len(errors)}")
    for e in errors:
        print("ERRO:", e)
    return 1 if errors or made != total else 0


if __name__ == "__main__":
    raise SystemExit(main())
