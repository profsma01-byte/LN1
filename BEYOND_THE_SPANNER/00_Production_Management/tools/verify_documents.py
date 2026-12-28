#!/usr/bin/env python3
"""Verify BTS document builds: page counts, word counts, footer presence,
DOCX integrity, placeholder counts. Writes a JSON report and prints a table.

Usage: verify_documents.py [--json-out PATH] SOURCE.md [SOURCE.md ...]
Each source is expected beside its built .pdf and .docx (same basename).
"""
import argparse, json, os, re, sys

INSTITUTION = "TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA"


def md_word_count(path):
    text = open(path, encoding="utf-8").read()
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            text = text[end + 5:]
    text = re.sub(r"\[\[PAGEBREAK\]\]", " ", text)
    text = re.sub(r"[#>*`_|-]+", " ", text)
    text = re.sub(r"\*\*?", " ", text)
    words = [w for w in re.findall(r"[A-Za-z0-9][A-Za-z0-9'./%-]*", text)]
    return len(words), text


def check(src):
    import fitz
    from docx import Document
    base = os.path.splitext(os.path.abspath(src))[0]
    pdf, docx = base + ".pdf", base + ".docx"
    words, _ = md_word_count(src)
    raw = open(src, encoding="utf-8").read()
    out = {
        "source": os.path.basename(src),
        "md_words_body": words,
        "placeholders_to_be_confirmed": raw.count("[TO BE CONFIRMED"),
        "proposed_markers": len(re.findall(r"proposed", raw, re.I)),
        "pdf_exists": os.path.exists(pdf),
        "docx_exists": os.path.exists(docx),
    }
    if out["pdf_exists"]:
        with fitz.open(pdf) as d:
            out["pdf_pages"] = d.page_count
            out["pdf_bytes"] = os.path.getsize(pdf)
            footer_pages = 0
            pdf_words = 0
            for page in d:
                t = page.get_text()
                pdf_words += len(re.findall(r"\S+", t))
                if INSTITUTION in t:
                    footer_pages += 1
            out["pdf_words_extracted"] = pdf_words
            out["pdf_pages_with_institution_name"] = footer_pages
            out["pdf_metadata_title"] = d.metadata.get("title", "")
    if out["docx_exists"]:
        doc = Document(docx)
        texts = [p.text for p in doc.paragraphs]
        for t in doc.tables:
            for row in t.rows:
                for c in row.cells:
                    texts.append(c.text)
        out["docx_paragraphs"] = len(doc.paragraphs)
        out["docx_tables"] = len(doc.tables)
        out["docx_words"] = len(re.findall(r"\S+", " ".join(texts)))
        out["docx_bytes"] = os.path.getsize(docx)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sources", nargs="+")
    ap.add_argument("--json-out", default=None)
    args = ap.parse_args()
    results = [check(s) for s in args.sources]
    for r in results:
        print(f"{r['source']}: PDF {r.get('pdf_pages','?')}pp (name on "
              f"{r.get('pdf_pages_with_institution_name','?')}pp), MD body words "
              f"{r['md_words_body']}, DOCX words {r.get('docx_words','?')}, "
              f"tables {r.get('docx_tables','?')}, placeholders {r['placeholders_to_be_confirmed']}")
    if args.json_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
        json.dump(results, open(args.json_out, "w", encoding="utf-8"), indent=2)
        print("JSON:", args.json_out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
