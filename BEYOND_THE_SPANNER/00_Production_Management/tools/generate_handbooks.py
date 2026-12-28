#!/usr/bin/env python3
"""Generate the Phase 06 Reference Handbooks (BTS-HB-01..07) from the verified
textbook chapters.

Volumes I-V are curated reference compilations: each contains the core text
(overview to case studies) of selected chapters, demoted one heading level,
wrapped in handbook apparatus (introductions, part briefings, checklists,
quick-reference tables, consolidated glossary and references). Assessment
sections (exercises, questions, answer guides) are excluded. Volume IV is
scoped strictly to Chapter 8's concepts-and-boundaries content: recognition,
protection awareness and referral — no high-voltage procedures or values.
HB-06 (pocket guide) and HB-07 (OBD-II guide) are generated/authored
quick-reference formats; HB-07 carries only generic (standardised) code
meanings with confirm-against-manufacturer notices.

Usage: generate_handbooks.py   (prints per-volume word diagnostics first)
"""
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
TB_DIR = os.path.normpath(os.path.join(HERE, "..", "..", "03_Comprehensive_Textbook"))
OUT_DIR = os.path.normpath(os.path.join(HERE, "..", "..", "05_Reference_Handbooks"))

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
            out.append(clean_ws(re.sub(r"^\d+\.\s+", "", p)).split(" ### ")[0].strip())
    return [o for o in out if o]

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

def strip_yaml(md):
    return re.sub(r"^---\n.*?\n---\n", "", md, count=1, flags=re.S)

END_MARKERS = ("Practical exercises", "Common professional mistakes", "Common mistakes")

def chapter_core(md):
    body = strip_yaml(md)
    start = body.index("\n## ") + 1
    end = len(body)
    for m in re.finditer(r"^## .+$", body, flags=re.M):
        h = m.group(0)
        if any(k in h for k in END_MARKERS) or re.search(r"Exercises\s*$", h):
            if m.start() > start:
                end = m.start()
                break
    core = body[start:end].strip()
    lines = []
    for l in core.splitlines():
        if l.startswith("### "):
            lines.append("#### " + l[4:])
        elif l.startswith("## "):
            lines.append("### " + l[3:])
        else:
            lines.append(l)
    return "\n".join(lines)

def fault_tables(md, chap):
    """Extract 3+-col tables whose header mentions fault/symptom/problem (symptom index)."""
    out = []
    blocks = re.split(r"\n\s*\n", md)
    for b in blocks:
        ls = [l for l in b.splitlines() if l.strip().startswith("|")]
        if len(ls) < 3:
            continue
        hdr = ls[0].lower()
        if any(k in hdr for k in ("fault", "symptom", "problem", "failure", "cause", "condition", "pattern", "diagnos")):
            out.append((chap, "\n".join(ls)))
    return out

def load_chapter(n):
    md = open(os.path.join(TB_DIR, f"BTS_Textbook_CH{n:02d}.md"), encoding="utf-8").read()
    sub = re.search(r"^subtitle: (.+)$", md, flags=re.M).group(1).strip()
    return dict(n=n, subtitle=sub, md=md, core=chapter_core(md),
                refs=section(md, "References and recommended reading").strip(),
                terms=parse_terms(section(md, "Key technical terminology", "Glossary")))

def md_table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    for r in rows:
        out.append("| " + " | ".join((c or "").replace("|", "/") for c in r) + " |")
    return "\n".join(out)

def yaml_block(title, subtitle, doc_label, status_line, short_title):
    return ("---\n" f"title: {title}\n" f"subtitle: {subtitle}\n"
            "eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA\n"
            f"doc_label: {doc_label}\n"
            "organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA\n"
            "mode: 100% Online\nduration: Two Weeks (14 Days)\n"
            "website: www.tbuglobalextensionusa.com\n"
            "president: Prof. Adeleke Daniel Durojaiye (PhD)\n"
            f"status_line: {status_line}\n" f"short_title: {short_title}\n" "---\n")

STD_SAFETY = ("**Safety and status notice.** This handbook is a reference compilation from the Comprehensive Textbook "
              "(draft v0.1, DRAFT_FOR_REVIEW). It teaches methods and principles for supervised training environments; "
              "manufacturer instructions and applicable workplace rules remain the controlling authority for every limit, "
              "torque, dimension and procedure value. Specialist review (R1) and safety review (R2) of the source chapters "
              "remain outstanding (BTS-PM-005), and dependent media must not be produced from held contents until those "
              "reviews pass: Chapter 8 (high-voltage boundaries), §9.12 (restraint-adjacent), Chapter 10 (ADAS calibration "
              "boundaries) and Chapter 11 (safety principles).")

# --------------------------------------------------------------- authored apparatus

VOL1_INTRO = """# About this volume

Volume I is the workshop's technology-and-maintenance reference: how vehicles are classified and built, how maintenance systems keep them safe and legal, and how transmission and driveline condition is understood and cared for. It compiles the core teaching text of Chapters 1, 2 and 6 of the Comprehensive Textbook, followed by service checklists, a quick-reference conversion table, a consolidated glossary and unified references.

## How to use this volume

Use the part introductions to orient yourself, then the chapter core text for depth. Keep the checklists beside the vehicle during service work: a checklist initialled at the time is evidence; reconstructed afterwards, it is not. Where this volume and a manufacturer publication differ for a specific vehicle, the manufacturer publication governs — this volume teaches the system, the manual governs the vehicle.
"""

VOL1_PARTS = {
1: "Chapter 1 supplies the vocabulary and measurement discipline every later page assumes: vehicle classification, architecture, force/torque/power fundamentals, measurement systems and tool identification. Read it as the dictionary for the rest of the volume.",
2: "Chapter 2 is the maintenance heart of the volume: service schedules, fluid systems, filters, tyres, underbody checks and the records that prove work was done. The checklists after Part III are distilled from this chapter for bench use.",
6: "Chapter 6 covers transmission and driveline technology — clutches, gearboxes, torque converters, differentials and four-wheel drive — with maintenance and fault-tracing guidance. Use its component-identification and power-flow material whenever driveline condition is in question.",
}

VOL1_CHECKLIST_SERVICE = """## Checklist A — Service visit (bench copy)

Work top to bottom; initial and date each block as completed. Anything you cannot complete is recorded as an exception with a reason — never silently skipped.

1. Confirm vehicle identity (VIN/engine code) and open the correct service history/schedule.
2. Record mileage/date and the items due at this visit from the schedule — before touching the vehicle.
3. Fluids: engine oil level/condition, coolant level/condition, brake fluid level, screenwash — each recorded against its datum.
4. Filters and breathers inspected as scheduled; replacements only as authorised.
5. Tyres: pressures (cold, recorded), tread condition/depth indications, damage, correct fitment.
6. Underbody visual: leaks, damage, security of components, exhaust and suspension condition as briefed.
7. Brakes/lights/steering/suspension quick safety function checks as briefed (Chapter 2 scope).
8. Battery, belts, hoses and visible connectors inspected for condition/security.
9. All fluid caps and dipsticks refitted and secure; levels rechecked after any top-up.
10. Service record completed: date, mileage, items done, items deferred with reasons, next due.
11. Old fluids/filters disposed of by the correct route; bay left clean.
12. Handover: customer/owner informed of work done, advisories and next due date, in recorded terms.
"""

VOL1_CHECKLIST_RECORDS = """## Checklist B — Records that protect the workshop

1. Every job card carries: vehicle identity, date/mileage in, customer concern verbatim, authorisation, findings, work done, verification, release signature.
2. Measurements always show value + unit + instrument + test point/datum.
3. Deferred items state the reason and the consequence explained to the customer.
4. Torque-critical fixings record the specification source used (manual/board instruction) — never "tightened" alone.
5. Fluid quantities and disposal routes are recorded where the workshop procedure requires them.
6. Comeback/customer-concern records quote the original concern verbatim before any new finding.
7. Records are corrected by strike-through, initial and date — never overwritten.
8. Retention and storage follow institutional policy; personal data handled per the privacy duties in Chapter 10.
"""

VOL1_QUICKREF = """## Quick reference — conversions used in this volume

Values as taught in Chapter 1/8; always confirm the current workshop chart before use on a live job.

| Conversion | Factor / relation |
|---|---|
| Torque: lbf·ft to N·m | × 1.35582 (e.g., 65 lbf·ft ≈ 48.0 N·m) |
| Length: inch to mm | × 25.4 |
| Temperature: °F to °C | (°F − 32) × 5/9 |
| Pressure: investigate before converting | Record the unit on the gauge; convert only with the workshop chart |
| Work/energy | W = F × d; rotational power P = T × ω |
"""

VOL2_INTRO = """# About this volume

Volume II is the diagnostician's reference: wiring-diagram literacy and fault-finding method (Chapter 4), the digital diagnostic environment — software, data logging, telematics and AI assistance with hard limits (Chapter 10) — and the electrical measurement foundations those methods stand on (Chapter 3). It closes with a symptom index harvested from the fault tables of Chapters 4, 5, 7 and 10, and a step-by-step diagnostic workflow distilled from the chapters.

## How to use this volume

Diagnose in the order the chapters teach: prove the complaint, identify the circuit/system, test in a stated order, conclude from the measurement that proves it, fix, then verify. The workflow summary after Part III is a memory aid for that order — it does not replace the chapter methods, and for ADAS/driver-assistance concerns this volume's boundary rules apply: document, protect, refer (§10.5/§10.16).
"""

VOL2_PARTS = {
4: "Chapter 4 teaches diagram symbols and conventions, circuit tracing, and the whole-vehicle diagnostic method on training rigs. Keep its symbol key and component-location discipline open beside every diagram task.",
10: "Chapter 10 covers the digital workshop: sensor fusion, guided diagnostics, data logging, AI assistance and its limits, telematics, OTA updates, cybersecurity and privacy. Its boundary content (recognition, documentation, referral) is part of the method, not an appendix to it.",
3: "Chapter 3 supplies the electrical quantities and measurement discipline (voltage, current, resistance, meter craft, test-point/reference discipline) without which diagram work degenerates into guesswork.",
}

VOL2_WORKFLOW = """## Diagnostic workflow at a glance (Chapters 3, 4 and 10 method)

1. **Prove the complaint.** Record the symptom verbatim, confirm it, note conditions (temperature, load, timing). No tests before the complaint is proven real and described.
2. **Identify the circuit/system.** From the diagram/community data: components, connectors, power/ground paths, control units involved.
3. **Plan the test order.** Cheapest, safest, most informative first; write the plan before measuring.
4. **Measure deliberately.** Correct instrument, jacks, range, test points and reference; value + unit + instrument + test point on every record.
5. **Compare against datum.** Specification, known-good pattern, or calculated expectation — stated before the verdict.
6. **Conclude from evidence.** The conclusion cites the measurement that proves it; contradictory evidence is investigated, never averaged away.
7. **Fix, then verify.** Clear the fault, re-run the proving test under the original conditions, and close the feedback loop in the record.
8. **Document and hand over.** Symptom, tests in order, results, conclusion, fix, verification — plus, for digital/ADAS concerns, the boundary record: recognised, protected, referred.
"""

VOL3_INTRO = """# About this volume

Volume III is the electrical and engine-management reference: quantities and circuits (Chapter 3), wiring diagrams and diagnostic method (Chapter 4), and engine management and fuel systems (Chapter 5). Together they take the technician from Ohm's law on a training board to fuel-demand arithmetic and sensor-signal reasoning on a supervised bench.

## How to use this volume

Keep the quick-reference tables at the end of the volume beside the meter: entitled quantities, laws and signal classes are memory aids distilled from the chapters, not substitutes for measuring. Fuel-system content is bench-and-rig training scope; no live fuel-system procedure on vehicles is taught or authorised by this volume.
"""

VOL3_PARTS = {
3: "Chapter 3 builds electrical fundamentals — charge, voltage, current, resistance and power; series/parallel behaviour; meter craft and reference-point discipline — on low-voltage training circuits.",
4: "Chapter 4 turns those fundamentals into diagram literacy and whole-vehicle diagnostic method: symbols, tracing, connector discipline and evidence-ordered fault-finding.",
5: "Chapter 5 covers engine management and fuel systems: air/fuel metering, pumps, injectors, sensors and actuators, with the fuel-demand and airflow calculations used throughout the volume. Bench work is supervised training-rig scope only.",
}

VOL3_QUICKREF = """## Quick reference — quantities, laws and signal classes (Chapters 3–5)

| Quantity / law | Relation (as taught) | Workshop use |
|---|---|---|
| Ohm's law | V = I × R | Predict/verify voltage drops and currents |
| Voltage divider | Vout = Vin × R2 ÷ (R1 + R2) | Sensor signal interpretation |
| Power (electrical) | P = V × I | Load and heating checks |
| Power (rotational) | P = T × ω | Engine output reasoning |
| Fuel demand | Fuel flow = power × BSFC | Injector capacity at prudent duty |
| Airflow (4-stroke) | Half displacement per revolution × volumetric efficiency | Mixture cross-checks |
| PWM duty | Average = peak × duty fraction | Actuator drive interpretation |
| Hall / inductive sensors | Frequency ∝ speed (Hall); amplitude ∝ speed (inductive) | Signal diagnosis method |

Signal-class rule from Chapters 3, 5 and 10: identify the signal type (analogue, digital/PWM, frequency) and its reference before judging its value.
"""

VOL4_INTRO = """# About this volume — and its boundary charter

Volume IV covers hybrid and electric vehicle technology **for the technician who must recognise it, protect people and components around it, and refer it correctly** — the competence boundary defined in Chapter 8 of the Comprehensive Textbook. It compiles Chapter 1's classification/architecture context and Chapter 8's core text, followed by an identification atlas, safe-state checklists, referral documentation templates, emergency-awareness principles and a consolidated glossary. **EV specialist review is required before publication (BTS-PM-002 gate); this edition is DRAFT_FOR_REVIEW.**

## Boundary charter (read before any other page)

1. **Recognition, protection, referral.** Those three verbs define everything this volume authorises.
2. **No contact.** No high-voltage component is opened, disconnected, measured, operated or cleaned by the reader of this volume. Orange cabling is a do-not-touch boundary.
3. **No values.** This volume states no voltages, currents, torques, clearances, isolation sequences or specifications for high-voltage systems. Values live in manufacturer documentation and specialist competence — if a task seems to need one, the boundary has been crossed: stop and refer.
4. **No implied competence.** Completing this volume qualifies nobody to work on high-voltage systems. It qualifies the reader to keep people safe around them and to hand over correctly.
5. **When in doubt, increase distance and escalate.** Uncertainty is never resolved by touching, probing or opening.
"""

VOL4_PARTS = {
1: "Chapter 1's classification and architecture material is included here for one reason: electrified vehicles are identified, zoned and referred correctly only when the technician first classifies vehicles by energy source and layout. Use Part I to recognise what kind of vehicle is in front of you before Part II's boundary rules apply.",
8: "Chapter 8 is the authority for this volume: hybrid/electric topologies in principle, energy storage and charging concepts, identification, workshop boundaries, protection awareness and referral discipline. Where this volume's apparatus and Chapter 8 differ, Chapter 8 prevails.",
}

VOL4_ATLAS = """## Identification atlas — recognition cues only

Each cue below is for recognition from a safe distance. None is an invitation to touch, open or operate anything.

| Cue | What it signals | Correct response |
|---|---|---|
| Badging/text (hybrid, electric, PHEV, EV, e- names) | Electrified powertrain present | Treat as HV-capable until proven otherwise by documentation |
| Orange or high-visibility cabling | High-voltage circuit boundary | Do not touch, cut, move or probe; keep tools and jewellery clear |
| Warning labels/placards (lightning symbols, HV text) | Hazard boundary marked by manufacturer | Read from safe distance; obey; damaged/illegible label = escalate |
| Charge inlet/port present | External charging possible; battery system live by design | Do not operate charging equipment unless specifically authorised and trained; unknown charging state = escalate |
| Large underfloor battery form / absent conventional exhaust-fuel cues | Traction battery architecture | Expect HV boundaries even when vehicle is silent and 'off' |
| Service disconnect presence (where visible externally) | Isolation point exists for specialists | Recognise existence only — never operate it under this volume |
| Silence at 'off' / no starter sound | Electric drive gives no audible state cues | Never infer safe state from sound or stillness |

Rule of the atlas: cues add caution; the absence of cues removes none. An unbadged or damaged vehicle is treated with the same discipline until documentation proves its type.
"""

VOL4_SAFESTATE = """## Checklist — Recognition safe-state (no-contact routine)

Complete in order; any 'no' stops the routine at escalation.

1. Vehicle type identified from badging/documentation (energy source classified, Chapter 1 method).
2. Supervisor informed that an electrified vehicle is present in the bay.
3. Vehicle secured exactly per workshop procedure as briefed (parking, keys/tagging, area control) — no HV system is operated or interfered with.
4. Boundary zone marked/agreed so non-authorised staff keep distance from orange-cabled areas.
5. Visual-only boundary scan completed from safe distance (atlas cues recorded).
6. No contact made with any HV component, cabling, charge equipment or disconnect device.
7. Charging state observed and recorded (connected/not connected) — equipment operated by nobody.
8. Customer/owner or fleet contact informed in recorded terms that work is referred.
9. Referral note completed (template below) and transmitted by the workshop route.
10. Vehicle left secured, zoned and handed over — safe state is a documented condition, not an assumption.
"""

VOL4_REFERRAL = """## Referral documentation — what 'complete' means

A referral note is complete when a specialist who has never seen the vehicle can act safely from the note alone. It always contains: (1) vehicle identity (registration/VIN as available) and classified energy source; (2) the boundary or concern that triggered referral, in observed facts only (what was seen, where); (3) the safe state left (secured, zoned, untouched); (4) any related non-HV work requested separately, clearly separated from the HV concern; (5) who was informed and when; (6) the specialist/contractor route used and its reference; (7) customer communication recorded; (8) the name/signature of the person making the referral. Opinions about HV condition ('probably fine', 'just a fuse') never appear in a referral note — observations and boundaries do.

| Field | Entry (complete at referral) |
|---|---|
| Vehicle identity (reg / VIN) | |
| Energy source & badging seen | |
| Boundary / concern (observed facts) | |
| Safe state left (secured, zoned, untouched) | |
| Separate non-HV work requested (if any) | |
| Customer informed (who/when/how) | |
| Referred to (specialist / contractor + ref.) | |
| Referred by (name / signature / date) | |
"""

VOL4_EMERG = """## Emergency awareness — principles only

These principles protect people until emergency services and HV specialists own the incident. They are not vehicle-intervention procedures.

1. **Smoke, heat, hissing, venting or fire involving the traction battery area: evacuate.** Raise the alarm, move people to distance, call emergency services. Do not attempt to fight a battery fire with workshop extinguishers beyond your training and the site plan.
2. **Inform responders of HV identity from safe distance** (labels/badging you can read without approaching) — information helps responders; proximity endangers you.
3. **Damaged orange cabling or collision-damaged HV components: treat as live.** Zone the area, keep distance, escalate. Never touch, move or insulate damaged HV parts with improvised materials.
4. **Casualty near an HV boundary:** personal safety first — do not become the second casualty by touching HV components or the vehicle if HV damage is suspected; alert emergency services and the site emergency lead immediately.
5. **After any incident:** preserve the scene, record observations, and hand over to specialists/state authority processes. The workshop's job after an incident is evidence and distance, not recovery heroics.
6. **Charging incidents** (heat/smell at inlet or equipment): do not operate equipment you are not authorised for; evacuate the immediate area and escalate per site plan.
"""

VOL4_VALUES = """## Competence boundary — who may do what

- **This volume's reader may:** classify the vehicle, recognise boundaries, zone and secure the area per workshop procedure, document observations, communicate with the customer, and refer to competent specialists.
- **Only manufacturer-trained, authorised HV technicians may:** open, disconnect, measure, test, repair or operate high-voltage systems — under manufacturer procedures, with rated equipment and PPE, in a properly equipped facility.
- **Nobody under this volume may** use general workshop tools, verbal permission, or familiarity from other vehicles as a substitute for HV authorisation.

## Values this handbook never states

No system voltages or nominal voltages, no isolation/test sequences, no torque values for HV joints, no clearance/creepage dimensions, no state-of-charge thresholds, no component repair procedures. If a document, label or person offers you such a value in a non-authorised context, the correct response under this volume is to stop, increase distance, and refer the question itself to the specialist route. Chapter 8's concepts-and-boundaries scope (BTS-QA-005) governs every page of this volume; EV specialist review (R1) and safety review (R2) are gates to any dependent production.
"""

VOL5_INTRO = """# About this volume

Volume V is the professional-practice reference: customer service and the digital service desk (Chapter 12), workshop entrepreneurship and business growth (Chapter 13), and the safety-management principles that license both (Chapter 11). It closes with service-desk standards, business-record guidance and professional-excellence commitments distilled from those chapters.

## How to use this volume

This volume teaches judgement with records: estimates that authorise honestly, complaints answered with measured findings, growth sequenced by arithmetic rather than optimism. All money teaching uses generic currency units (cu); the volume asserts no prices, fees, tax treatment or legal duties, which are jurisdiction-specific professional matters.
"""

VOL5_PARTS = {
12: "Chapter 12 covers estimates and authorisation, complaints and comebacks, the digital-age service desk, service-failure patterns and the ethics of honest service communication.",
13: "Chapter 13 covers the five business functions, operations and capacity, people as capital, honest marketing, and the financial core — costs, pricing logic, break-even and cash — all in generic currency units with simulated trading data.",
11: "Chapter 11 supplies the safety principles underpinning professional excellence: hazard/risk reasoning, hierarchy of controls and record discipline. It asserts no legal or manufacturer numeric limits; rated values always come from equipment instructions and applicable workplace rules.",
}

VOL5_SERVICE = """## Service-desk standards (from Chapter 12)

1. Capture the customer's concern verbatim before any diagnosis is discussed.
2. Quote estimates with labour, parts and taxes/fees separated; total only after authorisation state is recorded.
3. Options are presented with deferral consequences stated plainly; authorisation scope and ceiling recorded.
4. Findings communicated are measured findings — never impressions dressed as measurements.
5. Comebacks answered from records: original concern, measured findings, work authorised/done, verification.
6. Digital records mirror the conversation's honesty: same figures, same scope, same timestamps.
7. Safety screens precede commercial conversations where the concern touches safety.
8. Every handover closes the loop: work done, work deferred, advisories, next due — recorded and communicated.
"""

VOL5_RECORDS = """## Records that protect the business (from Chapter 13)

1. Job, labour-hour and cost records kept daily — growth decisions are only as good as these numbers.
2. Fixed vs variable classification defended from evidence, reviewed when prices or volumes move.
3. Break-even recomputed on stated assumptions; job definition attached to every break-even figure.
4. Utilisation tracked before capacity is bought: idle paid-for hours are the cheapest growth.
5. Receivables ageing watched weekly; slow payment is a costed risk, not an annoyance.
6. Marketing claims kept provable; retention measured, not assumed.
7. People records (competence, training, authorisations) maintained as capital assets, not paperwork.
"""

VOL5_EXCELLENCE = """## Professional-excellence commitments (Chapters 11–14 principles)

1. Safety reasoning stated before work starts; controls chosen in hierarchy order.
2. No numeric limit, torque or dimension asserted from memory — sources cited or work stopped.
3. Customer money handled transparently: separated, authorised, verified.
4. Growth sequenced: utilisation and retention before concrete and headcount.
5. Competence boundaries respected in writing, especially Chapter 8 high-voltage and §9.12 restraint boundaries.
6. CPD planned, evidenced and verifiable — professional excellence is a record, not a claim.
7. Mistakes recorded, analysed and fed back into checklists; blame is not a corrective action.
"""

HB6_FIRSTMOVES = [
 ("Vehicle will not start (cause unknown)", ["Confirm the concern: cranking behaviour, lights, sounds — record verbatim before testing.", "Identify the vehicle properly (VIN/code) and the circuit/system involved from the diagram.", "Prove power/ground integrity at the relevant points with stated references (Chapter 3/4 method).", "Test in a written plan order; conclude only from the measurement that proves it.", "After any fix, prove starting under the original conditions and record the verification."]),
 ("A measured value disagrees with specification", ["Stop. Re-prove the instrument (includes check/zero as briefed) and the test point/reference.", "Record value + unit + instrument + test point before judging.", "Check the datum itself: correct specification for this vehicle/variant? (Chapter 1 identification.)", "Repeat the measurement cold/warm or loaded/unloaded as the method requires.", "Disagreement that survives re-proof is a finding — record it, act on it, do not average it away."]),
 ("Service due — history unclear or missing", ["Read the schedule for mileage/date first; list items due before touching the vehicle.", "Seek history evidence (stamps, records, labels) and record what evidence actually exists.", "Inspect fluids/filters/tyres/belts against datums and record observed condition, not assumptions.", "Where history is absent, state the uncertainty in the record and price/inspect accordingly.", "Close with a written record: done, deferred (why), next due."]),
 ("Fluid level low, discoloured or leaking", ["Identify the fluid and reservoir correctly; gloves/eye protection; drip tray ready.", "Record level against datum (hot/cold as specified) before topping anything up.", "Look for the leak path before restoring level — level without cause is a comeback scheduled.", "Top up only with the correct fluid type as briefed; record quantity and type.", "Dispose of waste fluid by the correct route; recheck after running as briefed."]),
 ("Warning lamp on — concern unclear", ["Record lamp, conditions and any accompanying symptoms verbatim.", "Retrieve stored information by the chapter diagnostic method; note stored vs current evidence separately.", "Identify the circuit/system from the diagram; plan tests before measuring.", "Never clear and release without proving the fault state under original conditions.", "Digital/ADAS-related lamps: document, protect, refer (§§10.5/10.16)."]),
 ("Intermittent fault that will not reproduce", ["Record precise conditions of every occurrence (temperature, load, speed, timing).", "Use data logging/witness parameters as taught (Chapter 10) — capture the event, do not chase it live.", "Inspect for the pattern classes: connectors, grounds, chafing, thermal sensitivity.", "Reproduce on a rig/road test only under instructor/workshop authorisation and safety brief.", "Unproven intermittents are documented as unproven — never released as 'fixed'."]),
 ("Brake pedal feel changed / stopping distance up", ["Treat as safety-critical: stop-and-brief before road movement.", "Inspect fluid level/condition, leaks, pedal/hose observable condition by trained scope only.", "Record pedal travel/feel observations factually; do not adjust safety systems beyond brief.", "Escalate to qualified brake work route; record referral and communication.", "No release on impressions — release only on recorded verification by the competent route."]),
 ("Steering wander or uneven tyre wear", ["Record pressures (cold), tread condition/depth indications and wear pattern photographically/by sketch.", "Check observable steering/suspension security and condition (training/briefed scope).", "Measure geometry only on proper equipment against datums; record deviations.", "Wear pattern is evidence: match pattern to alignment/component hypotheses in order.", "Restraint/SRS items encountered: do not handle — recognise and refer (§9.12)."]),
 ("Drivetrain noise or vibration under load", ["Localise: at what speed/load/gear does it occur? Record exactly.", "Trace power flow conceptually (Chapter 6) before dismantling anything.", "Inspect observable mounts, joints and covers by briefed scope; record condition.", "Separate gear-mesh effects from final-drive and mount effects in your notes.", "Heavy rotating demonstrations: guards on, instructor-set speeds only."]),
 ("Fuel consumption complaint / poor running", ["Quantify the complaint (fuel used, distance, conditions) — vague complaints cannot be tested.", "Check the metering chain basics by briefed scope: filters, visible leaks, observable damage.", "Use the demand/airflow arithmetic (Chapter 5) to sanity-check expectations.", "Fuel-system opening work is supervised rig/bench scope only in this programme.", "Smell of fuel/spill: stop, ventilate per site plan, escalate — no improvisation."]),
 ("Customer comeback after recent work", ["Retrieve the original job record: concern verbatim, findings, authorisation, verification.", "Re-prove the original concern under its original conditions before theorising.", "Measure; do not attribute. Record new measured findings beside the original record.", "Communicate options with deferral consequences; re-authorise before spend.", "Close only with verification recorded against the original concern."]),
 ("Estimate dispute (cost or authorisation)", ["Produce the estimate record: labour/parts/taxes-fees separated, authorisation state explicit.", "Show measured findings behind each line; impressions are removed or labelled as such.", "Restate options and consequences; obtain recorded authorisation before proceeding.", "Never let the conversation promise figures the record does not contain.", "Generic currency units in training; live figures follow workshop pricing authority."]),
 ("ADAS/sensor concern after body or suspension work", ["BOUNDARY ENTRY: document the concern and conditions verbatim; do not attempt calibration.", "Record what work was done, warning states observed, and fusion/plausibility observations.", "Completed ≠ correct: a reported-success routine proves nothing without verification (Chapter 10).", "Refer to the competent calibration route before release; record the referral.", "Customer-data duties apply to every log/printout handled (§§10.13–10.14)."]),
 ("Hybrid/EV vehicle presented for general work", ["BOUNDARY ENTRY: classify energy source from badging/documentation first.", "Inform supervisor; zone the area; no contact with orange cabling or HV components.", "Complete recognition safe-state (Vol IV checklist) and referral note.", "Separate non-HV needs explicitly; HV concern goes only by the specialist route.", "Silence/'off' proves nothing — electrified until documentation proves otherwise."]),
 ("Smoke, fuel smell, damaged orange cabling — any bay", ["Stop work. Distance first, alarm per site plan, emergency services as required.", "Do not touch damaged HV parts, batteries or fuel leaks beyond site-plan actions.", "Inform responders of HV/fuel identity from safe distance.", "Preserve the scene; record observations after people are safe.", "Nobody under this programme improvises interventions on HV or fuel incidents."]),
]

HB7_INTRO = """# About this guide

This guide explains generic OBD-II practice: what the standardised diagnostic interface is, how generic fault codes are structured and read, what freeze-frame and live-data concepts mean, and how to work the diagnostic method (Chapters 4 and 10) through them. It is a generic reference: **every code meaning here is the standardised generic meaning**. Vehicle-specific meanings, manufacturer-controlled codes (P1xxx/P3xxx-style ranges and equivalents), parameter scaling and test limits are governed solely by manufacturer documentation for the specific vehicle. No manufacturer data is reproduced or fabricated in this guide.

## The interface in one paragraph

OBD-II standardises a diagnostic connector, communication protocols and a generic diagnostic data model (codes, live data, freeze frames, monitors) across passenger vehicles. The connector is conventionally located in the driver cabin area; exact location and protocol support are vehicle-specific — confirm in manufacturer documentation. Access to the connector authorises **reading generic diagnostic information only**; it grants no authority over any vehicle system, and in particular nothing about hybrid/high-voltage systems (Chapter 8 boundaries apply unchanged).
"""

HB7_BODY = """## Reading the generic code structure

A generic code is a letter plus four digits. The letter names the system family (P powertrain, C chassis, B body, U network/universal); the first digit distinguishes generic (0) from manufacturer-controlled (1) ranges in powertrain practice. This guide lists **generic powertrain codes and a small number of generic network/chassis examples** because those meanings are standardised. Manufacturer-controlled codes are diagnosed from manufacturer documentation only — a generic tool may display them, but generic software cannot define them, and this guide does not guess.

## Workflow: from lamp to evidence

1. Prove and record the complaint (lamp state, conditions, drivability notes) before connecting anything.
2. Read stored generic codes; record them verbatim with freeze-frame data. Stored ≠ current: note what is present now.
3. Identify the circuit/system from the wiring diagram (Chapter 4 method) — codes point, diagrams prove.
4. Plan tests in order (Chapter 3 measurement discipline): power/ground integrity, signal presence/plausibility, actuator response as briefed.
5. Use live data comparatively: generic parameters (engine speed, temperatures, fuel-trim behaviour, oxygen-sensor switching behaviour, calculated load, vehicle speed) are judged by pattern and by manufacturer-specified ranges — never by invented limits.
6. Conclude from the measurement that proves the code's cause, fix by the competent route, then verify: code cleared only after the fault state is proven gone under original conditions, monitors re-run as the manufacturer requires.
7. Document: codes read, conditions, tests in order, results, fix, verification. For emissions-relevant faults, follow applicable workshop/legal process — this guide states no legal thresholds.

## Freeze frame and monitors — concepts

Freeze frame captures key live values at the moment a fault was detected: the conditions are half the diagnosis, and discarding them discards evidence. Readiness monitors are the vehicle's own completed self-tests for emissions-relevant systems; their state tells you whether the vehicle has run its checks since codes were last cleared — a cleared code with monitors incomplete is a vehicle that has not yet had the chance to fail again, not a vehicle proven healthy. Manufacturer documentation defines monitor completion criteria and drive cycles; this guide defines the concepts only.

## Live data — reading patterns, not wishes

Generic live data is powerful precisely because it is comparative: short-term fuel trim reacting vs long-term trim adapting, oxygen sensors switching vs stuck, temperatures rising consistently vs implausibly. Judge patterns against the chapter methods (Chapters 3/5/10) and manufacturer ranges. Red flags taught across the textbook: implausible or frozen values, contradictions between independent evidences (a fusion-plausibility problem — Chapter 10), and values that change only when the connector is disturbed (connector/wiring evidence, Chapter 4).

## Hard limits of this guide

- Manufacturer-controlled codes, proprietary data lists, security access, coding/programming and ECU replacement procedures are **outside** this guide and outside generic-tool practice.
- No parameter limits, threshold values or expected ranges are stated here; they are vehicle-specific manufacturer data.
- ADAS/HV systems: generic OBD-II reading does not extend competence. Chapter 8/10 boundaries apply: document, protect, refer.
- A code is a symptom report from the vehicle's own monitoring, not a parts replacement instruction.
"""

HB7_CODES_INTRO = """## Generic codes — quick reference (standardised meanings)

Generic descriptions only. Always confirm the vehicle-specific meaning and diagnostic procedure in manufacturer documentation before acting. Manufacturer-controlled codes are not listed.

| Code | Generic description (standardised) |
|---|---|
"""

HB7_CODES = [
 ("P0101", "Mass air flow (MAF) sensor — range/performance malfunction"),
 ("P0102", "MAF sensor circuit — low input"),
 ("P0103", "MAF sensor circuit — high input"),
 ("P0115", "Engine coolant temperature sensor circuit malfunction"),
 ("P0117", "Engine coolant temperature sensor circuit — low input"),
 ("P0118", "Engine coolant temperature sensor circuit — high input"),
 ("P0128", "Coolant thermostat — below regulating temperature"),
 ("P0130", "Oxygen (O2) sensor circuit malfunction (Bank 1, Sensor 1)"),
 ("P0135", "O2 sensor heater circuit malfunction (Bank 1, Sensor 1)"),
 ("P0171", "System too lean (Bank 1)"),
 ("P0172", "System too rich (Bank 1)"),
 ("P0174", "System too lean (Bank 2)"),
 ("P0175", "System too rich (Bank 2)"),
 ("P0200", "Injector circuit malfunction"),
 ("P0300", "Random/multiple cylinder misfire detected"),
 ("P0301", "Cylinder 1 misfire detected"),
 ("P0302", "Cylinder 2 misfire detected"),
 ("P0303", "Cylinder 3 misfire detected"),
 ("P0304", "Cylinder 4 misfire detected"),
 ("P0325", "Knock sensor circuit malfunction"),
 ("P0335", "Crankshaft position sensor circuit malfunction"),
 ("P0340", "Camshaft position sensor circuit malfunction"),
 ("P0351", "Ignition coil A primary/secondary circuit malfunction"),
 ("P0401", "Exhaust gas recirculation — insufficient flow detected"),
 ("P0420", "Catalyst system efficiency below threshold (Bank 1)"),
 ("P0430", "Catalyst system efficiency below threshold (Bank 2)"),
 ("P0440", "Evaporative emission control system malfunction"),
 ("P0455", "Evaporative emission control system leak detected (gross leak)"),
 ("P0460", "Fuel level sensor circuit malfunction"),
 ("P0500", "Vehicle speed sensor circuit malfunction"),
 ("P0505", "Idle control system malfunction"),
 ("P0560", "System voltage malfunction"),
 ("P0700", "Transmission control system malfunction (MIL request)"),
 ("P0715", "Transmission input speed sensor circuit malfunction"),
 ("P0730", "Incorrect gear ratio"),
 ("P0740", "Torque converter clutch circuit malfunction"),
 ("C0035", "Wheel speed sensor circuit malfunction (generic chassis example)"),
 ("U0001", "High speed CAN communication bus (generic network example)"),
 ("U0100", "Lost communication with engine control module (generic network example)"),
]


HB7_ANATOMY = """## Code anatomy — reading the five characters

| Position | Meaning (generic framework) |
|---|---|
| 1st character (letter) | System family: P powertrain · C chassis · B body · U network/universal |
| 2nd character (digit) | 0 = generic (standardised) in the classic scheme; 1 = manufacturer-controlled in powertrain practice |
| 3rd character (digit) | Subsystem grouping (fuel/air metering, ignition, misfire, auxiliary emissions, speed/idle, computer/system ranges in generic tables) |
| Digits 4–5 | Specific fault index within the subsystem |

Worked reading: **P0301** = Powertrain · generic · misfire subsystem · cylinder 1. The anatomy tells you where to start proving evidence; the table description and manufacturer procedure tell you what to test. **U-codes** report communication integrity between modules — the diagnostic method is network evidence first (power, grounds, bus condition by the competent route), parts last.

## Tooling — what generic access can and cannot do

By capability class (statements are generic): entry-level generic readers typically display stored codes and simple live data; enhanced generic platforms add freeze-frame depth, graphing and monitor status; manufacturer systems add manufacturer-controlled codes, data lists, guided tests, security access and programming. This guide covers the generic classes only. Anything requiring security access, coding, or manufacturer-controlled data is outside generic practice and outside this guide — document, protect, refer (Chapter 8/10 boundaries apply to HV/ADAS systems whatever the tool in hand).
"""

HB7_PARAMS = """## Generic live-data parameters — pattern reading guide

Parameter names below are the standard generic set. Expected values and ranges are vehicle-specific manufacturer data and are deliberately not stated; judge pattern, plausibility and change-under-test.

| Parameter | Pattern to judge (generic) |
|---|---|
| Engine speed (rpm) | Stable at idle; responds plausibly to load changes |
| Coolant temperature | Rises coherently after start; disagrees with ambient only when the engine has run |
| Calculated load | Tracks throttle/load demand; implausible jumps signal airflow-evidence problems |
| Short-term fuel trim | Reacts quickly around lambda corrections; wild oscillation or saturation is evidence |
| Long-term fuel trim | Slow adaptation; large standing corrections mean base-mixture evidence is wrong somewhere |
| Oxygen sensor voltage(s) | Switching behaviour expected (Chapter 5 method); stuck or lazy patterns are evidence |
| Vehicle speed | Agrees with wheel-speed evidence from other modules (plausibility, Chapter 10) |
| Throttle position | Follows pedal plausibly; step or offset errors are evidence |
| Intake air temperature | Near ambient when cold-soaked; rises coherently when hot |
| Battery/system voltage | Charging-system behaviour evidence; sag or overvoltage patterns are evidence |
| Misfire counters (where generic) | Rising counts localise cylinder evidence before any part is condemned |
| EVAP purge duty (generic) | Commanded vs expected response judged by manufacturer procedure |

Rule carried from Chapters 3, 5 and 10: a parameter is evidence only with its conditions recorded (rpm, temperature, load, time). Numbers without conditions are anecdotes, not evidence.
"""


HB7_MONITORS = """## Generic monitor catalogue — what the vehicle tests itself

Monitors are the vehicle's scheduled self-tests, mostly emissions-related. Names and concepts below are generic; completion criteria, enable conditions and drive cycles are manufacturer data.

| Monitor (generic) | What it proves (concept) |
|---|---|
| Misfire monitor | Combustion stability across cylinders/conditions |
| Fuel-system monitor | Mixture control authority remains within learned limits |
| Comprehensive component monitor | Circuit/electrical integrity of monitored inputs and outputs |
| Catalyst monitor | Conversion behaviour inferred from downstream oxygen-sensor patterns |
| Heated oxygen sensor monitor | Sensor response speed/amplitude and heater function |
| EVAP monitor | Leak integrity and purge control of the evaporative system |
| EGR monitor | Exhaust-gas-recirculation flow response |
| Secondary air monitor | Air-injection system function (where fitted) |
| A/C refrigerant monitor | Refrigerant charge/pressure behaviour (where fitted) |
| Thermostat monitor | Coolant warm-up behaviour matches expected pattern |

**Freeze-frame recording protocol.** Before clearing anything, record: stored codes verbatim; freeze-frame values with units; the conditions (rpm, load, temperatures, speed) at capture; current live-data snapshot under the same conditions if reproducible. A code cleared without its freeze frame is evidence destroyed — the single most common generic-diagnostic error (see Pitfalls).

**After-clearing verification.** Clearing a code resets the vehicle's self-test state: monitors go incomplete until their conditions run. Verification therefore has two halves — (1) the fault state proven gone under original conditions by measurement, and (2) monitors returning to complete (or the manufacturer-specified drive cycle run) without the code resetting. Releasing a vehicle between those halves is releasing it unproven.
"""

HB7_SCEN = """## Three generic scenarios — method walkthroughs

**Scenario 1 — P0300 random misfire.** Codes stored with freeze frame showing conditions. Method: prove the misfire complaint under those conditions; read the misfire-counter pattern if the generic platform provides it; work mixture evidence (trims), ignition evidence and compression-evidence routes in a written test order (Chapters 4/5). The code names a symptom family, not a failed part: firing parts are condemned only by measurement.

**Scenario 2 — P0171 system too lean.** Freeze frame plus trim patterns are the evidence core: are trims correcting smoothly or saturated? Ingress-side evidence (unmetered air), delivery-side evidence (fuel pressure/volume by the competent route) and sensor-evidence checks are sequenced by test plan. Replacing sensors on the code alone is the professional error this guide exists to prevent.

**Scenario 3 — P0420 catalyst efficiency.** Verify complaint and conditions first; oxygen-sensor pattern evidence before/after the catalyst (generic live data) is judged by pattern and manufacturer procedure; fuel-trim and misfire evidence are cleared first, because upstream faults manufacture downstream codes. Catalyst verdicts are manufacturer-procedure verdicts.

## Pitfalls that manufacture wrong diagnoses

1. Clearing codes before recording freeze frame — evidence destroyed.
2. Treating stored codes as current faults (or vice versa).
3. Parts-swapping on code text without a single proving measurement.
4. Ignoring conditions: same code, different freeze frame, different fault.
5. Misreading manufacturer-controlled codes with generic software definitions.
6. Judging live data without recording conditions (rpm, temperature, load).
7. Averaging away contradictory evidences instead of escalating the contradiction (Chapter 10).
8. Declaring 'fixed' on code clearance without verification under original conditions.
9. Assuming OBD-II access implies authorisation over the systems it reports on.
10. Forgetting the diagram: codes point, circuits prove (Chapter 4).
"""

HB7_FOOT = """
*Generic descriptions are standardised shorthand for the fault the monitoring system reports. They identify where to start proving evidence (Chapter 4/10 method); they never authorise parts replacement, and the manufacturer procedure for the specific vehicle governs diagnosis and repair.*
"""

VOL5_CHECKLISTS_NOTE = "Apparatus follows Part III."

VOL1_PARTS[7] = "Chapter 7 (brake systems) is included for its maintenance dimension: brake inspection, fluid condition and hydraulic integrity checks are core service tasks. Its safety-critical service procedures remain supervised-workshop scope under manufacturer instructions."
VOL2_PARTS[5] = "Chapter 5 contributes engine-management diagnostic evidence: sensor and actuator faults, fuel-trim and mixture reasoning, and supervised bench diagnostic method — the powertrain half of computerized diagnosis."
VOL3_PARTS[10] = "Chapter 10 completes the electronic picture: sensor fusion, software-defined behaviour, over-the-air updates and the digital workflow surrounding every electrical system. Its ADAS boundary rules (recognition, documentation, referral) are part of the reference, not an appendix."
VOL4_PARTS[6] = "Chapter 6 is included strictly as driveline context: how torque reaches the wheels through clutches, gearboxes, reductions, torque converters and differentials — including the principle-level electric-drive material (single-speed reduction, motor torque delivery) that electrified vehicles share with conventional ones. Nothing in Part II authorises work on any electrified vehicle's high-voltage system; Chapter 8's boundaries govern."
VOL5_PARTS[14] = "Chapter 14 (assessment, evidence and CPD) closes the volume: how professional competence is evidenced, moderated and developed. Its assessment weightings and thresholds are illustrative training values — open institutional decisions (register A6–A8), not rules."
VOL4_ZONING = """## Workshop zoning, routing and handover language

**Zoning principles (site plan governs detail).** Electrified vehicles are received into a marked area agreed in the site plan; orange-cabled boundaries are never crossed by general staff; charging equipment is operated only by authorised, trained persons. Signage wording and pictograms follow the site plan and manufacturer labels — this volume invents no legends.

**Routing triage — three questions, asked in order.** (1) Is the vehicle electrified (badging/documentation)? If unsure, treat as electrified. (2) Does the concern touch, or could probing touch, any HV boundary? If yes or unsure: specialist route. (3) Is the requested work wholly outside HV boundaries and within your competence? Only then may general work proceed, with the HV boundary untouched and recorded.

**Handover sentences that keep everyone safe.** 'This vehicle is electrified; the concern is referred to [route] and the vehicle is secured and zoned.' / 'No high-voltage component has been touched; observations are on the referral note.' / 'The following non-HV items were completed separately: [list].' Sentences like these, recorded verbatim in substance, are what a specialist, an insurer or an investigator can rely on afterwards.
"""

VOLUMES = [
 dict(id="HB-01", base="BTS_Handbook_VolI",
      title="Reference Handbook Vol I — Modern Automotive Technology and Advanced Vehicle Maintenance",
      chapters=[1, 2, 6, 7], intro=VOL1_INTRO, parts=VOL1_PARTS,
      apparatus=[VOL1_CHECKLIST_SERVICE, VOL1_CHECKLIST_RECORDS, VOL1_QUICKREF],
      safety=STD_SAFETY, gate="Specialist review (R1) outstanding"),
 dict(id="HB-02", base="BTS_Handbook_VolII",
      title="Reference Handbook Vol II — Computerized Diagnostics and Troubleshooting",
      chapters=[4, 10, 3, 5], intro=VOL2_INTRO, parts=VOL2_PARTS,
      apparatus=[VOL2_WORKFLOW, "SYMPTOM_INDEX"],
      safety=STD_SAFETY, gate="Specialist review (R1) outstanding"),
 dict(id="HB-03", base="BTS_Handbook_VolIII",
      title="Reference Handbook Vol III — Electrical, Electronic and Engine Management",
      chapters=[3, 4, 5, 10], intro=VOL3_INTRO, parts=VOL3_PARTS,
      apparatus=[VOL3_QUICKREF],
      safety=STD_SAFETY + " Fuel-system content in this volume is supervised training-bench scope (Chapter 5).",
      gate="Specialist review (R1) outstanding"),
 dict(id="HB-04", base="BTS_Handbook_VolIV",
      title="Reference Handbook Vol IV — Hybrid and Electric Vehicle Technology (Recognition, Boundaries and Referral)",
      chapters=[1, 6, 8], intro=VOL4_INTRO, parts=VOL4_PARTS,
      apparatus=[VOL4_ATLAS, VOL4_SAFESTATE, VOL4_REFERRAL, VOL4_ZONING, VOL4_EMERG, VOL4_VALUES],
      safety=("**BOUNDARY NOTICE — VOL IV SCOPE LIMIT.** This volume is compiled from Chapter 8's concepts-and-boundaries "
              "content only. It teaches recognition, protection awareness and referral. It contains no high-voltage "
              "service procedures, isolation sequences, measurements or values, and authorises no high-voltage work. "
              "EV specialist review is a publishing gate for this volume (BTS-PM-002); until it and safety review (R2) "
              "pass, this handbook is DRAFT_FOR_REVIEW and no dependent media may be produced from it."),
      gate="EV specialist review (R1) + safety review (R2) outstanding — strict boundary scope"),
 dict(id="HB-05", base="BTS_Handbook_VolV",
      title="Reference Handbook Vol V — Workshop Management, Entrepreneurship and Professional Excellence",
      chapters=[12, 13, 11, 14], intro=VOL5_INTRO, parts=VOL5_PARTS,
      apparatus=[VOL5_SERVICE, VOL5_RECORDS, VOL5_EXCELLENCE],
      safety=STD_SAFETY + " All money teaching is in generic currency units (cu); no prices, fees, tax or legal duties are asserted.",
      gate="Specialist review (R1) outstanding"),
]

ROMAN = ["I", "II", "III", "IV", "V"]

def disp_title(ch):
    return re.sub(r"^Chapter \d+ — ", "", ch["subtitle"])

def consolidated_glossary(chapters):
    seen, rows = set(), []
    for ch in chapters:
        for term, definition in ch["terms"]:
            key = term.strip().lower()
            if key not in seen:
                seen.add(key)
                rows.append([term, definition, f"Chapter {ch['n']}"])
    return rows

def symptom_index_block(CH):
    out = ["## Symptom index — fault tables harvested from Chapters 4, 5, 7 and 10"]
    out.append("Selected fault/symptom tables re-presented for bench reference. Diagnosis still follows the chapter methods: prove the complaint, test in order, conclude from evidence.")
    for cn in (4, 5, 7, 10):
        tabs = fault_tables(CH[cn]["md"], cn)[:3]
        if tabs:
            out.append(f"### From Chapter {cn} — {disp_title(CH[cn])}")
            for _, t in tabs:
                out.append(t)
    return "\n\n".join(out)

def render_volume(spec, CH):
    L = [yaml_block(spec["title"], f"{spec['id']} · Reference Handbook (Phase 06) — core text of Chapters "
                                 f"{', '.join(str(c) for c in spec['chapters'])} with handbook apparatus",
                                 f"REFERENCE HANDBOOK · {spec['id']}",
                                 "HANDBOOK DRAFT v0.1 — 28 December 2026 · DRAFT_FOR_REVIEW",
                                 f"BTS Handbook {spec['id']}"),
         spec["intro"], spec["safety"]]
    toc = "\n".join(f"- Part {ROMAN[i]} — Chapter {c}: {disp_title(CH[c])}" for i, c in enumerate(spec["chapters"]))
    L.append("## Contents — parts in this volume\n\n" + toc +
             "\n- Handbook apparatus (checklists / quick reference / symptom index)\n- Consolidated glossary\n- References\n- Document control")
    for i, cn in enumerate(spec["chapters"]):
        ch = CH[cn]
        L.append(f"# Part {ROMAN[i]} — Chapter {cn}: {disp_title(ch)}\n\n{spec['parts'][cn]}")
        L.append(f"## Core reference text — Chapter {cn} (source: BTS-TB-{cn:02d})\n\n{ch['core']}")
    for ap in spec["apparatus"]:
        L.append(symptom_index_block(CH) if ap == "SYMPTOM_INDEX" else ap)
    grows = consolidated_glossary([CH[c] for c in spec["chapters"]])
    L.append("# Consolidated glossary — terms used in this volume\n\n" +
             md_table(["Term", "Working meaning (chapter terminology section)", "Source"], grows))
    refblocks = []
    for cn in spec["chapters"]:
        if CH[cn]["refs"]:
            refblocks.append(f"### References as printed in Chapter {cn}\n\n{CH[cn]['refs']}")
    L.append("# References — unified\n\n" + ("\n\n".join(refblocks) if refblocks else "Chapter reference sections as printed in the source chapters."))
    L.append("# Document control\n\n" + md_table(["Field", "Entry"], [
        ["Document ID", f"{spec['id']} (basename {spec['base']})"],
        ["Version / status", "v0.1 — DRAFT_FOR_REVIEW"],
        ["Date", "28 December 2026"],
        ["Source chapters", ", ".join(f"BTS-TB-{c:02d}" for c in spec["chapters"]) + " (core text; assessment sections excluded)"],
        ["Review gate", spec["gate"]]]))
    return "\n\n".join(L) + "\n"

def render_pocket(CH):
    L = [yaml_block("Troubleshooting Pocket Guide",
                    "BTS-HB-06 · Mobile-friendly one-concept quick reference — first moves, fault tables, terminology and boundary reminders",
                    "POCKET GUIDE · BTS-HB-06", "POCKET GUIDE DRAFT v0.1 — 28 December 2026 · DRAFT_FOR_REVIEW",
                    "BTS Pocket Troubleshooting Guide"),
         """# Troubleshooting Pocket Guide — how to use it in 30 seconds

Find your entry three ways: by **symptom** (Part A first moves), by **system table** (Part B fault tables), by **word** (Part C A–Z terminology). Each entry is one concept: the first moves to prove evidence, never a complete repair procedure. Values, limits and torques always come from the manufacturer publication for the specific vehicle — this guide states none. Boundary entries (HV, restraint, ADAS, fuel emergencies) override every other instinct: distance, document, refer.""",
         STD_SAFETY,
         "# Part A — Symptom first moves"]
    for title, moves in HB6_FIRSTMOVES:
        L.append(f"## {title}\n\n" + "\n".join(f"{i+1}. {m}" for i, m in enumerate(moves)))
    b = ["# Part B — Selected fault tables (from Chapters 2–10)"]
    for cn in range(2, 11):
        tabs = fault_tables(CH[cn]["md"], cn)[:3]
        if tabs:
            b.append(f"## Chapter {cn} — {disp_title(CH[cn])}")
            for _, t in tabs:
                b.append(t)
    L.append("\n\n".join(b))
    terms = {}
    for cn in range(1, 15):
        for term, definition in CH[cn]["terms"]:
            terms.setdefault(term.strip().lower(), (term, definition, cn))
    rows = []
    for key in sorted(terms):
        term, definition, cn = terms[key]
        first = definition.split(". ")[0].strip()
        if first and not first.endswith("."):
            first += "."
        rows.append([term, first, f"Ch. {cn}"])
    L.append("# Part C — Terminology A–Z (one-line first meanings)\n\n" +
             md_table(["Term", "First meaning (full definition in the chapter)", "Source"], rows))
    L.append("# Part D — Quantities and conversions (pocket card)\n\n" + VOL3_QUICKREF.split("\n", 2)[-1] + "\n\n" + VOL1_QUICKREF.split("\n", 2)[-1])
    L.append("# Part E — Boundary cards (carry these rules verbatim)\n\n**HV (hybrid/electric):** Recognise from badging/cabling at distance. No contact with orange cabling or HV components. Zone, secure per site plan, document, refer. Silence proves nothing.\n\n**Restraint (airbag/SRS):** Never handled in this programme. Recognise, keep distance from deployment zones as briefed, refer (§9.12). Battery work near SRS follows workshop procedure and manufacturer instruction only.\n\n**ADAS/calibration:** No calibration is performed or taught as a procedure here. Document conditions, note completed≠correct, refer before release (§§10.5/10.16).\n\n**Fuel:** Bench/rig scope only in this programme. Smell or spill: stop, ventilate per site plan, escalate. No improvisation.\n\n**Measurement discipline (all systems):** value + unit + instrument + test point, every time. A number without these four is not yet evidence.")
    L.append("# Document control\n\n" + md_table(["Field", "Entry"], [
        ["Document ID", "BTS-HB-06 (basename BTS_Pocket_Troubleshooting_Guide)"],
        ["Version / status", "v0.1 — DRAFT_FOR_REVIEW (condensed quick-reference; full methods in the textbook chapters)"],
        ["Date", "28 December 2026"],
        ["Gate", "Specialist review (R1) outstanding"]]))
    return "\n\n".join(L) + "\n"

def render_obd2(CH):
    grows = consolidated_glossary([CH[4], CH[10], CH[3]])
    code_rows = [[c, d] for c, d in HB7_CODES]
    L = [yaml_block("OBD-II Reference Guide",
                    "BTS-HB-07 · Searchable generic code and data guidance — standardised meanings only, no manufacturer data",
                    "OBD-II GUIDE · BTS-HB-07", "OBD-II GUIDE DRAFT v0.1 — 28 December 2026 · DRAFT_FOR_REVIEW",
                    "BTS OBD-II Reference Guide"),
         HB7_INTRO, HB7_BODY, HB7_ANATOMY, HB7_PARAMS, HB7_MONITORS, HB7_SCEN, HB7_CODES_INTRO + md_table(["Code", "Generic description (standardised)"], code_rows) + HB7_FOOT,
         "# Glossary — diagnostic terms used in this guide\n\n" +
         md_table(["Term", "Working meaning (chapter terminology section)", "Source"], grows),
         "# References — as printed in the source chapters\n\n" +
         "\n\n".join(f"### Chapter {c}\n\n{CH[c]['refs']}" for c in (4, 10, 3) if CH[c]["refs"]),
         "# Document control\n\n" + md_table(["Field", "Entry"], [
             ["Document ID", "BTS-HB-07 (basename BTS_OBDII_Reference_Guide)"],
             ["Version / status", "v0.1 — DRAFT_FOR_REVIEW"],
             ["Date", "28 December 2026"],
             ["Data policy", "Generic (standardised) OBD-II meanings only; no manufacturer-specific codes, limits or data reproduced"],
             ["Gate", "Specialist review (R1) outstanding"]])]
    return "\n\n".join(L) + "\n"

def main():
    CH = {n: load_chapter(n) for n in range(1, 15)}
    print("diagnostics:")
    for spec in VOLUMES:
        core_words = sum(len(CH[c]["core"].split()) for c in spec["chapters"])
        print(f" {spec['id']} chapters={spec['chapters']} core_words≈{core_words}")
    ft = sum(len(fault_tables(CH[c]["md"], c)) for c in range(2, 11))
    print(f" fault tables harvested (HB-06 pool, all chapters 2-10): {ft}")
    os.makedirs(OUT_DIR, exist_ok=True)
    for spec in VOLUMES:
        text = render_volume(spec, CH)
        path = os.path.join(OUT_DIR, spec["base"] + ".md")
        open(path, "w", encoding="utf-8").write(text)
        print(" wrote", path, len(text.split()), "raw words")
    for base, text in (("BTS_Pocket_Troubleshooting_Guide", render_pocket(CH)),
                       ("BTS_OBDII_Reference_Guide", render_obd2(CH))):
        path = os.path.join(OUT_DIR, base + ".md")
        open(path, "w", encoding="utf-8").write(text)
        print(" wrote", path, len(text.split()), "raw words")

if __name__ == "__main__":
    main()
