---
title: Reference Handbook Vol II — Computerized Diagnostics and Troubleshooting
subtitle: HB-02 · Reference Handbook (Phase 06) — core text of Chapters 4, 10, 3, 5 with handbook apparatus
eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
doc_label: REFERENCE HANDBOOK · HB-02
organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
mode: 100% Online
duration: Two Weeks (14 Days)
website: www.tbuglobalextensionusa.com
president: Prof. Adeleke Daniel Durojaiye (PhD)
status_line: HANDBOOK DRAFT v0.1 — 28 December 2026 · DRAFT_FOR_REVIEW
short_title: BTS Handbook HB-02
---


# About this volume

Volume II is the diagnostician's reference: wiring-diagram literacy and fault-finding method (Chapter 4), the digital diagnostic environment — software, data logging, telematics and AI assistance with hard limits (Chapter 10) — and the electrical measurement foundations those methods stand on (Chapter 3). It closes with a symptom index harvested from the fault tables of Chapters 4, 5, 7 and 10, and a step-by-step diagnostic workflow distilled from the chapters.

## How to use this volume

Diagnose in the order the chapters teach: prove the complaint, identify the circuit/system, test in a stated order, conclude from the measurement that proves it, fix, then verify. The workflow summary after Part III is a memory aid for that order — it does not replace the chapter methods, and for ADAS/driver-assistance concerns this volume's boundary rules apply: document, protect, refer (§10.5/§10.16).


**Safety and status notice.** This handbook is a reference compilation from the Comprehensive Textbook (draft v0.1, DRAFT_FOR_REVIEW). It teaches methods and principles for supervised training environments; manufacturer instructions and applicable workplace rules remain the controlling authority for every limit, torque, dimension and procedure value. Specialist review (R1) and safety review (R2) of the source chapters remain outstanding (BTS-PM-005), and dependent media must not be produced from held contents until those reviews pass: Chapter 8 (high-voltage boundaries), §9.12 (restraint-adjacent), Chapter 10 (ADAS calibration boundaries) and Chapter 11 (safety principles).

## Contents — parts in this volume

- Part I — Chapter 4: Computerized Vehicle Diagnostics and OBD-II Technology
- Part II — Chapter 10: AI and Digital Tools in Automotive Repairs
- Part III — Chapter 3: Automotive Electrical and Electronic Systems
- Part IV — Chapter 5: Fuel Injection Systems and Engine Performance
- Handbook apparatus (checklists / quick reference / symptom index)
- Consolidated glossary
- References
- Document control

# Part I — Chapter 4: Computerized Vehicle Diagnostics and OBD-II Technology

Chapter 4 teaches diagram symbols and conventions, circuit tracing, and the whole-vehicle diagnostic method on training rigs. Keep its symbol key and component-location discipline open beside every diagram task.

## Core reference text — Chapter 4 (source: BTS-TB-04)

### 4.1 Chapter overview

The modern vehicle continually examines itself. Sensors report what is happening thousands of times per second; control units compare reality against expectation; and when reality escapes its allowed band for long enough, the system stores a diagnostic trouble code (DTC), captures a snapshot of the conditions, lights a warning where required, and waits for a technician who knows how to interrogate the evidence. That interrogation — scanner in hand, reasoning disciplined, parts innocent until proven guilty — is the subject of this chapter.

Chapter 4 teaches onboard diagnostics (OBD) and its standardized form, OBD-II: what the system monitors, how codes, freeze-frame data, live data and readiness monitors work, how communication between vehicle and scan tool is organized, and — above all — the diagnostic workflow that turns codes into verified repairs. The chapter's central doctrine is stated on its figure and repeated wherever it matters: a trouble code names a *symptom the monitoring system detected*, never the failed part. Technicians who internalize that sentence stop wasting customers' money within a week.

### 4.2 Learning objectives

After studying this chapter you should be able to:

1. Explain why onboard diagnostics exist and what OBD-II standardizes.
2. Describe the sensor–control unit–actuator–monitor architecture.
3. Retrieve and record codes, freeze-frame data and readiness status correctly.
4. Interpret generic powertrain codes (P0xxx) and recognize manufacturer-specific extensions.
5. Interpret live data: engine speed, load, temperatures, MAP/MAF and fuel trims.
6. Explain pending, confirmed and cleared code states and monitor completion.
7. Apply the eight-step diagnostic workflow from complaint to verification.
8. Distinguish code-reader, enhanced scan-tool and manufacturer diagnostic capabilities.
9. Avoid the common diagnostic errors that erase evidence and condemn healthy parts.
10. Apply safe scan-tool, road-test and battery-support practices.

### 4.3 Key technical terminology

| Term | Meaning | Workshop example |
|---|---|---|
| OBD / OBD-II | Onboard diagnostics; the standardized second generation | Mandatory generic emissions-related diagnostics on applicable vehicles |
| DTC | Diagnostic trouble code stored by a control unit | P0171 in Figure 4.2's simulated screen |
| Freeze frame | Operating snapshot stored when a fault is detected | RPM/load/temperature/speed at detection |
| Live data (PID) | Real-time values reported by control units | Engine RPM, coolant temperature, fuel trims |
| Readiness monitor | A completed self-test result for a monitored system | Catalyst monitor complete / not yet run |
| MIL | Malfunction indicator lamp ("check engine") | Lit for confirmed emissions-relevant faults (generic rule) |
| Pending code | Fault detected once; confirmation criteria incomplete | Becomes stored/confirmed if detected again under defined conditions |
| Fuel trim | ECU's percentage correction to calculated fuel delivery | STFT/LTFT; positive = adding fuel (Section 4.6) |
| Generic code | Standardized definition across manufacturers | P0300 random/multiple misfire (Section 4.7) |
| Manufacturer-specific code | Maker-defined extension beyond generic set | P1xxx families and OEM enhanced data |
| Enhanced scan tool | Tool accessing manufacturer systems beyond generic OBD-II | Bi-directional controls and OEM procedures where supported |
| Drive cycle | Operating pattern allowing monitors to run | Manufacturer-specified; varies by system |
| Mode (service) | Standardized diagnostic request type (e.g. Mode 01 live data, Mode 03 stored codes in SAE J1979 terminology) | Tool selection depends on mode support |
| CAN | Controller Area Network vehicle communication bus | Chapter 9 develops network principles |
| Freeze-frame honesty | Recorded evidence destroyed by premature clearing | Workflow Step 4 protects it (Figure 4.1) |

> **Warning — scanning safely.** The driver never holds, reads or operates a handheld scan tool while the vehicle is moving. Road-test data capture requires a passenger operating the tool from a secured position, or static/graphing methods specified for the task. Disconnecting the battery to “reset the computer” destroys stored evidence, resets readiness monitors and can create new complaints; battery support during prolonged diagnostics uses an approved support supply per manufacturer instruction, never improvised jump connections. No diagnostic procedure in this chapter authorises probing airbag/SRS components.

### 4.4 Foundational concepts: how onboard diagnostics works

OBD grew from emissions regulation: authorities required vehicles to monitor their own emissions-relevant systems, detect deterioration, warn the driver, and store standardized evidence accessible to any technician's tool. OBD-II standardized the diagnostic connector, communication methods, code definitions (generic set), live-data parameters and monitor behaviours for applicable light-duty vehicles in regulated markets; later regulations and manufacturer systems extend and evolve the framework, and coverage/interpretation details vary by market and vehicle — always confirm applicability for the exact vehicle. The architectural loop is universal:

1. **Sensors** measure physical reality (speed, temperature, pressure, composition, position — Chapter 9).
2. **Control units** interpret signals against models and thresholds, command **actuators** (injectors, coils, throttle, solenoids), and run **monitors**: software tests that compare related signals (for example, commanded versus achieved behaviour) continuously or under defined enabling conditions.
3. When a monitor's fault criteria are met and debounced (confirmed over defined conditions to reject transients), the unit stores a DTC, captures **freeze-frame** data, may record a **pending** code on first detection, illuminates the MIL for confirmed emissions-relevant faults under jurisdiction rules, and preserves readiness state for emissions trip reporting.

Three consequences shape all professional practice. First, codes are *monitor verdicts about system behaviour*, so diagnosis means finding which physical cause violated the monitor's expectations. Second, data is *time-sensitive evidence*: freeze-frame values describe the moment of detection, which may differ entirely from the moment the vehicle reaches the workshop. Third, the system often knows *that* something is wrong long before it knows *where* — the technician's tests (Chapter 3 methods included) supply the where.

**Monitors, enabling conditions and debounce** explain why faults appear intermittent to newcomers. A monitor does not judge continuously; it runs when enabling conditions are met — engine warm, steady cruise, fuel level within a defined band, barometric pressure suitable — because comparing signals outside their valid window would produce false verdicts. Manufacturers therefore define trip patterns (drive cycles) that bring each monitor through its window, and readiness reports completion per monitor. Within its window, a monitor typically requires the abnormal behaviour to persist (debounce counters, repeated failures) before storing a confirmed code, protecting drivers from warning lamps for single transient events while still catching genuine deterioration. The diagnostic consequences are practical: a fault that sets only at motorway load (Case 4.2) may be unrepeatable at idle by design of physics and monitoring alike; readiness incomplete after a short workshop run may be normal physics, not a fault; and the verification drive must satisfy enabling conditions, not merely “drive it around the block”. When a customer reports “the light comes on sometimes”, the freeze frame's conditions are the map to the monitor's window — reproduce the window, and the fault becomes testable.

![Figure 4.1 — The eight-step diagnostic workflow taught in this chapter. Steps 4–5 protect and interpret evidence; step 8 verifies the repair under the original conditions.](figures/CH04_diagnostic_workflow.png)

### 4.5 Diagnostic systems and tools

A **code reader** retrieves generic stored codes (and often freeze frame) — useful for triage, insufficient for diagnosis. An **enhanced scan tool** adds manufacturer-specific codes and data, graphing, component tests and guided procedures within its coverage. **Manufacturer diagnostic systems** provide the deepest access: enhanced data lists, bi-directional actuator control, coding and, by qualified procedures only, programming — capability governed by the exact vehicle's service information (Chapter 10 addresses digital-tool discipline and cybersecurity awareness). Tool *selection* is therefore a diagnostic decision: match the job (confirm a generic code? capture ignition waveform data? run an OEM guided test?) to the tool whose coverage and accuracy the vehicle requires, and record tool type and software level on the job card because data interpretations differ between tools.

Communication evolved from early serial protocols to CAN-based access on modern vehicles, standardized through SAE J1979 modes (for example Mode 01 live data, Mode 03 stored codes, Mode 04 clear/reset, Mode 06 monitor results, Mode 09 vehicle information in the classic numbering) and ISO 15031-series emissions-diagnostic communication standards. The practical capability ladder is worth tabulating, because choosing the lowest tool that might work is a false economy that Case 4.2's pending-code evidence would not survive:

| Capability | Code reader | Enhanced scan tool | Manufacturer system |
|---|---|---|---|
| Generic stored codes + freeze frame | Yes (core function) | Yes | Yes |
| Pending codes, readiness, live-data graphing | Usually limited viewing | Yes, with recording/graphing | Yes, deepest data lists |
| Manufacturer-specific codes/data | No | Within stated coverage | Yes |
| Bi-directional actuator tests | No | Where supported/coverage allows | Yes, guided procedures |
| Coding / programming | No | Generally no | Qualified procedures only (Chapter 10) |

Record which rung produced your evidence on the job card; a “no codes” result from a generic reader on a vehicle requiring enhanced access is a statement about the tool, not the vehicle. The technician need not memorise protocol history; the durable skills are connector discipline (data-link connector location and pin conventions per applicable standard/manufacturer data), correct vehicle identification to the tool, session recording before clearing, and scepticism toward any value whose unit, scaling or timestamp is unclear.

![Figure 4.2 — Example scan-tool session with SIMULATED data for training. P0171, freeze frame, live data, fuel trims and readiness are interpreted in Sections 4.6–4.7. Values are illustrative, never specifications.](figures/CH04_scanner_screen.png)

### 4.6 Live data, fuel trims and plausibility

Live data turns the control unit's senses into technician-readable evidence. Core parameters include engine speed, calculated load, coolant and intake-air temperatures, manifold absolute pressure (MAP) and/or mass airflow (MAF), throttle position, vehicle speed, oxygen-sensor voltages/behaviour, and **fuel trims** — the control unit's running corrections to its calculated fuel delivery. **Short-term fuel trim (STFT)** responds in near-real time (oxygen-feedback corrections); **long-term fuel trim (LTFT)** learns persistent corrections into memory. Positive trims generally mean the ECU is *adding* fuel beyond its base calculation because sensors report a lean condition; negative trims mean it is *removing* fuel against a rich report. Worked Example 4.1 quantifies this. Interpretation is comparative and conditional: trims large at idle but normalising at cruise implicate idle-domain causes (vacuum leaks); trims growing with load implicate delivery-domain causes (fuel pressure, filter restriction signs); a single-bank deviation implicates bank-specific hardware. The trim *pattern across operating conditions* is the evidence — a single screenshot condemns nothing.

**Plausibility** extends the same logic to related signals: MAP and MAF jointly describe airflow and must agree within modelled expectations; coolant temperature must rise plausibly from cold start and agree with thermostat/fan behaviour; commanded throttle and measured airflow response must track together. Disagreement between related signals generates hypotheses (sensor drift, wiring/connector faults from Chapter 3, air leaks downstream of a meter, restrictions) that targeted tests then discriminate. Graphing live data over time — especially capturing the exact conditions the customer describes — routinely reveals what static snapshots hide: dropouts, slow responses, and condition-locked deviations.

**A plausibility worked pattern (simulated exercise data).** Suppose live data at a steady, warm, no-load 2,500 rpm shows the airflow meter reporting steadily while manifold pressure sits implausibly low for the throttle opening shown, and fuel trims are driven strongly positive — the control unit believes far less air is entering than the meter reports, and compensates for a lean report downstream. Ranked hypotheses: unmetered air entering after the meter (the engine breathes air the meter never counted — pressure falls, oxygen feedback calls for fuel), a drifting meter over-reporting, or a MAP circuit fault. Discriminating tests follow the ranking: intake-integrity examination first (cheapest, pattern-matching), then electrical integrity of both sensor circuits by Chapter 3 methods, then meter accuracy by known-good comparison or specified flow testing. Note what did *not* happen: no part was replaced because a parameter “looked wrong”. Plausibility generated a ranked question; tests answered it. That sequence, repeated across every electronic complaint in this programme, is the professional method Chapters 5 and 9 assume.

### 4.7 Trouble codes, freeze frame and readiness monitors

Generic powertrain codes begin **P0** followed by three digits identifying the monitored fault family under SAE J2012 definitions; **B** (body), **C** (chassis) and **U** (network) prefixes cover other domains, and manufacturer-specific extensions (commonly P1xxx ranges and OEM-defined subsets) escape generic definitions — decode exact codes against service information for the vehicle. Illustrative generic examples used throughout this chapter (meanings generic, always confirm to exact-vehicle data): **P0171** System Too Lean (Bank 1), **P0172** System Too Rich (Bank 1), **P0300** Random/Multiple Cylinder Misfire Detected, **P0302** Cylinder 2 Misfire Detected, **P0420** Catalyst System Efficiency Below Threshold (Bank 1), **P0401** Exhaust Gas Recirculation Flow Insufficient Detected. None of these names a failed part: P0171's lean verdict can be produced by unmetered air, low fuel delivery, exhaust leaks ahead of sensors, sensor faults and more — Sections 4.8 and Case 4.1 show the discrimination process.

The monitor families repay individual attention. The **misfire monitor** counts combustion irregularities per cylinder and overall (Worked Example 4.3), with thresholds protecting catalysts from overheating damage by unburned fuel — its severity logic is why flashing warnings demand immediate load reduction in manufacturer guidance. The **fuel-system monitor** judges whether oxygen-feedback control retains authority, which is precisely the trim behaviour of Section 4.6 watched over trips. The **catalyst monitor** compares upstream and downstream oxygen-sensor behaviour to infer oxygen-storage performance (P0420's domain) — sensibly last in diagnostic order, because upstream faults (misfire, rich running, oil or coolant contamination, exhaust leaks) corrupt its inputs and must be cleared first. The **evaporative (EVAP) monitor** pressure/vacuum-tests the fuel-vapour containment system under defined conditions (temperature, fuel level and soak windows), detecting leaks that release hydrocarbon vapour without any drivability symptom at all — the purest example of a monitor finding what senses cannot. **Oxygen-sensor and heater monitors** verify switching behaviour and heater circuit integrity so feedback control can be trusted. Each family has distinct enabling conditions, which is why one workshop idle rarely completes them all and why Step 8's drive cycle is a specified procedure, not a favour lap.

**Freeze-frame data** preserves engine speed, load, temperatures, speed and often fuel-trim or related values at detection — the conditions under which reality escaped expectation. Read as a witness statement: a misfire frozen at 2,400 rpm, 55% load, hot coolant tells a different story from one frozen at idle during cold start (Worked Example 4.2). **Pending codes** record first detection before confirmation criteria (repeat detection, second trip rules per system/market) complete; a pending code is an early warning to investigate, not a verdict. **Readiness monitors** report whether each monitored system (misfire, fuel system, catalyst, evaporative system, oxygen sensors and heaters, EGR, secondary air and others by application) has completed its self-tests: “complete/ready” means tested (pass or fail recorded), “not ready” means the enabling conditions have not yet occurred — a normal state after battery disconnect or code clearing, and a state the verification road test (Step 8) must remedy by completing the manufacturer's drive-cycle requirements where applicable. Clearing codes (Mode 04 function) erases stored evidence and resets monitors; it is a *post-repair* action, performed only after recording everything and completing authorised repair, followed by verification.

### 4.8 The diagnostic workflow in depth

Figure 4.1's eight steps expand as follows. **(1) Record** the complaint in customer words plus structured conditions (Chapter 1). **(2) Identify** the vehicle exactly; tool sessions on a misidentified vehicle produce confident nonsense. **(3) Inspect** visually and fluidly before electronics: leaks, damage, disconnected hoses, previous-work evidence solve a surprising share of “electronic” faults without any tool. **(4) Retrieve and record** all codes (stored, pending), freeze frame, readiness and relevant live data — screenshots or printed records filed to the job card — *before* clearing anything. **(5) Form ranked hypotheses** linking complaint, codes, freeze conditions and live-data patterns, naming the test that would discriminate each pair of rivals. **(6) Test discriminatively** (Chapter 3 electrical methods, fuel/air/mechanical tests of Chapters 2 and 5) one hypothesis at a time under controlled conditions. **(7) Repair or refer** with customer authorisation, specified parts and torque/procedure discipline. **(8) Verify** by reproducing the original conditions (the easiest drive-cycle route the manufacturer defines), confirming code absence, monitor completion where required, and complaint resolution with the customer. A repair verified only at idle after a code that set at motorway load is not verified.

**Common diagnostic errors** (each appears in the case studies): clearing codes before recording freeze frame; replacing the part named in a code description (the classic P0420 catalyst-and-nothing-else comeback); testing with a weak battery whose voltage sag spawns phantom codes; trusting one tool's scaled value without units/conditions; road-testing alone with a handheld tool; declaring readiness “not ready” a fault; and skipping step 8, returning the vehicle unproven.

**Hypothesis-testing discipline.** Step 5 succeeds when hypotheses are written as *testable rival claims*: “unmetered air after the meter” predicts idle-worst trims and smoke-test evidence at the leak site; “low fuel delivery” predicts load-worsening trims and measurable pressure/volume shortfall. Each test in Step 6 should be chosen because rival hypotheses predict *different* outcomes from it — a test whose result is expected identical under every hypothesis consumes workshop time without purchasing information. Change one variable at a time, record conditions with every reading (temperature, rpm, load — Chapter 1's measurement creed applied to electronic data), and treat a disconfirmed favourite hypothesis as progress, not embarrassment: the ranking was a tool for learning, and the evidence has now taught something durable. Finally, quantify where the system offers numbers — trim percentages, counter rates, pressure values — because quantified evidence survives handover to the next technician and persuades customers more honestly than adjectives.

### 4.9 Worked examples

> **Worked Example 4.1 — Fuel-trim arithmetic.**
> Figure 4.2 (simulated) shows STFT +14% and LTFT +9% at the captured condition. On the common additive display convention, total correction ≈ +23%: the ECU is delivering about 23% more fuel than its base calculation prescribes for the measured airflow, because oxygen feedback reports lean. Illustrative pulse maths: if the base injector pulse at that condition were 4.0 ms, the corrected pulse is about 4.0 × 1.23 ≈ **4.9 ms**. Interpretation boundary: display conventions and authority limits vary by manufacturer — confirm how the exact system reports trims. The diagnostic use is directional and comparative: sustained strongly positive trims mean “find out why the engine needs extra fuel”, never “fit the sensor the code mentions”.

> **Worked Example 4.2 — Reading a freeze frame (simulated exercise data).**
> Exercise freeze frame for a misfire code: engine speed 2,400 rpm, calculated load 55%, coolant 91 °C, vehicle speed 78 km/h, no misfire counters at idle in the exercise verification. Reasoning: the fault manifested under moderate load at road speed when fully warm — excluding cold-start-only and idle-only families, and directing tests toward load-dependent ignition/fuel delivery under supervision in a workshop/rolling-road context where the manufacturer procedure permits, rather than idle component-swapping. The freeze frame did not name a cylinder or a part; it named the *conditions*, which is its designed purpose.

> **Worked Example 4.3 — Misfire rate from counters (simulated exercise data).**
> Exercise monitor data for one cylinder over a defined interval: 60 misfire events counted against 2,400 combustion events for that cylinder. Rate = 60 ÷ 2,400 × 100 = **2.5%** of cycles misfiring in the exercise window. Interpretation discipline: counter definitions, sampling windows and action thresholds are manufacturer/system data — the arithmetic structure (events ÷ opportunities) is universal, the limits are not. A non-zero, load-correlated rate with a stored cylinder code (Step 4 records) elevates that cylinder's ignition/fuel/compression hypotheses in Step 5 ranking; a zero rate on a verified reproduction demotes them equally honestly.

### 4.10 Tools, procedures and safety

| Tool / capability | Role in this chapter | Key precaution |
|---|---|---|
| Generic code reader | Rapid stored-code/freeze-frame triage | Record everything; insufficient alone for repair decisions |
| Enhanced scan tool | OEM codes/data, graphing, guided tests within coverage | Correct vehicle ID; record tool/software; units and conditions noted |
| Manufacturer diagnostic system | Deepest data and procedures | Qualified use only; programming/security procedures per manufacturer (Chapter 10) |
| Battery support supply (approved) | Stable voltage during long sessions | Manufacturer-approved method; never improvised jump leads as support |
| Multimeter + Chapter 3 methods | Power/ground integrity behind every electronic complaint | Section 3.9 rules in full |
| Road-test protocol | Verification under original conditions | Passenger operates tool; secured equipment; legal route/speeds |

**Graphing and recording practice.** Static values invite static conclusions; graphs expose behaviour. When live data matters, select the smallest parameter set that discriminates the leading hypotheses (for a lean-pattern complaint: airflow or manifold pressure, fuel trims, oxygen-sensor behaviour, engine speed/load as condition axes), graph them together against time, and capture the customer's exact reproduction conditions — the acceleration, the hill, the hot restart — with the passenger-operating protocol of Section 4.10. Save the session file or screenshots to the job record with vehicle identification, tool and date: tomorrow's technician (perhaps you, after a weekend's forgetting) inherits evidence instead of folklore. Two cautions govern graphing. Sampling and scaling differ between tools, so a flat line may mean slow update rates rather than stable behaviour; and correlation in a graph is a hypothesis generator, not a verdict — the discriminating physical test still follows. Used this way, recorded data turns intermittent faults from anecdotes into reproducible experiments, which is the closest electronics comes to the certainty of a torque wrench reading.

### 4.11 Fault-pattern guide (generic orientation)

| Code family (generic examples) | Monitor verdict means | Hypothesis families to discriminate |
|---|---|---|
| P0300 / P030x misfires | Combustion missing in one/all cylinders under conditions | Ignition delivery, injector delivery, compression, wiring/connector (Chapter 3), fuel quality/pressure (Chapter 5) |
| P0171 / P0172 lean/rich Bank 1 | Fuel correction authority exceeded lean/rich | Unmetered air vs delivery shortfall (lean); leaking injector/pressure vs purge faults (rich); sensor plausibility |
| P0401 EGR flow insufficient | Commanded EGR not producing modelled effect | Passage restriction, valve execution, position feedback — test, do not guess |
| P0420 catalyst efficiency | Catalyst oxygen-storage performance degraded | Confirm upstream faults first (misfire/oil/coolant contamination, exhaust leaks, sensor behaviour) before catalyst verdict |

These rows orient hypothesis ranking; exact definitions, enabling conditions and test procedures are manufacturer data for the identified vehicle.

### 4.12 Case Study 4.1 — Lean at idle, innocent at cruise (simulated)

**Vehicle background.** Fictionalised 1.6-litre petrol hatchback (“Vehicle G”), 8 years old (simulated exercise data set).
**Customer complaint.** “Check-engine light came on last week. It idles a bit rough sometimes but drives fine.”
**Step 1–3 records.** Complaint confirmed: MIL on, slight idle roughness, normal cruise. Identification recorded; visual inspection shows a perished small vacuum hose at the intake manifold (exercise finding), oil/coolant levels correct, no intake-boot damage visible.
**Step 4 evidence (simulated).** Stored P0171; freeze frame at idle conditions; live data exercise set: at warm idle STFT +18%, LTFT +11% (total ≈ +29% on the display convention of Worked Example 4.1); at steady 2,500 rpm cruise STFT +4%, LTFT +5%. Readiness: fuel system complete; catalyst monitor not yet complete.
**Step 5 hypotheses ranked.** (a) Unmetered air entering after the airflow meter — effect largest at idle where manifold vacuum is high and engine air mass small, diluting at cruise: matches pattern and the perished hose. (b) Low fuel delivery — would bias rich-correction need increasingly with load, opposite pattern. (c) Airflow-meter under-reading — possible; discriminated by intake integrity tests and plausibility with MAP. (d) Exhaust leak ahead of oxygen sensor — considered; behaviour and inspection did not support priority.
**Step 6 discriminating test.** Intake-integrity examination by the manufacturer-approved smoke/pressure method in a supervised workshop (exercise): smoke emerges at the perished manifold hose joint, confirming unmetered air entry at the hypothesised site. Hose renewal to specification follows customer authorisation.
**Step 8 verification (exercise).** After repair: warm-idle trims return to small single-digit exercise values, cruise trims unchanged-normal, MIL off after proper code handling and drive-cycle completion, readiness progresses per procedure, complaint resolved on road test.
**Common mistakes exposed.** Replacing the airflow meter on P0171's wording; clearing the code repeatedly without recording trims; condemning fuel delivery while the pattern pointed at idle-domain air.
**Discussion questions.** 1) Why does the idle-versus-cruise pattern rank vacuum leakage first? 2) What would sustained positive trims at *high load* have suggested instead? 3) Why verify readiness completion rather than merely clearing the code?

### 4.13 Case Study 4.2 — The misfire that only lived at motorway load (simulated)

**Vehicle background.** Fictionalised 2.0-litre petrol saloon (“Vehicle H”), 6 years old (simulated exercise data).
**Customer complaint.** “It stumbles when accelerating onto the motorway. Light came on once, then went off. Fine around town.”
**Steps 1–3.** Conditions precisely recorded (load, warm engine, acceleration). Inspection: ignition-coil boots show heat-aged rubber; no obvious damage. Battery/support verified healthy before electronic testing (Chapter 3).
**Step 4 evidence (simulated).** No stored code at arrival; one **pending** P0302 recorded with freeze frame matching Worked Example 4.2 conditions (2,400 rpm, 55% load, hot). Live-data/graph capture on a passenger-operated road test (exercise data) shows Cylinder 2 misfire counters advancing only under load/acceleration, zero at idle/cruise. Exercise rate calculation follows Worked Example 4.3 form.
**Step 5–6 hypotheses and tests.** Load-only misfire ranks ignition-energy delivery under cylinder-pressure stress first (coil/boot/supply integrity), with injector delivery and compression as rivals. Manufacturer-procedure tests in a supervised workshop (exercise findings): coil/boot inspection reveals a carbon-tracked boot and weakened tower insulation path; compression balance exercise values are even; connector/power/ground integrity passes Chapter 3 checks. Boot/coil renewal by specified procedure, with plugs inspected as evidence (exercise: Cylinder 2 plug shows fuel-wet specks consistent with unburned charge events).
**Step 8 verification.** Road test reproducing motorway acceleration: counters remain zero in the exercise verification window, pending code history reviewed, proper drive-cycle/readiness completion, customer confirmation.
**Common mistakes exposed.** Clearing the pending code at first visit and losing the freeze frame that described the only honest reproduction conditions; idle-only testing of a load-only fault; replacing all coils by subscription instead of discriminating Cylinder 2.
**Discussion questions.** 1) Why was the pending code valuable evidence rather than a nuisance? 2) Which single condition (load) structured the entire test plan? 3) How does verification differ from “light stayed off around town”?

# Part II — Chapter 10: AI and Digital Tools in Automotive Repairs

Chapter 10 covers the digital workshop: sensor fusion, guided diagnostics, data logging, AI assistance and its limits, telematics, OTA updates, cybersecurity and privacy. Its boundary content (recognition, documentation, referral) is part of the method, not an appendix to it.

## Core reference text — Chapter 10 (source: BTS-TB-10)

### 10.1 Introduction: the digital turn in the workshop

Chapter 9 described vehicles that think in signals. Chapter 10 describes vehicles that perceive, predict and report — and the workshops that must diagnose them. Advanced driver assistance systems (ADAS) watch the road continuously; telematics units report vehicle health remotely; diagnostic platforms increasingly guide, suggest and even draft the diagnosis; and artificial intelligence (AI) tools summarize histories, propose fault trees and search documentation at a speed no paper manual ever offered. None of this retires the chapters before it: every digital claim about a vehicle still rests on sensors, wiring, power and networks measurable by the methods already taught, and every digital shortcut still fails the same way bad analog habits did — by acting on unverified assertion.

This chapter teaches the digital layer as a professional toolset with enforceable boundaries. Learners will understand what ADAS sensors do and how fusion combines them, why calibration is a manufacturer-procedure activity with validation duties rather than a workshop improvisation, what modern diagnostic software genuinely adds, how data logging turns intermittent faults into evidence, where AI assistance helps and where it fabricates, and how connectivity, updates and cybersecurity reshape responsibilities toward the customer and the vehicle. Throughout, one rule governs: **digital outputs are hypotheses until vehicle evidence confirms them** — the same discipline Chapter 4 applied to fault codes, now applied to smarter messengers.

### 10.2 Learning objectives

On completing this chapter, learners will be able to:

1. Describe what ADAS is — and is not — including the assistance-versus-autonomy boundary and the supervising driver's continuing duty.
2. Identify the principal ADAS sensors (camera, radar, ultrasonic, lidar-class and motion sensors) and explain sensor fusion and plausibility logic.
3. Explain why ADAS calibration is manufacturer-procedure-bound and condition-bound, and state the workshop's protection, documentation and referral duties.
4. Use modern diagnostic platforms with identity verification, plausibility checking and evidence-led guided diagnostics.
5. Design data-logging sessions that capture implicated plus witness parameters under reproducing conditions.
6. Apply the AI verification protocol (draft, verify, measure, decide) and refuse AI-sourced specifications or procedures.
7. Interpret telematics and remote-diagnostic outputs as sampled or remote hypotheses pending on-vehicle measurement.
8. State the before, during and after duties for over-the-air and platform-delivered software updates, including version records.
9. Apply workshop cybersecurity disciplines to every connected diagnostic session.
10. Apply privacy and customer-data duties to vehicle data, logs and records.
11. Execute the digital workflow — capture, consult, verify, repair, prove, record — with named human sign-off.
12. Recognize the digital-era misdiagnosis patterns of Table 10.1 and select their discriminating tests.

### 10.3 What ADAS is — and is not

Advanced driver assistance systems are driver-support functions built from sensing, computing and actuation: adaptive cruise control (which follows traffic at set gaps), autonomous emergency braking (which warns and, when necessary, brakes), lane-keeping and lane-departure functions, blind-spot monitoring, parking assistance, driver-attention monitoring and camera-based traffic-sign recognition among them. Exact function names, availability and behavior are manufacturer- and model-specific; generic descriptions here explain principles, never operating procedures.

Three boundaries define professional handling. First, **assistance is not autonomy**: systems designed to assist a supervising driver may degrade, disengage or misread situations no human would — weather, worn markings, unusual geometry — and the driver's duty to supervise remains. Second, **many functions share sensors**: one forward camera may feed lane, sign-recognition and braking logic (see Figure 10.1 for the sensor suite), so one damaged or misaligned sensor degrades every dependent function — a diagnostic pattern, not several independent faults. Third, **ADAS status is part of vehicle condition**: a vehicle leaving the workshop with degraded assistance (misaligned sensors, disabled warnings, incomplete calibration) is a safety outcome the technician owns through procedure, documentation and customer communication, whatever the repair ticket said. ADAS work is therefore taught in this programme as *recognition, protection and referral*: recognize the systems fitted, protect sensors during all repairs, and refer calibration and system-proving work to manufacturer procedures and competent facilities.

### 10.4 The sensor suite and fusion

The forward-looking suite (Figure 10.1) illustrates the architecture. A **camera** at the windscreen reads lane markings, vehicles, pedestrians and signs — rich semantics, weather- and light-sensitive. **Radar** (behind bumpers and grilles) measures range and relative velocity through rain and spray — robust physics, coarser classification. **Ultrasonic** sensors cover short range for parking and near-field awareness — blind at distance by design. **Lidar** (where fitted) maps three-dimensional surroundings by light pulses — precise geometry, cost- and weather-limited. **Wheel-speed, steering-angle, yaw-rate and acceleration** sensors (Chapter 9) supply the vehicle's own motion state, and **satellite positioning** (where fitted) adds absolute location.

No single sensor is trusted alone. **Fusion** combines them: camera says an object exists, radar says it closes at a measured rate, wheel speeds say how fast *we* travel — the fused estimate drives warnings and interventions, and disagreement between sources degrades confidence, often lighting the very warning lamps the technician must interpret.
Context completes the fusion picture. Ultrasonic near-field sensing and camera semantics fail in opposite weathers; radar's range-rate strength covers camera light limits; motion sensors arbitrate the ego-state every other measurement depends on. This complementarity is why workshops inspect *coverage and condition* before condemning function: soiled radar fasciae (ice, stickers, repaint thickness), a camera scratched by improper cleaning, ultrasonic faces damaged by bumper work are mundane physical faults presenting as sophisticated electronic complaints — Chapter 9's physical-evidence rule wearing new sensors. Cleaning and protection guidance is manufacturer-specific; the inspection reflex is universal.
 The diagnostic consequence is the chapter's recurring theme: ADAS complaints are plausibility complaints first (do the sources agree?), hardware complaints second (is a sensor damaged, dirty, displaced?) and calibration complaints third (does each sensor's aligned frame match the vehicle?), in an order only manufacturer information can finalize.

![Figure 10.1: Typical ADAS sensor coverage — camera, radar, ultrasonic and blind-spot sensing around the vehicle (generic schematic, not vehicle-specific).](figures/CH10_adas_sensors.png)

### 10.5 Calibration: concept, stakes and boundaries

Every ADAS sensor measures relative to an assumed frame: the camera assumes it looks straight ahead along the vehicle's reference axis; the radar assumes it points where the bumper points. Production sets that frame at the factory; collisions, component replacement, suspension work (alignment, ride height) and even wheel alignment change the vehicle around the sensor — and the sensor's frame must be re-established against manufacturer-specified targets, distances, heights and environments. This re-establishment is **calibration**, and its characteristics govern who may do it:

* **Procedure-bound.** Target types, placement distances, vehicle preparation (loads, pressures, alignment state), surface and lighting conditions, and acceptance criteria are manufacturer information. This textbook asserts none of them.
* **Validity-bound.** A calibration performed on an unaligned vehicle, at wrong ride height, or in an unsuitable environment may complete — the system may report success — while aiming wrongly. Completion is not correctness; only procedure-conformant conditions make the result meaningful.
* **Consequence-bound.** A mis-aimed forward sensor misjudges the world the safety logic acts on. The workshop duty is therefore absolute: protect sensors during body, glass and suspension work; never drive, tow or re-fuel a vehicle in ways that disturb uncalibrated frames without assessing them; and document calibration status (required, performed elsewhere, referred) on every affected job card.
Documentation here protects the customer twice: it proves the workshop noticed the dependency, and it prevents the silent release ('all lights out, therefore all well') that Table 10.1 indicts. Quietly-lit dashboards deserve their sentence because they are the digital era's mirror image of the parts-cannon era: systems designed to complain only when confidence falls can be silent through mis-aiming that never crosses a fault threshold, since the sensors honestly report a consistent — but wrongly framed — world. Only procedure-conformant calibration and proving detect that class, which is precisely why calibration status is a job-card field and not a road-test impression.


Workshops without calibration facilities, procedures and training refer ADAS calibration onward, as this programme's safety review requires before dependent practical media (see §10.17). What every technician *can* do — and must — is recognize fitted systems, keep sensor apertures clean and undamaged, avoid disturbing mounts and wiring, and never certify a vehicle roadworthy while its assistance frame is known-broken.

### 10.6 Diagnostic software and guided diagnostics

Modern diagnostic platforms (Chapter 4's scanner, matured) read every module, graph live data, run guided fault trees, perform component actuations, code replacements, flash updates (where authorized) and increasingly orchestrate calibration routines. Their genuine contributions are breadth (all-module access), structure (evidence-led trees that skip dead ends), and memory (service history, prior calibrations, campaign status where systems provide them). Their limits are the vehicle's limits plus one: **the software knows only what the vehicle reports and what the operator selects**. A wrong vehicle identification, a wrong model-year library, or a technician who clicks past evidence produces authoritative-looking nonsense — guided diagnostics amplifies operator discipline in both directions.
Two mature capabilities deserve explicit credit amid the cautions. Graphing resolves what single values cannot: rhythms, provocation responses and dropout shapes (Chapter 4) become visible, and the intermittent fault that evades a stationary bay confesses under logged road conditions. Guided trees, used by operators who still measure, encode manufacturer logic that no individual memory matches across a fleet of model variants — provided identity verification (correct vehicle, correct library, current subscription) precedes trust. The pattern matches the chapter whole: digital tools multiply the reach of disciplined measurement and multiply the confidence of undisciplined guessing with equal generosity; the operator's habits decide which multiplication the workshop experiences.


Professional use therefore mirrors Chapter 4 exactly: verify identity and data plausibility first, graph before condemning, actuate before replacing, and treat the tool's recommended part as a hypothesis whose circuit evidence the technician still collects. Tool subscription, licensing and update currency are workshop-management facts (an out-of-date library misdiagnoses a current vehicle), and tool-generated reports belong in the job record precisely because they show memory the human record cannot hold.

### 10.7 Data logging: making intermittents confess

Intermittent faults (Chapters 4 and 9) defeated observation because conditions cannot be recalled; logging defeats them by recording conditions as they occur. Modern scan tools record parameter streams — sensor values, statuses, freeze-frame-style snapshots — against time, road speed and driver actions, turning 'it happens sometimes' into a timestamped pattern: the stall coincides with heat soak, the dropout with a specific gear, the warning with a specific maneuver. Logging discipline has rules that echo the whole programme:

* Log the **parameters the symptom implicates plus their witnesses** (power, grounds, related sensors) — a lone signal without context repeats Chapter 4's single-code error.
* Log under **reproducing conditions** (temperature, load, road) with the vehicle driven as the customer drives it, safely and legally.
* **Sample fast enough for the phenomenon**: Worked Example 9.3's 400 Hz class signals cannot be reconstructed from slow polling; events are captured by the triggering logic and high-rate recording the tool provides, values by graphed streams.
* Preserve the log with its conditions in the job record — an unattributed graph is evidence without provenance.

[[PAGEBREAK]]

### 10.8 Artificial intelligence in diagnosis: capabilities and hard limits

AI assistance in the modern workshop takes several forms: natural-language search across workshop information (with citations back to sources), symptom-to-fault-tree drafting, service-history summarization, imaging aids (part identification, damage estimation support) and report drafting from job notes. Used within limits, these genuinely accelerate the information-gathering half of diagnosis — the half Chapter 4 organized. The limits are absolute and structural:

* **AI systems generate plausible text, not verified truth.** They can state wrong specifications fluently, invent procedures that do not exist, and agree with a user's false premise. This failure mode — confident fabrication — is the defining hazard of the technology, and it is why no AI output may supply a torque, tolerance, wiring route, calibration dimension or safety decision in this programme.
* **AI has not touched the vehicle.** It cannot measure voltage drop, smell overheating insulation, or feel a bearing's roughness. Its evidence is text; the technician's evidence is the vehicle. Where they conflict, the vehicle wins, every time, without appeal.
* **AI cannot hold responsibility.** The duty of verification — Chapter 4's Step 8, Chapter 9's loaded tests — belongs to the named technician and the workshop. 'The AI suggested it' is not a defense in any crawlback meeting.

Sanctioned workshop use therefore follows a verification protocol: use AI to *draft* structures (checklists, fault-tree candidates, history summaries), then verify every load-bearing claim against manufacturer information and vehicle measurement before acting. Draft, verify, measure, then decide — in that order, always. Organizations adopt explicit AI-use rules for exactly this reason (Approvals A11 in the programme register), and technicians are entitled — obliged — to refuse unverifiable answers however fluently presented.
Imaging aids carry the twin edge. Photograph-based damage assessment and part identification accelerate intake and ordering, yet image interpretation errs (occluded damage, look-alike components, scale illusions), so image-derived claims rejoin the evidence queue like any other: confirmed by hands, measurements and parts in hand before money moves. The principle unifies the chapter — every digital channel is a witness of some reliability, witnesses are cross-examined, and the vehicle itself is the final court. Workshops adopting these tools with that constitutional order gain speed without surrendering proof; workshops adopting them as oracles merely meet the crawlback sooner.


### 10.9 Telematics and remote diagnostics

Embedded telematics units report location, vehicle health indicators, event data and sometimes remote diagnostic sessions, enabling manufacturers and fleet operators to see patterns no single workshop visit captures: battery-drain trends, repeated fault-code appearances across a fleet, usage-based service prompts. For the workshop, telematics is both opportunity (the vehicle arrives with a history) and caution (data may be delayed, sampled, averaged or interpreted by the reporting system before the technician sees it).

Remote diagnosis — a specialist interrogating the vehicle through the diagnostic link or telematics channel — extends the same logic: valuable for scarce expertise, bound by the same evidence rules as local work (loaded tests by present hands, manufacturer procedures for actuations and updates, identity and authorization verified before sessions). The technician on site remains the senses of the remote expert; a remote opinion about an unmeasured circuit is a hypothesis with a long journey, not a verdict with a short one.

### 10.10 Over-the-air updates and software-defined repair

Increasingly, vehicle corrections, feature changes and even safety-relevant logic arrive as software delivered over the air or through the diagnostic link — recall campaigns without workshop visits for the software portion, calibrations revised by download. The repair implications are practical: software version becomes a vehicle datum worth recording (a fault can be introduced or cured by an update between visits, which the job history must explain); updates may require conditions (charge state, parked state, connectivity) whose interruption damages more than it delays — procedure, always; and post-update verification (codes cleared by cause, functions proven, adaptations relearned where required) closes the job exactly as Chapter 6's relearn discipline taught.

Software also reframes 'the repair': where a calibration fault once meant a workshop visit and a mechanical change, the same complaint may now be a version defect cured remotely — or introduced remotely overnight. The technician's value in a software-defined fleet moves toward evidence and verification: proving what the vehicle currently is, what changed, and whether the change behaves. That is Chapter 4's craft with a new evidence class, not a deprecated skill.
Fleet and insurance telematics extend the same grammar to organizational scale: population data (drain patterns across hundreds of vehicles, update-introduced faults by version) can indict a design family before any single workshop sees two cases — accelerant for the thinking technician, who still proves each individual vehicle on its own evidence. Population suspicion, individual proof: the chapter's epistemology in four words, valid from a single ground strap to a ten-thousand-vehicle trend.


### 10.11 Fault matrix: misdiagnoses of the digital era

Table 10.1 collects the recurring digital-era errors this programme trains against. Their common structure teaches the chapter: every entry substitutes an assertion (a lamp's absence, a tool's completion message, an AI suggestion, a remote opinion) for vehicle evidence.

| Symptom | Likely family | Discriminating test (generic) |
|---|---|---|
| Lamp absent, functions suspect | Sensors damaged/suppressed, never calibrated | Sensor/mount/power inspection; calibration status audit |
| Calibration 'completed', behavior wrong | Procedure conditions violated (alignment, height, environment) | Procedure-conformance review; refer/prove per manufacturer |
| Many ADAS warnings together | One shared sensor or common power/ground fault | Shared-sensor audit (Figure 10.1 logic) before module verdicts |
| Tool recommends a part, tests disagree | Wrong library/identity, or evidence skipped | Identity verification; loaded circuit tests (Ch. 9) |
| AI answer contradicts measurements | Fabrication or false premise | Vehicle evidence wins; verify against manufacturer data |
| Fault 'fixed itself' between visits | OTA update or adaptation change | Version/history audit; post-change verification |
| Remote session blames a module | Remote hypothesis, local circuit untested | Loaded tests on site before any module verdict |
| Customer data complaint | Undisclosed logging/sharing practice | Privacy review (§10.14); workshop disclosure audit |

*Table 10.1: Digital-era misdiagnosis patterns and their discriminating tests. All procedures remain manufacturer-specific.*

### 10.12 Workshop digital toolkit

Table 10.2 summarizes the digital toolkit by function and its governing evidence rule. The table's message is uniform: every tool extends the reach of Chapters 3, 4 and 9; none replaces their discipline.

| Tool | Function | Governing evidence rule |
|---|---|---|
| Diagnostic platform | All-module access, guided trees, actuation | Verify identity/plausibility; graph before condemning |
| Data logging | Timestamped parameter streams | Implicated + witness parameters, reproducing conditions |
| Calibration facility | ADAS frame re-establishment | Manufacturer procedure only; conditions are validity |
| AI assistant | Drafts, search, summaries | Draft-verify-measure-decide; never for specifications |
| Telematics portal | Remote health/history data | Sampled data; confirm by vehicle measurement |
| Update system | Software delivery (OTA/dealer class) | Procedure conditions; record versions; verify after |
| Digital job system | Records, images, reports | Evidence with provenance; audit trail retained |

*Table 10.2: The workshop digital toolkit and its evidence rules (generic).*

![Figure 10.2: The digital workflow — capture, consult, verify, repair, prove and record (generic schematic).](figures/CH10_digital_workflow.png)

### 10.13 Cybersecurity and data integrity

Connected vehicles invite hostile attention — unauthorized access through diagnostic, telematics or update paths, data interception, and software tampering are documented risk classes in the industry, and workshop practice is part of the defense. The technician-level disciplines are unglamorous and effective: only authorized diagnostic connections and software on production vehicles; credentials and security-access levels treated as controlled assets, never shared casually; updates and programming performed only through legitimate channels with procedure conditions met; suspicious tooling behavior (unexpected prompts, unfamiliar sessions) escalated, not clicked through; and vehicle data handled as the customer's property (§10.14). Cybersecurity in this programme is not a specialist's afterthought — it is the Chapter 9 rule 'verify identity before trusting data' extended to the whole vehicle, and workshops should expect manufacturer security requirements (which are model-specific) to be conditions of diagnostic work itself.

### 10.14 Privacy and customer data

Vehicles record location histories, usage patterns, biometric-adjacent data (driver-monitoring class systems) and media interactions; diagnostic sessions add fault and identity data. Workshop duties follow from ownership: customers are entitled to know what is collected, why, and who receives it (manufacturer telematics terms, workshop systems alike); data gathered for repair serves repair; recordings and logs retained in job records are access-controlled and disclosed on the same discipline as any customer record. Technicians who run logging sessions, download event data or use AI assistants with vehicle information must ensure workshop AI-use rules (A11) and data-handling procedures are followed — a leaked log or an unguarded prompt is a professional breach, not an IT footnote. Where the programme's own recording (voice/video media batches) is concerned, consent and handling follow the same principle: vehicle and customer data are never coursework material without authority.

### 10.15 The digital workflow and documentation

Figure 10.2 states the chapter's operating loop: **capture** evidence (measurement, logs, images, history), **consult** information (manufacturer data first, digital aids second), **verify** every load-bearing claim on the vehicle, **repair** under procedure, **prove** the result (Chapter 4's Step 8, conditions reproduced), and **record** the whole chain with its uncertainties honestly stated. Documentation is where digital work earns its keep professionally: timestamped graphs out-argue memory in crawlback disputes; version records explain overnight changes; calibration-status entries protect customer and workshop alike; and AI drafts, where used, are filed as drafts with their verification noted — never as the record of decision.

The loop also schedules skill: technicians who log before guessing, verify before condemning and record before releasing build the institutional memory that makes the next diagnosis faster. Digital tooling rewards exactly the habits this textbook has taught since Chapter 1 — measure, compare, prove, record — and punishes exactly their absence, only faster and at larger scale.

#### Worked Example 10.1 — Tyre size, wheel speed and indicated distance

A vehicle whose wheel-speed sensors count wheel revolutions can misjudge distance and speed if tyre circumference changes (different tyre size fitted against specification). Suppose the correct tyre circumference is 2.00 m and an incorrectly fitted tyre measures 1.96 m (generic teaching values). After 1,000 counted wheel revolutions the vehicle believes it travelled 2,000 m. True distance is 1,000 × 1.96 = 1,960 m. Error = 40 m over 2,000 m = **2.0% over-read**. At an indicated 100 km/h the true speed is about 98 km/h. The lesson is not arithmetic exoticism: tyre specification is a sensor-calibration input (Chapter 9's chain again), and 'the speedometer/model changed after tyres' is a measurement-chain complaint before it is an electronics complaint. Corrective action follows manufacturer information; the workshop contribution is recognizing the family and restoring the specified fitment.

#### Worked Example 10.2 — Logging volume and capture discipline

A logging session records 40 parameters at 2 samples per second for 30 minutes. Samples per parameter = 2 × 1,800 = 3,600; total values = 40 × 3,600 = **144,000 values** (before timestamps and statuses). Storage is cheap; attention is not. The discipline follows: log *implicated plus witness* parameters (a dozen well-chosen streams beat forty unexamined ones), annotate events (heat soak, gear, maneuver) against time, and review graphing against the symptom timeline — the file that explains the fault is found by experimental design, not by recording everything and hoping. High-rate phenomena (Worked Example 9.3's 400 Hz class) are captured by event-triggered mechanisms the tool provides, not by slow polling streams; knowing which mechanism captures which phenomenon is logging competence.

#### Worked Example 10.3 — Fusion plausibility check (generic)

A forward-collision function receives three speed evidences: wheel-speed-based vehicle speed 62 km/h, satellite-positioning speed 60 km/h, camera-estimated closing context consistent with traffic at that pace. The estimates agree within a few percent: plausibility holds, confidence high. Now suppose radar reports a closing object while wheel speeds show the vehicle stationary with the parking brake applied and ultrasonic sensors show clear space — sources disagree radically. Fusion logic correctly degrades confidence (warnings may suppress or escalate per design, manufacturer-specific), and the workshop translation is immediate: disagreement between independent sources indicts a *source* (sensor, mounting, calibration, power) long before it indicts the fused function. Diagnosis begins by identifying which witness is lying — the same evidential posture Chapter 9 taught for electrical witnesses, now for optical and radar ones.

### 10.16 Accuracy, verification and the human duty

Three verification standards close the chapter's technical content. **Measurement verification**: digital values are checked against independent instruments where they matter (scan value versus meter versus known condition) — disagreement is data, not inconvenience. **Procedure verification**: calibration and update completions are audited against their conditions (alignment state, environment, version recorded), because completed-but-invalid is the digital era's characteristic false pass. **Claim verification**: every external assertion — tool recommendation, remote opinion, AI draft, telematics alert — is graded by its evidence chain before it drives an action, and load-bearing claims require manufacturer information or vehicle measurement, full stop. Woven through all three is the human duty this programme refuses to delegate: a named technician signs that the vehicle was proven, and no software in the building can sign for them.

### 10.17 Cases from practice (simulated, composite)

**Case 10.1 — The windscreen that broke the lane.** A vehicle arrives for windscreen replacement after stone damage; the camera mounted at the glass is disturbed during the job. The lane functions warn intermittently afterward, and the customer reports the warnings began exactly with the glass work — a provenance clue the workshop almost dismisses ('glass is glass'). Investigation under manufacturer procedure finds the disturbed camera requires calibration (its mounting relationship to the vehicle changed with the glass unit), which the workshop cannot perform in-house: the vehicle is referred, with the status documented and the customer informed before release — not released with a hope.
The referred vehicle's interim status was handled with equal care: the customer drove away informed of intermittent lane warnings and the booked calibration, the referral included the glass-work provenance, and no function was represented as healthy in the interim. Damage limitation by honesty is a workshop skill this programme values alongside spanners: sometimes the correct repair is a correctly documented referral, executed without drama and without delay.
 On return, calibration per procedure restores function, verified on road conditions. The case generalizes: glass, bumper, suspension and alignment work are all ADAS-adjacent, and the job card — not memory — must carry the calibration question on every one. Simulated case: composite teaching scenario; procedures and values manufacturer-specific.

**Case 10.2 — The confident answer.** Faced with chafed-harness symptoms (Chapter 9's territory), a technician consults an AI assistant, which fluent-proposes a module replacement with elaborate supporting rationale. The voltage-drop tests, run anyway under workshop discipline, prove a corroded ground path; the module was innocent, and its replacement would have serialized the same fault onto a new part at the customer's expense. The debrief writes the chapter's rule into workshop practice: AI drafts may organize the search, but only vehicle measurement may close it — and the ground strap's loaded test (Chapter 3, elementary) outranks any fluent paragraph.
The crawlback meeting that never happened is the financial footnote: measured ground-path repair cost a fraction of the proposed module, and the job record — tests attached, AI draft filed as draft — closed the dispute before it opened. Workshops that file verification this way discover their AI tools become *more* useful, not less, because drafts arrive pre-sorted into the entered-through-the-front-door evidence queue. Simulated teaching case; any resemblance to the reader's last comeback is the point.
 Simulated case: composite teaching scenario; no real vehicle or product implied.

# Part III — Chapter 3: Automotive Electrical and Electronic Systems

Chapter 3 supplies the electrical quantities and measurement discipline (voltage, current, resistance, meter craft, test-point/reference discipline) without which diagram work degenerates into guesswork.

## Core reference text — Chapter 3 (source: BTS-TB-03)

### 3.1 Chapter overview

Beneath every modern vehicle lies a second machine made of electrons. It starts the engine, charges while the engine runs, lights the road, moves windows and wipers, and monitors every sensor this programme will meet. Electrical faults consequently hide inside mechanical complaints — the “engine fault” that is really a corroded ground, the “flat battery” that is really a parasitic drain — and the technician who cannot measure electricity confidently will misdiagnose those vehicles expensively, replacing healthy parts while the true defect hides in a cable.

This chapter builds electrical competence from first principles: voltage, current and resistance; Ohm's law and power, mastered through worked calculations; series and parallel behaviour; batteries, alternators and starter motors; fuses, relays, wiring diagrams and grounding; correct multimeter technique; and the voltage-drop method that professional diagnosis depends on. Electronic components are introduced at the level needed to understand sensors and control units in Chapter 9. Every principle is tied to a measurement, because in electricity — more than in any other system — an opinion without a reading is merely a guess with confidence.

### 3.2 Learning objectives

After studying this chapter you should be able to:

1. Explain voltage, current, resistance and electrical power with correct units.
2. Apply Ohm's law and the power formula to series and parallel circuits.
3. Explain conductor, insulator and semiconductor behaviour in automotive materials.
4. Describe lead-acid battery construction, capacity and state of charge.
5. Explain alternator and starter motor operation in principle.
6. State the protective purposes of fuses and the switching purposes of relays.
7. Read a generic wiring diagram: symbols, current paths, grounds and connectors.
8. Use a multimeter correctly for voltage, resistance and current measurements.
9. Perform loaded voltage-drop testing on power and ground paths.
10. Diagnose no-crank, slow-crank, no-charge and parasitic-drain complaints systematically.
11. Recognise electronic component roles (diode, transistor, sensor interfaces) at foundation level.
12. Apply battery, short-circuit and test-equipment safety rules without exception.

### 3.3 Key technical terminology

| Term | Meaning | Workshop example |
|---|---|---|
| Voltage (volt, V) | Electrical pressure/potential difference between two points | 12.6 V at a rested battery's terminals |
| Current (ampere, A) | Flow of charge through a circuit | 5 A through a headlamp (Worked Example 3.1) |
| Resistance (ohm, Ω) | Opposition to current flow | 2.4 Ω lamp resistance in Worked Example 3.1 |
| Power (watt, W) | Rate of electrical energy conversion, P = V × I | 60 W lamp in Worked Example 3.1 |
| Circuit | Complete loop of source, load and conductors | Battery → fuse → switch → lamp → ground → battery |
| Series connection | Components share one current path; voltage divides | Corroded ground in series steals load voltage |
| Parallel connection | Components share voltage; currents add | Lamps and motors fed from one fused branch |
| Load | Device converting electricity to work/light/heat/motion | Lamp, starter motor, blower |
| Ground (earth) | Return path, usually to the chassis/body and battery negative | Engine-to-body strap (Case Study 3.1) |
| Voltage drop | Voltage consumed across a resistance in a live circuit | 1.4 V lost across corrosion in Worked Example 3.2 |
| Parasitic drain | Current drawn with everything switched off | Case Study 3.2's overnight battery loss |
| Duty cycle / PWM | Rapid switching averaging full on/off pulses | Blower and actuator control (Chapter 9) |
| Rectification | Converting alternating current to direct current | Alternator diodes produce DC charging |
| Continuity | Unbroken electrical path (beep test) | Necessary but not sufficient evidence (Section 3.9) |
| State of charge | Battery charge level relative to full | Estimated by rested voltage and testing per manual |
| Cranking capacity | Battery ability to deliver starter current | Specified per battery standard for the exact battery |

> **Warning — vehicle batteries and short circuits.** A 12-volt battery can deliver hundreds of amperes into a short circuit — enough to weld a spanner, melt jewellery, ignite hydrogen gas vented from cells, and spray acid. Remove metal jewellery and watches before battery work, insulate tools used near terminals, never rest tools across terminals, keep flames away, protect eyes, and disconnect the negative terminal first (reconnect last) unless the manufacturer directs otherwise. Voltage is modest; current is unforgiving.

### 3.4 Foundational concepts: pressure, flow and opposition

Electricity in a vehicle's wiring is the movement of charge carriers (electrons in metal conductors) driven by a difference in electrical potential. Pump-and-pipe analogies help beginners — pressure as voltage, flow rate as current, restriction as resistance — provided the analogy's limits are remembered: electric circuits are closed loops, current is not “used up” by the load, and voltage drops across resistances while current stays the same everywhere in a series path. Figure 3.1 shows the canonical loop.

**Voltage (V)** is potential difference measured *between two points*. A single test lead against ground proves almost nothing in a live circuit; voltage is a difference, and professional testing always places both leads deliberately. **Current (I)** is the flow rate in amperes, identical at every point in a series path and dividing among branches in parallel. **Resistance (R)** is opposition measured in ohms: conductors are low, loads are designed values, insulators are effectively open circuits. **Ohm's law, V = I × R**, connects the three quantities for resistive circuits, and **P = V × I** gives electrical power converted to light, heat, motion or sound. The Ohm's-law triangle in Figure 3.1 covers the unknown letter to reveal its formula (cover V: I × R; cover I: V ÷ R; cover R: V ÷ I) — a memory scaffold, not a substitute for understanding.

**Series versus parallel** governs almost all diagnosis. In series, resistances add (Rtotal = R1 + R2 + …), current is common, and voltage divides in proportion to resistance: an unwanted series resistance — corrosion, a loose terminal, a damaged ground strap — steals voltage from the intended load, starving it. In parallel, voltage is common to every branch, conductances add, and currents sum at junctions: one shorted branch can blow the shared fuse and kill every load on it, while an open branch leaves its neighbours working. Worked Examples 3.2 and 3.3 turn these rules into numbers.

**Conductors, insulators, semiconductors.** Copper offers low resistance and carries vehicle power; insulation (PVC-type materials and loom) keeps currents in their intended paths and is damaged by heat, chafing and chemicals — damaged insulation creates the unwanted parallel paths (shorts) that blow fuses and melt harnesses. Semiconductors (silicon devices doped to control conduction) form diodes and transistors: the foundation of every sensor interface and control unit in Chapters 5 and 9.

![Figure 3.1 — A simple series circuit with Ohm's-law triangle. Conventional current direction is shown leaving the positive terminal; return via ground completes the loop.](figures/CH03_circuit_ohms.png)

### 3.5 Worked examples

> **Worked Example 3.1 — Ohm's law and power at a lamp.**
> A headlamp (illustrative values) operates at 12 V and draws 5.0 A. Resistance R = V ÷ I = 12 ÷ 5.0 = **2.4 Ω**. Power P = V × I = 12 × 5.0 = **60 W**. Check by parts: the lamp converts 60 joules per second into light and heat. Workshop meaning: resistance measured cold with a meter will differ from this hot operating value, because filament resistance rises with temperature — another reason loaded voltage/current measurements outrank cold ohmmeter guesses (Section 3.9).

> **Worked Example 3.2 — Corrosion stealing voltage (series).**
> A 12.6 V source feeds a 4.0 Ω load through a corroded ground connection adding 0.5 Ω in series. Total resistance = 4.0 + 0.5 = 4.5 Ω. Current I = V ÷ R = 12.6 ÷ 4.5 = **2.8 A**. Load voltage = I × Rload = 2.8 × 4.0 = **11.2 V**. Voltage lost across corrosion = 2.8 × 0.5 = **1.4 V**. Interpretation: a healthy circuit would deliver 12.6 V and 3.15 A to the load; half an ohm of corrosion has dimmed the load by over a volt and wasted power as heat at the bad connection. Half an ohm sounds negligible. In a starting circuit it is a no-start.

> **Worked Example 3.3 — Cable resistance and starter-circuit drop.**
> Copper resistivity ρ ≈ 1.72 × 10⁻⁸ Ω·m. Consider 4 m total conductor (2 m out, 2 m return) of 2.5 mm² cross-section carrying 40 A (starter-circuit scale, illustrative). R = ρL ÷ A = (1.72 × 10⁻⁸ × 4) ÷ (2.5 × 10⁻⁶) ≈ **0.0275 Ω**. Voltage drop = I × R = 40 × 0.0275 ≈ **1.1 V**, dissipating P = I²R ≈ 44 W as heat along the cable. Lessons: resistance grows with length and shrinking cross-section (hence short, thick starter cables), and even “good” cable consumes volts at starter currents. The cranking path — battery, cables, solenoid, motor, ground strap — must be treated as a system budget, tested by voltage drop under load (Section 3.9), never by eyeballing cable thickness.

### 3.6 Batteries, charging and starting systems

**The lead-acid battery.** Automotive batteries convert chemical energy to electrical energy through plates of lead compounds immersed in sulfuric-acid electrolyte. Cells (six in a nominal 12 V battery) combine to produce the terminal voltage; capacity (ampere-hours, Ah) describes how much charge the battery can deliver over time at specified discharge conditions, while cranking ratings describe high-current delivery for starting — both are standardised test properties of the exact battery, differing by design and application, never universal numbers to memorise. State of charge can be estimated from rested terminal voltage (after surface charge dissipates) and, properly, by the battery tester's method for that battery type. Sealed designs prohibit electrolyte servicing; only batteries designed with accessible cells permit hydrometer specific-gravity checks, by trained persons with acid protection. Terminals must be clean, tight (to specification, Chapter 1), and protected against corrosion; a loose terminal is a series resistance (Worked Example 3.2) with sparks included.

**Charging: the alternator.** Belt-driven by the engine, the alternator's rotating magnetic field (rotor, energised through slip rings by a small field current) induces alternating current in stator windings; a diode rectifier converts it to the vehicle's DC supply, and a regulator controls field strength to hold system voltage in the manufacturer's intended band across speed and load. Conventional systems cluster in the mid-14-volt region under many conditions, but modern smart-charging strategies vary voltage deliberately with temperature, battery state and load management — the specification for the exact vehicle governs, and a voltage reading is interpreted against it, with temperature and conditions recorded. Warning-lamp or charge-system complaints are therefore electrical diagnoses (Chapter 3 methods) before they are alternator condemnations: belts, fuses, wiring, grounds and regulator control circuits all present identically at the dashboard.

**Starting: the starter motor.** A series-wound motor delivers high torque at low speed through reduction gearing. The solenoid performs two jobs: it slides the pinion into ring-gear mesh and closes heavy contacts feeding motor current. Slow cranking with dimming lamps implicates the whole budget of Worked Example 3.3 — battery state, cables, connections, grounds, then the motor itself — tested by voltage drops while cranking, not by starter replacement on suspicion. Click-without-crank implicates solenoid control circuits, terminals and battery capacity for the heavy contacts. Repeated extended cranking overheats the motor and flattens the battery; diagnose the budget properly and briefly.

### 3.7 Protection and switching: fuses and relays

A **fuse** sacrifices itself at a rated current to protect *wiring* from overheating and fire: the fuse rating is chosen for the cable, not the load's appetite. Replacing a blown fuse with a higher rating, wire, or foil defeats the protection and invites harness fires; a repeatedly blowing fuse is a short-circuit diagnosis awaiting proper testing (insulation damage, chafed loom, failed load), never a bigger fuse. A **fusible link** performs similar protection in heavy main feeds with slow-blow character. A **relay** uses a small, safely switched control current (coil side) to operate a high-current contact pair, letting a delicate dashboard switch command a starter solenoid, fan or lamp circuit without carrying its current; relays also enable control-unit switching of loads. Relay testing distinguishes coil circuit (control power, ground, command) from contact circuit (feed, output, load ground) — each tested loaded, per Section 3.9. Solid-state switching (transistors, smart power devices) performs relay-like functions inside control units without moving contacts, introducing diagnostic-tester territory covered in Chapters 4–5.

![Figure 3.2 — Generic wiring-diagram symbols. Symbol shapes vary by manufacturer; the legend in the exact vehicle's service information always governs.](figures/CH03_wiring_symbols.png)

### 3.8 Wiring diagrams, grounds and connectors

A wiring diagram is a map of intended current paths: power feeds (often unswitched battery feeds, ignition-switched feeds, or control-unit switched outputs), protection, switches and relays, loads, and the ground return that completes every circuit. Figure 3.2 introduces generic symbols; manufacturers vary shapes and conventions, so the diagram set for the exact vehicle — with its legend, connector views and component locations — is the only authority. Reading method: find the load, trace its power feed back to protection and source, trace its ground forward to the ground point, then identify the control path (switch, relay coil, or control unit output). Most “mystery” faults resolve once all three paths are visible on paper.

**Grounds deserve equal respect.** Vehicle body and engine metal form the return conductor for most circuits; a corroded, loose or painted-over ground point inserts series resistance exactly as Worked Example 3.2 models. Multiple ground points (engine-to-body straps, body-to-battery negatives, local splice grounds) each carry defined loads; shared-ground corrosion produces cross-circuit symptoms — a blower that affects dashboard lights, a brake lamp that brightens when indicators flash — that baffle parts-changers and delight voltage-drop testers. **Connectors and terminals** fail by corrosion (green-white deposits), pushed-back pins, spread terminals losing spring tension, and water ingress: inspect under load conditions and with the wiring diagram's pin identification, repair to specification with correct terminals and seals, and never pierce insulation for testing where a back-probe or breakout method exists. Harness routing must restore original clips and clearances; a repaired wire rubbing a body edge is tomorrow's short circuit.

### 3.9 Measurement: the multimeter and voltage-drop testing

The automotive multimeter measures voltage (parallel with the component, leads across the drop), current (in series with the circuit path, or by clamp over a conductor without breaking it), resistance/continuity (circuit de-energised and ideally isolated), and often frequency, duty cycle and diode drop. Rules that protect people and vehicles: use a meter and leads rated for the task with fused current inputs; know which jack each lead occupies before measuring current; never measure resistance or continuity on a live circuit or into a control unit unless the manufacturer explicitly directs it (meter test voltage can damage electronics and readings are meaningless powered); clamp meters measure current without circuit interruption and are preferred for starter and parasitic currents; and always confirm meter function on a known source (Chapter 1 zero/check habit) before condemning a vehicle system.

**Voltage-drop testing (the professional core skill).** With the circuit operating under load, measure the voltage consumed across each part of the path: source terminals, cables, connections, switch/relay contacts, load, and ground return. An ideal conductor drops ~0 V; significant drops localise unwanted resistance precisely because the current is real. Procedure for a power feed: red lead at the battery positive, black lead stepped along the feed path toward the load while it operates; any step showing drop locates the resistance between those two probe points. Mirror the procedure on the ground side from load ground terminal back to battery negative. Interpretation uses the manufacturer's limits for the exact system; as a learning orientation, drops are expected in millivolts-to-tenths across healthy cable runs and connections, while drops approaching a volt under load condemn the segment between the probes. The method's power is localisation: Worked Example 3.2's 1.4 V corrosion drop becomes a findable, fixable half-ohm at a named terminal instead of a mysterious dim lamp. **Continuity (beeper) testing is not a substitute**: an ohmmeter injects a tiny test current and will happily beep through a thread of surviving strands that collapses under load current. Continuity proves a path exists; only loaded voltage drop proves it can work.

**Parasitic drain testing (principle).** With the vehicle in its normal switched-off, locked, settled state per manufacturer sleep procedure, measure total drain (clamp meter or series meter by approved method), then isolate branches by fuse voltage-drop comparison (millivolt drop across each fuse reveals its branch current without disturbing modules' sleep states where the method is approved) or by fuse removal where the manual permits. Module sleep times, courtesy-lamp behaviour and aftermarket equipment all belong to the exact vehicle's data; the search pattern — total first, then branch isolation, then component confirmation — is universal.

### 3.10 Electronic components: foundations for Chapter 9

A **diode** conducts readily in one direction and blocks reverse current (identified by a forward voltage drop on diode test, direction-specific) — alternator rectification and warning-lamp protection depend on it. A **transistor** uses a small control signal to switch or amplify a larger current; control units switch injectors, coils, fans and solenoids this way, including pulse-width modulation (rapid on/off averaging) for proportional control. **Resistors** set currents and divide voltages for sensor references; **capacitors** smooth supplies and store charge; **sensors** (Chapter 9) convert physical quantities into voltages or resistances control units interpret, all referenced to clean power feeds and grounds. The Chapter 3 takeaway is architectural: control electronics are only as trustworthy as their power and ground integrity, which is why every Chapter 9 sensor complaint begins with the supply and ground checks taught here. Integrated circuits and modules are tested by specified input/output behaviour and diagnostic data (Chapter 4), never by internal probing.

#### Harness care and connector service in depth

Wiring harnesses are engineered flexible systems, not bundles of copper to be treated casually. Conductors flex with engine movement, expand with heat, and live beside exhausts, steering shafts and rotating belts; insulation ages, hardened by heat cycles and hacked by careless previous repairs. Professional harness care begins with routing discipline: every clip restored, every grommet seated, every loom clear of sharp edges, heat sources and moving parts, with the original separation between power cables and sensitive sensor wiring preserved where the design specifies it. A harness reinstalled “close enough” chafes silently for months and returns as an intermittent short — the most time-consuming electrical fault class precisely because the damage hides inside its own loom.

Connector service follows the same respect. Terminals are released with the correct extraction tools for that connector family, never with improvised picks that spread spring tension permanently; seals are inspected and renewed where specified; pin drag is checked with the correct test-pin method rather than by forcing a meter lead into the cavity. Corrosion is removed by approved cleaning methods and the underlying moisture path (failed seal, blocked drain, cracked conduit) is repaired, or the corrosion simply re-forms on schedule. Splices, where the manufacturer permits repair, are made with specified sealed methods — solder-and-seal or crimp-and-seal systems as directed — and never by twisting bare conductors inside tape, which oxidises into exactly the series resistance Worked Example 3.2 describes. Every connector disturbed during diagnosis is reseated fully, locks engaged, and its circuit retested under load before the vehicle leaves. The harness is the vehicle's nervous system; Chapter 3's measurements read it, and this craft preserves it.

### 3.11 Fault matrices

**No-crank / slow-crank:**

| Pattern | Hypotheses | Discriminating tests |
|---|---|---|
| Click once, lamps die | Battery capacity/terminals; heavy cable/ground drops | Loaded voltage drops across full cranking path |
| Clicks repeatedly | Solenoid control feed/ground; weak battery | Control-circuit voltage/current under command |
| Slow crank, lamps dim hard | State of charge; cable/ground resistance; starter drag | Battery test per manual; ground-path drop (Case 3.1) |
| Cranks normally, no start | Starter circuit healthy; fault elsewhere | Compression/fuel/spark chapters — do not keep cranking |

**No-charge / charging warning:**

| Pattern | Hypotheses | Tests |
|---|---|---|
| Lamp on, voltage at battery falls with loads | Belt slip/break; fuse/link; alternator/regulator; wiring drops | Belt/fuse/terminal inspection; loaded drops; output test per manual |
| Lamp flickers with vibration | Terminal/connector intermittence | Wiggle testing under measurement; terminal tension inspection |
| Voltage abnormally high (lamps flare) | Regulator control failure | Specified system-voltage procedure; do not just fit a battery |

**Repeated flat battery:** parasitic drain procedure (Section 3.9); charging-system verification; battery self-discharge/age test; short-trip duty assessment. Distinguish a battery *discharged by the vehicle* from a battery *failed internally* by testing after proper charging per manual.

### 3.12 Tools and equipment

| Tool | Chapter 3 use | Precaution |
|---|---|---|
| Automotive multimeter (fused, rated leads) | Voltage, drop, current, resistance, diode tests | Correct jacks; never resistance on live circuits |
| Current clamp (DC) | Starter, charging and parasitic currents without breaking circuits | Zero the clamp; conductor centred; sleep-state timing |
| Battery tester (conductance/load per manual) | State-of-health and cranking-capacity assessment | Method matches battery type; surface charge managed |
| Jumper cables / support supply | Controlled diagnostic support | Correct polarity sequence; rated cables; never smoke-test by sparks |
| Back-probes, breakout leads, fuse adapters | Non-damaging circuit access | Approved methods only; never pierce sealed connectors |
| Hydrometer | Serviceable-cell electrolyte checks only | Acid PPE; sealed batteries excluded |
| Terminal tools, dielectric compounds per manual | Connector service | Correct terminal tools; compounds only where specified |

### 3.13 Safety precautions

Beyond the Section 3.3 battery warning: charging batteries vent hydrogen — ventilate, no flames/sparks, eye protection; electrolyte is corrosive — gloves and eyewear, flush skin exposure with water and seek guidance; short-circuit currents heat tools and cables instantly — insulated tools, jewellery off, covers over adjacent positive terminals during work; fans and belts can start without warning on many vehicles — treat engine bays as live until proven off; never ground a live probe or bridge terminals to “test for spark” near fuel systems; hybrid/EV high-voltage systems (orange cabling) are outside this chapter's practical scope entirely — identification and referral only (Chapter 8). Airbag/SRS circuits store deployment energy: no resistance testing or probing of SRS components outside manufacturer procedures by qualified persons.

### 3.14 Manufacturer-specific limitations

Battery sizes, ratings and test methods; charging voltage strategies and lamp logic; starter current draws; fuse/relay assignments; module sleep times and normal drains; terminal torque values; connector types and repair methods — all are exact-vehicle data. This chapter teaches method and comparative reasoning; every specification applied at the bench comes from service information for the identified vehicle. Generic “typical” orientations in the text (for example conventional charging-voltage neighbourhoods) are labelled as orientations and never as pass/fail criteria.

### 3.15 Case Study 3.1 — The starter that was innocent (simulated)

**Vehicle background.** Fictionalised 2.0-litre manual saloon (“Vehicle E”), 7 years old (exercise data set; no real specification represented).
**Customer complaint.** “It cranks slower every week. The garage fitted a new starter last month and it's no better. Lamps dim badly when I turn the key.”
**History and observations.** Battery replaced 14 months ago. No-charge lamp absent. Terminals clean and tight on visual inspection.
**Diagnostic reasoning.** Prior starter renewal without improvement is evidence: the fault survived a major-component change, pointing at the shared cranking budget — battery state, heavy cables, connections, grounds — before motor theory. Dimming lamps under crank load confirm heavy voltage sag somewhere in the path.
**Tests and findings (simulated exercise data).** Rested battery voltage 12.55 V (exercise). During cranking: battery posts 10.8 V; at the starter motor's main terminal 10.1 V (0.7 V lost along the positive path — exercise value); at the engine block measured against battery negative, 9.9 V — a **0.9 V drop across the ground path** during cranking. The engine-to-body ground strap shows corrosion at its body fixing, hidden under its protective sleeve. Current-clamp cranking draw reads high-normal in the exercise data, consistent with a struggling motor fed poorly rather than a failed motor.
**Interpretation.** Series resistance in the ground return (Worked Example 3.2 at starter scale) starved the replacement starter exactly as it starved the original. The motor was innocent twice.
**Resolution.** In supervised workshop practice: disconnect battery negative, clean strap terminals and body/engine contact faces to bright metal (no grinding of painted specified faces beyond manual instruction), renew the strap hardware as specified (exercise setting: terminal torque to the case specification), reassemble, then repeat loaded drops: exercise retest shows ground-path drop reduced to the low-tenths range and positive-path drop similarly reduced after terminal attention, cranking speed normal, lamps recovering promptly. Road/start-after-start verification follows.
**Common mistakes exposed.** Condemning the starter by sound; “testing” grounds with a continuity beeper (Section 3.9); cleaning only visible terminal tops while the fault hid under a sleeve.
**Discussion questions.** 1) Which single measurement convicted the ground strap? 2) Why did lamps dimming support (not prove) the hypothesis? 3) What job-card record prevents the next starter being fitted on suspicion?

### 3.16 Case Study 3.2 — Flat every morning (simulated)

**Vehicle background.** Fictionalised small hatchback (“Vehicle F”), used for short daily trips (exercise data set).
**Customer complaint.** “Battery flat most mornings. Sometimes it jumps and drives fine all day.”
**History and observations.** Battery 3 years old, replaced once previously for the same complaint. No warning lamps. Charging voltage behaviour normal on a quick check (exercise: system voltage rises appropriately with engine running and loads applied).
**Diagnostic reasoning.** Pattern separates into three hypotheses: parasitic drain overnight; charging failure masked by short trips; battery internal failure/self-discharge. Each has a discriminating test before any part is condemned.
**Tests and findings (simulated exercise data).** After proper charging and rested-voltage check, battery tester (exercise values) passes the battery. Clamp-meter drain measurement following the manufacturer's sleep sequence (exercise procedure): total drain settles abnormally high in the exercise data at ~740 mA. Fuse voltage-drop isolation (approved method for this exercise vehicle) localises the drain to the interior-lamps branch. Inspection finds the glovebox lamp remaining fed — its switch plunger is not fully released with the compartment empty (exercise finding), holding the lamp circuit (and its control path) awake all night. Charging output and belt condition pass exercise checks.
**Interpretation.** A ~0.74 A overnight drain removes roughly 6–7 Ah across a 9-hour night — enough, repeatedly on short-trip duty, to flatten a healthy battery. The battery was the victim, twice replaced in the vehicle's history under the same unresolved cause.
**Resolution.** Supervised repair of the lamp switch/plunger circuit to specification, drain re-measured in the exercise retest at a small remaining value consistent with module sleep behaviour for this exercise vehicle, battery recharged and load-verified, customer advised on short-trip charge maintenance. In real practice sleep times, permitted drains and branch methods come from the exact vehicle's service information; disturbing module sleep by opening doors during measurement is itself a classic false-drain cause.
**Common mistakes exposed.** Replacing batteries serially; measuring drain before modules sleep; pulling fuses randomly (waking modules and corrupting the search); ignoring aftermarket accessories in the branch isolation.
**Discussion questions.** 1) Why measure total drain before isolating branches? 2) How does fuse-drop isolation avoid waking modules? 3) What customer advice addresses the short-trip element honestly?

# Part IV — Chapter 5: Fuel Injection Systems and Engine Performance

Chapter 5 contributes engine-management diagnostic evidence: sensor and actuator faults, fuel-trim and mixture reasoning, and supervised bench diagnostic method — the powertrain half of computerized diagnosis.

## Core reference text — Chapter 5 (source: BTS-TB-05)

### 5.1 Chapter overview

Every spark-ignition engine is, at heart, an air pump that burns a carefully measured ration of fuel. Chapter 4 taught how the control system *observes* the engine; this chapter teaches how it *feeds* the engine. Fuel injection replaced the carburetor because electronic metering can match fuel quantity to conditions thousands of times per minute with an accuracy no purely mechanical device could sustain across altitude, temperature, fuel blends and component ageing. Understanding that metering — how much air enters, how the computer converts air measurement into injector opening time, how fuel pressure and injector flow capacity limit the result, and where performance actually comes from — turns fuel-system diagnosis from guesswork about glamorous parts into arithmetic and pressure tests.

The chapter follows the fuel from tank to cylinder and the air from filter to valve, then treats the three quantities that govern everything else: the air–fuel ratio, injector pulse width and duty cycle, and the engine's breathing efficiency. Worked examples put numbers on each. Two simulated case studies — a lean surge traced to fuel starvation under load, and a rich rough idle traced to one leaking injector — show the Chapter 4 workflow applied to hardware. Throughout, generic teaching values are labelled as examples: real pressures, flows and pulse times are specified by each manufacturer for each engine, and the controlling source is always the service information for the exact vehicle.

### 5.2 Learning objectives

After studying this chapter you should be able to:

1. Explain why precise fuel metering matters for power, economy, emissions and catalyst survival.
2. Define stoichiometric ratio and lambda, and state the effects of mixtures richer and leaner than stoichiometric.
3. Describe the fuel path (tank, pump, filter, rail, regulator) and the air path (filter, meter, throttle, manifold) of a generic port-injection system.
4. Distinguish port fuel injection from gasoline direct injection in metering location and pressure regime (generic terms only).
5. Explain injector pulse width and duty cycle, and calculate both from engine speed and pulse time.
6. Estimate fuel demand from power and brake-specific fuel consumption, and check injector capacity against it.
7. Relate airflow, volumetric efficiency and air–fuel ratio in a single calculation.
8. Interpret fuel-trim evidence on the fuel side: single-cylinder, idle-worst and load-worst patterns.
9. Apply safe fuel-system practices: depressurization, fire prevention and pressure-specific cautions.
10. Identify the performance limits set by knock, breathing and calibration integrity, without overstating what bolt-on parts can do.
11. Discriminate fuel-delivery faults (pressure versus volume) with measured tests.
12. State which values in this chapter are teaching examples and where exact-vehicle values come from.

### 5.3 Key technical terminology

| Term | Meaning | Workshop example |
|---|---|---|
| Air–fuel ratio (AFR) | Mass of air divided by mass of fuel in the charge | ≈14.7 : 1 stoichiometric for petrol (generic teaching value) |
| Lambda (λ) | Actual AFR divided by stoichiometric AFR | λ = 1.00 at stoichiometric; λ > 1 lean, λ < 1 rich |
| Stoichiometric ratio | Chemically complete-burn ratio for a given fuel | ≈14.7 : 1 by mass for petrol; lower for ethanol blends |
| Fuel rail | Pressurized distribution pipe feeding every injector | Rail pressure sensor feedback on many systems |
| Injector | Solenoid-operated valve spraying metered fuel | One leaking injector fouls one spark plug (Case 5.2) |
| Pulse width | Injector opening time for one injection event | A few ms at idle; many ms at full load (examples) |
| Duty cycle | Pulse-open time as a percentage of cycle time | 15% cruise vs 80% full load in Worked Example 5.1 |
| Volumetric efficiency | Actual air charge vs swept volume | 85% used as a teaching example in Worked Example 5.3 |
| MAF sensor | Measures air mass flow into the engine | Primary fueling input on many engines |
| MAP sensor | Measures manifold absolute pressure | Air charge inferred with speed/temperature corrections |
| Fuel trim | ECU correction to base fueling from oxygen-sensor feedback | Positive = adding fuel; see Chapter 4 |
| Dead time | Opening/closing delay before fuel actually flows | Effective pulse = commanded pulse minus dead time |
| BSFC | Fuel consumed per unit power (g/kWh) | 270 g/kWh teaching example in Worked Example 5.2 |
| Knock | Abnormal combustion from overly rapid end-gas burning | Limits boost and spark advance; damages engines if uncontrolled |

### 5.4 Foundational concepts: why metering accuracy rules everything

A gasoline engine does not burn liquid fuel; it burns a vaporized, mixed charge of fuel droplets, vapor and air. Too little fuel and the misfire threshold approaches — the mixture cannot sustain flame reliably, torque falls, exhaust oxygen rises and unburned hydrocarbons escape. Too much fuel and oxygen is wasted, plugs foul, oil dilutes, the catalyst overheats from oxidizing the surplus, and power eventually falls too. Between those cliffs lies a narrow band where the three-way catalyst can simultaneously oxidize carbon monoxide and hydrocarbons and reduce nitrogen oxides: very close to stoichiometric. That is why closed-loop fuel control (Chapter 4) holds the mixture hovering around λ = 1.00 under cruise conditions, and why departures from it — commanded rich for component protection or power at full load, commanded lean at some light-load calibrations — are deliberate, time-limited exceptions rather than accidents.

The stoichiometric ratio itself is a property of the fuel, not the engine. For typical petrol the textbook value is approximately 14.7 parts air to 1 part fuel by mass. Ethanol contains oxygen within its own molecules, so blends need proportionally less air: an ethanol-rich blend's stoichiometric ratio is much lower, which is precisely why flex-fuel-capable systems must detect or be told the blend before their fueling arithmetic makes sense (Section 5.19). Lambda normalizes all of this: λ = 1.00 always means "exactly enough air for this fuel," whatever the fuel is. Technicians who think in lambda stop being confused when a scan tool reports a wideband sensor's λ directly instead of a switching voltage.

| Mixture | Power tendency | Fuel economy tendency | Exhaust/emissions tendency |
|---|---|---|---|
| Lean (λ > 1) | Falls as lean limit approaches; misfire risk | Best near the lean side stable point (calibration-dependent) | Lower CO; HC rises sharply with misfire; NOx peaks near slight-lean/rich-of-lean region |
| Stoichiometric (λ = 1.00) | Moderate (typically a few percent below best-power richness) | Good; required for three-way catalyst window | All three regulated pollutants controllable by catalyst |
| Rich (λ < 1) | Best power typically slightly rich of stoichiometric | Poor — fuel wasted, dilution and fouling | High CO and HC; catalyst overheats if sustained with oxygen |

Two lessons follow. First, "more fuel" is not "more power" beyond a small margin — and chronic overfueling destroys catalysts and plugs while achieving nothing. Second, fuel trims (Chapter 4) are the control system's running commentary on metering accuracy: persistent large corrections mean something in the *measurement or delivery chain* — air leaks, meter drift, pressure or volume faults, injector imbalance — has shifted the delivered mixture away from the commanded one. The technician's job is to find which link shifted, not to reset the commentary.

![Figure 5.1 — Generic port fuel-injection layout: fuel path through filter and rail to injectors spraying into the manifold ports; air path through filter, MAF sensor and throttle; ECU dashed control lines (generic schematic, not to scale)](figures/CH05_fuel_system.png)

### 5.5 Worked examples

**Worked Example 5.1 — Cycle time and duty cycle.** A four-cylinder four-stroke engine runs at 3,000 rpm. Each cylinder completes one cycle (intake, compression, power, exhaust) every two revolutions. Revolution time = 60 s ÷ 3,000 = 0.020 s = 20 ms, so one cylinder's cycle time = 2 × 20 = **40 ms**. Suppose the ECU commands a 6 ms pulse at light cruise: duty cycle = 6 ÷ 40 × 100 = **15%**. At full load the same engine might command 32 ms: duty = 32 ÷ 40 = **80%**. *Interpretation:* duty cycle is meaningless without speed — the same 6 ms pulse is 15% at 3,000 rpm but only 7.5% at 1,500 rpm (cycle 80 ms). Engineers also keep full-load duty below 100% with margin, because an injector held open continuously cannot meter at all (Section 5.8).

**Worked Example 5.2 — Fuel demand and injector capacity.** *(All values are generic teaching examples.)* An engine produces 100 kW at full load with a brake-specific fuel consumption of 270 g/kWh. Fuel use = 100 × 270 = 27,000 g/h = **27 kg/h**. At a petrol density of about 0.74 kg/L, that is 27 ÷ 0.74 ≈ **36.5 L/h ≈ 608 cm³/min** in total. Across four injectors, the average is **152 cm³/min per injector**. Injectors are rated at 100% duty, so to deliver that average at a prudent maximum duty of 80%, each injector must flow at least 152 ÷ 0.80 = **190 cm³/min** at rail pressure. *Interpretation:* if the fitted injectors flow less, the engine cannot reach the assumed power at that fuel quality no matter what else is changed — capacity arithmetic precedes modification opinions.

**Worked Example 5.3 — Airflow and mixture cross-check.** *(Generic teaching example.)* A four-stroke engine intakes once per cylinder per two revolutions, so it draws on average half its displacement per revolution. A 2.0-litre engine at 3,000 rpm with volumetric efficiency 85% therefore draws 2.0 × 0.85 ÷ 2 = 0.85 L per revolution; at 50 rev/s that is 42.5 L/s = **2.55 m³/min**. At an air density of 1.2 kg/m³ the mass flow is ≈3.06 kg/min ≈ **184 kg/h**. At stoichiometric 14.7 : 1, fuel required = 184 ÷ 14.7 ≈ **12.5 kg/h** — about 46 kW at Worked Example 5.2's example consumption rate, a plausible mid-speed operating point. At 6,000 rpm with the same example breathing, airflow and fuel demand roughly double (≈25 kg/h, ≈93 kW), approaching Worked Example 5.2's 100 kW full-load scenario. *Interpretation:* air measurement, fuel delivery and power figures must agree within a few percent at the *same* speed and load; when a measured airflow implies far more fuel than the rail can deliver (or vice versa), the disagreement itself localizes the fault family — and capacity is always judged at peak breathing (highest speed × load), never at cruise.

### 5.6 Fuel delivery: from tank to rail

The electric pump — in-tank on most modern vehicles, which conveniently cools it in fuel — lifts fuel through a strainer and filter to the rail. The filter's job is not optional cleanliness: injector orifices are tiny, and a single particle can unbalance or stick a pintle. Rail pressure is set either by a mechanical regulator (return-type systems spill surplus fuel back to the tank; vacuum-referenced variants modulate pressure with manifold vacuum) or electronically (returnless systems place regulation at the pump or use pump-speed control, deleting the return line). In both architectures the rail's other job is damping: pulsations from the pump and injector events must not reach the injectors as pressure waves, or metering repeatability suffers.

Port-injection (PFI) rail pressures sit in the "few hundred kilopascal" region on typical teaching examples (roughly 3–4 bar is a commonly encountered order of magnitude — exact values are manufacturer-specific and must never be assumed). Gasoline direct injection (GDI) adds a cam-driven high-pressure pump and multiplies rail pressure into the megapascal region, because fuel must atomize against cylinder pressure during the injection window. The professional consequence is a discipline boundary, not a number: PFI lines are opened only after depressurization (Section 5.13), while GDI high-pressure lines demand trained personnel, correct tooling and the exact manufacturer's procedure — this textbook intentionally states no GDI service pressures or procedures beyond that boundary.

Modern in-tank modules commonly combine the pump, strainer sock, fuel-level sender and (on returnless designs) the pressure regulator in one serviceable unit, which is why module-level diagnosis follows Chapter 3's loaded voltage-drop discipline: a pump starved by corroded terminals or a tired ground delivers low volume while still producing plausible static pressure. Fuel quality is part of delivery health too — water contamination, microbial growth in long-stored fuel, and debris from a deteriorating tank can restrict strainers and bias injectors, leaving evidence (discolored filter contents, rust flecks) that a blind parts swap would discard. Record what the removed filter and fuel actually looked like; contaminated systems recur until the source is addressed.

> **Shop practice — static pressure is a weak test.** A pump can hold respectable pressure against a closed gauge yet fail to deliver volume when demand rises. Fuel starvation under load (Case 5.1) hides behind a normal idle pressure reading. Where the manufacturer specifies a flow/volume test it outranks a static pressure snapshot; where only pressure is specified, test it *under demand conditions* the procedure allows, and record conditions with the value (Chapter 4 discipline).

### 5.7 Air metering and throttle control

The ECU cannot command fuel it cannot predict air for, because in a port-injected engine the fuel must roughly match air that has not yet reached the cylinder. Two measurement philosophies dominate. Mass-airflow (MAF) systems measure incoming air mass directly (hot-film/hot-wire elements across whom passing air cools a heated element in proportion to mass flow) — accurate across altitude and intake modification, but vulnerable to contamination and to unmetered air entering downstream. Manifold-absolute-pressure (MAP) systems measure manifold pressure and compute air charge from pressure, engine speed, temperature and a volumetric-efficiency model stored in calibration — blind to intake leaks' effect on *measured* flow in the same way, but dependent on model correctness. Either way, intake-air temperature and barometric pressure corrections keep density honest.

The throttle sets the ceiling on air entry. Cable throttles link pedal to butterfly directly; electronic throttle control (drive-by-wire) inserts the ECU as a supervisor that arbitrates driver demand against stability, cruise, idle and emissions strategies. For diagnosis the practical points are three: an electronic throttle that defaults or sticks is a safety-relevant fault to be handled by procedure, never forced; airflow *restrictions* (clogged filter, crushed intake duct) starve the engine exactly like fuel starvation does, so "lean under load" investigations must check the air side with the same rigor as the fuel side; and volumetric efficiency is not a fixed engine constant — it varies with speed, load, valve timing strategy and intake/exhaust condition, which is why Worked Example 5.3 labels its 85% as an example for one operating point.

### 5.8 Injectors and pulse-width control

An injector is a fast solenoid valve: energizing the coil lifts a needle or pintle against spring and fuel-pressure forces, opening calibrated orifices for exactly the commanded duration. Fuel quantity per event is therefore pressure-dependent flow rate × effective open time. Effective open time is commanded pulse minus dead time — the milliseconds lost to coil inductance, needle travel and closing delay, which the ECU compensates by adding an offset to every pulse. At very short pulses (idle on small engines) dead time is a large fraction of the total, which is why injector characterization matters and why replacing injectors with a different type without calibration support corrupts idle fueling first.

Figure 5.2 shows the metering principle. Note what duty cycle protects: at 100% the injector never closes, atomization quality and per-event control vanish, and the ECU loses authority. Healthy calibrations reserve headroom, which is why Worked Example 5.2 sizes injectors at 80% maximum duty. Sequential (in-cylinder-timed) injection fires each injector once per cycle synchronized to its cylinder; older batch/group schemes fired several together — simpler, slightly less refined, and a reason idle quality and emissions improved as sequential control became universal. Balance between injectors matters as much as total flow: one injector flowing 15% low creates one lean cylinder that global fuel trims cannot fix, leaving a signature — a single-cylinder misfire or plug reading different from its neighbors — that Case 5.2's mirror image (one injector over-delivering) demonstrates from the rich side.

Deposits alter spray shape before they alter total flow, so two injectors with equal bench flow can still fuel their cylinders differently in the port — one atomizing cleanly, the other dribbling onto the port wall where it arrives late and unevenly across the cycle. The feedback system sees only the bank average (Chapter 4), so deposit-driven imbalance hides inside plausible global trims until a plug reads differently or a cylinder-contribution test exposes it. Cleaning is therefore a measured intervention with before/after flow and balance evidence, not a ritual: the manufacturer position for the exact injector type governs method and chemicals, and some units are service-replace-only.

![Figure 5.2 — Injector pulse width at idle versus high load (illustrative pulses; real values are engine- and condition-specific)](figures/CH05_injector_pulse.png)

### 5.9 Fuel trims revisited on the fuel side

Chapter 4 established that trims are corrections, not verdicts. On the fuel side they become a map of *where* metering has gone wrong. A single leaking or over-delivering injector drives the affected bank rich: negative trims on that bank only, one fouled plug, and — if the leak continues after shutdown — rail pressure bleeding down toward a flooded hot restart. A single weak injector does the opposite on one cylinder. Global (all-cylinder) idle-worst positive trims that normalize with speed point at unmetered air (Chapter 4 pattern); global load-worst positive trims point at delivery capacity — pump volume, filter restriction, kinked line, or a meter under-reading airflow — because demand, not leakage, scales with load. The discriminating habit is identical to Chapter 4's: change one variable (load, speed, temperature), watch which evidence moves, and let the pattern name the family before any part is touched.

| Feature | Port fuel injection (PFI) | Gasoline direct injection (GDI) |
|---|---|---|
| Injector location | Intake port, upstream of intake valve | In the cylinder head, spraying into the chamber |
| Fuel pressure regime | Low: a few hundred kPa (generic order) | High: megapascal region (generic order) |
| Homogenization aid | Port turbulence and valve heating aid vaporization | Spray targeting + in-cylinder motion; timing flexibility |
| Known generic issues | Deposit build-up at injector tip affecting spray | Intake-valve carbon (no port fuel washing), dilution if mis-serviced |
| Service discipline boundary | Depressurize, then open lines per procedure | High-pressure system: trained personnel + exact procedure only |

### 5.10 Performance: where power really comes from

Power is airflow × fueling accuracy × conversion efficiency, bounded by knock. Breathing improvements (less restrictive intake/exhaust, better valve events) raise volumetric efficiency; forced induction raises charge density. But every extra kilogram of air demands its proportional fuel within injector and pump capacity (Worked Example 5.2), spark timing must respect the knock limit for the fuel and chamber temperatures actually present, and the catalyst and oxygen sensors impose their own operating windows. This is why serious performance work is an integrated calibration exercise: hardware that moves the engine away from its calibrated breathing model without matching software produces faults, not speed — and mixture changes that defeat emissions controls are unlawful in many jurisdictions and destructive everywhere.

Altitude and temperature reduce air density and therefore power and airflow-proportional fueling together; a healthy closed-loop system compensates automatically, which is one reason MAF-based fueling holds mixture accuracy where a purely mechanical system could not. For the workshop, the transferable skill is plausibility: measured airflow, commanded pulse, fuel pressure/delivery and resulting torque behavior must tell one consistent story (Worked Example 5.3). When they do not, the inconsistency is the diagnosis's starting point.

Reading the torque and power curves from Chapter 2 beside fuel data completes the picture. Torque peaks where breathing and combustion efficiency together are best; power keeps rising while torque holds at speed. A fuel-side fault rarely respects those curves politely: volume starvation bites hardest at high airflow demand (high speed *and* load), a leaking injector corrupts low-airflow idle first, and a restriction in the intake tract mimics both by capping the air the fuel is trying to match. Plotting commanded pulse width against measured airflow — pulse should climb smoothly with air mass per cycle — exposes steps, plateaus and saturations that single readings conceal, and it gives the customer-facing explanation ('the engine asks for more fuel than the supply can deliver at highway load, and here is the trace') that turns an estimate into evidence.

### 5.11 Fault matrices

| Pattern | Likely family | Discriminating test |
|---|---|---|
| Lean surge/hesitation growing with load; positive trims load-worst | Fuel volume starvation or airflow-meter under-reading | Fuel pressure *and* flow under load per procedure; MAF plausibility vs MAP/speed model |
| Rough rich idle, one fouled plug, bank-negative trims | One over-delivering/leaking injector | Injector balance/leak-down test per procedure; rail pressure decay after shutdown |
| Single-cylinder misfire, others normal | Dead/weak injector, ignition or compression on that cylinder | Swap/isolate by procedure; injector pulse and resistance checks; then Chapter 2/4 sequence |
| Hard hot restart, long crank after heat soak | Pressure bleed-down (leaking injector/regulator/check valve) | Rail pressure decay test; plug reading for fuel fouling |
| No-start, no rail pressure | Pump supply, relay/fuse, wiring, pump itself | Voltage at pump under load (Chapter 3 drop method); pressure/flow per procedure |
| Normal idle, power loss with clean exhaust evidence | Restricted intake/airflow or exhaust back-pressure | Intake inspection; back-pressure test where specified; airflow plausibility |

### 5.12 Tools and equipment

| Tool/equipment | Use in this chapter | Boundary |
|---|---|---|
| Scan tool with live data/graphing | Pulse width, trims, MAF/MAP plausibility (Chapter 4 skills) | Record conditions; commanded ≠ delivered |
| Fuel pressure gauge kit (correct adapters) | Rail pressure at rest, idle and under specified load | Depressurize before disconnecting; catch fuel safely |
| Fuel flow/volume test gear (where specified) | Volume delivery — the test static pressure cannot replace | Use manufacturer-specified method only |
| Multimeter + clamp meter | Pump voltage-drop and current draw (Chapter 3 methods) | Live-circuit resistance prohibited (Ch. 3) |
| Injector test equipment (service/balance) | Flow balance and leak-down assessment | Follow procedures; match sets/calibration rules per manufacturer |
| PPE, eye protection, suitable extinguisher | Fuel work fire and spray precautions | No ignition sources; ventilation |

### 5.13 Safety precautions

> **Warning — fuel fire, spray and pressure.** Petrol and its vapor ignite readily and burn invisibly in bright light. Relieve fuel pressure by the manufacturer's specified method before loosening any line; expect sprayed fuel even after shutdown on systems that retain pressure; keep a suitable extinguisher at hand, eliminate sparks and smoking materials, protect eyes against pressurized spray, and keep fuel off hot surfaces and skin. Disconnecting the battery does not depressurize a rail. Gasoline-direct-injection high-pressure circuits are a trained-personnel-only boundary in this programme: no line is opened on the basis of this chapter.

Work in ventilated areas; soak up spills with approved materials and dispose of fuel-soaked waste as hazardous waste per local rules. Hot engines burn — exhaust components and recently run parts demand respect during pressure tests. The same discipline that protects the technician protects the diagnosis: an uncontrolled fuel spray is also destroyed evidence.

### 5.14 Manufacturer-specific limitations

No fuel pressure, injector flow rate, pulse time, duty limit or cleaning method in this chapter is a service specification; each is either a labelled teaching example or an order-of-magnitude orientation. Exact values, adapters, depressurization methods, injector coding/matching rules (some systems calibrate per-injector correction codes — always confirm for the exact vehicle), and blend-compatibility limits (notably higher ethanol blends and older fuel-system materials) come only from the vehicle manufacturer's service information. Ultraviolet-dye "miracle" cleaners, flush chemicals and ultrasonic baths each have manufacturer positions that vary; none is endorsed here generically. Performance modifications alter every assumption in Worked Examples 5.1–5.3 and require matching calibration and legality checks; a textbook cannot authorize them.

### 5.15 Case Study 5.1 — Lean surge under load (simulated)

**Complaint.** A port-injected sedan hesitates and surges when accelerating onto a highway, worse with air conditioning on; idle and gentle cruising feel normal. **Evidence pack (simulated).** No stored codes; long-term trims +6% at idle but +19% under load (positive = ECU adding fuel); rail pressure 310 kPa at idle (within the case's service range) falling to 190 kPa during a loaded road test with the gauge teed in per procedure; airflow plausible against the speed/load model. **Reasoning.** Chapter 4's pattern table: load-worst lean correction = delivery capacity family. Air-side plausibility is intact, ruling the meter down the list. Static pressure misled nobody who tested under demand: the pump was making pressure but not volume — classic for a restricted filter on this simulated vehicle, confirmed when the removed filter (service item, long overdue) showed heavy contamination and flow through a known-good filter restored loaded pressure to specification range. Filter replaced, loaded pressure and trims retested (trims settled near +4% both conditions), road test clean. **Lesson.** "Normal pressure" at idle is the beginning of a fuel-delivery test, not the end; volume under load is the discriminating variable, and it was measured before any pump was condemned.

### 5.16 Case Study 5.2 — Rich idle and the flooded plug (simulated)

**Complaint.** The same class of vehicle idles roughly, smells of fuel, and is hard to restart hot, though cold starts are acceptable. **Evidence pack (simulated).** Bank trims strongly negative at idle (−14% total), improving only slightly with speed; one spark plug fuel-fouled while its neighbors read normal; rail pressure decays rapidly after key-off (pressure-hold failure in this simulated case); no misfire code yet, but cylinder-contribution data show the fouled cylinder dragging. **Reasoning.** One cylinder rich with global feedback trying to compensate: negative trims on the bank, single-plug fouling, and pressure decay after shutdown point at one injector leaking fuel continuously — delivering fuel at idle that should not exist, and flooding the port during hot soak. A per-procedure injector leak/balance test isolated the unit; it was replaced (as a matched service action per the case's procedure) and trims, plug appearance and pressure-hold all normalized; hot restart verified under the original heat-soak conditions. **Lesson.** Injector faults are per-cylinder evidence first and global-trim evidence second; reading plugs and pressure decay found in minutes what shotgun injector-set replacement would also have "fixed" at several times the cost and none of the certainty.

## Diagnostic workflow at a glance (Chapters 3, 4 and 10 method)

1. **Prove the complaint.** Record the symptom verbatim, confirm it, note conditions (temperature, load, timing). No tests before the complaint is proven real and described.
2. **Identify the circuit/system.** From the diagram/community data: components, connectors, power/ground paths, control units involved.
3. **Plan the test order.** Cheapest, safest, most informative first; write the plan before measuring.
4. **Measure deliberately.** Correct instrument, jacks, range, test points and reference; value + unit + instrument + test point on every record.
5. **Compare against datum.** Specification, known-good pattern, or calculated expectation — stated before the verdict.
6. **Conclude from evidence.** The conclusion cites the measurement that proves it; contradictory evidence is investigated, never averaged away.
7. **Fix, then verify.** Clear the fault, re-run the proving test under the original conditions, and close the feedback loop in the record.
8. **Document and hand over.** Symptom, tests in order, results, conclusion, fix, verification — plus, for digital/ADAS concerns, the boundary record: recognised, protected, referred.


## Symptom index — fault tables harvested from Chapters 4, 5, 7 and 10

Selected fault/symptom tables re-presented for bench reference. Diagnosis still follows the chapter methods: prove the complaint, test in order, conclude from evidence.

### From Chapter 5 — Fuel Injection Systems and Engine Performance

| Pattern | Likely family | Discriminating test |
|---|---|---|
| Lean surge/hesitation growing with load; positive trims load-worst | Fuel volume starvation or airflow-meter under-reading | Fuel pressure *and* flow under load per procedure; MAF plausibility vs MAP/speed model |
| Rough rich idle, one fouled plug, bank-negative trims | One over-delivering/leaking injector | Injector balance/leak-down test per procedure; rail pressure decay after shutdown |
| Single-cylinder misfire, others normal | Dead/weak injector, ignition or compression on that cylinder | Swap/isolate by procedure; injector pulse and resistance checks; then Chapter 2/4 sequence |
| Hard hot restart, long crank after heat soak | Pressure bleed-down (leaking injector/regulator/check valve) | Rail pressure decay test; plug reading for fuel fouling |
| No-start, no rail pressure | Pump supply, relay/fuse, wiring, pump itself | Voltage at pump under load (Chapter 3 drop method); pressure/flow per procedure |
| Normal idle, power loss with clean exhaust evidence | Restricted intake/airflow or exhaust back-pressure | Intake inspection; back-pressure test where specified; airflow plausibility |

### From Chapter 7 — Braking, Steering and Suspension Systems

| Pattern | Likely family | Discriminating test |
|---|---|---|
| Spongy/long pedal, level correct | Air in hydraulics or flexible hoses ballooning | Pedal-height comparison; bleeding per procedure; hose inspection under pressure |
| Pulls to one side under braking | Uneven friction, sticking caliper/slide, collapsed hose liner | Pad/disc inspection both sides; wheel temperatures after braking; hose restriction check |
| Squeal, grind or scraping | Worn pads/shoes, debris, glazed friction surfaces | Strip inspection; wear-indicator evidence; disc scoring measurement |
| Pulsation in pedal/steering under braking | Disc thickness variation or runout | Dial-indicator runout/thickness measurement vs manufacturer limits |
| Drags/hot wheel after release | Caliper piston/slide seized; hose one-way restriction | Wheel-off spin resistance; compare both sides; hose flow evidence |
| Wander, loose on-center feel | Worn joints/bushings; toe/caster drift | Play check at joints (lever); alignment measurement after play repair |
| Inner/outer edge tyre wear, feathering | Camber/toe out of specification; worn joints/bearings | Tread-depth mapping; joint play; alignment angles vs specification |
| Bounce persists over bumps; nose-dive exaggerated | Worn/weak damper(s) | Damper physical inspection (leak, damage); comparative bounce/road test per procedure |
| Clunk over bumps or on brake application | Bushings, links, loose caliper/guide pins, mounts | Lever/pry inspection; torque/security checks per procedure |

### From Chapter 10 — AI and Digital Tools in Automotive Repairs

| Symptom | Likely family | Discriminating test (generic) |
|---|---|---|
| Lamp absent, functions suspect | Sensors damaged/suppressed, never calibrated | Sensor/mount/power inspection; calibration status audit |
| Calibration 'completed', behavior wrong | Procedure conditions violated (alignment, height, environment) | Procedure-conformance review; refer/prove per manufacturer |
| Many ADAS warnings together | One shared sensor or common power/ground fault | Shared-sensor audit (Figure 10.1 logic) before module verdicts |
| Tool recommends a part, tests disagree | Wrong library/identity, or evidence skipped | Identity verification; loaded circuit tests (Ch. 9) |
| AI answer contradicts measurements | Fabrication or false premise | Vehicle evidence wins; verify against manufacturer data |
| Fault 'fixed itself' between visits | OTA update or adaptation change | Version/history audit; post-change verification |
| Remote session blames a module | Remote hypothesis, local circuit untested | Loaded tests on site before any module verdict |
| Customer data complaint | Undisclosed logging/sharing practice | Privacy review (§10.14); workshop disclosure audit |

# Consolidated glossary — terms used in this volume

| Term | Working meaning (chapter terminology section) | Source |
|---|---|---|
| OBD / OBD-II | Onboard diagnostics; the standardized second generation | Chapter 4 |
| DTC | Diagnostic trouble code stored by a control unit | Chapter 4 |
| Freeze frame | Operating snapshot stored when a fault is detected | Chapter 4 |
| Live data (PID) | Real-time values reported by control units | Chapter 4 |
| Readiness monitor | A completed self-test result for a monitored system | Chapter 4 |
| MIL | Malfunction indicator lamp ("check engine") | Chapter 4 |
| Pending code | Fault detected once; confirmation criteria incomplete | Chapter 4 |
| Fuel trim | ECU's percentage correction to calculated fuel delivery | Chapter 4 |
| Generic code | Standardized definition across manufacturers | Chapter 4 |
| Manufacturer-specific code | Maker-defined extension beyond generic set | Chapter 4 |
| Enhanced scan tool | Tool accessing manufacturer systems beyond generic OBD-II | Chapter 4 |
| Drive cycle | Operating pattern allowing monitors to run | Chapter 4 |
| Mode (service) | Standardized diagnostic request type (e.g. Mode 01 live data, Mode 03 stored codes in SAE J1979 terminology) | Chapter 4 |
| CAN | Controller Area Network vehicle communication bus | Chapter 4 |
| Freeze-frame honesty | Recorded evidence destroyed by premature clearing | Chapter 4 |
| ADAS | Advanced driver assistance systems — sensing/computing/actuation functions supporting a supervising driver. | Chapter 10 |
| Calibration | Manufacturer-procedure re-establishment of a sensor's measurement frame against specified references and conditions. | Chapter 10 |
| Fusion (sensor) | Combination of independent sensor sources into a joint estimate, with disagreement degrading confidence. | Chapter 10 |
| Telematics | Vehicle-embedded remote reporting of location, health and event data. | Chapter 10 |
| Over-the-air (OTA) update | Software delivered remotely (or via controlled channels) changing vehicle behavior without mechanical work. | Chapter 10 |
| Data logging | Timestamped recording of vehicle parameters under defined conditions for diagnostic evidence. | Chapter 10 |
| Fabrication (AI) | Fluent generation of incorrect statements presented without uncertainty cues. | Chapter 10 |
| Voltage (volt, V) | Electrical pressure/potential difference between two points | Chapter 3 |
| Current (ampere, A) | Flow of charge through a circuit | Chapter 3 |
| Resistance (ohm, Ω) | Opposition to current flow | Chapter 3 |
| Power (watt, W) | Rate of electrical energy conversion, P = V × I | Chapter 3 |
| Circuit | Complete loop of source, load and conductors | Chapter 3 |
| Series connection | Components share one current path; voltage divides | Chapter 3 |
| Parallel connection | Components share voltage; currents add | Chapter 3 |
| Load | Device converting electricity to work/light/heat/motion | Chapter 3 |
| Ground (earth) | Return path, usually to the chassis/body and battery negative | Chapter 3 |
| Voltage drop | Voltage consumed across a resistance in a live circuit | Chapter 3 |
| Parasitic drain | Current drawn with everything switched off | Chapter 3 |
| Duty cycle / PWM | Rapid switching averaging full on/off pulses | Chapter 3 |
| Rectification | Converting alternating current to direct current | Chapter 3 |
| Continuity | Unbroken electrical path (beep test) | Chapter 3 |
| State of charge | Battery charge level relative to full | Chapter 3 |
| Cranking capacity | Battery ability to deliver starter current | Chapter 3 |
| Air–fuel ratio (AFR) | Mass of air divided by mass of fuel in the charge | Chapter 5 |
| Lambda (λ) | Actual AFR divided by stoichiometric AFR | Chapter 5 |
| Stoichiometric ratio | Chemically complete-burn ratio for a given fuel | Chapter 5 |
| Fuel rail | Pressurized distribution pipe feeding every injector | Chapter 5 |
| Injector | Solenoid-operated valve spraying metered fuel | Chapter 5 |
| Pulse width | Injector opening time for one injection event | Chapter 5 |
| Duty cycle | Pulse-open time as a percentage of cycle time | Chapter 5 |
| Volumetric efficiency | Actual air charge vs swept volume | Chapter 5 |
| MAF sensor | Measures air mass flow into the engine | Chapter 5 |
| MAP sensor | Measures manifold absolute pressure | Chapter 5 |
| Dead time | Opening/closing delay before fuel actually flows | Chapter 5 |
| BSFC | Fuel consumed per unit power (g/kWh) | Chapter 5 |
| Knock | Abnormal combustion from overly rapid end-gas burning | Chapter 5 |

# References — unified

### References as printed in Chapter 4

- SAE J1979. *E/E Diagnostic Test Modes*. SAE International. (Standardized diagnostic services/modes.)
- SAE J2012. *Diagnostic Trouble Code Definitions*. SAE International. (Generic DTC definitions.)
- ISO 15031 series. *Road vehicles — Communication between vehicle and external test equipment for emissions-related diagnostics*. International Organization for Standardization. (OBD communication framework.)
- Halderman, J. D. *Automotive Technology: Principles, Diagnosis, and Repair*. Pearson. (OBD-II systems and diagnostic procedure.)
- Erjavec, J. *Automotive Technology: A Systems Approach*. Cengage Learning. (Computerized diagnostics service methods.)
- Duffy, J. *Modern Automotive Technology*. Goodheart-Willcox. (Onboard diagnostics and scan-tool practice.)
- Manufacturer service information for the exact vehicle — controlling source for code definitions beyond the generic set, enabling conditions, drive cycles and test procedures.

> **Chapter status.** Draft v0.1 for qualified specialist review. All screen/freeze-frame/case values are simulated and labelled; generic code meanings are orientation guidance pending exact-vehicle confirmation.

---

*End of Chapter 4 (BTS-TB-04 v0.1). Companion workbook: Unit 04. Companion presentation/video: DAY04.*

### References as printed in Chapter 10

Listed sources are background and authority classes. Model-specific manufacturer information controls every procedure, dimension and value and is deliberately not reproduced in this textbook.

1. Robert Bosch GmbH, *Automotive Handbook* (current edition) — general background on sensors, networks and assistance systems.
2. Vehicle-manufacturer service, diagnostic, calibration and software information for the specific vehicle — the controlling authority cited throughout this programme.
3. SAE J3016-class driving-automation terminology and ISO/SAE 21434-class cybersecurity engineering concepts (current editions) — terminology and risk-framework background.
4. Professional-body guidance on ADAS calibration competence, facility requirements and technician authorization (current editions) — competence-boundary background.
5. Data-protection authority guidance on connected-vehicle and location data — privacy-duty background for workshop practice.
6. Programme documents BTS-PM-001 to BTS-PM-005 — production plan, deliverables manifest, curriculum map, design system and checkpoint log, including approvals item A11 (AI-use rules) and review holds R1–R2.

*End of Chapter 10 — DRAFT_FOR_REVIEW. ADAS calibration, update and cybersecurity procedures are manufacturer-specific; this chapter teaches recognition, protection, referral and verification duties only.*

### References as printed in Chapter 3

- Halderman, J. D. *Automotive Technology: Principles, Diagnosis, and Repair*. Pearson. (Electrical fundamentals through starting/charging diagnosis.)
- Erjavec, J. *Automotive Technology: A Systems Approach*. Cengage Learning. (Electrical system service methods.)
- Duffy, J. *Modern Automotive Technology*. Goodheart-Willcox. (Battery, starting and charging service.)
- Reif, K. (ed.). *Automotive Technology*. Springer Vieweg. (Vehicle electrical architecture survey.)
- Nunney, M. J. *Light and Heavy Vehicle Technology*. Routledge. (Commercial-vehicle electrical installation context.)
- Manufacturer service information and wiring-diagram sets for the exact vehicle — controlling sources for all ratings, assignments, test values and repair methods.

> **Chapter status.** Draft v0.1 for qualified specialist review. Simulated case data are labelled within the cases; orientations given (for example conventional charging neighbourhoods) are explicitly non-specification guidance.

---

*End of Chapter 3 (BTS-TB-03 v0.1). Companion workbook: Unit 03. Companion presentation/video: DAY03.*

### References as printed in Chapter 5

- Halderman, J. D. *Automotive Technology: Principles, Diagnosis, and Repair*. Pearson. (Fuel delivery, injection metering and service methods.)
- Erjavec, J. *Automotive Technology: A Systems Approach*. Cengage Learning. (PFI/GDI systems and performance fundamentals.)
- Duffy, J. *Modern Automotive Technology*. Goodheart-Willcox. (Fuel-system operation and workshop procedure.)
- Heywood, J. B. *Internal Combustion Engine Fundamentals*. McGraw-Hill. (Air–fuel ratio, volumetric efficiency and engine performance theory.)
- Robert Bosch GmbH. *Automotive Handbook*. (Injection system components and control principles.)
- Manufacturer service information for the exact vehicle — controlling source for fuel pressures, flow rates, depressurization, injector matching/coding, blend compatibility and any GDI high-pressure procedure.

> **Chapter status.** Draft v0.1 for qualified specialist review. All pressures, flows, pulse times and case values are labelled teaching examples or simulated data; exact-vehicle service information controls every specification and procedure.

---

*End of Chapter 5 (BTS-TB-05 v0.1). Companion workbook: Unit 05. Companion presentation/video: DAY05.*

# Document control

| Field | Entry |
|---|---|
| Document ID | HB-02 (basename BTS_Handbook_VolII) |
| Version / status | v0.1 — DRAFT_FOR_REVIEW |
| Date | 28 December 2026 |
| Source chapters | BTS-TB-04, BTS-TB-10, BTS-TB-03, BTS-TB-05 (core text; assessment sections excluded) |
| Review gate | Specialist review (R1) outstanding |
