---
title: OBD-II Reference Guide
subtitle: BTS-HB-07 · Searchable generic code and data guidance — standardised meanings only, no manufacturer data
eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
doc_label: OBD-II GUIDE · BTS-HB-07
organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
mode: 100% Online
duration: Two Weeks (14 Days)
website: www.tbuglobalextensionusa.com
president: Prof. Adeleke Daniel Durojaiye (PhD)
status_line: OBD-II GUIDE DRAFT v0.1 — 28 December 2026 · DRAFT_FOR_REVIEW
short_title: BTS OBD-II Reference Guide
---


# About this guide

This guide explains generic OBD-II practice: what the standardised diagnostic interface is, how generic fault codes are structured and read, what freeze-frame and live-data concepts mean, and how to work the diagnostic method (Chapters 4 and 10) through them. It is a generic reference: **every code meaning here is the standardised generic meaning**. Vehicle-specific meanings, manufacturer-controlled codes (P1xxx/P3xxx-style ranges and equivalents), parameter scaling and test limits are governed solely by manufacturer documentation for the specific vehicle. No manufacturer data is reproduced or fabricated in this guide.

## The interface in one paragraph

OBD-II standardises a diagnostic connector, communication protocols and a generic diagnostic data model (codes, live data, freeze frames, monitors) across passenger vehicles. The connector is conventionally located in the driver cabin area; exact location and protocol support are vehicle-specific — confirm in manufacturer documentation. Access to the connector authorises **reading generic diagnostic information only**; it grants no authority over any vehicle system, and in particular nothing about hybrid/high-voltage systems (Chapter 8 boundaries apply unchanged).


## Reading the generic code structure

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


## Code anatomy — reading the five characters

| Position | Meaning (generic framework) |
|---|---|
| 1st character (letter) | System family: P powertrain · C chassis · B body · U network/universal |
| 2nd character (digit) | 0 = generic (standardised) in the classic scheme; 1 = manufacturer-controlled in powertrain practice |
| 3rd character (digit) | Subsystem grouping (fuel/air metering, ignition, misfire, auxiliary emissions, speed/idle, computer/system ranges in generic tables) |
| Digits 4–5 | Specific fault index within the subsystem |

Worked reading: **P0301** = Powertrain · generic · misfire subsystem · cylinder 1. The anatomy tells you where to start proving evidence; the table description and manufacturer procedure tell you what to test. **U-codes** report communication integrity between modules — the diagnostic method is network evidence first (power, grounds, bus condition by the competent route), parts last.

## Tooling — what generic access can and cannot do

By capability class (statements are generic): entry-level generic readers typically display stored codes and simple live data; enhanced generic platforms add freeze-frame depth, graphing and monitor status; manufacturer systems add manufacturer-controlled codes, data lists, guided tests, security access and programming. This guide covers the generic classes only. Anything requiring security access, coding, or manufacturer-controlled data is outside generic practice and outside this guide — document, protect, refer (Chapter 8/10 boundaries apply to HV/ADAS systems whatever the tool in hand).


## Generic live-data parameters — pattern reading guide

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


## Generic monitor catalogue — what the vehicle tests itself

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


## Three generic scenarios — method walkthroughs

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


## Generic codes — quick reference (standardised meanings)

Generic descriptions only. Always confirm the vehicle-specific meaning and diagnostic procedure in manufacturer documentation before acting. Manufacturer-controlled codes are not listed.

| Code | Generic description (standardised) |
|---|---|
| Code | Generic description (standardised) |
|---|---|
| P0101 | Mass air flow (MAF) sensor — range/performance malfunction |
| P0102 | MAF sensor circuit — low input |
| P0103 | MAF sensor circuit — high input |
| P0115 | Engine coolant temperature sensor circuit malfunction |
| P0117 | Engine coolant temperature sensor circuit — low input |
| P0118 | Engine coolant temperature sensor circuit — high input |
| P0128 | Coolant thermostat — below regulating temperature |
| P0130 | Oxygen (O2) sensor circuit malfunction (Bank 1, Sensor 1) |
| P0135 | O2 sensor heater circuit malfunction (Bank 1, Sensor 1) |
| P0171 | System too lean (Bank 1) |
| P0172 | System too rich (Bank 1) |
| P0174 | System too lean (Bank 2) |
| P0175 | System too rich (Bank 2) |
| P0200 | Injector circuit malfunction |
| P0300 | Random/multiple cylinder misfire detected |
| P0301 | Cylinder 1 misfire detected |
| P0302 | Cylinder 2 misfire detected |
| P0303 | Cylinder 3 misfire detected |
| P0304 | Cylinder 4 misfire detected |
| P0325 | Knock sensor circuit malfunction |
| P0335 | Crankshaft position sensor circuit malfunction |
| P0340 | Camshaft position sensor circuit malfunction |
| P0351 | Ignition coil A primary/secondary circuit malfunction |
| P0401 | Exhaust gas recirculation — insufficient flow detected |
| P0420 | Catalyst system efficiency below threshold (Bank 1) |
| P0430 | Catalyst system efficiency below threshold (Bank 2) |
| P0440 | Evaporative emission control system malfunction |
| P0455 | Evaporative emission control system leak detected (gross leak) |
| P0460 | Fuel level sensor circuit malfunction |
| P0500 | Vehicle speed sensor circuit malfunction |
| P0505 | Idle control system malfunction |
| P0560 | System voltage malfunction |
| P0700 | Transmission control system malfunction (MIL request) |
| P0715 | Transmission input speed sensor circuit malfunction |
| P0730 | Incorrect gear ratio |
| P0740 | Torque converter clutch circuit malfunction |
| C0035 | Wheel speed sensor circuit malfunction (generic chassis example) |
| U0001 | High speed CAN communication bus (generic network example) |
| U0100 | Lost communication with engine control module (generic network example) |
*Generic descriptions are standardised shorthand for the fault the monitoring system reports. They identify where to start proving evidence (Chapter 4/10 method); they never authorise parts replacement, and the manufacturer procedure for the specific vehicle governs diagnosis and repair.*


# Glossary — diagnostic terms used in this guide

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

# References — as printed in the source chapters

### Chapter 4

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

### Chapter 10

Listed sources are background and authority classes. Model-specific manufacturer information controls every procedure, dimension and value and is deliberately not reproduced in this textbook.

1. Robert Bosch GmbH, *Automotive Handbook* (current edition) — general background on sensors, networks and assistance systems.
2. Vehicle-manufacturer service, diagnostic, calibration and software information for the specific vehicle — the controlling authority cited throughout this programme.
3. SAE J3016-class driving-automation terminology and ISO/SAE 21434-class cybersecurity engineering concepts (current editions) — terminology and risk-framework background.
4. Professional-body guidance on ADAS calibration competence, facility requirements and technician authorization (current editions) — competence-boundary background.
5. Data-protection authority guidance on connected-vehicle and location data — privacy-duty background for workshop practice.
6. Programme documents BTS-PM-001 to BTS-PM-005 — production plan, deliverables manifest, curriculum map, design system and checkpoint log, including approvals item A11 (AI-use rules) and review holds R1–R2.

*End of Chapter 10 — DRAFT_FOR_REVIEW. ADAS calibration, update and cybersecurity procedures are manufacturer-specific; this chapter teaches recognition, protection, referral and verification duties only.*

### Chapter 3

- Halderman, J. D. *Automotive Technology: Principles, Diagnosis, and Repair*. Pearson. (Electrical fundamentals through starting/charging diagnosis.)
- Erjavec, J. *Automotive Technology: A Systems Approach*. Cengage Learning. (Electrical system service methods.)
- Duffy, J. *Modern Automotive Technology*. Goodheart-Willcox. (Battery, starting and charging service.)
- Reif, K. (ed.). *Automotive Technology*. Springer Vieweg. (Vehicle electrical architecture survey.)
- Nunney, M. J. *Light and Heavy Vehicle Technology*. Routledge. (Commercial-vehicle electrical installation context.)
- Manufacturer service information and wiring-diagram sets for the exact vehicle — controlling sources for all ratings, assignments, test values and repair methods.

> **Chapter status.** Draft v0.1 for qualified specialist review. Simulated case data are labelled within the cases; orientations given (for example conventional charging neighbourhoods) are explicitly non-specification guidance.

---

*End of Chapter 3 (BTS-TB-03 v0.1). Companion workbook: Unit 03. Companion presentation/video: DAY03.*

# Document control

| Field | Entry |
|---|---|
| Document ID | BTS-HB-07 (basename BTS_OBDII_Reference_Guide) |
| Version / status | v0.1 — DRAFT_FOR_REVIEW |
| Date | 28 December 2026 |
| Data policy | Generic (standardised) OBD-II meanings only; no manufacturer-specific codes, limits or data reproduced |
| Gate | Specialist review (R1) outstanding |
