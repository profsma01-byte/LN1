---
title: Modern Automotive Technology and Mechanical Excellence
subtitle: Chapter 8 — Hybrid and Electric Vehicle Technology
eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
doc_label: COMPREHENSIVE TEXTBOOK — CHAPTER 8 (DRAFT v0.1)
organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
mode: 100% Online
duration: Two Weeks (14 Days)
website: www.tbuglobalextensionusa.com
president: Prof. Adeleke Daniel Durojaiye (PhD)
status_line: TEXTBOOK DRAFT v0.1 — Specialist review pending — 28 December 2026
short_title: BTS Textbook Chapter 8 — Hybrid and EV Technology
---
# Chapter 8 — Hybrid and Electric Vehicle Technology

## 8.1 Chapter overview

Hybrid and battery-electric vehicles rearrange everything Chapters 2–7 taught about producing motion: no idle, no multi-ratio gearbox in the pure case, torque from standstill, fuel — or electrons — metered by power electronics rather than injectors, and braking that partially refills the energy store. This chapter teaches the concepts a modern automotive professional needs on electrified vehicles: the topologies that connect engines, motors, batteries and wheels (Figure 8.1); the energy arithmetic of kilowatt-hours, charging time and regenerative braking; battery and charging fundamentals at orientation level; and the diagnostic evidence a generalist workshop can legitimately gather — above all, the health of the humble 12 V auxiliary system that gates everything high-voltage.

One boundary governs the whole chapter and is repeated wherever it bites: traction high-voltage circuits operate at potentially lethal voltages, and opening them is restricted to trained, authorized personnel working to manufacturer procedures with the correct protective equipment. This chapter therefore teaches recognition, energy-flow reasoning and generalist-safe tests; it contains no high-voltage service procedures, and completing this online programme does not qualify anyone for high-voltage work. Within that boundary there is a great deal of legitimate, valuable competence — understanding topologies, reading energy data, protecting the 12 V system, explaining range physics to customers, and knowing exactly when and how to refer — and it is that competence this chapter builds.
In the 14-day programme sequence this chapter is the hinge between the mechanical chassis/electrical foundations of Days 01–07 and the professional-practice days that follow: the same evidence discipline applies, but the energy store has changed chemistry and the safety boundary has become the lesson itself. Participants who finish it should be able to talk about an electrified vehicle the way Chapters 4–7 taught them to talk about any vehicle — in measured quantities, stated conditions and named fault families — and to say, precisely and without embarrassment, where their authorization ends.


## 8.2 Learning objectives

After studying this chapter you should be able to:

1. Distinguish energy (kWh) from power (kW) and use both in range and charging calculations.
2. Describe series, parallel and power-split hybrid topologies and battery-electric drive generically.
3. Explain why traction motors allow single-speed reduction drive.
4. Describe inverter, DC/DC conversion and motor roles in energy flow (Figure 8.2).
5. Explain regenerative braking and its blending with friction brakes (Chapter 7).
6. Describe AC (onboard-charger) versus DC fast-charging paths in generic terms.
7. State the role of the battery management system and state-of-charge windows conceptually.
8. Explain why the 12 V auxiliary battery gates vehicle-ready operation on electrified vehicles.
9. Calculate range from usable energy, charging time from power, and recoverable braking energy.
10. Apply the programme high-voltage boundary: recognition, referral and generalist-safe tests only.
11. Explain cold-weather range reduction mechanisms without overstating faults.
12. Identify which electrified-vehicle values are manufacturer information never to be assumed generically.

## 8.3 Key technical terminology

| Term | Meaning | Workshop example |
|---|---|---|
| Traction battery (HV battery) | High-voltage energy store driving the motor(s) | Orange-outlined in Figure 8.2 (generic) |
| Kilowatt-hour (kWh) | Energy: power sustained for one hour | 60 kWh nominal pack in Worked Example 8.1 |
| Kilowatt (kW) | Power: rate of energy transfer | 11 kW AC charging in Worked Example 8.2 |
| Inverter | Converts DC to AC for the motor (and reverse for regen) | Between battery and motor in Figure 8.1 (BEV) |
| DC/DC converter | Steps HV down to charge the 12 V auxiliary system | Keeps auxiliary battery alive in electric driving |
| Contactor | High-voltage relay connecting the traction battery | Cannot close against a dead 12 V system (Case 8.1) |
| State of charge (SoC) | Stored energy as a percentage of capacity | Displayed charge percentage (generic) |
| Regenerative braking | Motor-as-generator returning energy to the battery | 0.024 kWh per simulated stop in Worked Example 8.3 |
| Series hybrid | Engine generates electricity; motor alone drives wheels | Range-extender concept (Figure 8.1) |
| Parallel hybrid | Engine and motor can both drive the wheels | Shared gearbox output (Figure 8.1) |
| PHEV | Plug-in hybrid: grid-chargeable, larger battery | Charge-sustaining after electric range (generic) |
| BEV | Battery-electric vehicle: no engine, battery only | Figure 8.2 energy flow |
| Auxiliary (12 V) battery | Low-voltage system for controls, contactors, lights | Case 8.1's root cause |
| Thermal management | Heating/cooling of battery and cabin systems | Cold-weather range effects (Case 8.2) |

## 8.4 Foundational concepts: energy, power and electric torque

Two units organize the whole subject. Power (kilowatts) is a rate — how fast energy flows, as in an 11 kW charger or a 150 kW motor peak (teaching-scale examples). Energy (kilowatt-hours) is an amount — how much has flowed, as in a 60 kWh battery. Confusing them is the root of most range misunderstandings: a big battery (energy) charged slowly (power) and a small battery charged quickly may hold the same charge at a given moment while behaving entirely differently on the road. Every calculation in this chapter is one of three forms: energy ÷ consumption = distance (range), energy ÷ power = time (charging), and ½mv² = kinetic energy (regenerative potential). Master those and electrified-vehicle arithmetic is mastered.
Every arrow in Figure 8.2 loses a little energy on the way: charging conversion, battery resistance, inverter switching, motor copper and iron losses, and reduction-gear meshing each take a percentage. The percentages are design-specific, but the habit they teach is general — energy accounting must carry an efficiency allowance at each conversion (Worked Example 8.2 models the habit with its 90% example) and measured consumption (kWh per 100 km from the vehicle's own trip data) always outranks brochure arithmetic when the two disagree. Diagnostically, an unexplained consumption step-change with healthy subsystems points at the lossy links — under-inflated tyres, dragging friction brakes blending against regeneration, or thermal loads — before any powertrain suspicion.


Electric traction motors characteristically deliver strong torque from very low speed across a wide speed range without anything resembling an engine's idle or narrow torque band. That single trait collapses the gearbox problem of Chapter 6: a fixed single-speed reduction (the final-drive concept alone) lets the motor start the vehicle, cruise efficiently at highway speed and reverse by reversing rotation — no clutch, no ratios to select, no idle to manage. Hybrids keep an engine for energy-carrying density and add motors where they help most; the topologies of Figure 8.1 are simply the possible mechanical/electrical marriages between engine, motor, battery and wheels.

![Figure 8.1 — Series, parallel and battery-electric powertrain topologies (generic block diagrams)](figures/CH08_powertrain_topology.png)

## 8.5 Worked examples

**Worked Example 8.1 — Range from usable energy.** *(Generic teaching values.)* Nominal pack 60 kWh; usable window 90% (example buffer strategy) = 54 kWh. Consumption 18 kWh per 100 km (example). Range = 54 ÷ 18 × 100 = **300 km**. *Interpretation:* the buffer is deliberate — batteries are cycled inside a protected window — and consumption, not just capacity, sets range: the same car at 22 kWh/100 km (example winter load) drops to ≈245 km with no fault present (Case 8.2).

**Worked Example 8.2 — Charging time.** *(Generic teaching values.)* Adding 30 kWh of stored energy from an 11 kW AC supply: ideal time = 30 ÷ 11 ≈ **2.7 hours**. At 90% charging efficiency the grid must supply 33.3 kWh, taking ≈ **3.0 hours** at the same power. *Interpretation:* charging time is energy divided by power, then corrected by efficiency — and reduced further in practice by charge-curve tapering near full (Section 8.6), so estimates are planning figures, never promises. Power (kW) bought charging speed; energy (kWh) bought how much arrived.

**Worked Example 8.3 — Regenerative braking energy.** *(Generic teaching values.)* A 1,500 kg vehicle at 50 km/h (13.9 m/s) carries kinetic energy = ½ × 1,500 × 13.9² ≈ 144,700 J ≈ **0.040 kWh**. Recovering 60% (example round-trip allowance) returns ≈ **0.024 kWh** per such stop to the battery. One stop is trivial; one hundred similar stops return ≈2.4 kWh — roughly 13 km of range at Worked Example 8.1's consumption. *Interpretation:* regeneration is a city-driving dividend accumulated stop by stop, limited by motor/battery acceptance — which is why it shrinks in cold weather (Case 8.2) without anything being broken.

## 8.6 Traction batteries and charging concepts

Traction batteries are lithium-ion systems in orientation terms — cell families differ (nickel-containing layered oxides, iron-phosphate variants and others are named in vehicle literature at concept level), managed by a battery management system that monitors cell groups, estimates state of charge, enforces charge/discharge limits and coordinates thermal management. The usable window is deliberately narrower than the nameplate (Worked Example 8.1's buffer), because long-term cell health is bought with shallower cycling. None of this is service information: cell-level, pack-level and BMS-threshold work is manufacturer-procedure territory for trained high-voltage personnel (Section 8.11), and this chapter asserts no voltage, capacity, temperature limit or procedure for any pack.

Charging divides by where conversion happens. AC charging (the generic Level 1 / Level 2 family of terms, supply voltages varying by region) sends alternating current to the vehicle's onboard charger, which converts it to DC for the battery at onboard-limited power — convenient overnight energy, power-limited by hardware in the car. DC fast charging supplies conditioned DC from the charging station directly toward the battery, bypassing the onboard charger and achieving far higher power — at the cost of station infrastructure and thermal stress the battery management system must accept or taper against. In both paths the charge rate tapers as the battery fills and under thermal limits: the last portion of charge is slower, an expected curve rather than a fault, and timing estimates must say so.
Charge acceptance deserves one more generalist distinction because customers experience it as misbehavior. A session that starts fast and tapers is the battery management system protecting cell health and temperature — the curve is the design working. A session that is slow from the first minute, in mild conditions, with a warm battery, is a different evidence pattern: external supply limits, connection practice, or vehicle-side acceptance limits, recorded as supplied-versus-accepted power behavior and referred with conditions documented. Conflating the two patterns — condemning hardware for a taper, or excusing a flat session as 'normal tapering' — is the charging-diagnosis error this section exists to prevent.

Batteries also age. Usable capacity declines gradually with cycles, calendar time, heat exposure and deep-discharge history, and the management system adapts its window estimates accordingly — a years-old vehicle legitimately holds less energy than it did new, at the same indicated state of charge. State of health (SoH) language refers to that capacity retention concept; its measurement, thresholds and any warranty implications are manufacturer information, never generic workshop estimates from dashboard bars alone. For generalist work the transferable skill is trend literacy: range and charging evidence recorded with temperatures and loads (Cases 8.1–8.2 discipline) separates gradual aging, seasonal physics and genuine faults from one another far better than any single-session snapshot.


## 8.7 Electric drive units and energy flow

Figure 8.2 traces a battery-electric vehicle's energy flows. The traction battery's DC feeds an inverter that synthesizes AC for the traction motor (permanent-magnet synchronous and induction types are the common orientation-level families, chosen for torque density, efficiency maps and cost); a fixed reduction gear couples motor to wheels. Under braking the same machine generates: the inverter runs power backward, the DC/DC converter maintains the 12 V system from the traction side in electric driving, and the friction brakes of Chapter 7 blend in to complete deceleration the motor cannot (or should not) provide alone — pedal feel on such vehicles is therefore a designed blend, and changes in it are first checked against friction-brake condition (Chapter 7 evidence) before any electrified-system suspicion.

The 12 V auxiliary battery — conventionally a small low-voltage battery by chemistry on most designs — is the unsung gatekeeper. It powers the computers that authorize readiness, the contactors that connect the traction battery, pumps, locks, lights and the DC/DC converter's control side. A depleted auxiliary battery presents exactly like a dead vehicle: flickering displays, no ready mode, contactors silent — while the traction pack sits healthy and fully charged behind open relays. Case 8.1 turns on this single fact, and Section 8.9 institutionalizes it as the first test of every electrified no-start.
Motor families repay one orientation paragraph. Permanent-magnet synchronous machines offer high torque density and efficiency across the operating map typical of passenger vehicles; induction machines avoid magnet materials and offer different cost/supply characteristics, with rotor losses handled by design. Power electronics pair with either: the inverter synthesizes variable-frequency AC whose voltage and frequency track commanded torque and speed, inverting the flow for regeneration and, in hybrids, for engine starting and generation duties. Reduction gearing is typically a single fixed ratio (sometimes two-stage or a combined differential/drive unit), and its fluid — where separately specified — follows manufacturer specification like any gearbox fluid in Chapter 6. None of these traits is a service instruction; they are the vocabulary in which scan data, symptoms and referrals are intelligible.

What the 12 V system carries explains its gatekeeping power. Beyond contactors and computers: instrument clusters and body controllers, door locks and lighting, brake and steering assistance electronics on many designs, thermal-management pumps and fans at low-voltage level, and the control side of the DC/DC converter that replenishes the auxiliary battery from the traction side while driving. A weak auxiliary battery therefore degrades a dozen apparently unrelated functions at once — slow cranking of systems, flickering displays, spurious warnings — a pattern easily misread as multiple faults when it is one failing battery (or its charging path) speaking through every module it feeds.


![Figure 8.2 — Battery-electric energy flow including regenerative return and the 12 V auxiliary system (generic diagram, not a service procedure)](figures/CH08_ev_energy_flow.png)

## 8.8 Hybrid architectures in practice

Figure 8.1's series hybrid never connects engine to wheels mechanically: the engine drives a generator, electricity buffers through a battery and inverter to a motor that alone drives — mechanical simplicity bought with double energy conversion. The parallel hybrid shares a gearbox output between engine and motor, letting each assist or substitute within mechanical limits. Most mass-market hybrids go further with power-split devices: a planetary-type arrangement (Chapter 6's gearset logic) continuously blends engine mechanical power, motor torque and generator reaction, achieving CVT-like ratio freedom with no belt. Plug-in hybrids add grid charging and a larger battery: electric-only operation until the buffer's floor, then charge-sustaining hybrid operation (the battery is thereafter held in its window by generated energy, not emptied further). Engines in all architectures still run for loads electricity cannot economically carry — sustained high power, cabin heat in cold weather, battery protection — which is why "the engine runs sometimes" is normal hybrid behavior, and why Cases like 8.2 are explained before they are condemned.
Energy-management strategy is the software personality behind those behaviors. Controllers continuously arbitrate sources against demand: electric-only at low load where efficiency favors it, engine start for sustained power or heat, blended assist for acceleration, generation windows for battery protection. The same hardware therefore presents different personalities by temperature, state of charge and load — behavior that must be read against conditions (Chapter 4 discipline again) before it is judged. A hybrid whose engine runs at cold start to protect the battery and heat the cabin is executing strategy, not exhibiting a fault, and the scan-session data (temperatures, SoC, mode flags) is the evidence that proves which.


## 8.9 Fault matrices (generalist-safe patterns)

Pattern discipline on electrified vehicles has an extra rule: establish which side of the high-voltage boundary the evidence lives on before designing any test. Dashboard behavior, charge-session behavior, 12 V measurements and externally visible condition are generalist territory; anything requiring enclosure opening, live traction-circuit measurement or component substitution inside HV boundaries is referral territory by definition. The matrix below is organized on exactly that line — every first test in it can be performed without opening a high-voltage enclosure.

| Pattern | Likely family | Generalist-safe first test |
|---|---|---|
| Vehicle dead, no ready mode, displays flicker | Depleted 12 V auxiliary battery (gatekeeper failure) | 12 V state/health test and charge per procedure; recheck readiness (Case 8.1) |
| Ready mode achieved, charging fails to start | External supply/charge equipment or charge-port evidence; vehicle side per information | Verify supply and connection practice; read available charge data; refer vehicle-side HV faults |
| Warning lamp with reduced power (limp) | System protective response to a detected fault | Scan-session evidence gathering; manufacturer-guided referral — no HV opening |
| Range collapses in cold weather, normal in mild weather | Thermal derating + heating loads (expected physics) | Temperature/load evidence review; tyre pressures; customer explanation (Case 8.2) |
| 12 V repeatedly flat | Parasitic drain or charging-converter/CV fault family | Chapter 3 parasitic-drain method and 12 V charging evidence |
| Brake feel changed under blended braking | Friction-brake condition first (pads, discs, fluid — Chapter 7) | Chapter 7 inspection sequence before electrified-system suspicion |
| Repeated charging stops / very slow DC charge | Charge-curve taper, thermal limits or external supply limits | State-of-charge/temperature context review; equipment verification; refer vehicle-side faults |

## 8.10 Tools and equipment

Tool selection on electrified vehicles is boundary selection. Every item below is chosen because its use keeps the technician on the low-voltage, external or data-reading side of the line drawn in Section 8.11; the specialist high-voltage toolkit (rated insulating gloves and tools, category-rated test instruments, de-energization proving equipment) is named here only so participants recognize it as specialist equipment in specialist facilities, not as a shopping list for generalist workshops.

| Tool/equipment | Use in this chapter | Boundary |
|---|---|---|
| Scan tool (manufacturer-capable session) | Reading electrified-system data/evidence where access is provided | No procedure execution beyond generalist authorization |
| 12 V battery tester/charger | Auxiliary-system health — the first test (Case 8.1) | Low-voltage side only in this programme |
| Multimeter (low-voltage circuits) | 12 V charging/drain evidence (Chapters 3–4 methods) | Traction circuits are outside programme scope entirely |
| Tyre pressure gauge | Rolling-resistance evidence in range complaints | Pressures per vehicle information |
| Manufacturer information access | Identification, specifications, referral criteria | Controlling source for every electrified value |
| Referred specialist HV equipment/facilities | All traction-circuit work | Trained, authorized personnel only (Section 8.11) |

## 8.11 Safety precautions

> **Warning — high voltage is lethal; this programme stops at the boundary.** Traction systems operate at hundreds of volts with energy stores capable of fatal shock, severe burns and sustained arcing. Orange cable identification is a widespread generic convention — always confirm identification on the exact vehicle — but color recognition is awareness, not protection. Opening, probing live, or repairing traction battery, inverter, motor or orange-cabled circuits is restricted to trained, authorized high-voltage personnel using manufacturer procedures, rated PPE, insulated tooling and verified de-energization. Nothing in this chapter or this online workshop qualifies any participant for such work, and online completion must never be represented as high-voltage competence.

Generalist-safe practice within the boundary: test and service the 12 V auxiliary system per its own procedures; inspect externally (damage, leaks, warning labels) without opening HV enclosures; keep damaged electrified vehicles isolated and refer post-accident vehicles to specialist handling (Chapter 11 develops rescue/awareness boundaries); and treat charging areas with ordinary electrical respect — undamaged supply equipment, dry connections, no improvised extensions. If in doubt about which side of the boundary a task lies on, it lies on the far side: stop and refer.

## 8.12 Manufacturer-specific limitations

No pack voltage, capacity, cell chemistry specification, charge power, temperature limit, fluid, torque or procedure for any hybrid or electric vehicle is stated in this chapter, deliberately. Architectures, voltage classes, buffer strategies, charging hardware, thermal systems and service disconnect arrangements differ by manufacturer and model, and every value belongs to the exact vehicle's information under trained-personnel procedures. Specialist review (register items R1–R2, BTS-PM-005 §4) is required before any dependent media (presentations, videos, practical demonstrations) is produced from this chapter — the textbook draft exists so that reviewers can bound it, not so that workshops can service from it. The generalist competence it does certify is recognition, arithmetic, 12 V discipline, data gathering and correct referral.
A usable referral packet contains: the customer complaint in the customer's words; conditions (temperature, state of charge, load, recent charging) with every observation; 12 V test results and history; scan-session identifiers and relevant data (fault memory, readiness-style states) obtained through authorized access; external condition notes (damage, leaks, labels intact); and every action already taken, including parts replaced on the low-voltage side. Packets assembled this way let the specialist facility start at confirmation rather than repeat the entire investigation — which is what 'correct referral' means in practice, and why evidence discipline, not courage, is the generalist's contribution to high-voltage safety culture.


## 8.13 Case Study 8.1 — The electric car that would not wake (simulated)

**Complaint.** A battery-electric hatchback, parked for a long weekend, shows flickering displays and will not enter ready mode; the traction battery indicates a healthy charge level on the cluster's last session. **Evidence pack (simulated).** The 12 V auxiliary battery measures 10.8 V at rest (case value) and collapses under a light load test; no scan communication is stable until a charger supports the 12 V side, after which system data report no traction faults. **Reasoning and resolution.** The gatekeeper logic of Section 8.7 predicts exactly this presentation: contactors and computers cannot authorize readiness from a depleted auxiliary battery, so a healthy traction pack sits unreachable behind open relays. The auxiliary battery was replaced with the correct specification unit per the manufacturer's low-voltage procedure — no high-voltage enclosure was opened at any point — whereupon contactors engaged, ready mode achieved normally, DC/DC charging of the auxiliary system verified, and a charge session completed. **Lesson.** On every electrified no-start, the 12 V auxiliary battery is test one, not test ten; condemning a traction battery from a dark dashboard is the chapter's canonical expensive mistake.
Follow-up closes the case properly: auxiliary charging behavior (system voltage in ready mode) was verified rather than assumed, the long-weekend parasitic context was reviewed with the customer, and a repeat-drain check using Chapter 3's method was scheduled if discharge recurred — because a battery that died unexplained once can die again from a drain that replacement alone does not fix. The traction system required no attention at any stage, which is the point: the correct first test made the expensive hypothesis unnecessary.


## 8.14 Case Study 8.2 — Winter range has halved (simulated)

**Complaint.** A plug-in hybrid owner's electric range, normally near the vehicle-information figure in mild weather, has fallen by roughly 40% in cold weather, and the engine runs more often; the owner suspects a battery fault. **Evidence pack (simulated).** Scan-session data (case values) show battery temperatures near freezing at departure, reduced allowable discharge/regen acceptance flags, and cabin-heating energy dominating early-trip consumption while the engine provides heat; tyre pressures are checked and corrected (cold-soaked under-inflation found); the 12 V system is healthy. No fault codes relevant to propulsion are present. **Reasoning and resolution.** Three physical mechanisms account for the evidence without any failed component: cold cells accept and deliver less power (protective derating), regenerative acceptance falls with them, and resistance cabin heating draws traction energy that in summer comes free from engine waste heat. Tyre pressures were set to specification, and the resolution delivered was manufacturer-guidance-based expectation setting — including preconditioning the vehicle while connected to charging supply where the system supports it, and the normal seasonal recovery pattern — with a booked mild-weather recheck that duly confirmed normal range. **Lesson.** Seasonal range complaints are energy-accounting problems first and fault hunts second: Worked Examples 8.1–8.3 predict the winter numbers from temperature and heating load alone, and parts replaced against physics return as repeat complaints in spring.
Documentation protected everyone in this case: the recorded temperatures, pressures corrected, consumption figures and the manufacturer's seasonal guidance were filed with the job card, so when the customer's spring recheck showed normal range, the file demonstrated a physics explanation confirmed — not a fault that 'fixed itself'. Workshops that record electrified-vehicle evidence to this standard rarely argue about range; workshops that do not, argue constantly.


## 8.15 Practical exercises

1. **Range calculation.** Usable energy 45 kWh, consumption 16.5 kWh/100 km (teaching values): compute range. *Expected:* 45 ÷ 16.5 × 100 ≈ 273 km.
2. **Charging time.** Adding 36 kWh at 7.4 kW AC (teaching values): compute ideal time and time at 88% efficiency. *Expected:* ≈4.9 h ideal; ≈5.5 h at 88% (before taper effects).
3. **Regenerative energy.** A 1,200 kg vehicle at 30 km/h (8.33 m/s): compute kinetic energy in kWh and recovered energy at 65% (teaching values). *Expected:* ≈0.0116 kWh stored as motion; ≈0.0075 kWh recovered.
4. **Generalist triage.** Three packs (dead EV no-ready; repeated 12 V drain; winter range collapse): assign the first generalist-safe test and the referral boundary for each. *Expected:* 12 V health test; Chapter 3 drain method; temperature/load evidence review — HV opening referred in all cases.
5. **Energy-flow tracing.** From the supplied simulated state table (contactor and converter states, in generic open/closed terms), explain why the vehicle cannot enter ready mode and name the single generalist-testable cause to check first. *Expected:* open contactors traced to a failed 12 V source; auxiliary test before any HV suspicion.

## 8.16 Common professional mistakes

- **Condemning the traction battery for a dead 12 V auxiliary system** — the gatekeeper failure that Case 8.1 exists to prevent.
- **Opening orange-identified or HV-enclosed components without qualification, procedure and authorization** — the boundary violation Section 8.11 exists to prevent; there is no workshop-experience exception.
- **Promising nameplate range or linear fast-charge times to customers** — usable windows, consumption and taper are physics (Worked Examples 8.1–8.2), and expectation setting is part of the service.
- **Diagnosing seasonal range loss as battery failure** — thermal derating and heating loads predict it (Case 8.2); recheck in mild conditions before verdicts.
- **Blaming electrified systems for brake-feel changes without Chapter 7 friction evidence** — blended braking still stops the vehicle with discs and pads; inspect that side first.
- **Treating any small 12 V battery as a correct replacement** — specification, capacity and venting requirements are manufacturer information even on the low-voltage side.

## 8.17 Emerging technologies

Power electronics keep improving (wide-bandgap semiconductor inverters are discussed industry-wide for efficiency and size), packs are increasingly structural (cell-to-pack designs integrated into the floor), heat pumps move cabin heating from resistance penalty toward COP > 1 scavenging — directly attacking Case 8.2's winter mechanism — and bidirectional capability (vehicle-to-grid / vehicle-to-load concepts) moves from pilot toward product in several markets. Charging power and connector standards continue to evolve regionally. For the technician the constants hold: energy arithmetic unchanged, 12 V gatekeeping unchanged, HV boundaries unchanged, and every new architecture arriving first as manufacturer information to be learned — never as generic workshop assumption.
Charging infrastructure evolves in parallel: higher-power DC stations, improved charge-curve communication between vehicle and station, and plug standards that vary by region and era all affect what 'charging problem' evidence means — a slow session may be station-limited, vehicle-limited by temperature or state of charge, or genuinely faulty, and the generalist's contribution is recording supplied-versus-accepted power behavior and conditions rather than verdicts. Workshops serving electrified fleets should expect this chapter's concepts to remain stable while every specific vehicle instruction around them is revised by manufacturers regularly.


## 8.18 Chapter summary

Electrified vehicles trade the engine's narrow-band compromise for electric torque, buffered energy and software-defined flows. Series, parallel, power-split and battery-electric topologies differ in how mechanical and electrical paths meet the wheels; inverters, converters and a single-speed reduction execute the result; regenerative braking recovers a stop-by-stop dividend through the same motor that drives; and charging — AC through the car's own charger or DC around it — obeys the same energy ÷ power arithmetic as everything else. The 12 V auxiliary system gates all of it. Within the high-voltage boundary, the professional contribution is real and valuable: correct arithmetic, customer explanations grounded in physics, disciplined low-voltage testing, clean evidence gathering and precise referral. Beyond that boundary, trained and authorized specialists with manufacturer procedures take over — and recognizing the boundary instantly is itself the competence this chapter certifies.
That boundary is not a diminished role. The workshops electrified-vehicle owners actually reach first are generalist workshops, and the quality of the first hour — 12 V discipline, evidence pack, expectation setting, correct referral — determines whether the specialist hour that may follow is a confirmation or a restart. This programme trains for that first hour to the standard the later professional-practice days will assume.


## 8.19 Review questions

### Multiple-choice questions (choose the best answer)

1. Traction battery energy capacity is measured in:  A. kilowatts only  B. volts only  C. amperes only  D. kilowatt-hours.
2. Charging and motor power are expressed in:  A. kilowatt-hours  B. hertz  C. kilowatts  D. ohms.
3. A depleted 12 V auxiliary battery on an EV typically:  A. prevents contactors closing so ready mode is denied  B. increases driving range  C. disables only the radio  D. charges the traction battery faster.
4. In a series hybrid:  A. the engine drives the wheels mechanically only  B. no battery is fitted  C. the engine drives a generator only and a motor drives the wheels  D. the motor never drives the wheels.
5. In a parallel hybrid:  A. engine and motor can both drive the wheels  B. no engine is fitted  C. the engine only generates electricity  D. only the engine ever drives.
6. Regenerative braking means:  A. friction brakes charge the battery  B. brakes cool the traction battery  C. the motor acts as a generator returning energy to the battery  D. the engine recharges only the 12 V battery.
7. The inverter's role is to:  A. store fuel  B. select gearbox ratios  C. pump coolant  D. convert between DC and AC for the traction motor.
8. Single-speed reduction suits BEVs because:  A. batteries require ratio shifting  B. traction motors give strong torque over a wide speed range  C. tyres require gear changes  D. motors must idle like engines.
9. Generic Level 2 AC charging refers to:  A. engine-driven generation  B. wireless charging in all cases  C. AC charging through the vehicle's onboard charger  D. DC power supplied directly to the battery.
10. DC fast charging differs from AC charging because:  A. it needs no cable  B. conditioned DC bypasses the onboard charger (generic)  C. it charges only the 12 V battery  D. it uses gasoline.
11. Adding 30 kWh at 11 kW ideally takes approximately:  A. 11 hours  B. 2.7 hours  C. 0.3 hours  D. 27 hours.
12. Range with 54 kWh usable at 18 kWh per 100 km is approximately:  A. 180 km  B. 54 km  C. 300 km  D. 540 km.
13. Orange HV cable identification is:  A. a low-voltage marking  B. a generic convention to confirm on the exact vehicle  C. purely decorative  D. never used in practice.
14. Opening traction-circuit components is:  A. safe whenever the ignition is off  B. a general workshop task  C. safe after a short wait  D. trained, authorized personnel only, per manufacturer procedure.
15. Cold-weather range reduction mainly results from:  A. reduced tyre grip alone  B. faster motor speeds  C. longer daylight hours  D. battery thermal limits and cabin heating energy.
16. Kinetic energy of a 1,500 kg vehicle at 50 km/h is approximately:  A. 0.040 kWh  B. 4.0 kWh  C. 40 kWh  D. 0.40 kWh.
17. A power-split hybrid device generically:  A. blends engine and motor power paths through a planetary-type arrangement  B. is a carburetor  C. deletes the traction battery  D. drives only one wheel.
18. State of charge (SoC) describes:  A. stored energy as a percentage of capacity  B. motor rotational speed  C. tyre pressure  D. coolant level only.
19. A PHEV differs from a conventional HEV mainly by:  A. using diesel fuel only  B. having no electric motor  C. having no traction battery  D. grid-chargeability and a larger traction battery.
20. The first generalist test on an EV that will not enter ready mode is:  A. removing the inverter  B. opening the HV battery  C. draining the coolant  D. the 12 V auxiliary battery state.

### Short-answer questions

1. Distinguish kW from kWh using one charging and one battery example each.
2. Calculation: usable energy 45 kWh at consumption 16.5 kWh/100 km — find the range.
3. Why does a traction motor's torque characteristic allow single-speed reduction drive?
4. What mechanical-path difference separates series from parallel hybrids?
5. Explain why a depleted 12 V battery prevents an EV from entering ready mode.
6. Describe regenerative braking blended with friction brakes in generic terms.
7. How does the DC fast-charging energy path differ from AC charging?
8. Calculation: adding 36 kWh at 7.4 kW — find the ideal charging time.
9. State the programme's high-voltage boundary and who may open traction circuits.
10. Give three mechanisms behind cold-weather electric range reduction.

### Practical and analytical exercises

1. Compute range for usable energy 45 kWh at 16.5 kWh/100 km, then recompute at a winter consumption of 22 kWh/100 km (teaching values) and explain the difference without faults.
2. Compute ideal and 88%-efficiency charging times for adding 36 kWh at 7.4 kW (teaching values), stating the taper caveat.
3. Compute kinetic energy (kWh) of a 1,200 kg vehicle at 30 km/h and recovered energy at 65% (teaching values).
4. For the three simulated packs (dead EV; repeated 12 V drain; winter range collapse), write the first generalist-safe test and referral decision for each.
5. Trace energy flow in the supplied simulated state table and identify the single 12 V-side cause that explains open contactors.

## 8.20 Answer guide (Chapter 8)

**MCQ:** 1-D, 2-C, 3-A, 4-C, 5-A, 6-C, 7-D, 8-B, 9-C, 10-B, 11-B, 12-C, 13-B, 14-D, 15-D, 16-A, 17-A, 18-A, 19-D, 20-D.
**Short answers (model points):** 1 kW is rate (11 kW charger fills at that speed); kWh is amount (60 kWh pack is how much it holds) — time = kWh ÷ kW. 2 45 ÷ 16.5 × 100 ≈ 273 km. 3 Strong torque from low speed over a wide band removes launch/cruise ratio needs; fixed reduction suffices, reverse by motor reversal. 4 Series: no mechanical engine-to-wheel path (generator only). Parallel: engine and motor share mechanical output paths. 5 Contactors/computers are 12 V-powered; depleted auxiliary battery denies authorization and contactor closure regardless of traction charge. 6 Motor generates during deceleration returning energy; friction brakes blend the remainder and guarantee pedal/response consistency. 7 AC: grid AC → onboard charger → battery DC. DC fast: station-conditioned DC toward battery, bypassing onboard charger (generic). 8 36 ÷ 7.4 ≈ 4.9 hours ideal (before efficiency/taper). 9 Traction circuits: trained, authorized personnel per manufacturer procedure only; programme participants stop at recognition, 12 V tests and referral. 10 Cold-cell power/regen derating; cabin heating energy (especially resistance heat); denser air/rolling losses and under-inflation effects — physics before faults. **Practical/analytical:** Exercise 3 expected (teaching values): KE ≈ 0.0116 kWh; recovered ≈ 0.0075 kWh. (Exact data-set answers follow the exercise packs issued with the workbook.)

## 8.21 References and recommended reading

- Halderman, J. D. *Automotive Technology: Principles, Diagnosis, and Repair*. Pearson. (Hybrid/electric vehicle orientation and service awareness.)
- Erjavec, J. *Automotive Technology: A Systems Approach*. Cengage Learning. (Electrified powertrain fundamentals.)
- Duffy, J. *Modern Automotive Technology*. Goodheart-Willcox. (Hybrid/electric systems overview and workshop boundaries.)
- Robert Bosch GmbH. *Automotive Handbook*. (Electric drive, battery and power-electronics principles.)
- U.S. Department of Energy, Alternative Fuels Data Center. *Electric vehicle basics and charging educational resources*. (Public reference for charging-level terminology and consumer guidance.)
- Manufacturer service information for the exact vehicle — controlling source for every electrified-vehicle specification and for all high-voltage procedures, which are restricted to trained, authorized personnel.

> **Chapter status.** Draft v0.1 for qualified specialist review (R1/R2: mandatory before any dependent media). All energies, powers, temperatures and case values are labelled teaching examples or simulated data; no high-voltage service procedure is given or implied, and completion of this chapter confers no high-voltage qualification.

---

*End of Chapter 8 (BTS-TB-08 v0.1). Companion workbook: Unit 08. Companion presentation/video: DAY08.*
