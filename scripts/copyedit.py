"""Mechanical copy-edit sweep: consistency, not judgement.

This is the pass a copy-editor would automate before reading for sense. It
finds doubled words, spacing and punctuation faults, mixed spelling varieties,
dash and range style, broken internal cross-references and inconsistent casing
of the book's own coined terms. It does not rewrite anything: every finding is
reported with its file, line and context so a human can decide.

    .venv/bin/python scripts/copyedit.py

Outputs qa/COPYEDIT_REPORT.md and qa/copyedit_results.json. Advisory: exit 0.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

from model import MAN, ROOT, chapter_files, load_book, load_references, parse_file

QA = ROOT / "qa"

# American -> British. The book is set in British English; reference titles are
# exempt because a cited title must keep the spelling it was published with.
US_GB = {
    "behavior": "behaviour", "behaviors": "behaviours", "behavioral": "behavioural",
    "color": "colour", "colors": "colours", "colored": "coloured",
    "favor": "favour", "favors": "favours", "favorite": "favourite",
    "labor": "labour", "neighbor": "neighbour", "neighbors": "neighbours",
    "neighborhood": "neighbourhood", "harbor": "harbour",
    "organize": "organise", "organized": "organised", "organizing": "organising",
    "organization": "organisation", "organizations": "organisations",
    "organizational": "organisational",
    "recognize": "recognise", "recognized": "recognised", "recognizing": "recognising",
    "realize": "realise", "realized": "realised", "realizing": "realising",
    "emphasize": "emphasise", "emphasized": "emphasised",
    "minimize": "minimise", "maximize": "maximise",
    "normalize": "normalise", "normalized": "normalised",
    "categorize": "categorise", "prioritize": "prioritise",
    "analyze": "analyse", "analyzed": "analysed", "analyzing": "analysing",
    "paralyze": "paralyse",
    "center": "centre", "centers": "centres", "centered": "centred",
    "fiber": "fibre", "liter": "litre", "meter": "metre", "theater": "theatre",
    "defense": "defence", "offense": "offence",
    # "license" is the correct British VERB (the noun is "licence"); the sources
    # use it only as a verb and in the SIL Open Font License name, so it is not
    # a finding. Same reasoning as "practice" below.
    "practice": None,                      # noun/verb identical in BrE: skip
    "program": "programme", "programs": "programmes",
    "modeling": "modelling", "modeled": "modelled",
    "traveling": "travelling", "traveled": "travelled",
    "counseling": "counselling", "counselor": "counsellor",
    "fulfill": "fulfil", "fulfillment": "fulfilment",
    "enrollment": "enrolment", "installment": "instalment",
    "judgment": "judgement", "acknowledgment": "acknowledgement",
    "aging": "ageing", "gray": "grey", "skeptical": "sceptical",
    "artifact": "artefact", "artifacts": "artefacts",
    "amongst": None, "while": None,
}
US_GB = {k: v for k, v in US_GB.items() if v}

# Proper nouns and quoted titles keep their published spelling.
EXEMPT_CONTEXT = re.compile(
    r"(Center for|Centers for|National Center|Institute|Journal of|Annual Review|"
    r"American Psychologist|Psychological Review|Guilford|Wiley|Routledge|"
    r"https?://|doi\.org|10\.\d{4})", re.I)

ALLOWED_DOUBLES = {"that", "had", "very"}


def sources():
    """(label, path, text) for every controlled source, references excluded."""
    out = []
    for p in sorted(chapter_files()):
        out.append((p.stem, p, p.read_text(encoding="utf-8")))
    for sub in ("frontmatter", "backmatter", "workbook"):
        for p in sorted((MAN / sub).glob("*.md")):
            out.append((f"{sub}/{p.stem}", p, p.read_text(encoding="utf-8")))
    return out


def prose_lines(text):
    """(line number, line) with markup, citation keys and syntax lines removed."""
    for i, raw in enumerate(text.splitlines(), 1):
        s = raw.strip()
        if not s or s.startswith((":::", "---", "!figure", "!lines", "|---")):
            continue
        s = re.sub(r"\[\[[a-z0-9_]+\]\]", "", s)
        s = s.replace("**", "").replace("*", "")
        yield i, s


# Named frameworks are proper names and keep their capitals everywhere they are
# referred to by name. Practice titles are instructions and stay in sentence
# case: they are deliberately NOT treated as proper names.
TECHNICAL_PROGRAM = re.compile(
    r"(universal|motor|action|emotion|behavioural|behavioral|neural)\s+programs?\b", re.I)


def canonical_names():
    """Framework device names, including the core form of longer titles."""
    refs, nums = load_references()
    names = {}
    for p in chapter_files():
        doc = parse_file(p, nums)
        for b in doc["blocks"]:
            if b["type"] == "box" and b["kind"] == "framework":
                title = b["title"].split(" — ")[0].strip()
                title = re.sub(r"\*\*|\*", "", title)
                for part in title.split(", and "):
                    part = part.strip()
                    core = re.sub(r"\s+for work$", "", part)
                    core = re.sub(r"\s+map$", "", core)
                    for form in {part, core}:
                        if len(form) > 6:
                            names[form.lower()] = form
    return names


def casing_mismatch(actual, canon):
    """Compare a prose occurrence with the canonical name, ignoring the case of
    a leading article, which follows its position in the sentence."""
    m = re.match(r"(the|a|an)\s+", actual, re.I)
    cut = m.end() if m else 0
    if cut and not canon.lower().startswith(actual[:cut].lower()):
        cut = 0
    if actual[cut:] == canon[cut:]:
        return None
    return actual[:cut] + canon[cut:]


def run():
    book = load_book()
    nchap = len(book["chapters"])
    names = canonical_names()
    findings = defaultdict(list)

    for label, path, text in sources():
        for ln, s in prose_lines(text):
            where = {"file": str(path.relative_to(ROOT)), "line": ln,
                     "context": s[:160]}

            for m in re.finditer(r"\b([A-Za-z]{2,})\s+\1\b", s, re.I):
                if m.group(1).lower() not in ALLOWED_DOUBLES:
                    findings["doubled_word"].append(
                        {**where, "detail": m.group(0)})

            if re.search(r"[^\s] {2,}[^\s]", s) and not s.startswith("|"):
                findings["double_space"].append({**where, "detail": "two spaces"})

            for m in re.finditer(r"\s+[,;:](?=\s|$)", s):
                findings["space_before_punctuation"].append(
                    {**where, "detail": repr(m.group(0))})

            # Straight marks in the SOURCE are expected: model.smart_quotes()
            # converts them once for every edition. What matters is that none
            # survives into the output, which is checked separately below.
            for m in re.finditer(r"[\"']", s):
                findings["source_straight_marks_converted_at_render"].append(
                    {**where, "detail": m.group(0)})

            if not EXEMPT_CONTEXT.search(s):
                for us, gb in US_GB.items():
                    for m in re.finditer(rf"\b{us}\b", s, re.I):
                        if us.startswith("program") and TECHNICAL_PROGRAM.search(s):
                            continue          # technical term, kept as published
                        findings["spelling_variety"].append(
                            {**where, "detail": f"{m.group(0)} -> {gb}"})

            for m in re.finditer(r"\btowards\b", s, re.I):
                findings["house_style_toward"].append(
                    {**where, "detail": f"{m.group(0)} -> toward",
                     "from": m.group(0), "to": "toward"})

            for m in re.finditer(r"\b\d+\s*-\s*\d+\b", s):
                findings["hyphen_in_numeric_range"].append(
                    {**where, "detail": m.group(0)})

            for m in re.finditer(r"\w\u2014\w", s):
                findings["unspaced_em_dash"].append({**where, "detail": m.group(0)})

            if "..." in s:
                findings["ascii_ellipsis"].append({**where, "detail": "..."})

            for m in re.finditer(r"([!?])\1+", s):
                findings["repeated_punctuation"].append(
                    {**where, "detail": m.group(0)})

            for m in re.finditer(r"\b[Cc]hapters?\s+(\d+)", s):
                n = int(m.group(1))
                if not 1 <= n <= nchap:
                    findings["cross_reference_out_of_range"].append(
                        {**where, "detail": m.group(0)})

            low = s.lower()
            for key, canon in names.items():
                for m in re.finditer(r"\b" + re.escape(key) + r"\b", low):
                    actual = s[m.start():m.end()]
                    fix = casing_mismatch(actual, canon)
                    if fix:
                        findings["framework_name_casing"].append(
                            {**where, "detail": f"{actual} -> {fix}",
                             "from": actual, "to": fix})

            for a, b in (("coregulation", "co-regulation"),
                         ("self concept", "self-concept"),
                         ("triggerprofile", "trigger profile"),
                         ("allo static", "allostatic")):
                if a in low:
                    findings["term_form"].append({**where, "detail": f"{a} -> {b}"})

        if text != text.rstrip() + "\n" and not text.endswith("\n"):
            findings["missing_final_newline"].append(
                {"file": str(path.relative_to(ROOT)), "line": 0,
                 "context": "", "detail": "no trailing newline"})

    # Output check: no straight mark may survive into the typeset editions.
    txt = ROOT / "deliverables" / "The_Patterns_We_Carry.txt"
    output_marks = {}
    if txt.exists():
        t = txt.read_text(encoding="utf-8")
        output_marks = {"apostrophe": t.count("'"), "double": t.count('"'),
                        "curly_apostrophe": t.count("\u2019"),
                        "curly_open": t.count("\u201c"), "curly_close": t.count("\u201d")}
        for i, line in enumerate(t.splitlines(), 1):
            if "'" in line or '"' in line:
                findings["straight_marks_in_output"].append(
                    {"file": str(txt.relative_to(ROOT)), "line": i,
                     "context": line[:160], "detail": "straight mark survived"})

    counts = {k: len(v) for k, v in sorted(findings.items())}
    results = {
        "generated_utc": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "scope": "chapters, front matter, back matter, workbook; reference titles exempt",
        "note": "Advisory consistency sweep. It does not read for sense and does not "
                "replace a copy-edit or proofread.",
        "counts": counts,
        "output_quote_marks": output_marks,
        "findings": {k: v for k, v in sorted(findings.items())},
    }
    QA.mkdir(parents=True, exist_ok=True)
    (QA / "copyedit_results.json").write_text(
        json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    L = ["# Copy-edit consistency sweep", "",
         f"Generated {results['generated_utc']}", "",
         results["note"], "",
         "Scope: every controlled source file. Reference titles, URLs and DOIs are "
         "exempt from the spelling check, because a cited title keeps the spelling "
         "it was published with.", "",
         "House style recorded here: **toward** (not towards), by majority usage; "
         "**licence** as the noun and **license** as the verb; **programme** for a "
         "plan or regimen, **program** only in the technical sense used by the "
         "emotion literature; double quotation marks for quoted speech, with "
         "typographic marks applied at the model layer so all four editions agree; "
         "framework names in Title Case wherever they are named, practice titles in "
         "sentence case.", "", "## Summary", "",
         "| Check | Findings |", "|---|---|"]
    if counts:
        for k, n in counts.items():
            L.append(f"| {k.replace('_', ' ')} | {n} |")
    else:
        L.append("| none | 0 |")
    for k, items in sorted(findings.items()):
        L += ["", f"## {k.replace('_', ' ')} ({len(items)})", ""]
        L += ["| File | Line | Detail | Context |", "|---|---|---|---|"]
        for f in items[:120]:
            ctx = f["context"].replace("|", "\\|")
            L.append(f"| {f['file']} | {f['line']} | {f['detail']} | {ctx} |")
        if len(items) > 120:
            L.append(f"| … | | | {len(items) - 120} further items in "
                     f"`qa/copyedit_results.json` |")
    (QA / "COPYEDIT_REPORT.md").write_text("\n".join(L) + "\n", encoding="utf-8")

    total = sum(counts.values())
    print(f"copy-edit sweep: {total} findings across {len(counts)} checks")
    for k, n in counts.items():
        print(f"  {k:34} {n}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
