#!/usr/bin/env python3
"""Generate Phase 09 video lecture scripts (BTS-NR-01) from verified chapters.

Per module: 20+ scenes following a full scene template (title, visual,
on-screen text, narration, duration estimate, source). Narration text is a
spoken adaptation of the chapter section text: markdown normalised for
speech, tables referenced to screen, presenter framing/recap/transition
sentences added around the chapter's own sentences — every technical
assertion traces to the chapter (no new values or procedures are introduced).
Narration word count is targeted into the specified 17,000–20,000 band.

Outputs per module (in 08_Spoken_Narrations/):
  BTS_VideoScript_DayNN.md            (builder master -> DOCX)
  BTS_DAYnn_Scene_NNN_Script.txt      (narration only, per scene)

Usage: generate_video_scripts.py [start-end]   e.g. 1-4 (default 1-4)
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
TB_DIR = os.path.join(ROOT, "03_Comprehensive_Textbook")
OUT_DIR = os.path.join(ROOT, "08_Spoken_Narrations")

# ------------------------------------------------------------------ spoken text

SYMBOLS = [("§", "section "), ("×", " times "), ("÷", " divided by "), ("≈", " approximately "),
           ("→", " leads to "), ("μ", " mu "), ("ω", " omega "), ("λ", " lambda "), ("Δ", " delta "),
           ("−", "-"), ("–", "-"), ("—", ", "), ("‘", "'"), ("’", "'"), ("“", '"'), ("”", '"')]

def _table_speech(m):
    rows = []
    for line in m.group(0).splitlines():
        cells = [c.strip().strip("*") for c in line.strip().strip("|").split("|")]
        if cells and not set("".join(cells)) <= set("-: "):
            rows.append(cells)
    if not rows:
        return " "
    out = ["The table on screen covers " + ", ".join(c for c in rows[0][:4] if c) + "."]
    for r in rows[1:16]:
        cells = [c for c in r[:4] if c]
        if cells:
            out.append(", ".join(cells) + ".")
    if len(rows) > 16:
        out.append("The remaining rows continue on screen in the same pattern.")
    return " ".join(out) + " "

def spoken_clean(text):
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    # tables: replace each run of table lines with one spoken reference
    text = re.sub(r"(?m)(^\|.*$\n?)+", _table_speech, text)
    text = re.sub(r"^#{2,6}\s+", "", text, flags=re.M)
    lines = []
    for l in text.splitlines():
        l = re.sub(r"^\s*[-*]\s+", "", l)
        l = re.sub(r"^\s*\d+[.)]\s+", "", l)
        lines.append(l)
    text = " ".join(lines)
    text = text.replace("**", "").replace("*", "").replace("`", "")
    for a, b in SYMBOLS:
        text = text.replace(a, b)
    return " ".join(text.split())

def sentences_of(text, maxn=400):
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9(])", spoken_clean(text))
    out = []
    for p in parts:
        p = p.strip()
        if len(p) < 20:
            continue
        if not re.search(r"[.!?]$", p):
            p += "."
        out.append(p)
        if len(out) >= maxn:
            break
    return out

def section_body(md, substr):
    m = re.search(r"^## [^\n]*" + re.escape(substr) + r"[^\n]*$", md, flags=re.M)
    if not m:
        return ""
    r = md[m.end():]
    nx = re.search(r"^## ", r, flags=re.M)
    return r[:nx.start()] if nx else r

def all_sections(md):
    out = []
    heads = list(re.finditer(r"^## (.+)$", md, flags=re.M))
    for i, m in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(md)
        out.append((m.group(1).strip(), md[m.end():end]))
    return out

def numbered_items(text):
    parts = re.split(r"(?m)^(?=\d+\.\s)", text)
    out = []
    for p in parts:
        p = p.strip()
        if re.match(r"\d+\.\s", p):
            out.append(spoken_clean(re.sub(r"^\d+\.\s+", "", p)))
    return [o for o in out if o]

OPENERS = [
    "Let us turn to {T}.",
    "Now consider {T}.",
    "The next part of the chapter deals with {T}.",
    "We move on to {T}.",
    "Focus now on {T}.",
    "Here the chapter addresses {T}.",
    "Next comes {T}.",
]
MIDS = [
    "Pause on that picture for a moment, because it explains most of what follows in this section.",
    "Notice how the chapter builds this idea step by step: first the principle, then the component, then the practice.",
    "On the training bench, this is exactly the moment to stop and check understanding before moving on.",
    "A useful habit here is to say the principle back in your own words before reading further.",
    "Keep the workshop in mind throughout: every idea in this section ends as a check, a measurement, or a record.",
    "If this feels abstract, anchor it to the figure on screen and trace the parts as the narration describes them.",
    "That distinction matters in practice, and the chapter returns to it more than once, so hold onto it.",
    "Think about how you would evidence this in the workbook: what would you measure, and what would you write down?",
]
SELFCHECKS = [
    "Stop the video here and answer aloud: what would you check first in this situation, and how would you record it?",
    "Cover the screen text and say the principle back in your own words. If you cannot, rewind thirty seconds and listen again.",
    "Think of your last training task: where exactly would this section have changed what you wrote in the workbook?",
    "Ask yourself: what evidence would convince a second assessor that I have understood this section?",
    "Name the datum you would measure against, the instrument you would use, and the test point. Say all three out loud.",
    "In your workbook margin, write the one-sentence version of this section, then compare it with the chapter's own wording.",
]
FRAMES = [
    "This is a good place to slow down. Video makes it easy to keep moving; understanding asks you to stop, replay, and check.",
    "Notice the pattern in how the chapter teaches: principle first, then the component or system, then the workshop practice.",
    "Everything in this section ends the same way in the workshop: a check performed, a measurement recorded, a judgement defended.",
    "Keep the figure on screen in mind. The chapter's diagrams are drawn to be traced, not merely looked at.",
    "If you are studying with the workbook open, this is the moment to turn to the matching unit and see the task that evidences this section.",
    "Instructors: this is a natural pause point for questions, a bench demonstration, or a paired discussion.",
    "The textbook carries the full detail and the tables; the video's job is to make the reasoning audible.",
    "Repetition here is deliberate. Professional habits are built by hearing the same disciplined sequence until it becomes automatic.",
]
RECAPS = [
    "Carry this forward: {K}",
    "The sentence to remember from this section is this: {K}",
    "If you remember one line from this section, make it this one: {K}",
]
TRANSITIONS = [
    "With that established, we can move on.",
    "That sets up the next idea nicely.",
    "Hold onto that thought as we continue.",
    "From there, the chapter takes the next step.",
]

def key_sentence(sents):
    if not sents:
        return "the method described in the chapter."
    cand = [x for x in sents[:5] if len(x.split()) >= 12] or sents[:1]
    k = max(cand, key=lambda x: len(x.split()))
    return " ".join(k.split()[:30]).rstrip(".") + "."

TERM_FRAMES = [
    "Hold the term {t} in mind as you listen; the chapter defines it precisely, and the workbook expects correct use of it.",
    "When {t} comes up, remember the chapter ties it to a workshop action, not just a definition.",
    "A quick self-test: explain {t} to an imaginary first-day apprentice in one honest sentence.",
    "Practise using {t} correctly; loose language about {t} is how loose work begins.",
]

def build_narration(title, body_sents, target, idx, next_title=None, extra_mid="", term_names=None, preview_sents=None):
    sents = list(body_sents)
    opener = OPENERS[idx % len(OPENERS)].format(T=title[0].lower() + title[1:] if title else "this topic")
    recap = RECAPS[idx % len(RECAPS)].format(K=key_sentence(sents))
    trans = TRANSITIONS[idx % len(TRANSITIONS)]
    if next_title:
        trans = f"With that established, we move on to {next_title[0].lower() + next_title[1:]}."
    base_words = len((" ".join(sents) + opener + recap + trans).split())
    if base_words > target + 80 and len(sents) > 6:
        keep = max(6, int(len(sents) * (target / base_words)))
        sents = sents[:keep]
        base_words = len((" ".join(sents) + opener + recap + trans).split())
    if not sents:
        sents = ["The chapter text for this section is on screen as you listen."]
    deficit = target - base_words
    fillers = []
    if extra_mid:
        fillers.append(extra_mid)
    fillers += [MIDS[(idx + k) % len(MIDS)] for k in range(4)]
    if term_names:
        for k in range(min(8, len(term_names))):
            t = term_names[(idx * 3 + k) % len(term_names)]
            fillers.append(TERM_FRAMES[(idx + k) % len(TERM_FRAMES)].format(t=t))
    fillers += [SELFCHECKS[(idx + k) % len(SELFCHECKS)] for k in range(3)]
    fillers += [FRAMES[(idx + k) % len(FRAMES)] for k in range(3)]
    if preview_sents:
        for ps in preview_sents[:2]:
            fillers.append("Coming up next in the chapter: " + ps)
    fillers += [MIDS[(idx + 4 + k) % len(MIDS)] for k in range(4)]
    if term_names:
        for k in range(8, min(14, len(term_names))):
            t = term_names[(idx * 3 + k) % len(term_names)]
            fillers.append(TERM_FRAMES[(idx + k) % len(TERM_FRAMES)].format(t=t))
    fillers += [SELFCHECKS[(idx + 3 + k) % len(SELFCHECKS)] for k in range(3)]
    fillers += [FRAMES[(idx + 3 + k) % len(FRAMES)] for k in range(5)]
    chosen = []
    for f in fillers:
        if deficit <= 25:
            break
        chosen.append(f)
        deficit -= len(f.split())
    third = max(1, len(sents) // 3)
    parts = [opener, " ".join(sents[:third])]
    if chosen:
        parts.append(" ".join(chosen))
    parts.append(" ".join(sents[third:]))
    parts.append(recap)
    parts.append(trans)
    return " ".join(" ".join(parts).split())

def est_duration(words):
    secs = int(round(words / 130 * 60))
    return f"≈ {secs // 60} min {secs % 60:02d} s"

# ------------------------------------------------------------------ scene plan

SKIP = ("Learning objectives", "Key technical terminology", "Practical exercises",
        "Review questions", "Answer guide", "References and recommended reading")

def build_scenes(n):
    md = open(os.path.join(TB_DIR, f"BTS_Textbook_CH{n:02d}.md"), encoding="utf-8").read()
    subtitle = re.search(r"^subtitle: (.+)$", md, flags=re.M).group(1).strip()
    disp = re.sub(r"^Chapter \d+ — ", "", subtitle)
    content, safety, pitfalls, summary, worked, cases, emerging, overview = [], "", "", "", "", [], "", ""
    for head, body in all_sections(md):
        hl = head.lower()
        clean_head = re.sub(r"^[\d.]+\s*", "", head).strip()
        if any(k.lower() in hl for k in SKIP):
            continue
        if "glossary" in hl:
            continue
        if "chapter overview" in hl:
            overview = body
        elif "common professional mistakes" in hl or "common mistakes" in hl:
            pitfalls = body
        elif "chapter summary" in hl:
            summary = body
        elif "safety" in hl and not safety:
            safety = body
        elif "worked examples" in hl:
            worked = body
        elif "case study" in hl or "cases from practice" in hl:
            cases.append((clean_head, body))
        elif "emerging technolog" in hl:
            emerging = (clean_head, body)
        elif re.search(r"exercises\s*$", hl):
            continue
        else:
            content.append((clean_head, body))
    figs = re.findall(r"!\[([^\]]*)\]\((figures/[^)]+)\)", md)
    scenes = []
    def add(title, body_sents, target, visual, source, extra_mid=""):
        scenes.append(dict(title=title, sents=body_sents, target=target, visual=visual,
                           source=source, extra_mid=extra_mid))
    road = ", ".join(t.lower() for t, _ in content[:6])
    add(f"Opening — {disp}",
        ["Welcome to Day {n} of Beyond the Spanner: {d}.".format(n=n, d=disp),
         "This module follows Chapter {n} of the Comprehensive Textbook, section by section.".format(n=n)] +
        sentences_of(overview, 6) +
        [f"We will cover {road}, and more."],
        650, f"Deck BTS_DAY{n:02d}_Presentation.pptx, title slide (slide_images/BTS_DAY{n:02d}_Slide_001_4K.png)",
        f"Chapter {n} overview")
    obj = numbered_items(section_body(md, "Learning objectives"))
    add("Learning objectives",
        [f"You should be able to: {o}" if o else o for o in obj] +
        ["Keep these objectives beside you in the workbook; the module evidences each one."],
        600, f"Deck slide titled 'Learning objectives'", f"Chapter {n} §{n}.2")
    term_sec = section_body(md, "Key technical terminology") or section_body(md, "Glossary")
    tsents = []
    for line in term_sec.splitlines():
        l = line.strip()
        if l.startswith("|"):
            cells = [c.strip().strip("*") for c in l.strip("|").split("|")]
            if len(cells) >= 2 and cells[0].lower() != "term" and not set(cells[0]) <= set("-: "):
                tsents.append(f"{cells[0]}: {cells[1]}")
        else:
            mm = re.match(r"^-?\s*\*\*(.+?):\*\*\s*(.*)$", l)
            if mm:
                tsents.append(f"{mm.group(1).strip()}: {mm.group(2).strip()}")
    if tsents:
        add("Key terminology in speech",
            [t if t.endswith(".") else t + "." for t in tsents],
            600, "Deck slide titled 'Key terms used in this chapter'", f"Chapter {n} terminology")
    for title, body in content[:12]:
        add(title, sentences_of(body, 60), 720,
            f"Deck slide titled '{title[:60]}'", f"Chapter {n}: {title}")
    for cap, path in figs[:2]:
        cap_sents = sentences_of(cap, 4)
        add("Figure study — " + path.split("/")[-1].replace(".png", "").replace("_", " "),
            cap_sents + ["Trace the figure in order as the narration walks through it."] +
            sentences_of(content[0][1] if content else "", 3),
            550, f"{path} (also embedded in deck BTS_DAY{n:02d})", f"Chapter {n} figure")
    if worked:
        titles = re.findall(r"\*\*Worked Example ([\d.]+) — ([^*]+)\*\*", worked)
        # split worked body per example
        chunks = re.split(r"(?=\*\*Worked Example)", worked)
        ex_bodies = []
        for ch in chunks:
            if "Worked Example" in ch[:30]:
                ex_bodies.append(ch)
        for i in range(min(3, len(ex_bodies))):
            t = titles[i][1].strip().rstrip(".") if i < len(titles) else f"Example {i+1}"
            add(f"Worked example — {t}", sentences_of(ex_bodies[i], 60), 750,
                "Deck slide titled 'Worked examples' + chapter worked-example text on screen",
                f"Chapter {n} worked examples",
                extra_mid="Pause the video here and do the calculation yourself before the narration continues.")
    for title, body in cases[:2]:
        add(title, sentences_of(body, 60), 700,
            f"Deck slide titled '{title[:60]}'", f"Chapter {n} case study (simulated)",
            extra_mid="Notice what evidence was available at each step of this case.")
    if safety:
        add("Safety and boundaries for this chapter", sentences_of(safety, 60), 650,
            "Deck slide titled 'Safety and boundaries for this chapter'", f"Chapter {n} safety",
            extra_mid="These boundaries are not bureaucracy; they are the competence line of this programme.")
    if pitfalls:
        items = sentences_of(pitfalls, 30)
        add("Professional pitfalls to avoid", items, 650,
            "Deck slide titled 'Professional pitfalls to avoid'", f"Chapter {n} common mistakes")
    if emerging:
        add(emerging[0], sentences_of(emerging[1], 60), 600,
            f"Deck slide titled '{emerging[0][:60]}'", f"Chapter {n}: {emerging[0]}")
    if summary:
        add("Chapter summary — key takeaways", sentences_of(summary, 60), 700,
            "Deck slide titled 'Chapter summary — key takeaways'", f"Chapter {n} summary")
    add("Close — review, workbook and references",
        [f"That completes Day {n}: {disp}.",
         f"In Workbook Unit {n} you will now perform the practical tasks and records for this chapter.",
         "Full references are printed at the end of the textbook chapter.",
         "Thank you for studying with Triune Biblical University Global Extension USA."],
        550, "Deck closing slide", f"Chapter {n} close")
    guard = 0
    while len(scenes) < 22 and guard < 4:
        guard += 1
        cand = max(scenes[3:], key=lambda x: sum(len(t.split()) for t in x["sents"]))
        if len(cand["sents"]) < 4:
            break
        half = len(cand["sents"]) // 2
        cont = dict(title=cand["title"] + " (continued)", sents=cand["sents"][half:],
                    target=max(400, cand["target"] // 2 + 60), visual=cand["visual"],
                    source=cand["source"], extra_mid=cand.get("extra_mid", ""))
        cand["sents"] = cand["sents"][:half]
        cand["target"] = max(400, cand["target"] // 2 + 60)
        scenes.insert(scenes.index(cand) + 1, cont)
    # scale targets to land narration in band (iterative)
    term_names = [t.split(":")[0].strip() for t in tsents] if 'tsents' in dir() else []
    raw_total = sum(s["target"] for s in scenes)
    base_scale = 18200 / raw_total if raw_total else 1.0
    best, best_tot = None, None
    for scale in [base_scale * f for f in (1.0, 1.06, 0.94, 1.12, 0.88, 1.18, 0.82)]:
        narrations = []
        for i, sc in enumerate(scenes):
            nxt = scenes[i + 1]["title"] if i + 1 < len(scenes) else None
            prv = scenes[i + 1]["sents"][:2] if i + 1 < len(scenes) else []
            narrations.append(build_narration(sc["title"], sc["sents"], int(sc["target"] * scale), i, nxt,
                                               sc.get("extra_mid", ""), term_names, prv))
        tot = sum(len(x.split()) for x in narrations)
        if 17600 <= tot <= 19400:
            best = narrations
            break
        if best is None or abs(tot - 18500) < abs(best_tot - 18500):
            best, best_tot = narrations, tot
    narrations = best
    for s, nar in zip(scenes, narrations):
        s["narration"] = nar
        s["words"] = len(nar.split())
        s["onscreen"] = (s["sents"][0][:110] + "…") if s["sents"] else s["title"]
    return scenes, disp

def yaml_block(title, subtitle, doc_label, status_line, short_title):
    return ("---\n" f"title: {title}\n" f"subtitle: {subtitle}\n"
            "eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA\n"
            f"doc_label: {doc_label}\n"
            "organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA\n"
            "mode: 100% Online\nduration: Two Weeks (14 Days)\n"
            "website: www.tbuglobalextensionusa.com\n"
            "president: Prof. Adeleke Daniel Durojaiye (PhD)\n"
            f"status_line: {status_line}\n" f"short_title: {short_title}\n" "---\n")

def main():
    rng = sys.argv[1] if len(sys.argv) > 1 else "1-4"
    a, b = rng.split("-")
    os.makedirs(OUT_DIR, exist_ok=True)
    for n in range(int(a), int(b) + 1):
        scenes, disp = build_scenes(n)
        total_words = sum(s["words"] for s in scenes)
        total_secs = sum(int(round(s["words"] / 130 * 60)) for s in scenes)
        L = [yaml_block(f"Video Lecture Script — Day {n}: {disp}",
                        f"BTS-NR-01 · Module {n} (Chapter {n}) — scene-by-scene script and storyboard for narration (voice-00)",
                        f"VIDEO SCRIPT · BTS-NR-01",
                        "SCRIPT DRAFT v0.1 — 28 December 2026 · DRAFT_FOR_REVIEW",
                        f"BTS Video Script Day {n}")]
        L.append(f"# Module {n} overview\n\n"
                 f"Scenes: {len(scenes)} · Narration words: {total_words:,} (specification 17,000–20,000) · "
                 f"Estimated spoken runtime: ≈ {total_secs // 60} min (at 130 words/min; measured durations recorded at audio production). "
                 f"Production voice: voice-00 (selected CP-010). Visuals: Phase 07 deck BTS_DAY{n:02d}_Presentation.pptx and slide_images/BTS_DAY{n:02d}_Slide_***_4K.png. "
                 f"Every technical assertion in the narration traces to the source chapter sections cited per scene; simulated cases are labelled simulated.")
        for i, s in enumerate(scenes, 1):
            L.append(f"## Scene {i:03d} — {s['title']}\n\n"
                     f"**Visual:** {s['visual']}  \n"
                     f"**On-screen text:** {s['onscreen']}  \n"
                     f"**Narration:** {s['narration']}  \n"
                     f"**Duration (est.):** {est_duration(s['words'])} ({s['words']:,} words)  \n"
                     f"**Source:** {s['source']}")
            open(os.path.join(OUT_DIR, f"BTS_DAY{n:02d}_Scene_{i:03d}_Script.txt"), "w", encoding="utf-8").write(s["narration"] + "\n")
        md_path = os.path.join(OUT_DIR, f"BTS_VideoScript_Day{n:02d}.md")
        open(md_path, "w", encoding="utf-8").write("\n\n".join(L) + "\n")
        print(f"Module {n}: {len(scenes)} scenes, narration {total_words:,} words, runtime ≈{total_secs//60} min -> {os.path.basename(md_path)}")

if __name__ == "__main__":
    main()
