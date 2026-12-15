#!/usr/bin/env python3
"""
Generátor vzdáleného znalostního balíčku blaze-harmony-bundle.json
pro aplikaci AI Lektor & BLAZE HARMONY (Antigravity Edition).

Načte oficiální PDF manuály (případně .txt/.md podklady) ze složky `pdfs/`,
vytěží z nich text, připojí centrální servisní pravidla z `rules.json`
a uloží výsledný balíček `blaze-harmony-bundle.json`.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import unicodedata
from pathlib import Path
from typing import Any


def slugify(text: str) -> str:
    """Převede název souboru na stabilní ASCII identifikátor."""
    normalized = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", normalized).strip("-").lower()
    return slug or "document"


def extract_pdf_text(pdf_path: Path) -> str:
    """Vytěží text z PDF pomocí dostupné knihovny (pypdf, pymupdf nebo pdfplumber)."""
    # 1. pypdf
    try:
        from pypdf import PdfReader  # type: ignore

        reader = PdfReader(str(pdf_path))
        pages = [page.extract_text() or "" for page in reader.pages]
        return "\n\n".join(p.strip() for p in pages if p and p.strip())
    except ImportError:
        pass

    # 2. PyMuPDF (fitz)
    try:
        import fitz  # type: ignore

        with fitz.open(str(pdf_path)) as doc:
            pages = [page.get_text("text") or "" for page in doc]
        return "\n\n".join(p.strip() for p in pages if p and p.strip())
    except ImportError:
        pass

    # 3. pdfplumber
    try:
        import pdfplumber  # type: ignore

        with pdfplumber.open(str(pdf_path)) as pdf:
            pages = [page.extract_text() or "" for page in pdf.pages]
        return "\n\n".join(p.strip() for p in pages if p and p.strip())
    except ImportError:
        pass

    raise RuntimeError(
        "Chybí knihovna pro čtení PDF. Nainstalujte např.: pip install pypdf"
    )


def load_rules(rules_file: Path) -> list[dict[str, Any]]:
    """Načte centrální pravidla ze souboru JSON (seznam řetězců nebo objektů)."""
    if not rules_file.exists():
        return []

    raw = json.loads(rules_file.read_text(encoding="utf-8"))
    if not isinstance(raw, list):
        raise ValueError(f"Soubor {rules_file} musí obsahovat JSON pole pravidel.")

    now_iso = dt.datetime.now(dt.timezone.utc).isoformat()
    normalized: list[dict[str, Any]] = []

    for idx, item in enumerate(raw, start=1):
        if isinstance(item, str):
            text = item.strip()
            if text:
                normalized.append(
                    {
                        "id": f"central-rule-{idx}",
                        "text": text,
                        "source": "remote",
                        "createdAt": now_iso,
                    }
                )
        elif isinstance(item, dict):
            text = str(item.get("text", "")).strip()
            if text:
                normalized.append(
                    {
                        "id": str(item.get("id") or f"central-rule-{idx}"),
                        "text": text,
                        "source": "remote",
                        "createdAt": str(item.get("createdAt") or now_iso),
                    }
                )

    return normalized


def build_docs(pdfs_dir: Path) -> list[dict[str, Any]]:
    """Zpracuje všechny PDF/TXT/MD soubory ve vstupním adresáři."""
    if not pdfs_dir.exists():
        return []

    supported_exts = {".pdf", ".txt", ".md"}
    files = sorted(
        p for p in pdfs_dir.iterdir()
        if p.is_file() and p.suffix.lower() in supported_exts
    )

    docs: list[dict[str, Any]] = []
    for file_path in files:
        if file_path.suffix.lower() == ".pdf":
            content = extract_pdf_text(file_path)
            category = "PDF Manuál"
        else:
            content = file_path.read_text(encoding="utf-8").strip()
            category = "Technický podklad"

        if not content:
            print(f"[VAROVÁNÍ] Soubor {file_path.name} neobsahuje žádný extrahovatelný text, přeskakuji.")
            continue

        mtime = dt.datetime.fromtimestamp(file_path.stat().st_mtime, tz=dt.timezone.utc)
        title = file_path.stem.replace("_", " ").replace("-", " ").strip()

        docs.append(
            {
                "id": f"manual-{slugify(file_path.stem)}",
                "title": title,
                "category": category,
                "updatedAt": mtime.date().isoformat(),
                "enabled": True,
                "content": content,
            }
        )
        print(f"[OK] Zpracován dokument: {file_path.name} ({len(content)} znaků)")

    return docs


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Vygeneruje blaze-harmony-bundle.json ze složky s PDF manuály a centrálních pravidel."
    )
    parser.add_argument("--pdfs-dir", type=Path, default=Path("pdfs"), help="Složka se zdrojovými PDF/TXT soubory")
    parser.add_argument("--rules-file", type=Path, default=Path("rules.json"), help="Soubor s centrálními pravidly")
    parser.add_argument("--output", type=Path, default=Path("blaze-harmony-bundle.json"), help="Výstupní JSON balíček")
    parser.add_argument("--version", type=str, default=dt.date.today().isoformat(), help="Verze balíčku")
    args = parser.parse_args()

    docs = build_docs(args.pdfs_dir)
    rules = load_rules(args.rules_file)

    bundle = {
        "app": "AI Lektor & BLAZE HARMONY (Antigravity Edition)",
        "version": args.version,
        "updatedAt": dt.datetime.now(dt.timezone.utc).isoformat(),
        "docs": docs,
        "rules": rules,
    }

    args.output.write_text(json.dumps(bundle, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nHotovo: vygenerováno {len(docs)} dokumentů a {len(rules)} pravidel -> {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
