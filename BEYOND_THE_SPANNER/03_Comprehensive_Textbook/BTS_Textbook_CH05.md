---
title: Modern Automotive Technology and Mechanical Excellence
subtitle: Chapter 5 — Fuel Injection Systems and Engine Performance
eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
doc_label: COMPREHENSIVE TEXTBOOK — CHAPTER 5 (DRAFT v0.1)
organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
mode: 100% Online
duration: Two Weeks (14 Days)
website: www.tbuglobalextensionusa.com
president: Prof. Adeleke Daniel Durojaiye (PhD)
status_line: TEXTBOOK DRAFT v0.1 — Specialist review pending — 28 December 2026
short_title: BTS Textbook Chapter 5 — Fuel Injection and Performance
---
# Chapter 5 — Fuel Injection Systems and Engine Performance

## 5.1 Chapter overview

Every spark-ignition engine is, at heart, an air pump that burns a carefully measured ration of fuel. Chapter 4 taught how the control system *observes* the engine; this chapter teaches how it *feeds* the engine. Fuel injection replaced the carburetor because electronic metering can match fuel quantity to conditions thousands of times per minute with an accuracy no purely mechanical device could sustain across altitude, temperature, fuel blends and component ageing. Understanding that metering — how much air enters, how the computer converts air measurement into injector opening time, how fuel pressure and injector flow capacity limit the result, and where performance actually comes from — turns fuel-system diagnosis from guesswork about glamorous parts into arithmetic and pressure tests.

The chapter follows the fuel from tank to cylinder and the air from filter to valve, then treats the three quantities that govern everything else: the air–fuel ratio, injector pulse width and duty cycle, and the engine's breathing efficiency. Worked examples put numbers on each. Two simulated case studies — a lean surge traced to fuel starvation under load, and a rich rough idle traced to one leaking injector — show the Chapter 4 workflow applied to hardware. Throughout, generic teaching values are labelled as examples: real pressures, flows and pulse times are specified by each manufacturer for each engine, and the controlling source is always the service information for the exact vehicle.

## 5.2 Learning objectives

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

## 5.3 Key technical terminology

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

## 5.4 Foundational concepts: why metering accuracy rules everything

A gasoline engine does not burn liquid fuel; it burns a vaporized, mixed charge of fuel droplets, vapor and air. Too little fuel and the misfire threshold approaches — the mixture cannot sustain flame reliably, torque falls, exhaust oxygen rises and unburned hydrocarbons escape. Too much fuel and oxygen is wasted, plugs foul, oil dilutes, the catalyst overheats from oxidizing the surplus, and power eventually falls too. Between those cliffs lies a narrow band where the three-way catalyst can simultaneously oxidize carbon monoxide and hydrocarbons and reduce nitrogen oxides: very close to stoichiometric. That is why closed-loop fuel control (Chapter 4) holds the mixture hovering around λ = 1.00 under cruise conditions, and why departures from it — commanded rich for component protection or power at full load, commanded lean at some light-load calibrations — are deliberate, time-limited exceptions rather than accidents.

The stoichiometric ratio itself is a property of the fuel, not the engine. For typical petrol the textbook value is approximately 14.7 parts air to 1 part fuel by mass. Ethanol contains oxygen within its own molecules, so blends need proportionally less air: an ethanol-rich blend's stoichiometric ratio is much lower, which is precisely why flex-fuel-capable systems must detect or be told the blend before their fueling arithmetic makes sense (Section 5.19). Lambda normalizes all of this: λ = 1.00 always means "exactly enough air for this fuel," whatever the fuel is. Technicians who think in lambda stop being confused when a scan tool reports a wideband sensor's λ directly instead of a switching voltage.

| Mixture | Power tendency | Fuel economy tendency | Exhaust/emissions tendency |
|---|---|---|---|
| Lean (λ > 1) | Falls as lean limit approaches; misfire risk | Best near the lean side stable point (calibration-dependent) | Lower CO; HC rises sharply with misfire; NOx peaks near slight-lean/rich-of-lean region |
| Stoichiometric (λ = 1.00) | Moderate (typically a few percent below best-power richness) | Good; required for three-way catalyst window | All three regulated pollutants controllable by catalyst |
| Rich (λ < 1) | Best power typically slightly rich of stoichiometric | Poor — fuel wasted, dilution and fouling | High CO and HC; catalyst overheats if sustained with oxygen |

Two lessons follow. First, "more fuel" is not "more power" beyond a small margin — and chronic overfueling destroys catalysts and plugs while achieving nothing. Second, fuel trims (Chapter 4) are the control system's running commentary on metering accuracy: persistent large corrections mean something in the *measurement or delivery chain* — air leaks, meter drift, pressure or volume faults, injector imbalance — has shifted the delivered mixture away from the commanded one. The technician's job is to find which link shifted, not to reset the commentary.

![Figure 5.1 — Generic port fuel-injection layout: fuel path through filter and rail to injectors spraying into the manifold ports; air path through filter, MAF sensor and throttle; ECU dashed control lines (generic schematic, not to scale)](figures/CH05_fuel_system.png)

## 5.5 Worked examples

**Worked Example 5.1 — Cycle time and duty cycle.** A four-cylinder four-stroke engine runs at 3,000 rpm. Each cylinder completes one cycle (intake, compression, power, exhaust) every two revolutions. Revolution time = 60 s ÷ 3,000 = 0.020 s = 20 ms, so one cylinder's cycle time = 2 × 20 = **40 ms**. Suppose the ECU commands a 6 ms pulse at light cruise: duty cycle = 6 ÷ 40 × 100 = **15%**. At full load the same engine might command 32 ms: duty = 32 ÷ 40 = **80%**. *Interpretation:* duty cycle is meaningless without speed — the same 6 ms pulse is 15% at 3,000 rpm but only 7.5% at 1,500 rpm (cycle 80 ms). Engineers also keep full-load duty below 100% with margin, because an injector held open continuously cannot meter at all (Section 5.8).

**Worked Example 5.2 — Fuel demand and injector capacity.** *(All values are generic teaching examples.)* An engine produces 100 kW at full load with a brake-specific fuel consumption of 270 g/kWh. Fuel use = 100 × 270 = 27,000 g/h = **27 kg/h**. At a petrol density of about 0.74 kg/L, that is 27 ÷ 0.74 ≈ **36.5 L/h ≈ 608 cm³/min** in total. Across four injectors, the average is **152 cm³/min per injector**. Injectors are rated at 100% duty, so to deliver that average at a prudent maximum duty of 80%, each injector must flow at least 152 ÷ 0.80 = **190 cm³/min** at rail pressure. *Interpretation:* if the fitted injectors flow less, the engine cannot reach the assumed power at that fuel quality no matter what else is changed — capacity arithmetic precedes modification opinions.

**Worked Example 5.3 — Airflow and mixture cross-check.** *(Generic teaching example.)* A four-stroke engine intakes once per cylinder per two revolutions, so it draws on average half its displacement per revolution. A 2.0-litre engine at 3,000 rpm with volumetric efficiency 85% therefore draws 2.0 × 0.85 ÷ 2 = 0.85 L per revolution; at 50 rev/s that is 42.5 L/s = **2.55 m³/min**. At an air density of 1.2 kg/m³ the mass flow is ≈3.06 kg/min ≈ **184 kg/h**. At stoichiometric 14.7 : 1, fuel required = 184 ÷ 14.7 ≈ **12.5 kg/h** — about 46 kW at Worked Example 5.2's example consumption rate, a plausible mid-speed operating point. At 6,000 rpm with the same example breathing, airflow and fuel demand roughly double (≈25 kg/h, ≈93 kW), approaching Worked Example 5.2's 100 kW full-load scenario. *Interpretation:* air measurement, fuel delivery and power figures must agree within a few percent at the *same* speed and load; when a measured airflow implies far more fuel than the rail can deliver (or vice versa), the disagreement itself localizes the fault family — and capacity is always judged at peak breathing (highest speed × load), never at cruise.

## 5.6 Fuel delivery: from tank to rail

The electric pump — in-tank on most modern vehicles, which conveniently cools it in fuel — lifts fuel through a strainer and filter to the rail. The filter's job is not optional cleanliness: injector orifices are tiny, and a single particle can unbalance or stick a pintle. Rail pressure is set either by a mechanical regulator (return-type systems spill surplus fuel back to the tank; vacuum-referenced variants modulate pressure with manifold vacuum) or electronically (returnless systems place regulation at the pump or use pump-speed control, deleting the return line). In both architectures the rail's other job is damping: pulsations from the pump and injector events must not reach the injectors as pressure waves, or metering repeatability suffers.

Port-injection (PFI) rail pressures sit in the "few hundred kilopascal" region on typical teaching examples (roughly 3–4 bar is a commonly encountered order of magnitude — exact values are manufacturer-specific and must never be assumed). Gasoline direct injection (GDI) adds a cam-driven high-pressure pump and multiplies rail pressure into the megapascal region, because fuel must atomize against cylinder pressure during the injection window. The professional consequence is a discipline boundary, not a number: PFI lines are opened only after depressurization (Section 5.13), while GDI high-pressure lines demand trained personnel, correct tooling and the exact manufacturer's procedure — this textbook intentionally states no GDI service pressures or procedures beyond that boundary.

Modern in-tank modules commonly combine the pump, strainer sock, fuel-level sender and (on returnless designs) the pressure regulator in one serviceable unit, which is why module-level diagnosis follows Chapter 3's loaded voltage-drop discipline: a pump starved by corroded terminals or a tired ground delivers low volume while still producing plausible static pressure. Fuel quality is part of delivery health too — water contamination, microbial growth in long-stored fuel, and debris from a deteriorating tank can restrict strainers and bias injectors, leaving evidence (discolored filter contents, rust flecks) that a blind parts swap would discard. Record what the removed filter and fuel actually looked like; contaminated systems recur until the source is addressed.

> **Shop practice — static pressure is a weak test.** A pump can hold respectable pressure against a closed gauge yet fail to deliver volume when demand rises. Fuel starvation under load (Case 5.1) hides behind a normal idle pressure reading. Where the manufacturer specifies a flow/volume test it outranks a static pressure snapshot; where only pressure is specified, test it *under demand conditions* the procedure allows, and record conditions with the value (Chapter 4 discipline).

## 5.7 Air metering and throttle control

The ECU cannot command fuel it cannot predict air for, because in a port-injected engine the fuel must roughly match air that has not yet reached the cylinder. Two measurement philosophies dominate. Mass-airflow (MAF) systems measure incoming air mass directly (hot-film/hot-wire elements across whom passing air cools a heated element in proportion to mass flow) — accurate across altitude and intake modification, but vulnerable to contamination and to unmetered air entering downstream. Manifold-absolute-pressure (MAP) systems measure manifold pressure and compute air charge from pressure, engine speed, temperature and a volumetric-efficiency model stored in calibration — blind to intake leaks' effect on *measured* flow in the same way, but dependent on model correctness. Either way, intake-air temperature and barometric pressure corrections keep density honest.

The throttle sets the ceiling on air entry. Cable throttles link pedal to butterfly directly; electronic throttle control (drive-by-wire) inserts the ECU as a supervisor that arbitrates driver demand against stability, cruise, idle and emissions strategies. For diagnosis the practical points are three: an electronic throttle that defaults or sticks is a safety-relevant fault to be handled by procedure, never forced; airflow *restrictions* (clogged filter, crushed intake duct) starve the engine exactly like fuel starvation does, so "lean under load" investigations must check the air side with the same rigor as the fuel side; and volumetric efficiency is not a fixed engine constant — it varies with speed, load, valve timing strategy and intake/exhaust condition, which is why Worked Example 5.3 labels its 85% as an example for one operating point.

## 5.8 Injectors and pulse-width control

An injector is a fast solenoid valve: energizing the coil lifts a needle or pintle against spring and fuel-pressure forces, opening calibrated orifices for exactly the commanded duration. Fuel quantity per event is therefore pressure-dependent flow rate × effective open time. Effective open time is commanded pulse minus dead time — the milliseconds lost to coil inductance, needle travel and closing delay, which the ECU compensates by adding an offset to every pulse. At very short pulses (idle on small engines) dead time is a large fraction of the total, which is why injector characterization matters and why replacing injectors with a different type without calibration support corrupts idle fueling first.

Figure 5.2 shows the metering principle. Note what duty cycle protects: at 100% the injector never closes, atomization quality and per-event control vanish, and the ECU loses authority. Healthy calibrations reserve headroom, which is why Worked Example 5.2 sizes injectors at 80% maximum duty. Sequential (in-cylinder-timed) injection fires each injector once per cycle synchronized to its cylinder; older batch/group schemes fired several together — simpler, slightly less refined, and a reason idle quality and emissions improved as sequential control became universal. Balance between injectors matters as much as total flow: one injector flowing 15% low creates one lean cylinder that global fuel trims cannot fix, leaving a signature — a single-cylinder misfire or plug reading different from its neighbors — that Case 5.2's mirror image (one injector over-delivering) demonstrates from the rich side.

Deposits alter spray shape before they alter total flow, so two injectors with equal bench flow can still fuel their cylinders differently in the port — one atomizing cleanly, the other dribbling onto the port wall where it arrives late and unevenly across the cycle. The feedback system sees only the bank average (Chapter 4), so deposit-driven imbalance hides inside plausible global trims until a plug reads differently or a cylinder-contribution test exposes it. Cleaning is therefore a measured intervention with before/after flow and balance evidence, not a ritual: the manufacturer position for the exact injector type governs method and chemicals, and some units are service-replace-only.

![Figure 5.2 — Injector pulse width at idle versus high load (illustrative pulses; real values are engine- and condition-specific)](figures/CH05_injector_pulse.png)

## 5.9 Fuel trims revisited on the fuel side

Chapter 4 established that trims are corrections, not verdicts. On the fuel side they become a map of *where* metering has gone wrong. A single leaking or over-delivering injector drives the affected bank rich: negative trims on that bank only, one fouled plug, and — if the leak continues after shutdown — rail pressure bleeding down toward a flooded hot restart. A single weak injector does the opposite on one cylinder. Global (all-cylinder) idle-worst positive trims that normalize with speed point at unmetered air (Chapter 4 pattern); global load-worst positive trims point at delivery capacity — pump volume, filter restriction, kinked line, or a meter under-reading airflow — because demand, not leakage, scales with load. The discriminating habit is identical to Chapter 4's: change one variable (load, speed, temperature), watch which evidence moves, and let the pattern name the family before any part is touched.

| Feature | Port fuel injection (PFI) | Gasoline direct injection (GDI) |
|---|---|---|
| Injector location | Intake port, upstream of intake valve | In the cylinder head, spraying into the chamber |
| Fuel pressure regime | Low: a few hundred kPa (generic order) | High: megapascal region (generic order) |
| Homogenization aid | Port turbulence and valve heating aid vaporization | Spray targeting + in-cylinder motion; timing flexibility |
| Known generic issues | Deposit build-up at injector tip affecting spray | Intake-valve carbon (no port fuel washing), dilution if mis-serviced |
| Service discipline boundary | Depressurize, then open lines per procedure | High-pressure system: trained personnel + exact procedure only |

## 5.10 Performance: where power really comes from

Power is airflow × fueling accuracy × conversion efficiency, bounded by knock. Breathing improvements (less restrictive intake/exhaust, better valve events) raise volumetric efficiency; forced induction raises charge density. But every extra kilogram of air demands its proportional fuel within injector and pump capacity (Worked Example 5.2), spark timing must respect the knock limit for the fuel and chamber temperatures actually present, and the catalyst and oxygen sensors impose their own operating windows. This is why serious performance work is an integrated calibration exercise: hardware that moves the engine away from its calibrated breathing model without matching software produces faults, not speed — and mixture changes that defeat emissions controls are unlawful in many jurisdictions and destructive everywhere.

Altitude and temperature reduce air density and therefore power and airflow-proportional fueling together; a healthy closed-loop system compensates automatically, which is one reason MAF-based fueling holds mixture accuracy where a purely mechanical system could not. For the workshop, the transferable skill is plausibility: measured airflow, commanded pulse, fuel pressure/delivery and resulting torque behavior must tell one consistent story (Worked Example 5.3). When they do not, the inconsistency is the diagnosis's starting point.

Reading the torque and power curves from Chapter 2 beside fuel data completes the picture. Torque peaks where breathing and combustion efficiency together are best; power keeps rising while torque holds at speed. A fuel-side fault rarely respects those curves politely: volume starvation bites hardest at high airflow demand (high speed *and* load), a leaking injector corrupts low-airflow idle first, and a restriction in the intake tract mimics both by capping the air the fuel is trying to match. Plotting commanded pulse width against measured airflow — pulse should climb smoothly with air mass per cycle — exposes steps, plateaus and saturations that single readings conceal, and it gives the customer-facing explanation ('the engine asks for more fuel than the supply can deliver at highway load, and here is the trace') that turns an estimate into evidence.

## 5.11 Fault matrices

| Pattern | Likely family | Discriminating test |
|---|---|---|
| Lean surge/hesitation growing with load; positive trims load-worst | Fuel volume starvation or airflow-meter under-reading | Fuel pressure *and* flow under load per procedure; MAF plausibility vs MAP/speed model |
| Rough rich idle, one fouled plug, bank-negative trims | One over-delivering/leaking injector | Injector balance/leak-down test per procedure; rail pressure decay after shutdown |
| Single-cylinder misfire, others normal | Dead/weak injector, ignition or compression on that cylinder | Swap/isolate by procedure; injector pulse and resistance checks; then Chapter 2/4 sequence |
| Hard hot restart, long crank after heat soak | Pressure bleed-down (leaking injector/regulator/check valve) | Rail pressure decay test; plug reading for fuel fouling |
| No-start, no rail pressure | Pump supply, relay/fuse, wiring, pump itself | Voltage at pump under load (Chapter 3 drop method); pressure/flow per procedure |
| Normal idle, power loss with clean exhaust evidence | Restricted intake/airflow or exhaust back-pressure | Intake inspection; back-pressure test where specified; airflow plausibility |

## 5.12 Tools and equipment

| Tool/equipment | Use in this chapter | Boundary |
|---|---|---|
| Scan tool with live data/graphing | Pulse width, trims, MAF/MAP plausibility (Chapter 4 skills) | Record conditions; commanded ≠ delivered |
| Fuel pressure gauge kit (correct adapters) | Rail pressure at rest, idle and under specified load | Depressurize before disconnecting; catch fuel safely |
| Fuel flow/volume test gear (where specified) | Volume delivery — the test static pressure cannot replace | Use manufacturer-specified method only |
| Multimeter + clamp meter | Pump voltage-drop and current draw (Chapter 3 methods) | Live-circuit resistance prohibited (Ch. 3) |
| Injector test equipment (service/balance) | Flow balance and leak-down assessment | Follow procedures; match sets/calibration rules per manufacturer |
| PPE, eye protection, suitable extinguisher | Fuel work fire and spray precautions | No ignition sources; ventilation |

## 5.13 Safety precautions

> **Warning — fuel fire, spray and pressure.** Petrol and its vapor ignite readily and burn invisibly in bright light. Relieve fuel pressure by the manufacturer's specified method before loosening any line; expect sprayed fuel even after shutdown on systems that retain pressure; keep a suitable extinguisher at hand, eliminate sparks and smoking materials, protect eyes against pressurized spray, and keep fuel off hot surfaces and skin. Disconnecting the battery does not depressurize a rail. Gasoline-direct-injection high-pressure circuits are a trained-personnel-only boundary in this programme: no line is opened on the basis of this chapter.

Work in ventilated areas; soak up spills with approved materials and dispose of fuel-soaked waste as hazardous waste per local rules. Hot engines burn — exhaust components and recently run parts demand respect during pressure tests. The same discipline that protects the technician protects the diagnosis: an uncontrolled fuel spray is also destroyed evidence.

## 5.14 Manufacturer-specific limitations

No fuel pressure, injector flow rate, pulse time, duty limit or cleaning method in this chapter is a service specification; each is either a labelled teaching example or an order-of-magnitude orientation. Exact values, adapters, depressurization methods, injector coding/matching rules (some systems calibrate per-injector correction codes — always confirm for the exact vehicle), and blend-compatibility limits (notably higher ethanol blends and older fuel-system materials) come only from the vehicle manufacturer's service information. Ultraviolet-dye "miracle" cleaners, flush chemicals and ultrasonic baths each have manufacturer positions that vary; none is endorsed here generically. Performance modifications alter every assumption in Worked Examples 5.1–5.3 and require matching calibration and legality checks; a textbook cannot authorize them.

## 5.15 Case Study 5.1 — Lean surge under load (simulated)

**Complaint.** A port-injected sedan hesitates and surges when accelerating onto a highway, worse with air conditioning on; idle and gentle cruising feel normal. **Evidence pack (simulated).** No stored codes; long-term trims +6% at idle but +19% under load (positive = ECU adding fuel); rail pressure 310 kPa at idle (within the case's service range) falling to 190 kPa during a loaded road test with the gauge teed in per procedure; airflow plausible against the speed/load model. **Reasoning.** Chapter 4's pattern table: load-worst lean correction = delivery capacity family. Air-side plausibility is intact, ruling the meter down the list. Static pressure misled nobody who tested under demand: the pump was making pressure but not volume — classic for a restricted filter on this simulated vehicle, confirmed when the removed filter (service item, long overdue) showed heavy contamination and flow through a known-good filter restored loaded pressure to specification range. Filter replaced, loaded pressure and trims retested (trims settled near +4% both conditions), road test clean. **Lesson.** "Normal pressure" at idle is the beginning of a fuel-delivery test, not the end; volume under load is the discriminating variable, and it was measured before any pump was condemned.

## 5.16 Case Study 5.2 — Rich idle and the flooded plug (simulated)

**Complaint.** The same class of vehicle idles roughly, smells of fuel, and is hard to restart hot, though cold starts are acceptable. **Evidence pack (simulated).** Bank trims strongly negative at idle (−14% total), improving only slightly with speed; one spark plug fuel-fouled while its neighbors read normal; rail pressure decays rapidly after key-off (pressure-hold failure in this simulated case); no misfire code yet, but cylinder-contribution data show the fouled cylinder dragging. **Reasoning.** One cylinder rich with global feedback trying to compensate: negative trims on the bank, single-plug fouling, and pressure decay after shutdown point at one injector leaking fuel continuously — delivering fuel at idle that should not exist, and flooding the port during hot soak. A per-procedure injector leak/balance test isolated the unit; it was replaced (as a matched service action per the case's procedure) and trims, plug appearance and pressure-hold all normalized; hot restart verified under the original heat-soak conditions. **Lesson.** Injector faults are per-cylinder evidence first and global-trim evidence second; reading plugs and pressure decay found in minutes what shotgun injector-set replacement would also have "fixed" at several times the cost and none of the certainty.

## 5.17 Practical exercises

1. **Rig duty-cycle measurement.** On a fused training rig with an injector simulator, vary commanded pulse and cycle time; compute duty cycle for each setting and verify against the rig's indicator. *Expected:* duty values matching pulse ÷ cycle within instrument tolerance; correct identification of the setting where duty reaches 100%.
2. **Pressure under demand (simulated data pack).** Given rail-pressure traces at idle, cruise and full load for a healthy and a volume-starved system, identify which trace fails and name the next test. *Expected:* load-dependent fall identified as volume starvation; manufacturer flow test requested before pump replacement.
3. **Airflow cross-check calculation.** For a 1.6-litre engine at 4,000 rpm, VE 80% (example values), compute air mass flow and stoichiometric fuel demand; compare with a supplied injector-capacity figure. *Expected:* ≈ 2.6 m³/min air, ≈ 184 kg/h air, ≈ 12.5 kg/h fuel; capacity verdict with reasoning.
4. **Trim-pattern triage.** Three short evidence packs (idle-worst lean; load-worst lean; single-bank rich) — assign fault family and one discriminating test to each. *Expected:* unmetered-air, delivery-capacity and single-injector families respectively, with tests named, not parts.
5. **Injector sizing sanity check.** Given 74 kW, BSFC 280 g/kWh (example), four injectors and 85% maximum duty, compute the minimum rated injector flow. *Expected:* 20.7 kg/h ≈ 466 cm³/min total, 117 cm³/min average, ≥137 cm³/min rated per injector.

## 5.18 Common professional mistakes

- **Treating a healthy idle pressure reading as a passed fuel-delivery test** — volume under load is the discriminating test (Case 5.1).
- **Replacing injector sets on suspicion** — one leaking unit condemned by evidence (Case 5.2) costs a fraction of a set and teaches where to look next time.
- **Reading fuel trims as the fault** — trims are the symptom commentary; the fault is whichever link shifted metering (Section 5.9).
- **Opening fuel lines on battery-disconnected optimism** — residual pressure does not care about the ignition switch (Section 5.13).
- **Assuming injectors flow identically** — strainers, deposits and manufacturing tolerance unbalance them; balance testing exists for a reason.
- **Expecting hardware without calibration to add power** — breathing changes without matching fuel/spark maps create faults and risks (Section 5.10).

## 5.19 Emerging technologies

Direct injection continues to spread because in-cylinder timing of fuel delivery allows charge-motion and catalyst-heating strategies port systems cannot match, at the cost of high-pressure hardware, deposit management on intake valves, and stricter service discipline. Dual-injection systems (port plus direct) combine port injection's valve-washing and low-load refinement with direct injection's high-load benefits. Ethanol blending keeps pressuring materials compatibility and mixture-ratio detection: systems intended for higher blends carry flex-fuel sensing and compatible materials throughout, while others are certified only to a stated blend — the exact-vehicle limit governs, always. Electrification changes fueling indirectly: hybrid torque-fill softens transients, engine-off coasting alters catalyst thermal management, and start-stop duty stresses starting/charging components covered in Chapter 3. None of these trends changes the metering arithmetic of Section 5.5; they change where and when the same arithmetic is applied.

## 5.20 Chapter summary

Fuel injection is disciplined arithmetic executed in milliseconds: measured air becomes commanded pulse width, pulse width becomes delivered fuel, and delivered fuel must agree with rail pressure, injector capacity and engine demand at every speed. Stoichiometry and lambda define the target; duty cycle and volumetric efficiency define the operating space; fuel trims report the disagreement when hardware and command drift apart. The technician who tests pressure under load, reads trim patterns by condition, sizes injectors by calculation and respects pressure boundaries will solve fuel-system faults by evidence — and will recognize performance claims for what they are: airflow statements that must survive the same arithmetic.

## 5.21 Review questions

### Multiple-choice questions (choose the best answer)

1. The stoichiometric air–fuel ratio for petrol by mass is approximately:  A. 10.0 : 1  B. 20.0 : 1  C. 12.5 : 1  D. 14.7 : 1.
2. Lambda 1.00 indicates:  A. a rich mixture  B. a lean mixture  C. the actual ratio equals the stoichiometric ratio  D. zero fuel flow.
3. A lean mixture (lambda greater than 1) generally:  A. has excess air relative to fuel  B. contains more fuel than the available oxygen can burn  C. is richer than stoichiometric  D. guarantees maximum power.
4. Injector duty cycle is:  A. fuel pressure divided by rail volume  B. injector count divided by cylinder count  C. pulse-open time divided by total cycle time  D. pulse time multiplied by engine speed.
5. At 3,000 rpm on a four-stroke engine, one cylinder cycle takes:  A. 40 ms  B. 10 ms  C. 20 ms  D. 100 ms.
6. The fuel rail's role is to:  A. measure incoming airflow  B. return surplus fuel to the tank  C. distribute pressurized fuel to all injectors  D. store fuel for cold starts only.
7. A mass airflow (MAF) sensor primarily measures:  A. fuel pressure  B. throttle angle only  C. exhaust back-pressure  D. the mass of air entering the engine.
8. MAP-based air-charge estimation relies on:  A. coolant temperature alone  B. manifold pressure with speed and temperature corrections  C. fuel rail pressure  D. battery voltage.
9. Positive fuel trims generally mean the ECU is:  A. commanding direct injection only  B. disabling oxygen-sensor feedback  C. adding fuel beyond its base calculation  D. removing fuel.
10. A single dead injector on a four-cylinder engine most characteristically causes:  A. doubled rail pressure  B. misfire confined to one cylinder  C. no change at idle  D. all cylinders equally rich.
11. Fuel pressure normal at idle but falling under load points first to:  A. low engine oil  B. insufficient fuel volume delivery  C. a dirty air filter only  D. spark-plug fouling.
12. Before opening fuel lines, the first safety principle is to:  A. run the engine until the lines are empty  B. work quickly while parts are hot  C. depressurize per the manufacturer procedure  D. disconnect the battery only.
13. Port fuel injection sprays fuel:  A. into the exhaust manifold  B. into the intake port upstream of the intake valve  C. directly into the combustion chamber only  D. into the throttle bore only.
14. Gasoline direct injection differs from port injection mainly because:  A. it meters fuel with a carburetor  B. it uses no injectors  C. it needs no fuel pump  D. injectors sit in the cylinder at far higher fuel pressure.
15. Volumetric efficiency describes:  A. compression ratio squared  B. injector flow per millisecond  C. fuel pressure per unit volume  D. actual air charge versus cylinder swept volume.
16. Knock limits usable performance because excessive advance or boost:  A. drives abnormal combustion with damaging pressure peaks  B. reduces fuel pressure  C. extends injector pulse without limit  D. cools the intake charge.
17. Brake-specific fuel consumption expresses:  A. fuel used per unit of power produced  B. air used per cylinder  C. fuel pressure per injector  D. duty cycle per revolution.
18. Leaking injector(s) most typically produce:  A. rich corrections and possible hard hot restart  B. lean corrections only  C. zero fuel consumption  D. raised rail pressure at rest.
19. Returnless fuel systems differ from return-type systems because:  A. fuel is stored permanently in the rail  B. fuel sprays into the exhaust  C. they have no fuel pump  D. surplus fuel is not sent back through a separate return line.
20. Higher-ethanol fuel blends require:  A. larger carburetor jets only  B. assuming every engine accepts any blend  C. removing the fuel filter  D. checking manufacturer compatibility and control capability first.

### Short-answer questions

1. Explain why holding the mixture near stoichiometric matters for three-way catalyst operation.
2. Calculation: at 4,500 rpm, find one cylinder's cycle time on a four-stroke engine, and the duty cycle for an 18 ms pulse.
3. Why can static rail pressure be normal while fuel delivery still fails under load?
4. Compare port injection and direct injection by injector location and pressure regime (generic terms).
5. Idle-worst lean trims versus load-worst lean trims: what family does each suggest, and why?
6. Define volumetric efficiency and interpret an 85% value at one operating point.
7. List the first safe steps before opening any fuel line on a port-injection system.
8. Explain why one leaking injector causes hard hot restarting (two mechanisms).
9. Why do calibrations avoid sustained 100% injector duty cycle?
10. Why must intake or exhaust hardware changes be matched by calibration changes?

### Practical and analytical exercises

1. Using the training-rig data issued with the workbook, compute duty cycle at three speed/pulse combinations and identify the first setting that saturates the injector.
2. From the supplied pressure-trace pack, decide which vehicle has a volume-delivery fault and state the specified test you would request next.
3. Recompute Worked Example 5.3 for a 1.6-litre engine at 4,000 rpm and VE 80% (example values); state fuel demand at stoichiometric ratio.
4. For each supplied trim pack (idle-worst lean, load-worst lean, single-bank rich), name the fault family and one discriminating test.
5. Size injectors for a 74 kW four-cylinder engine at BSFC 280 g/kWh and 85% maximum duty (example values); show each step.

## 5.22 Answer guide (Chapter 5)

**MCQ:** 1-D, 2-C, 3-A, 4-C, 5-A, 6-C, 7-D, 8-B, 9-C, 10-B, 11-B, 12-C, 13-B, 14-D, 15-D, 16-A, 17-A, 18-A, 19-D, 20-D.
**Short answers (model points):** 1 Catalyst needs near-stoichiometric exhaust windows to oxidize CO/HC and reduce NOx simultaneously; sustained rich/lean extremes overwhelm storage/conversion and overheat or poison surfaces. 2 Rev time 60/4500 = 13.3 ms; cycle = 26.7 ms; duty = 18/26.7 ≈ 67%. 3 Pressure at zero/low flow only proves pump can dead-head; worn pump or restriction passes static test but cannot sustain volume at demand — test flow/loaded pressure. 4 PFI: injectors in port at low (few-hundred-kPa order) pressure. GDI: injectors in cylinder at megapascal-order pressure with trained-personnel service boundary. 5 Idle-worst: unmetered air leak dominates at small metered airflow. Load-worst: delivery capacity (volume/pressure/meter accuracy) cannot meet demand. 6 Actual charge mass/volume vs swept volume at stated conditions; 85% means the cylinder filled 85% of geometric displacement under those example conditions — varying with speed/load/VE factors. 7 Depressurize by specified method; ignition sources eliminated; extinguisher and ventilation ready; eye protection; expect residual spray; contain fuel safely. 8 Continuous delivery floods one port (rich cylinder, negative trims) and bleeds rail pressure during soak (low cranking pressure, wet plugs) — both delay hot firing. 9 At 100% the injector never closes: no per-event metering authority, poor atomization control, no reserve for transients or ageing. 10 Breathing model changes (VE/airflow) make base fuel/spark maps wrong; uncorrected result is lean/rich faults, knock risk and emissions defeat — calibration must match hardware within approval rules. **Practical/analytical:** Exercise 3 expected (examples): ≈2.6 m³/min air, ≈184 kg/h air, ≈12.5 kg/h fuel at stoichiometric (four-stroke: displacement drawn per revolution is halved). Exercise 5 expected: 20.7 kg/h ≈ 466 cm³/min total; 117 cm³/min average per injector; ≥137 cm³/min rated at 85% duty. (Exact data-set answers follow the exercise packs issued with the workbook.)

## 5.23 References and recommended reading

- Halderman, J. D. *Automotive Technology: Principles, Diagnosis, and Repair*. Pearson. (Fuel delivery, injection metering and service methods.)
- Erjavec, J. *Automotive Technology: A Systems Approach*. Cengage Learning. (PFI/GDI systems and performance fundamentals.)
- Duffy, J. *Modern Automotive Technology*. Goodheart-Willcox. (Fuel-system operation and workshop procedure.)
- Heywood, J. B. *Internal Combustion Engine Fundamentals*. McGraw-Hill. (Air–fuel ratio, volumetric efficiency and engine performance theory.)
- Robert Bosch GmbH. *Automotive Handbook*. (Injection system components and control principles.)
- Manufacturer service information for the exact vehicle — controlling source for fuel pressures, flow rates, depressurization, injector matching/coding, blend compatibility and any GDI high-pressure procedure.

> **Chapter status.** Draft v0.1 for qualified specialist review. All pressures, flows, pulse times and case values are labelled teaching examples or simulated data; exact-vehicle service information controls every specification and procedure.

---

*End of Chapter 5 (BTS-TB-05 v0.1). Companion workbook: Unit 05. Companion presentation/video: DAY05.*
