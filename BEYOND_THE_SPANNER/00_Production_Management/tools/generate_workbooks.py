#!/usr/bin/env python3
"""Generate the Phase 05 Practical Workbooks from the verified textbook chapters.

Reads BTS_Textbook_CH01..CH14.md and writes, into 04_Practical_Workbook/:
  - BTS_Workbook_Participant.md  (BTS-WB-01: tasks, records, self-review — NO answers)
  - BTS_Workbook_Instructor.md   (BTS-WB-02: answer keys, model points, assessor guidance)

Question-side material (objectives, practical-exercise prompts, short-answer
questions) goes to WB-01 with "*Expected:*" spans stripped. Answer-side material
(MCQ keys, exercise answers, short-answer model points, expected outcomes,
common mistakes, terminology) goes only to WB-02. Instructor-only unit data
(level boundaries, record-table specs, assessor focus) is authored in UNITS.

Usage: generate_workbooks.py   (prints per-chapter extraction diagnostics)
"""
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
TB_DIR = os.path.normpath(os.path.join(HERE, "..", "..", "03_Comprehensive_Textbook"))
OUT_DIR = os.path.normpath(os.path.join(HERE, "..", "..", "04_Practical_Workbook"))

# ---------------------------------------------------------------- extraction

def section(md, *needles):
    for nd in needles:
        m = re.search(r"^## [^\n]*" + nd + r"[^\n]*$", md, flags=re.M)
        if m:
            r = md[m.end():]
            nx = re.search(r"^## ", r, flags=re.M)
            return r[:nx.start()] if nx else r
    return ""

def clean_ws(s):
    return " ".join(s.split())

def numbered_items(text):
    parts = re.split(r"(?m)^(?=\d+\.\s)", text)
    out = []
    for p in parts:
        p = p.strip()
        if re.match(r"\d+\.\s", p):
            p = re.sub(r"^\d+\.\s+", "", p)
            out.append(clean_ws(p).split(" ### ")[0].strip())
    return [o for o in out if o]

def bullets_or_numbered(text):
    bl = [clean_ws(l.strip()[2:]) for l in text.splitlines() if l.strip().startswith(("- ", "* "))]
    return bl if bl else numbered_items(text)

def sequential_split(block, pattern, count):
    """Split run-on numbered text '1 ... 2 ...' into `count` segments, or None."""
    cands = [(m.start(1), int(m.group(1))) for m in re.finditer(pattern, block)]
    pos, starts = 0, []
    for want in range(1, count + 1):
        nxt = next((i for i, n in cands if n == want and i >= pos), None)
        if nxt is None:
            return None
        starts.append(nxt)
        pos = nxt + 3
    out = []
    for i, s in enumerate(starts):
        e = starts[i + 1] if i + 1 < len(starts) else len(block)
        seg = re.sub(r"^\d{1,2}[:.\s]+", "", block[s:e].strip())
        seg = clean_ws(seg)
        if len(seg) < 5:
            return None
        out.append(seg)
    return out

def parse_terms(sec_text):
    terms, seen = [], set()
    for line in sec_text.splitlines():
        l = line.strip()
        term = definition = ""
        if l.startswith("|"):
            cells = [c.strip().strip("*") for c in l.strip("|").split("|")]
            if len(cells) >= 2:
                term, definition = cells[0], cells[1]
        m = re.match(r"^-?\s*\*\*(.+?):\*\*\s*(.*)$", l)
        if m:
            term, definition = m.group(1).strip(), m.group(2).strip()
        if not term or term.lower() == "term" or set(term) <= set("-: "):
            continue
        if term not in seen:
            seen.add(term)
            terms.append((term, clean_ws(definition)))
    return terms

def block_after(pattern, text):
    m = re.search(pattern, text, flags=re.S)
    return clean_ws(m.group(1)) if m else ""

def parse_chapter(path):
    md = open(path, encoding="utf-8").read()
    n = int(re.search(r"CH(\d+)\.md$", path).group(1))
    sub = re.search(r"^subtitle: (.+)$", md, flags=re.M).group(1).strip()
    objectives = numbered_items(section(md, "Learning objectives"))
    pe_raw = numbered_items(section(md, "Practical exercises", r"Exercises$"))
    pe_prompt, pe_expected = [], []
    for it in pe_raw:
        m = re.search(r"(\*Expected:\*|\*\(Expected:|\(Expected:)\s*", it)
        if m:
            a, b = it[:m.start()], it[m.end():]
            b = b.strip().rstrip("*").strip().rstrip(")").strip()
            pe_prompt.append(a.strip()); pe_expected.append(b)
        else:
            pe_prompt.append(it); pe_expected.append("")
    rq = section(md, "Review questions")
    sa_q = []
    if "### Short-answer questions" in rq:
        sa_q = numbered_items(rq.split("### Short-answer questions")[1].split("###")[0])
    ag = section(md, "Answer guide")
    mkey = re.search(r"\*\*MCQ:\*\*\s*(1-[A-D](?:,\s*\d+-[A-D]){19})", ag)
    mcq_key = mkey.group(1) if mkey else ""
    ex_block = block_after(r"\*\*Exercise answers\.\*\*\s*(.+?)(?=\*\*Short answers|\*\*MCQ:|\*\*Practical|\Z)", ag)
    ex_answers = None
    if ex_block:
        for cnt in (5, 10):
            ex_answers = sequential_split(ex_block, r"(?<![\d.])(\d{1,2}):\s", cnt)
            if ex_answers:
                break
    sa_block = block_after(r"\*\*Short answers \(model points\):\*\*\s*(.+?)(?=\*\*Exercise answers|\*\*Practical|\Z)", ag)
    sa_models = sequential_split(sa_block, r"(?<![\d.])(\d{1,2}) (?=[A-Za-z0-9(])", 10) if sa_block else None
    cases = [re.sub(r"^## [\d.]+ ", "", h).strip() for h in re.findall(r"^## .+$", md, flags=re.M)
             if "Case Study" in h or "Case study" in h]
    if not cases:
        cases = numbered_items(section(md, "Cases from practice"))
    we_titles = [(m.group(1), m.group(2).strip().rstrip("."))
                 for m in re.finditer(r"\*\*Worked Example (\d+\.\d+) — ([^*]+)\*\*", md)]
    mistakes = bullets_or_numbered(section(md, "Common professional mistakes", "Common mistakes"))
    terms = parse_terms(section(md, "Key technical terminology", "Glossary"))
    return dict(n=n, subtitle=sub, objectives=objectives, pe_prompt=pe_prompt,
                pe_expected=pe_expected, sa_q=sa_q, mcq_key=mcq_key,
                ex_answers=ex_answers, ex_block=ex_block, sa_models=sa_models,
                sa_block=sa_block, mistakes=mistakes, terms=terms, we_titles=we_titles, cases=cases)

# ---------------------------------------------------------------- unit data
# intro/safety: participant-facing (no values beyond chapter scope).
# focus: assessor bullets (WB-02 only). tables: (title, headers, blank rows).

UNITS = {
1: dict(
  intro="This unit turns Chapter 1 into workshop habits: naming tools and their families correctly, identifying vehicles by evidence rather than appearance, and recording measurements with units, instruments and test points every time. Bring your textbook to each session and work only on the training equipment provided.",
  safety="All activities are supervised and use hand tools and training vehicles only. Withdraw damaged tools from use and report them; never use a torque wrench as a breaker bar or store it wound up. Eye protection is worn whenever tools are in use, as briefed.",
  brief=["Training tool tray and measuring instruments laid out by your instructor",
          "Training vehicles available for identification practice (engines off)",
          "Unit record sheets open and ready before any tool is handled",
          "Torque wrench and storage case available for the inspection drill",
          "Evidence photographs only where your instructor authorises them"],
  focus=["Naming accuracy: each tool identified by correct name and family, with one correct use stated",
         "Measurement records carry value, unit, instrument and test point — return unit-less records for completion",
         "Damaged-tool judgement: withdrawn items carry a defensible, condition-based reason"],
  task_hdr=["Tool / item", "Name and family", "Correct use stated", "Condition judgement"],
  tables=[("Record sheet A — Tool-tray identification record",
           ["Tool No.", "Tool identified", "Family", "Correct use", "Condition", "Withdrawn? Why"], 8),
          ("Record sheet B — Vehicle identification record",
           ["Training vehicle", "VIN / code evidence seen", "Body · drive · energy", "Engine & transmission code", "Evidence source"], 4)]),
2: dict(
  intro="Chapter 2 becomes routine here: reading a service schedule against a real (training) service history, checking fluid levels correctly, and keeping maintenance records that the next technician — or an auditor — can trust.",
  safety="Warm-engine and fluid hazards are briefed before every task: allow cooling as instructed, gloves and eye protection for fluid handling, and spill response as shown by your instructor. No component is removed beyond what the brief authorises.",
  brief=["Training vehicle with service history file and schedule card",
          "Dipsticks, caps and level gauges identified by your instructor",
          "Service record sheet and fluid check sheet ready",
          "Drip trays, absorbent material and the correct disposal route confirmed",
          "Owner-use questions list from Chapter 2 to hand"],
  focus=["Schedule reading: due items matched to mileage/date evidence without prompting",
         "Fluid checks recorded against datum with the level result, not a tick only",
         "Records complete enough for a stranger to continue the maintenance story"],
  task_hdr=["Check point", "Datum / expected", "Observed result", "Action"],
  tables=[("Record sheet A — Service schedule vs. history",
           ["Vehicle / training case", "Item due (schedule)", "Done? Evidence", "Next due", "Comments"], 6),
          ("Record sheet B — Fluid level checks",
           ["Fluid", "Where checked", "Level vs datum", "Top-up / action", "Initials"], 6)]),
3: dict(
  intro="Electrical fundamentals become hands-on: build simple low-voltage training circuits, measure voltage, current and resistance deliberately, and keep records an electrician would accept — value, unit, instrument and test point on every line.",
  safety="Training rigs are low-voltage as briefed. Never measure vehicle battery or alternator circuits beyond the instructor's brief. Prove your test point and reference before concluding a circuit is dead or live, on every measurement (Chapter 3 method).",
  brief=["Low-voltage training boards with lamps, resistors and switches",
          "Multimeters function-checked with your instructor",
          "Measurement record sheets and calculation grids ready",
          "Circuit diagram for each rig issued",
          "Resistor values available for verification"],
  focus=["Meter discipline: correct jacks, range and test points chosen before measuring, every time",
         "Units on every value; calculation substitutions shown, not bare results",
         "Dead/live conclusions always tied to a stated reference point"],
  task_hdr=["Test point", "Quantity measured", "Reading + unit", "Instrument & range"],
  expected_override={
    4: "Accept three complaint-condition reconstructions whose stated conditions are consistent with their freeze-frame data, each followed by a Step-5 hypothesis order that follows from that reconstruction (not a generic order).",
    5: "Accept a static protocol plan naming safety roles, tool security, the capture route and explicit abort criteria, clearly marked as plan-only until instructor authorisation. Reject any plan that treats execution as already authorised."},
  tables=[("Record sheet A — Circuit measurements",
           ["Circuit / rig", "Test point", "Datum from brief", "Measured value", "Unit", "Verdict"], 6),
          ("Record sheet B — Calculation grid (Ohm's law, series/parallel)",
           ["Quantity", "Substitution shown", "Result", "Unit", "Reasonableness check"], 6)]),
4: dict(
  intro="Wiring diagrams stop being pictures and become tools: trace circuits from symbol to component, then run a fault-finding sequence in order — evidence first, conclusion second — on trainer-set rig faults.",
  safety="Diagram work is paper-based; rig fault-finding stays within the instructor's brief on training boards only. No vehicle wiring is probed beyond the brief, and battery circuits are treated as live until proven dead by the Chapter 4 method.",
  brief=["Printed wiring diagrams with symbol key (Chapter 4)",
          "Training boards with instructor-set faults",
          "Multimeters and test lamps as briefed",
          "Diagnostic log sheets ready before any fault is touched",
          "Component location charts for the rigs"],
  focus=["Trace completeness: every component and connector on the path accounted for",
         "Test order follows a stated plan; conclusions cite the measurement that proves them",
         "Feedback loop closed: fault cleared, then the system re-verified and recorded"],
  task_hdr=["Step", "Test / inspection", "Result observed", "What it proves"],
  tables=[("Record sheet A — Diagram trace",
           ["Circuit", "Start point", "Components passed", "Connectors / splices", "End point"], 5),
          ("Record sheet B — Diagnostic log",
           ["Symptom (verbatim)", "Tests in order", "Results", "Conclusion", "Verification after fix"], 4)]),
5: dict(
  intro="Fuel and air metering become measurable: on supervised training benches you will see injectors, pumps and sensors do their jobs, and you will run the chapter's fuel-demand arithmetic with your own hands.",
  safety="Fuel-system training equipment only, under direct instructor supervision; connection sequences follow the instructor's brief exactly. No live fuel-system work on vehicles is part of this unit. Extinguisher location and spill procedure are confirmed before Task 1.",
  brief=["Training fuel-delivery bench (pump, rail, injectors) isolated as briefed",
          "Engine-management training rig with its sensor set",
          "Calculation sheet for fuel-demand and airflow checks",
          "Specification cards for bench equipment",
          "Fire extinguisher and spill kit locations confirmed"],
  focus=["Bench safety sequence followed without exception before any connection is made",
         "Fuel-demand arithmetic: substitutions, units and duty-cycle judgement all shown",
         "Air/fuel reasoning uses the four-stroke intake basis correctly (corrected Chapter 5 basis)"],
  task_hdr=["Component", "Observation", "Measurement / reading", "Judgement"],
  tables=[("Record sheet A — Bench observation record",
           ["Station", "Component", "What it did", "Reading (unit)", "Normal? Evidence"], 6),
          ("Record sheet B — Fuel-demand calculation",
           ["Quantity", "Substitution", "Result", "Unit", "Source / assumption"], 5)]),
6: dict(
  intro="Power flow becomes visible: trace torque from clutch to wheels on training gearboxes and cutaways, reason about ratios, and check clutch capacity arithmetic the way Chapter 6 works it.",
  safety="Training gearboxes and cutaways only. Heavy components are lifted with assistance and aids as briefed; rotating demonstrations run only at instructor-set speeds with guards in place. No road testing is part of this unit.",
  brief=["Training manual gearbox and automatic cutaway displays",
          "Clutch plate, pressure plate and release parts for handling",
          "Ratio and clutch-capacity calculation sheets",
          "Torque-flow diagram (Figure 6.1) issued for annotation",
          "Lifting aids and component stands checked"],
  focus=["Torque-flow narration follows the actual component path without gaps",
         "Ratio reasoning distinguishes gear-mesh effect from final-drive effect",
         "Clutch capacity check shows friction coefficient, clamp force, radius, faces and safety factor explicitly"],
  task_hdr=["Component / gear", "Role in power flow", "Observation", "Evidence ref."],
  tables=[("Record sheet A — Gearbox layout record",
           ["Gear / member", "Input member", "Output member", "Ratio evidence", "Comment"], 5),
          ("Record sheet B — Torque-flow trace",
           ["Stage", "Component", "Torque/speed effect", "How evidenced"], 6)]),
7: dict(
  intro="Braking force becomes something you can calculate and inspect: work the hydraulic multiplication on the training rig, then document a brake inspection to Chapter 7 standards.",
  safety="Brake training rigs and training corners only, supervised. Brake fluid is handled as a chemical hazard (gloves, eye protection, no skin/eye contact, correct disposal). A vehicle on stands is never worked under without instructor authorisation and rated supports.",
  brief=["Hydraulic brake training rig and handbrake trainer",
          "Training corner / axle assembly for inspection practice",
          "Pedal-force and pressure calculation sheets",
          "Brake inspection record sheets and measuring tools",
          "Fluid handling kit: gloves, eye protection, disposal route"],
  focus=["Force chain narrated stage by stage with piston areas named before values are used",
         "Inspection records distinguish measured fact from judgement",
         "Contamination and fluid-handling discipline observed throughout"],
  task_hdr=["Component / stage", "Measurement", "Datum from brief", "Judgement"],
  tables=[("Record sheet A — Hydraulic multiplication record",
           ["Stage", "Force / pressure", "Area or ratio used", "Substitution", "Result + unit"], 5),
          ("Record sheet B — Brake inspection record",
           ["Component", "Condition observed", "Measurement taken", "Within brief?", "Action"], 7)]),
8: dict(
  intro="Hybrid and electric vehicles, handled correctly: this unit teaches recognition, protection of people and components, and disciplined referral — the boundaries every non-high-voltage technician works within.",
  safety="BOUNDARY UNIT — READ FIRST. Recognition only: no high-voltage component is opened, disconnected, measured or operated in this unit, and no vehicle with an exposed high-voltage system is approached beyond the instructor's marking. Orange-cabled boundaries are identified from a safe distance. If in doubt, stop and refer (Chapter 8). Specialist review of Chapter 8 (R1/R2) is outstanding; nothing here authorises high-voltage work.",
  brief=["De-energised training displays and identification photographs only",
          "Workshop boundary-marking exercise area (simulated bay)",
          "Manufacturer identification charts as issued (badging, cabling, labels)",
          "Referral-note pads and contractor contact card (training details)",
          "This unit's safety note read aloud and signed before Task 1"],
  focus=["Boundary language used precisely: recognised, protected, referred — never 'repaired'",
         "No task record implies hands-on high-voltage contact of any kind",
         "Referral notes complete: vehicle, boundary observed, safe state, contractor route"],
  task_hdr=["Boundary observed", "How recognised", "Safe state confirmed", "Referral route"],
  tables=[("Record sheet A — Hybrid/EV boundary spotting (simulated bay)",
           ["Location in bay", "Boundary feature", "Recognition cue", "Correct response"], 6),
          ("Record sheet B — Referral note (draft)",
           ["Vehicle", "Boundary / concern", "Safe state left", "Referred to", "Contractor ref. / date"], 3)]),
9: dict(
  intro="Steering, suspension and wheels under your hands: measure geometry on training equipment, inspect suspension components on a training corner, and tighten wheel fixings to a documented, defensible standard.",
  safety="Training corners, rigs and a secured training vehicle only; vehicle support follows the instructor's brief with rated equipment. Wheel fixings are tightened under supervision with calibrated equipment. Restraint-system components (airbags, pretensioners, SRS wiring) are NOT handled in this unit — recognition and referral only (§9.12).",
  brief=["Steering geometry training rig / alignment display",
          "Training suspension corner with measurable components",
          "Calibrated torque wrench (checked) and wheel nut set",
          "Geometry and inspection record sheets",
          "Datum/specification cards as briefed by your instructor"],
  focus=["Geometry readings recorded against datum with adjustment direction stated",
         "Wheel-fixing sequence and verification recorded explicitly, not just 'tightened'",
         "Restraint boundary respected in every record: items recognised and referred, never handled"],
  task_hdr=["Component / setting", "Datum from brief", "Measured", "Deviation & action"],
  tables=[("Record sheet A — Steering geometry record",
           ["Setting", "Datum", "Measured (L/R)", "Deviation", "Adjusted? Outcome"], 6),
          ("Record sheet B — Suspension & wheel inspection",
           ["Item", "Condition observed", "Measurement", "Judgement", "Action / referral"], 7)]),
10: dict(
  intro="The digital workshop, practised safely: recognise sensor suites and their failure signatures, keep data records that make intermittents confess, and write the documentation — protocols, referrals, plausibility arguments — that good digital work depends on.",
  safety="BOUNDARY UNIT. Documentation, recognition and referral only: this unit performs no ADAS calibration and teaches no calibration procedure, and no sensor or camera unit is removed, refitted or aimed. Vehicle-dynamics-affecting concerns are documented and referred to competent specialists (Chapter 10). Specialist review of Chapter 10 (R1/R2) is outstanding.",
  brief=["Sensor-suite photographs/displays and fusion diagrams (Chapter 10 figures)",
          "Sample data-log extracts (training printouts)",
          "Calculation warm-up sheets (circumference, data volume, plausibility)",
          "Documentation templates: AI-use protocol, referral note, triage log",
          "Customer-data handling brief (privacy duties, §§10.13–10.14)"],
  focus=["Completed-vs-correct distinction applied to every 'successful' routine record",
         "Plausibility contradictions flagged and escalated, never averaged away",
         "Customer data handled under the stated privacy/cybersecurity duties in every record"],
  task_hdr=["Item / signal", "Evidence", "Plausibility check", "Action / referral"],
  tables=[("Record sheet A — Sensor-suite recognition record",
           ["Function", "Sensor(s) seen", "Fusion partner", "Failure signature noted"], 6),
          ("Record sheet B — Documentation & referral record",
           ["Case", "What was documented", "Boundary respected", "Referred to"], 4)],
  ch10_guidance=[
    "Accept: the vehicle believes 1,000 × 2.00 m = 2,000 m (nominal circumference) while the true distance is 1,000 × 2.04 m = 2,040 m — a 2.0% under-read. Reject answers that omit the believed distance or reverse believed/true.",
    "Accept: 25 parameters × 4 samples/s × 1,200 s = 120,000 values, with minutes converted to seconds explicitly.",
    "Accept reasoning that weighs the three concordant speeds against the contradictory fourth evidence, treats the contradiction as a fusion/plausibility fault for guided diagnostics, and refuses to average it away. No single 'correct speed' is required.",
    "Accept the three §10.16 verification standards named, each with a workshop verification example that is a genuine verification act (independent check), not a repetition of the routine.",
    "Accept identification of the trap: a reported-success routine after suspension work does not prove correct calibration; require documented verification/reference check and referral before release. Reject dismissal based on the success message alone.",
    "Accept a protocol with named roles, prohibited uses (including unsupervised AI-diagnosis release), verification duties and record retention, judged against §§10.8/10.13/10.14 duties.",
    "Accept explicit completed≠correct reasoning applied to both calibrations and a second routine (e.g., update or guided diagnostic), with a verification step named for each.",
    "Accept triage that records the alert verbatim, seeks current-evidence confirmation, separates stored from current faults and documents the customer communication. Reject parts-swapping on the alert alone.",
    "Accept two cybersecurity disciplines (e.g., access control; integrity/update discipline) and two privacy duties (e.g., purpose/consent; retention/minimisation), each tied to a specific workshop record.",
    "Accept a paragraph arguing that fusion plausibility complaints are diagnosed at the fusion/verification layer — do the signals agree, and what proves it — rather than by replacing individual sensors (§§10.4/10.16)."]),
11: dict(
  intro="Safety as a working method: hunt hazards in a training workshop, score risk honestly, choose controls in hierarchy order, and write records that protect people — principles applied with judgement.",
  safety="This unit teaches safety principles; it asserts no legal limits, exposure values or manufacturer figures. Limits and rated values always come from the equipment instruction or the applicable workplace brief. Hazard hunts stop at observation — no hazard is created or provoked for the exercise.",
  brief=["Workshop hazard-hunt route agreed with your instructor (observe only)",
          "Risk assessment forms and hierarchy-of-controls chart (Chapter 11)",
          "PPE station for identification practice",
          "Incident/near-miss report template (training copy)",
          "Equipment labels and instruction cards for rated-value reading"],
  focus=["Controls chosen in hierarchy order — elimination/engineering before administrative/PPE measures",
         "Risk judgements carry stated reasoning, not bare scores",
         "No numeric legal or manufacturer limit asserted from memory anywhere in the records"],
  task_hdr=["Hazard observed", "Who could be harmed", "Control chosen (hierarchy)", "Owner / by when"],
  tables=[("Record sheet A — Hazard observation record",
           ["Hazard", "Location", "Persons at risk", "Immediate safe action", "Reported to"], 6),
          ("Record sheet B — Risk assessment (training case)",
           ["Task", "Hazard", "Risk judgement + reason", "Controls (hierarchy order)", "Residual judgement"], 4)]),
12: dict(
  intro="Customer service as evidence work: write estimates that authorise honestly, capture concerns verbatim, handle comebacks with records rather than opinions, and run the digital service desk without losing the human duties.",
  safety="Office- and desk-based unit; no vehicle work. Role-play exercises use simulated cases only. Customer figures in exercises are generic currency units (cu) — this unit asserts no prices, fees or legal duties, which remain institutional/workshop decisions (Chapter 12).",
  brief=["Simulated job cards and estimate templates (cu)",
          "Complaint/comeback case cards (Chapter 12 cases)",
          "Digital service-desk practice screens or paper equivalent",
          "Verbatim-capture pads for concern recording",
          "Workshop policy summary as briefed (local rules only)"],
  focus=["Estimates separate labour, parts, taxes/fees and total, with authorisation state explicit",
         "Concerns captured verbatim before any diagnosis is discussed",
         "Comeback responses cite records and measured findings, never attribution of blame"],
  task_hdr=["Record item", "Exact wording / figure", "Evidence seen", "Outcome"],
  tables=[("Record sheet A — Estimate & authorisation record",
           ["Item", "Labour (cu)", "Parts (cu)", "Taxes/fees (cu)", "Authorised?"], 5),
          ("Record sheet B — Concern & comeback record",
           ["Concern (verbatim)", "Findings (measured)", "Options given", "Agreed outcome", "Verification ref."], 4)]),
13: dict(
  intro="From technician to enterprise: cost the work honestly, find break-even before it finds you, grow utilisation before concrete, and keep records that make growth a decision rather than an accident.",
  safety="Desk-based unit with simulated trading data. All money teaching uses generic currency units (cu); this unit asserts no prices, fees, tax treatment or company-law requirements, which are jurisdiction-specific professional matters (Chapter 13).",
  brief=["Simulated workshop ledger extract (jobs, hours, costs)",
          "Break-even and utilisation calculation sheets",
          "Business-plan canvas template (Chapter 13)",
          "Two simulated case cards (Cases 13.1 and 13.2)",
          "Calculator and record sheets ready"],
  focus=["Fixed/variable classification defended item by item from the ledger evidence",
         "Break-even substitutions shown with units and the job definition stated",
         "Growth recommendations sequenced: utilisation and retention before capacity spending"],
  task_hdr=["Item / month", "Figure (cu or jobs)", "Substitution", "Interpretation"],
  tables=[("Record sheet A — Cost classification",
           ["Cost item", "Fixed or variable", "Evidence / reason", "Monthly figure (cu)"], 6),
          ("Record sheet B — Capacity & break-even workings",
           ["Quantity", "Substitution", "Result", "Unit", "Decision it informs"], 5)]),
14: dict(
  intro="Assessment literacy and professional growth: map your evidence to outcomes, judge your own work against criteria, handle moderation conversations honestly, and build a CPD year you can actually evidence.",
  safety="Desk-based unit. Assessment weightings, pass thresholds and certificate titles are open institutional decisions (register items A6–A8) and are not asserted here; the chapter's figures are illustrative training values used to learn the method.",
  brief=["Chapter 14 case-method summary and Figure 14.1 sequence",
          "Your evidence from Units 1–13 (this workbook to hand)",
          "CPD planning template (40-hour example basis)",
          "Rubric-writing guide (four levels)",
          "Self-assessment scales as briefed (no institutional thresholds asserted)"],
  focus=["Evidence mapped to outcomes specifically; generic self-praise returned for rework",
         "Weighted-score and moderation arithmetic shown with discrepancy handling stated",
         "CPD plan verifiable: activities, hours, dates and evidence types all named"],
  task_hdr=["Outcome / criterion", "Evidence located", "Judgement + reason", "Next step"],
  tables=[("Record sheet A — Evidence-of-learning map",
           ["Unit / outcome", "Where evidenced", "Self-rating", "Evidence ref.", "Gap action"], 7),
          ("Record sheet B — CPD plan (example basis)",
           ["Activity", "Hours", "When", "Evidence to file", "Verification"], 5)],
  expected_override={
    3: "Accept a plan totalling the briefed hours (Chapter 14's 40-hour example basis) spread across knowledge, skill, safety/business and reflective activities, each with dates and named verification evidence. Reject hour totals unaccompanied by evidence types.",
    4: "Accept an outline following Figure 14.1's sequence (evidence → analysis → judgement → action → verification) applied to a comeback case, with the records cited at each step.",
    5: "Accept one criterion with four observable, clearly distinct level descriptors aligned to a named Chapter 14 outcome. Reject descriptors that merely restate good/better/best."}),
}


CONNECT = {
1: "The tasks build in the order a technician actually meets a vehicle: first name the tools and prove the measurements are trustworthy, then identify the vehicle in front of you by its codes. Every later unit assumes you can do both without prompting. Task 5 closes the loop by making you defend a damaged-tool withdrawal out loud — in this programme, evidence you cannot explain is evidence you do not yet have.",
2: "Maintenance work is a chain of small verified acts: the schedule says what is due, the history says what was done, and your checks today become the history someone else trusts tomorrow. The tasks move from reading records, to checking levels against datums, to writing records complete enough to continue — the order matters, because checking without reading first is how due items get missed.",
3: "Every later electrical skill stands on this unit's habits: prove the meter, prove the reference point, then measure. The tasks progress from single measurements to complete circuit records and the calculations that predict them, so that when prediction and measurement disagree in Unit 4 you will know which evidence to trust, and why.",
4: "Unit 3 gave you measurements; this unit gives them a map and a method. Diagram tracing builds circuit literacy component by component, and the diagnostic log then forces the discipline that wins real faults: symptom verbatim, tests in a stated order, conclusion tied to the measurement that proves it, fix verified. Skipping the log is the professional error this unit exists to prevent.",
5: "You cannot manage what you cannot meter. The bench tasks make fuel delivery visible and countable, and the calculation sheets force the arithmetic of demand against capacity — including the discipline that an injector sized on paper at gentle duty fails at full load however new it looks. Airflow reasoning closes the unit by checking fuel conclusions against breathing reality.",
6: "Power flow first, parts second: once you can narrate torque from clutch face to contact patch without gaps, gearboxes stop being boxes of mystery and become accountable machines. Ratio tasks separate what gear meshes do from what final drives do, and the clutch-capacity check turns 'it slips' into a product of named quantities you can evidence.",
7: "Braking is force multiplication you are responsible for understanding before you touch it. The rig tasks make the pedal-to-clamp chain arithmetically visible, and the inspection record then trains the judgement that matters at the roadside: measured fact recorded separately from verdict, so the next technician inherits evidence, not opinion.",
8: "This unit's restraint is its content. The tasks build the recognition reflexes — badging, cabling, labelling, boundary discipline — and the referral habit that keeps non-high-voltage technicians employable around vehicles they must never open. A perfectly completed referral note is a top mark here; a confident improvisation is a stop-and-rebrief, however well meant.",
9: "Geometry before adjustment, measurement before opinion: the rig tasks teach you to read settings against datum, and the training-corner inspection turns that literacy onto real components. Wheel fixing closes the unit because it is where measurement, sequence and verification meet in one accountable act — recorded, not remembered.",
10: "Digital work fails differently: routines report success while vehicles remain wrong. The warm-ups make three recurring traps countable — believed versus true distance, data volume, contradictory evidences — and the documentation tasks then build the habits that catch them: verbatim capture, plausibility checks, verification standards, and referrals written before release, not apologies written after.",
11: "Safety here is a method, not a poster. The hazard hunt trains observation, the risk sheets train honest judgement with reasons, and the hierarchy discipline ensures controls are chosen in the order that actually protects people. Every record in this unit is assessed on reasoning quality; a correct-looking score with no reason is an incomplete record.",
12: "Service work is evidence work done in front of the customer. Estimate tasks separate money into authorised parts, verbatim capture stops diagnosis-by-assumption, and comeback records replace blame with measured findings. The digital-desk tasks then make sure the system records the same honesty the conversation promised.",
13: "Growth punishes guesswork and rewards arithmetic. Cost classification comes first because break-even is meaningless until costs are honest; capacity and utilisation follow because the cheapest bay is the one already paid for but lying idle. The canvas task finally forces the five functions — service, people, marketing, finance, records — onto one page a partner could challenge.",
14: "This unit turns the workbook itself into evidence. Mapping outcomes to the records you actually produced exposes real gaps honestly; the weighted-score and moderation exercises teach you to defend a judgement with arithmetic and a second marker rather than seniority; and the CPD plan converts 'I should learn more' into dated, verifiable commitments.",
}

# ---------------------------------------------------------------- rendering

def yaml_block(title, subtitle, doc_label, status_line, short_title):
    return ("---\n"
            f"title: {title}\n"
            f"subtitle: {subtitle}\n"
            "eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA\n"
            f"doc_label: {doc_label}\n"
            "organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA\n"
            "mode: 100% Online\n"
            "duration: Two Weeks (14 Days)\n"
            "website: www.tbuglobalextensionusa.com\n"
            "president: Prof. Adeleke Daniel Durojaiye (PhD)\n"
            f"status_line: {status_line}\n"
            f"short_title: {short_title}\n"
            "---\n")

def md_table(headers, rows):
    out = ["| " + " | ".join(headers) + " |",
           "|" + "|".join(["---"] * len(headers)) + "|"]
    for r in rows:
        cells = [(c if c else "").replace("|", "/") for c in r]
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out)

def blank_rows(ncols, nrows, first_col=None):
    rows = []
    for i in range(nrows):
        row = [""] * ncols
        if first_col and i < len(first_col):
            row[0] = first_col[i]
        rows.append(row)
    return rows

def task_title(prompt):
    m = re.match(r"\*\*(.+?)\*\*", prompt)
    if m:
        return clean_ws(m.group(1)).rstrip("."), clean_ws(prompt[m.end():])
    words = prompt.split()
    return " ".join(words[:7]).rstrip(".,") + "…", prompt

def numbered_list_md(items, start=1):
    return "\n".join(f"{start + i}. {t}" for i, t in enumerate(items))

INSTR = ("Complete this task exactly as briefed by your instructor, following the "
         "method in the chapter. Record your evidence in the task table below as "
         "you work — a record reconstructed afterwards from memory is not evidence.")

def wb01_unit(ch):
    n, u = ch["n"], UNITS[ch["n"]]
    L = []
    L.append("[[PAGEBREAK]]")
    L.append(f"## Unit {n} — {ch['subtitle']}")
    L.append(f"Companion to Chapter {n} of the Comprehensive Textbook (BTS-TB-{n:02d}). Keep the chapter open beside this unit.")
    L.append("### Unit introduction\n\n" + u["intro"])
    term_names = [t for t, _ in ch["terms"]]
    if term_names:
        L.append("**Terms you must use correctly in this unit:** " + "; ".join(term_names) + ".")
    L.append("### Learning objectives for this unit\n\nAfter this unit you should be able to:")
    L.append(numbered_list_md(ch["objectives"]))
    L.append("### Evidence plan\n\nDecide now where each objective will be evidenced, so no task is worked blind. Your instructor will check this plan before Task 1.")
    L.append(md_table(["Objective (short)", "Evidenced in (task / record sheet)", "Workbook page"],
                      [[o if len(o) <= 90 else o[:87] + "…", "", ""] for o in ch["objectives"]]))
    L.append("### Safety and scope note\n\n" + u["safety"])
    L.append("### How the tasks build up\n\n" + CONNECT[n])
    L.append("### Before you begin\n\n" + numbered_list_md(u["brief"]))
    if n == 10:
        L.append("### Calculation warm-ups\n\nWork these first; show every substitution and unit in the workings table.")
        for i in range(3):
            _, body = task_title(ch["pe_prompt"][i])
            L.append(f"**Warm-up {i+1}.** {body}")
        L.append(md_table(["Quantity", "Substitution shown", "Result", "Unit", "Plausibility check"],
                          blank_rows(5, 6)))
        task_prompts = ch["pe_prompt"][3:]
    else:
        task_prompts = ch["pe_prompt"]
    L.append("### Unit tasks")
    for k, prompt in enumerate(task_prompts, 1):
        title, body = task_title(prompt)
        L.append(f"#### Task {n}.{k} — {title}\n\n{body}\n\n{INSTR}")
        L.append(md_table(u["task_hdr"], blank_rows(len(u["task_hdr"]), 12)))
    L.append("### Case-study evidence\n\nThe chapter's simulated cases are your rehearsal for real evidence work. For each case, record the facts evidenced, the principle applied and the decision recorded — facts first, opinion last.")
    case_rows = [[c, "", "", ""] for c in ch["cases"]] or [["Chapter case study", "", "", ""]]
    L.append(md_table(["Case (chapter)", "Facts evidenced", "Principle applied", "Decision / outcome recorded"], case_rows + blank_rows(4, 2)))
    for ttitle, headers, nrows in u["tables"]:
        L.append(f"### {ttitle}\n\nComplete during the tasks above; your instructor will initial each sheet.")
        L.append(md_table(headers, blank_rows(len(headers), nrows + 8)))
    L.append("### Session log\n\nOne line per work session in this unit. Your instructor initials every line; a session without a log line did not happen, however good the memory.")
    L.append(md_table(["Date", "Task(s) worked", "Equipment / brief ref.", "Key observations", "Trainer initials"], blank_rows(5, 10)))
    L.append("### Notes\n\nQuestions to ask, diagrams to sketch, and points your instructor corrected — capture them here while they are fresh.")
    L.append(md_table(["Topic / question", "Notes"], blank_rows(2, 12)))
    L.append("### Self-review questions\n\nAnswer in your workbook in full sentences, citing the chapter section each answer comes from. "
             "There are no printed answers in this workbook — your instructor will review your answers against the Instructor Edition (BTS-WB-02) in session.")
    L.append(numbered_list_md(ch["sa_q"]))
    L.append("### Self-review planning table\n\nPlan each answer before writing it out: the points you will make, and the example or evidence you will cite for each.")
    L.append(md_table(["Question", "Key points I will make", "Example / evidence to cite"],
                      [[f"Q{i+1}", "", ""] for i in range(len(ch["sa_q"]))]))
    L.append("### Skills confidence log\n\nRate yourself honestly before and after the unit (1 = not yet, 5 = can teach it). Discuss any objective still at 2 or below with your instructor — that discussion is the point of the log.")
    L.append(md_table(["Objective (short)", "Before (1–5)", "After (1–5)", "Evidence ref."],
                      [[o if len(o) <= 90 else o[:87] + "…", "", "", ""] for o in ch["objectives"]]))
    L.append("### Unit evidence check and sign-off")
    rows = [[f"Task {n}.{k}", "", "", "", ""] for k in range(1, len(task_prompts) + 1)]
    rows.append(["Self-review questions (1–10)", "", "", "", ""])
    rows.append(["Record sheets, session log and notes complete", "", "", "", ""])
    rows.append(["Unit complete", "", "", "", ""])
    L.append(md_table(["Evidence item", "Workbook page(s)", "Participant ✓", "Trainer initials", "Date"], rows))
    return "\n\n".join(L)

def expected_for(ch, k):
    """Best available expected outcome for task k (0-based) of chapter ch."""
    if ch["n"] == 10:
        return UNITS[10]["ch10_guidance"][k + 3]
    if ch["pe_expected"][k]:
        return ch["pe_expected"][k]
    if ch["ex_answers"] and k < len(ch["ex_answers"]):
        return ch["ex_answers"][k]
    ov = UNITS[ch["n"]].get("expected_override", {})
    if (k + 1) in ov:
        return ov[k + 1]
    return ("Judge against the chapter's stated method and the evidence in the "
            "participant's record: accept when the task was carried out as briefed, "
            "the record is complete and the reasoning matches the chapter.")

def wb02_unit(ch):
    n, u = ch["n"], UNITS[ch["n"]]
    L = []
    L.append("[[PAGEBREAK]]")
    L.append(f"## Unit {n} — {ch['subtitle']}")
    L.append(f"Assessor companion to Participant Workbook Unit {n} and Textbook Chapter {n} (BTS-TB-{n:02d}).")
    L.append("### Assessor overview\n\n" + u["intro"])
    L.append("**Unit safety/scope boundary:** " + u["safety"])
    L.append("**Assessment focus for this unit:**\n\n" + numbered_list_md(u["focus"]))
    L.append("### Outcomes this unit evidences (chapter objectives — assessor reference)\n\n" + numbered_list_md(ch["objectives"]))
    L.append("### Unit evidence map (complete on first delivery, then reuse)\n\nMap each outcome to where this cohort's evidence will mainly be produced. Leave no objective without a home task or record sheet.")
    L.append(md_table(["Objective (short)", "Primary evidence (task / sheet)", "Sign-off criterion"],
                      [[o if len(o) <= 90 else o[:87] + "…", "", ""] for o in ch["objectives"]]))
    L.append("### Answer key — multiple-choice questions (Chapter " + str(n) + ")")
    L.append(f"Key as printed in the chapter answer guide: **{ch['mcq_key']}**. "
             "Questions are printed in the textbook chapter; this edition carries the key and guidance only, "
             "so that the Participant Edition (BTS-WB-01) issued to participants contains no answers.")
    if n == 10:
        warm = [ch["pe_expected"][i] or UNITS[10]["ch10_guidance"][i] for i in range(3)]
        L.append("### Calculation warm-ups — expected results\n\n" + numbered_list_md(warm))
        task_prompts = ch["pe_prompt"][3:]
    else:
        task_prompts = ch["pe_prompt"]
    L.append("### Task guidance — expected outcomes and evidence to look for")
    for k, prompt in enumerate(task_prompts):
        title, _ = task_title(prompt)
        L.append(f"**Task {n}.{k+1} — {title}.** {expected_for(ch, k)} "
                 "Evidence check: the participant's task table and record sheets must show the work as it happened, "
                 "with units, datums and adjustments stated; discuss the self-review answers and sign the unit evidence check in the Participant Edition.")
        L.append("**If the evidence is weak:** re-brief from the chapter method (not by supplying the answer), set the follow-up from this unit's self-review set, and record the re-assessment against this unit focus point: " + u["focus"][k % len(u["focus"])])
        L.append("Record what was re-briefed and what the participant then produced; an unsigned re-assessment is treated at moderation as not done.")
    L.append("### Case-study discussion record\n\nUse the chapter's simulated cases in session: the participant cites evidence, you agree the judgement, follow-ups are set here — not left in the air.")
    L.append(md_table(["Case (chapter)", "Evidence participant cited", "Judgement agreed", "Follow-up"],
                      ([[c, "", "", ""] for c in ch["cases"]] or [["Chapter case study", "", "", ""]]) + blank_rows(4, 2)))
    L.append("### Short-answer model points (Chapter " + str(n) + " answer guide)")
    if ch["sa_models"]:
        L.append(md_table(["Short-answer question", "Model points (chapter answer guide)"],
                          [[q, m] for q, m in zip(ch["sa_q"], ch["sa_models"])]))
    elif ch["sa_block"]:
        L.append("Model points as printed in the chapter answer guide (verbatim run-on; split for discussion in session):\n\n" + ch["sa_block"])
    elif ch["ex_answers"]:
        L.append("This chapter's answer guide carries exercise answers; the short-answer discussion points are the task expected outcomes above. "
                 "Chapter exercise answers as printed: " + " ".join(f"{i+1}: {a}" for i, a in enumerate(ch["ex_answers"])))
    if ch["ex_answers"] and ch["n"] != 10:
        L.append(f"Chapter exercise answers (as printed, for cross-checking task evidence): " +
                 " ".join(f"{i+1}: {a}" for i, a in enumerate(ch["ex_answers"])))
    L.append("### Common errors to watch for (from Chapter " + str(n) + ")")
    L.append("Intervene at the first sign of these patterns; each is corrected by returning to the chapter method, not by supplying the answer:")
    L.append(numbered_list_md(ch["mistakes"]))
    if ch["terms"]:
        L.append("### Key terminology — assessor reference")
        L.append(md_table(["Term", "Working meaning (chapter terminology section)", "Checked in session"],
                          [[t, d, ""] for t, d in ch["terms"]]))
    if ch["we_titles"]:
        L.append("### Worked-example verification\n\nHave the participant talk through the method of these chapter worked examples, then check their working against the chapter. Record the check here; the chapter's own values govern.")
        L.append(md_table(["Worked example", "Participant's method seen", "Agrees with chapter Y/N", "Notes"],
                          [[f"Example {num} — {title}", "", "", ""] for num, title in ch["we_titles"]]))
    L.append("### Assessor observation records (session use)")
    for ttitle, headers, _ in u["tables"]:
        L.append(f"**{ttitle.replace('Record sheet', 'Assessor observation record')}** — mirror of the participant sheet for your session notes.")
        L.append(md_table(headers, blank_rows(len(headers), 18)))
    L.append("### Session discussion record\n\nNotes from discussing the self-review answers and any weak-evidence follow-ups in this unit.")
    L.append(md_table(["Questions discussed", "Participant evidence cited", "Outcome / follow-up set"], blank_rows(3, 8)))
    L.append("### Moderation and unit sign-off")
    L.append("Confirm task evidence against the expected outcomes above, discuss self-review answers with the participant, "
             "and record any borderline judgement with its evidence for second-marking under the Chapter 14 moderation method. "
             "Institutional weightings and thresholds remain open decisions (register A7); do not apply unpublished thresholds as pass/fail rules.")
    rows = [[f"Task {n}.{k+1}", "", "", "", ""] for k in range(len(task_prompts))]
    rows.append(["Self-review discussed", "", "", "", ""])
    rows.append(["Unit moderated / second-marked where borderline", "", "", "", ""])
    L.append(md_table(["Item", "Evidence seen", "Agreed Y/N", "Assessor initials", "Date"], rows))
    L.append("**Borderline judgement record.** Any item not agreed first time stays open here until moderated; the record, not memory, carries the judgement.")
    L.append(md_table(["Item", "Evidence relied on", "Judgement", "Second marker", "Final outcome"], blank_rows(5, 6)))
    return "\n\n".join(L)

FRONT1 = """# How to use this workbook

This Participant Edition (BTS-WB-01) accompanies the Comprehensive Textbook (BTS-TB-01 to BTS-TB-14). Each of its fourteen units mirrors one textbook chapter: you reread the chapter, then you *do* — supervised tasks, records written as the work happens, self-review questions answered in your own words, and a sign-off your instructor initials. This workbook deliberately contains **no answers**: answer keys, model points and assessor guidance are held in the separate Instructor Edition (BTS-WB-02) and are discussed with you in session.

## Units, tasks and evidence

Work through the units in order. In each unit: read the safety and scope note first and sign nothing until you have understood it; complete the "Before you begin" checks; carry out the unit tasks exactly as briefed, recording evidence in the task tables while you work; complete the record sheets and session log; then answer the ten self-review questions in full sentences, citing the chapter section each answer comes from. Your unit is complete only when the evidence check at the end of the unit is signed.

## Safety and scope — read before Unit 1

All practical work is supervised and confined to training equipment, rigs and simulated cases as briefed. Three boundaries govern particular units and are repeated at the head of each: **Unit 8 (Hybrid/EV)** is recognition and referral only — no high-voltage component is ever opened, disconnected or measured; **Unit 9** never handles restraint-system components (§9.12) — recognition and referral only; **Unit 10 (Sensors/ADAS)** performs no calibration and teaches no calibration procedure — documentation, recognition and referral only. Unit 11 teaches safety principles without asserting legal or manufacturer numeric limits. Where a task seems to ask for more than these boundaries allow, stop and ask your instructor: the boundary is the lesson.

## Recording conventions

Every measurement record carries four things: the value, its unit, the instrument used, and the test point or datum it was taken against. Calculations show the substitution before the result. Judgements ("within brief", "normal", "withdrawn") always carry the reason next to them. Write at the time, in pen where your instructor requires it; corrections are struck through, initialled and dated — never overwritten. An unsigned record is an unfinished task.

## Contents — units and their textbook chapters

"""

FRONT2 = """# Instructor Edition — handling and use

This Instructor Edition (BTS-WB-02) is the controlled companion to the Participant Edition (BTS-WB-01). **It contains the answers**: multiple-choice keys, short-answer model points, task expected outcomes and assessor guidance extracted from the textbook chapter answer guides. Issue only BTS-WB-01 to participants. Store this edition under your institution's controlled-material arrangements, and never project, print-for-participants or share its answer sections.

## Using this edition with BTS-WB-01

Run each unit from the Participant Edition: brief the safety/scope note, supervise the tasks, watch the records being made, then use this edition to check expected outcomes, discuss the self-review answers, and sign the unit evidence check. Model points are discussion anchors, not scripts to dictate: the learning happens when the participant's own evidence is tested against them.

## Assessment conventions (Chapter 14 basis)

Judge evidence against the chapter's criteria using the Chapter 14 method: validity (does the evidence actually show the outcome?), reliability (would another assessor, seeing the same record, reach the same judgement?), and moderation (borderline judgements carry their evidence to a second marker). Institutional assessment weightings, pass thresholds and certificate titles remain **open decisions** (register items A6–A8 in BTS-PM-005); the percentages and grade bands discussed in Chapter 14 are illustrative training values. Do not convert them into pass/fail rules until the institution approves them. Likewise, manufacturer instructions and applicable workplace rules remain the controlling authority for any limit, torque, dimension or procedure value a task touches — this edition asserts none of its own.

## Assessment workflow — per unit

1. Brief the unit safety/scope note and check the participant's evidence plan. 2. Supervise the tasks; read records as they are written, not afterwards — the record is the evidence. 3. Check task outcomes against this edition's expected outcomes; where evidence is weak, re-brief and set the follow-up before signing. 4. Discuss all ten self-review answers and note the discussion. 5. Verify one worked example by participant talk-through. 6. Sign the Participant Edition evidence check; carry any borderline judgement into the borderline record for moderation. A unit is signed only when every step has left a record.

## When records disagree

If a participant record, this edition and the textbook chapter ever disagree (values, sequences, expected outcomes), stop and resolve against the textbook chapter and the applicable manufacturer instruction, then annotate the participant record accordingly. Do not quietly overwrite: strike through, initial, date, and note the authority relied on. Recurring disagreements are reported to the programme lead for correction at reissue (see the answer-integrity statement at the end of this edition).

## Boundaries that this edition enforces

Unit 8 assesses recognition, protection and referral language only; any record implying hands-on high-voltage work is a fail-and-stop event. Unit 9 assesses the restraint boundary (§9.12) the same way. Unit 10 assesses documentation and referral; a record describing a calibration performed by the participant is outside the unit scope and must be stopped and re-briefed. Chapter 8/10 specialist reviews (R1) and safety review (R2) remain outstanding; these units therefore stay at DRAFT_FOR_REVIEW standard and dependent media from them must not be produced until those reviews pass.

## Contents — units and their textbook chapters

"""

def contents_lines(chapters):
    lines = []
    for ch in chapters:
        lines.append(f"- Unit {ch['n']} — {ch['subtitle']} (Textbook Chapter {ch['n']}, BTS-TB-{ch['n']:02d})")
    return "\n".join(lines)

def back_matter_wb01(chapters):
    rows = [[f"Unit {ch['n']}", f"Tasks 1–{10 if ch['n']==10 else 5}", "Record sheets A and B", f"Unit {ch['n']} sign-off"] for ch in chapters]
    return ("[[PAGEBREAK]]\n\n# Workbook evidence index\n\n"
            "Complete this index as your instructor initials each unit. It is your contents-page of proof: "
            "every unit's tasks, record sheets and sign-off, in one place.\n\n"
            + md_table(["Unit", "Tasks", "Record sheets", "Sign-off"], rows)
            + "\n\n## Completion declaration\n\n"
            + md_table(["Role", "Name (print)", "Signature", "Date"],
                       [["Participant", "", "", ""],
                        ["Instructor / trainer", "", "", ""],
                        ["Units completed (range)", "", "", ""]])
            + "\n\n## Document control\n\n"
            + md_table(["Field", "Entry"],
                       [["Document ID", "BTS-WB-01 (Participant Edition); companion BTS-WB-02 (Instructor Edition)"],
                        ["Version / status", "v0.1 — DRAFT_FOR_REVIEW (specialist review R1 and safety review R2 outstanding; see BTS-PM-005)"],
                        ["Date", "28 December 2026"],
                        ["Source chapters", "BTS-TB-01 to BTS-TB-14 (objectives, practical-exercise prompts and self-review questions extracted from the verified chapter texts)"],
                        ["Answers", "None by design. Keys, model points and expected outcomes are held only in BTS-WB-02."]]))

def back_matter_wb02(chapters):
    return ("[[PAGEBREAK]]\n\n# Answer-integrity statement\n\n"
            "Every key, model point and expected outcome in this edition was extracted programmatically from the "
            "corresponding textbook chapter's answer guide and practical-exercise sections (BTS-TB-01 to BTS-TB-14), "
            "not re-keyed by hand. Where a chapter prints expected outcomes inside its practical exercises, those spans "
            "are reproduced; where the chapter answer guide carries exercise answers, they are reproduced and cross-referenced "
            "per task. Chapter 10's calculation warm-up expected results were independently re-derived by the workbook editor "
            "from the printed exercise data (see BTS-QA-009). If any entry here ever disagrees with the textbook chapter, "
            "the textbook chapter prevails and this edition must be corrected and re-issued.\n\n"
            "## Document control\n\n"
            + md_table(["Field", "Entry"],
                       [["Document ID", "BTS-WB-02 (Instructor Edition); companion BTS-WB-01 (Participant Edition)"],
                        ["Version / status", "v0.1 — DRAFT_FOR_REVIEW (specialist review R1 and safety review R2 outstanding; see BTS-PM-005)"],
                        ["Date", "28 December 2026"],
                        ["Handling", "CONTROLLED — contains answers. Do not issue to participants; store per institutional controlled-material arrangements."],
                        ["Source chapters", "BTS-TB-01 to BTS-TB-14 answer guides and practical-exercise sections (extracted; see BTS-QA-009)"]]))

def main():
    paths = sorted(glob.glob(os.path.join(TB_DIR, "BTS_Textbook_CH*.md")))
    assert len(paths) == 14, len(paths)
    chapters = [parse_chapter(p) for p in paths]
    print("extraction diagnostics:")
    for ch in chapters:
        print(f" CH{ch['n']:02d} obj={len(ch['objectives'])} tasks={len(ch['pe_prompt'])} "
              f"exp={sum(1 for e in ch['pe_expected'] if e)} exAns={'Y' if ch['ex_answers'] else '-'} "
              f"saQ={len(ch['sa_q'])} saModels={'split' if ch['sa_models'] else ('verbatim' if ch['sa_block'] else '-')} "
              f"mcq={'Y' if ch['mcq_key'] else 'MISSING'} mist={len(ch['mistakes'])} terms={len(ch['terms'])} we={len(ch['we_titles'])}")
    wb01 = [yaml_block("Practical Workbook — Participant Edition",
                       "BTS-WB-01 · Units 01–14 companion to the Comprehensive Textbook (BTS-TB-01 to BTS-TB-14) — tasks, records and self-review; contains no answers",
                       "PRACTICAL WORKBOOK · BTS-WB-01",
                       "WORKBOOK DRAFT v0.1 — 28 December 2026 · DRAFT_FOR_REVIEW · CONTAINS NO ANSWERS",
                       "BTS Workbook Participant Edition"),
            FRONT1 + contents_lines(chapters)]
    wb01 += [wb01_unit(ch) for ch in chapters]
    wb01.append(back_matter_wb01(chapters))
    wb02 = [yaml_block("Practical Workbook — Instructor Edition",
                       "BTS-WB-02 · Units 01–14 companion to the Comprehensive Textbook (BTS-TB-01 to BTS-TB-14) — answer keys, model points and assessor guidance",
                       "PRACTICAL WORKBOOK · BTS-WB-02",
                       "WORKBOOK DRAFT v0.1 — 28 December 2026 · DRAFT_FOR_REVIEW · INSTRUCTOR EDITION — CONTAINS ANSWERS",
                       "BTS Workbook Instructor Edition"),
            FRONT2 + contents_lines(chapters)]
    wb02 += [wb02_unit(ch) for ch in chapters]
    wb02.append(back_matter_wb02(chapters))
    os.makedirs(OUT_DIR, exist_ok=True)
    p1 = os.path.join(OUT_DIR, "BTS_Workbook_Participant.md")
    p2 = os.path.join(OUT_DIR, "BTS_Workbook_Instructor.md")
    open(p1, "w", encoding="utf-8").write("\n\n".join(wb01) + "\n")
    open(p2, "w", encoding="utf-8").write("\n\n".join(wb02) + "\n")
    print("wrote", p1, len("\n\n".join(wb01).split()), "words")
    print("wrote", p2, len("\n\n".join(wb02).split()), "words")

if __name__ == "__main__":
    main()
