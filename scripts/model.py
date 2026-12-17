"""Controlled-Markdown parser and document model.

Single source of truth for every renderer. The grammar is deliberately small:

    ---                      YAML-ish front matter (key: value)
    ## / ###                 section head / sub-head
    > text                   pull quote
    - item / 1. item         lists
    | a | b |                tables (second row is the separator)
    ::: kind Title ... :::   containers (case/framework/practice/reflect/evidence/care/note)
    !figure id | caption     original diagram, declared in data/figures.json
    !lines N                 N ruled writing lines (workbook)
    ***                      section break
    **bold** *italic* [[key]]  inline emphasis and citation

Unknown citation keys fail the build rather than emitting a broken marker.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
MAN = ROOT / "manuscript"

BOX_KINDS = ("case", "framework", "practice", "reflect", "evidence", "care", "note")

INLINE = re.compile(r"(\[\[[A-Za-z0-9_]+\]\]|\*\*.+?\*\*|\*[^*\n]+?\*)")
TABLE_SEP = re.compile(r"^\|[\s:\-|]+\|$")


# --------------------------------------------------------------------------- data
def load_book() -> dict:
    return _smarten_obj(json.loads((DATA / "book.json").read_text(encoding="utf-8")))


def load_references():
    """Return (refs, nums). nums maps citation key -> 1-based reference number."""
    raw = json.loads((DATA / "references.json").read_text(encoding="utf-8"))
    refs = raw["references"] if isinstance(raw, dict) else raw
    refs = sorted(refs, key=lambda r: r.get("sort") or r["key"])
    nums = {r["key"]: i + 1 for i, r in enumerate(refs)}
    return refs, nums


def load_figure_specs() -> dict:
    raw = json.loads((DATA / "figures.json").read_text(encoding="utf-8"))
    figs = raw["figures"] if isinstance(raw, dict) else raw
    return {f["id"]: f for f in figs}


# --------------------------------------------------------------------------- inline
def smart_quotes(text: str) -> str:
    """Typographic quotes, applied once at the model layer so every edition agrees.

    The controlled sources are typed with straight marks. None of them uses a
    single mark as a quotation mark (checked by scripts/copyedit.py), so every
    apostrophe becomes a right single quote. Double marks are paired by
    position, looking through emphasis markup so that "**word**" pairs correctly.
    """
    out = []
    for i, ch in enumerate(text):
        if ch == "'":
            out.append("\u2019")
        elif ch == '"':
            j = i - 1
            while j >= 0 and text[j] in "*_":
                j -= 1
            prev = text[j] if j >= 0 else ""
            opening = prev == "" or prev.isspace() or prev in "([{\u2014\u2013"
            out.append("\u201c" if opening else "\u201d")
        else:
            out.append(ch)
    return "".join(out)


def _smarten_obj(obj):
    if isinstance(obj, str):
        return smart_quotes(obj)
    if isinstance(obj, list):
        return [_smarten_obj(x) for x in obj]
    if isinstance(obj, dict):
        return {k: _smarten_obj(v) for k, v in obj.items()}
    return obj


def parse_inline(text: str, nums=None) -> list:
    text = smart_quotes(text)
    runs: list = []
    pos = 0
    for m in INLINE.finditer(text):
        if m.start() > pos:
            runs.append({"text": text[pos:m.start()]})
        tok = m.group(0)
        if tok.startswith("[["):
            key = tok[2:-2]
            if nums is not None and key not in nums:
                raise KeyError(f"unknown citation key '{key}'")
            runs.append({"cite": key})
        elif tok.startswith("**"):
            for r in parse_inline(tok[2:-2], nums):
                r = dict(r)
                r["b"] = True
                runs.append(r)
        else:
            for r in parse_inline(tok[1:-1], nums):
                r = dict(r)
                r["i"] = True
                runs.append(r)
        pos = m.end()
    if pos < len(text):
        runs.append({"text": text[pos:]})
    return [r for r in runs if r.get("text", "") != "" or "cite" in r]


def runs_to_plain(runs) -> str:
    return "".join(r.get("text", "") for r in runs)


def runs_words(runs) -> int:
    return len(runs_to_plain(runs).split())


# --------------------------------------------------------------------------- blocks
def _split_row(line: str) -> list:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_blocks(lines: list, nums=None) -> list:
    blocks: list = []
    i = 0
    n = len(lines)
    while i < n:
        raw = lines[i]
        line = raw.rstrip()
        s = line.strip()
        if not s:
            i += 1
            continue

        if s == "***":
            blocks.append({"type": "break"})
            i += 1
            continue

        if s.startswith("!figure "):
            body = s[len("!figure "):]
            fid, _, cap = body.partition("|")
            blocks.append({"type": "figure", "id": fid.strip(),
                           "caption": parse_inline(cap.strip(), nums)})
            i += 1
            continue

        if s.startswith("!lines"):
            parts = s.split()
            k = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 2
            blocks.append({"type": "lines", "n": max(1, min(40, k))})
            i += 1
            continue

        if s.startswith(":::"):
            head = s[3:].strip()
            kind, _, title = head.partition(" ")
            kind = kind.strip().lower()
            title = title.strip()
            depth = 1
            j = i + 1
            inner: list = []
            while j < n:
                t = lines[j].strip()
                if t.startswith(":::"):
                    if t == ":::":
                        depth -= 1
                        if depth == 0:
                            break
                    else:
                        depth += 1
                inner.append(lines[j])
                j += 1
            blocks.append({"type": "box", "kind": kind, "title": smart_quotes(title),
                           "blocks": parse_blocks(inner, nums)})
            i = j + 1
            continue

        if s.startswith("### "):
            blocks.append({"type": "heading", "level": 3,
                           "text": parse_inline(s[4:].strip(), nums)})
            i += 1
            continue

        if s.startswith("## "):
            blocks.append({"type": "heading", "level": 2,
                           "text": parse_inline(s[3:].strip(), nums)})
            i += 1
            continue

        if s.startswith("# "):
            blocks.append({"type": "heading", "level": 1,
                           "text": parse_inline(s[2:].strip(), nums)})
            i += 1
            continue

        if s.startswith("> "):
            buf = []
            while i < n and lines[i].strip().startswith("> "):
                buf.append(lines[i].strip()[2:])
                i += 1
            blocks.append({"type": "quote", "text": parse_inline(" ".join(buf), nums)})
            continue

        if s.startswith("|"):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            header = _split_row(rows[0])
            body = rows[1:]
            if body and TABLE_SEP.match(body[0]):
                body = body[1:]
            blocks.append({
                "type": "table",
                "header": [parse_inline(c, nums) for c in header],
                "rows": [[parse_inline(c, nums) for c in _split_row(r)] for r in body],
            })
            continue

        if re.match(r"^[-*]\s+", s):
            items = []
            while i < n and re.match(r"^[-*]\s+", lines[i].strip()):
                items.append(parse_inline(re.sub(r"^[-*]\s+", "", lines[i].strip()), nums))
                i += 1
            blocks.append({"type": "list", "ordered": False, "items": items})
            continue

        if re.match(r"^\d+\.\s+", s):
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                items.append(parse_inline(re.sub(r"^\d+\.\s+", "", lines[i].strip()), nums))
                i += 1
            blocks.append({"type": "list", "ordered": True, "items": items})
            continue

        buf = []
        while i < n:
            t = lines[i].strip()
            if (not t or t.startswith((":::", "## ", "### ", "# ", "> ", "|", "!figure",
                                       "!lines", "***"))
                    or re.match(r"^[-*]\s+", t) or re.match(r"^\d+\.\s+", t)):
                break
            buf.append(t)
            i += 1
        if buf:
            blocks.append({"type": "para", "text": parse_inline(" ".join(buf), nums)})
    return blocks


def parse_file(path: Path, nums=None) -> dict:
    if not isinstance(path, Path):
        path = Path(path)
    text = path.read_text(encoding="utf-8")
    lines = text.split("\n")
    meta: dict = {}
    if lines and lines[0].strip() == "---":
        j = 1
        while j < len(lines) and lines[j].strip() != "---":
            k, _, v = lines[j].partition(":")
            if v:
                meta[k.strip()] = smart_quotes(v.strip())
            j += 1
        lines = lines[j + 1:]
    return {"meta": meta, "blocks": parse_blocks(lines, nums), "path": path}


# --------------------------------------------------------------------------- walks
def walk(blocks):
    for b in blocks:
        yield b
        if b["type"] == "box":
            yield from walk(b["blocks"])


def count_words(blocks) -> int:
    total = 0
    for b in walk(blocks):
        t = b["type"]
        if t in ("para", "heading", "quote"):
            total += runs_words(b["text"])
        elif t == "box":
            total += len(b["title"].split())
        elif t == "list":
            total += sum(runs_words(x) for x in b["items"])
        elif t == "table":
            total += sum(runs_words(c) for c in b["header"])
            total += sum(runs_words(c) for r in b["rows"] for c in r)
        elif t == "figure":
            total += runs_words(b["caption"])
    return total


def blocks_text(blocks) -> list:
    out = []
    for b in walk(blocks):
        t = b["type"]
        if t in ("para", "heading", "quote"):
            out.append(runs_to_plain(b["text"]))
        elif t == "box" and b["title"]:
            out.append(b["title"])
        elif t == "list":
            out += [runs_to_plain(x) for x in b["items"]]
        elif t == "table":
            out += [runs_to_plain(c) for c in b["header"]]
            out += [runs_to_plain(c) for r in b["rows"] for c in r]
        elif t == "figure":
            out.append(runs_to_plain(b["caption"]))
    return out


def prose_text(blocks) -> list:
    """Prose only: tables and list items excluded (their cells are not sentences)."""
    out = []
    for b in blocks:
        t = b["type"]
        if t in ("para", "heading", "quote"):
            out.append(runs_to_plain(b["text"]))
        elif t == "box":
            out += prose_text(b["blocks"])
    return out


def prose_no_boilerplate(blocks) -> list:
    """Prose for the opener audit.

    Reflection prompts, practice instructions and evidence-classification notes are
    deliberately parallel across chapters ("Which of your…", "Time cost. Thirty
    minutes to…", "The claim that … is …"); counting their boilerplate as stylistic
    tics is a false positive.
    """
    out = []
    for b in blocks:
        t = b["type"]
        # Section headings are titles, not sentences: excluded from the opener audit.
        if t in ("para", "quote"):
            out.append(runs_to_plain(b["text"]))
        # Care boxes carry safety language. Its wording is deliberately identical
        # across chapters and must not be varied to satisfy a style screen.
        elif t == "box" and b["kind"] not in ("reflect", "practice", "evidence", "care"):
            out += prose_no_boilerplate(b["blocks"])
    return out


def collect_citations(blocks, out: set):
    for b in walk(blocks):
        runs = []
        t = b["type"]
        if t in ("para", "heading", "quote"):
            runs = b["text"]
        elif t == "list":
            runs = [r for it in b["items"] for r in it]
        elif t == "table":
            runs = [r for c in b["header"] for r in c]
            runs += [r for row in b["rows"] for c in row for r in c]
        elif t == "figure":
            runs = b["caption"]
        for r in runs:
            if "cite" in r:
                out.add(r["cite"])
    return out


def box_kinds(blocks) -> dict:
    counts: dict = {}
    for b in blocks:
        if b["type"] == "box":
            counts[b["kind"]] = counts.get(b["kind"], 0) + 1
    return counts


def chapter_files() -> list:
    return sorted((MAN / "chapters").glob("ch*.md"))
