"""Paginated subject index, generated from the typeset PDF.

The index is the last section of the back matter, so adding it cannot move the
pages it refers to. build.py therefore typesets once, harvests the folios, and
typesets again with the references filled in; the body pagination is asserted
identical between the two passes.

Reflowable formats have no fixed pagination, so the same index is emitted there
with chapter references instead. Each edition states which basis it uses.

References are to substantive discussion: a page is indexed when the term
occurs at least twice on it, and the principal treatment is set in bold.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from model import ROOT

TMP = ROOT / "_tmp"
CACHE = TMP / "subject_pages.json"

# display term, matching pattern, chapter of principal treatment (or None)
TERMS = [
    ("accommodation", r"accommodation", 2),
    ("achievement", r"achievement|achieving", 18),
    ("activation", r"activation", 12),
    ("adaptation", r"adaptation|adapted", 4),
    ("adolescence", r"adolescen\w*", 15),
    ("allostatic load", r"allostatic", 28),
    ("anger", r"anger|angry", 13),
    ("anniversaries", r"anniversar\w*", 27),
    ("apology", r"apolog\w*", 24),
    ("approval", r"approval", 18),
    ("assimilation", r"assimilation", 2),
    ("attachment", r"attachment", 5),
    ("attention", r"attention", 8),
    ("avoidance", r"avoidance|avoidant|avoiding", 17),
    ("baseline", r"baseline", 32),
    ("beginner, being a", r"beginner", 35),
    ("belonging", r"belonging", 29),
    ("bereavement", r"bereavement", 27),
    ("blame", r"blame", 6),
    ("boundaries", r"boundar\w*", 23),
    ("burnout", r"burnout", 28),
    ("care, seeking", r"clinician|therapist|practitioner", 26),
    ("case illustrations", r"case illustration\w*", 1),
    ("climate, household", r"climate", 6),
    ("co-regulation", r"co-regulation|coregulation", 3),
    ("coherence", r"coherence|coherent", 5),
    ("committee, protective", r"committee", 14),
    ("comparison", r"comparison|comparing", 10),
    ("conduct, choosing on", r"conduct", 36),
    ("conflict", r"conflict", 6),
    ("constraint, live", r"live constraint|constraint is live", 26),
    ("contempt", r"contempt\w*", 24),
    ("contribution", r"contribution", 37),
    ("control", r"control", 14),
    ("cost", r"\bcosts?\b", 4),
    ("critic, the", r"\bcritic\b", 14),
    ("cue", r"\bcues?\b", 2),
    ("culture", r"cultur\w*", 9),
    ("deprivation", r"deprivation", 3),
    ("diagnosis", r"diagnos\w*", 15),
    ("disappointment", r"disappoint\w*", 19),
    ("discrimination", r"discrimination", 9),
    ("distance", r"distance", 19),
    ("drift", r"drift", 38),
    ("emotion", r"emotion\w*", 13),
    ("empathy", r"empath\w*", 29),
    ("envy", r"envy", 13),
    ("evidence, classification of", r"established|converging|contested", None),
    ("expectation", r"expectation\w*", 2),
    ("experiments", r"experiment\w*", 33),
    ("extinction", r"extinction", 30),
    ("fatigue", r"fatigue", 28),
    ("fear", r"\bfear\b", 17),
    ("friction", r"friction", 34),
    ("friendship", r"friendship\w*", 36),
    ("generalisation", r"generalisation|generalised", 2),
    ("generosity", r"generosity|generous", 8),
    ("grief", r"grief|grieving", 27),
    ("guilt", r"guilt", 13),
    ("habit", r"habit\w*", 2),
    ("hypervigilance", r"hypervigilan\w*", 6),
    ("identity", r"identity", 15),
    ("illness", r"illness", 38),
    ("inheritance", r"inheritance|inherited", 39),
    ("interoception", r"interocepti\w*", 12),
    ("interval", r"interval", 22),
    ("language", r"language", 9),
    ("lapse", r"lapse", 38),
    ("learning", r"learning", 2),
    ("load", r"\bload\b", 28),
    ("loneliness", r"loneliness|lonely", 36),
    ("loss", r"\bloss\b", 27),
    ("maintenance", r"maintenance", 38),
    ("memory", r"memor\w*", 3),
    ("mentor", r"mentor\w*", 29),
    ("migration", r"migration|migrant\w*", 9),
    ("modelling", r"modelling", 39),
    ("money", r"money", 8),
    ("motivation", r"motivation", 34),
    ("narrator", r"narrator", 11),
    ("niche, developmental", r"developmental niche", 9),
    ("orienting", r"orienting", 12),
    ("pattern", r"\bpatterns?\b", 1),
    ("plateau", r"plateau\w*", 30),
    ("prediction", r"prediction\w*", 2),
    ("prediction error", r"prediction error", 2),
    ("protection", r"protection|protective", 4),
    ("purpose", r"purpose", 37),
    ("reassurance", r"reassur\w*", 19),
    ("recognition", r"recognition", 21),
    ("records", r"\brecords?\b", 11),
    ("recovery", r"recovery", 28),
    ("rehearsal", r"rehears\w*", 35),
    ("rejection", r"rejection", 21),
    ("relief", r"relief", 20),
    ("renewal", r"renewal", 30),
    ("repair", r"repair\w*", 24),
    ("repetition", r"repetition\w*", 1),
    ("resilience", r"resilien\w*", 4),
    ("review", r"\breview\w*", 38),
    ("roles", r"\broles?\b", 7),
    ("rumination", r"ruminat\w*", 11),
    ("rupture", r"rupture\w*", 24),
    ("safety", r"safety", 26),
    ("scaffolding", r"scaffold\w*", 34),
    ("scarcity", r"scarcity", 8),
    ("self-compassion", r"self-compassion", 35),
    ("self-concept", r"self-concept", 15),
    ("sensitive period", r"sensitive period\w*", 3),
    ("settings", r"\bsettings?\b", 3),
    ("shame", r"shame", 13),
    ("siblings", r"sibling\w*", 6),
    ("sleep", r"sleep", 28),
    ("stopping rule", r"stopping rule", 40),
    ("sufficiency", r"sufficien\w*", 8),
    ("temperament", r"temperament", 15),
    ("transmission", r"transmission|transmitted", 25),
    ("trauma", r"trauma\w*", 26),
    ("trigger profile", r"trigger\w*", 16),
    ("trust", r"trust", 21),
    ("turning points", r"turning point\w*", 29),
    ("uncertainty", r"uncertaint\w*", 14),
    ("withdrawal", r"withdraw\w*", 19),
    ("witness", r"witness\w*", 30),
    ("work", r"\bwork\b", 37),
    ("workable range", r"workable range", 12),
]

MAX_REFS = 14


def normalise(text: str) -> str:
    text = text.replace("\ufffe", "")
    text = re.sub(r"-\r?\n", "", text)
    text = text.replace("\r", " ").replace("\n", " ")
    return re.sub(r"\s+", " ", text)


def page_map(pdf_path: Path):
    """Return (pages, offset) where pages are body pages with printed folios."""
    import pypdf
    import pypdfium2 as pdfium
    r = pypdf.PdfReader(str(pdf_path))

    def flat(items, acc=None):
        acc = acc if acc is not None else []
        for it in items:
            if isinstance(it, list):
                flat(it, acc)
            else:
                acc.append((it.title, r.get_destination_page_number(it) + 1))
        return acc

    outline = flat(r.outline)
    chapters = {}
    for title, pg in outline:
        m = re.match(r"^(\d{2}) ", title)
        if m:
            chapters[int(m.group(1))] = pg
    if not chapters:
        raise RuntimeError("no chapter outline entries found; cannot paginate the index")
    from model import load_book
    first_part = load_book()["parts"][0]["title"]
    body_start = next(pg for title, pg in outline if title == first_part)
    back_start = next((pg for title, pg in outline if title == "References"), None)
    if back_start is None:
        raise RuntimeError("no References outline entry; cannot bound the index")
    offset = body_start - 1
    doc = pdfium.PdfDocument(str(pdf_path))
    pages = []
    for i in range(body_start - 1, back_start - 1):
        folio = i + 1 - offset
        ch = max((n for n, pg in chapters.items() if pg <= i + 1), default=1)
        pages.append({"folio": folio, "chapter": ch,
                      "text": normalise(doc[i].get_textpage().get_text_range())})
    return pages, offset, chapters


def harvest(pdf_path: Path) -> dict:
    pages, offset, chapters = page_map(pdf_path)
    hits = {}
    for term, pattern, main in TERMS:
        rx = re.compile(pattern, re.I)
        scored = []
        for p in pages:
            n = len(rx.findall(p["text"]))
            if n >= 2:
                scored.append((n, p["folio"], p["chapter"]))
        scored.sort(key=lambda t: (-t[0], t[1]))
        keep = sorted(scored[:MAX_REFS], key=lambda t: t[1])
        principal = None
        if main and main in chapters:
            lo = chapters[main] - offset
            hi = (chapters.get(main + 1, 10 ** 6) - offset)
            inrange = [f for _, f, _ in keep if lo <= f < hi]
            if inrange:
                principal = inrange[0]
        hits[term] = {"folios": [f for _, f, _ in keep],
                      "chapters": sorted({c for _, _, c in keep}),
                      "principal": principal, "main_chapter": main}
    data = {"offset": offset, "chapters": chapters, "hits": hits,
            "body_pages": len(pages)}
    TMP.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n",
                     encoding="utf-8")
    return data


def _ranges(nums):
    out, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        out.append(str(nums[i]) if j == i else f"{nums[i]}\u2013{nums[j]}")
        i = j + 1
    return out


def materialise(mode: str = "chapters") -> Path:
    """Write _tmp/index_subject.md. mode is 'pages' or 'chapters'."""
    data = None
    if CACHE.exists():
        data = json.loads(CACHE.read_text(encoding="utf-8"))
    if mode == "pages" and data is None:
        mode = "chapters"
    if mode == "chapters":
        # chapter references derived from the manuscript itself
        import model
        refs, nums = model.load_references()
        docs = {int(p.stem[2:]): model.parse_file(p, nums)
                for p in model.chapter_files()}
        texts = {n: " ".join(model.blocks_text(d["blocks"])) for n, d in docs.items()}
        hits = {}
        for term, pattern, main in TERMS:
            rx = re.compile(pattern, re.I)
            scored = [(len(rx.findall(t)), n) for n, t in texts.items()
                      if len(rx.findall(t)) >= 2]
            scored.sort(key=lambda x: (-x[0], x[1]))
            keep = sorted(scored[:MAX_REFS], key=lambda x: x[1])
            hits[term] = {"chapters": [n for _, n in keep],
                          "main_chapter": main, "folios": [], "principal": None}
    else:
        hits = data["hits"]

    if mode == "pages":
        basis = ("References are to page numbers in this edition. A page is listed where "
                 "the subject is discussed rather than merely mentioned; the principal "
                 "treatment is set in bold. Frameworks and practices have their own "
                 "indexes immediately before the subject guide.")
    else:
        basis = ("This edition reflows, so references are to chapter numbers rather than "
                 "pages; the PDF is the paginated record. A chapter is listed where the "
                 "subject is discussed rather than merely mentioned, and the principal "
                 "treatment is set in bold where the edition can show emphasis; the "
                 "plain-text edition cannot. Frameworks and practices have their own "
                 "indexes immediately before the subject guide.")

    lines = ["---", "title: Subject index", "---", "", basis, ""]
    letter = None
    for term, pattern, main in sorted(TERMS, key=lambda t: t[0].lower()):
        h = hits.get(term)
        if not h:
            continue
        initial = term[0].upper()
        if initial != letter:
            letter = initial
            lines += ["", f"## {letter}", ""]
        if mode == "pages":
            fol = h["folios"]
            if not fol:
                continue
            parts = []
            for grp in _ranges(fol):
                start = int(grp.split("\u2013")[0])
                parts.append(f"**{grp}**" if h["principal"] == start else grp)
            ref = ", ".join(parts)
        else:
            chs = h["chapters"]
            if not chs:
                continue
            parts = [f"**{n}**" if n == h["main_chapter"] else str(n) for n in chs]
            ref = ", ".join(parts)
        lines.append(f"{term} \u2014 {ref}")
        lines.append("")
    lines += ["", "This index is generated automatically from the typeset edition at "
              "build time. It is not a hand-compiled index and does not claim the "
              "judgement of one; a professional indexer's pass remains outstanding "
              "before publication.", ""]
    TMP.mkdir(parents=True, exist_ok=True)
    path = TMP / "index_subject.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


if __name__ == "__main__":
    import sys
    pdf = ROOT / "deliverables" / "The_Patterns_We_Carry.pdf"
    d = harvest(pdf)
    materialise("pages")
    print(f"harvested {len(d['hits'])} terms over {d['body_pages']} body pages; "
          f"offset {d['offset']}")
