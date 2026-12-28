---
title: Modern Automotive Technology and Mechanical Excellence
subtitle: Chapter 6 — Modern Transmission Systems and Maintenance
eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
doc_label: COMPREHENSIVE TEXTBOOK — CHAPTER 6 (DRAFT v0.1)
organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
mode: 100% Online
duration: Two Weeks (14 Days)
website: www.tbuglobalextensionusa.com
president: Prof. Adeleke Daniel Durojaiye (PhD)
status_line: TEXTBOOK DRAFT v0.1 — Specialist review pending — 28 December 2026
short_title: BTS Textbook Chapter 6 — Transmissions
---
# Chapter 6 — Modern Transmission Systems and Maintenance

## 6.1 Chapter overview

An engine produces useful torque only across a limited speed band, while a road vehicle demands everything from a standing-start crawl up a grade to quiet high-speed cruising. The transmission is the negotiated settlement between those two truths. By trading speed for torque (low gears) or torque for speed (overdrive), and by disconnecting the engine from the wheels when the vehicle must stand still, every transmission type — manual, automatic, continuously variable, dual-clutch — solves the same problem with different machinery. This chapter explains that shared problem first, then each family's solution: friction clutch and constant-mesh gears with synchromesh in the manual box; fluid coupling, planetary gears and hydraulic control in the automatic; pulley-and-belt ratio variation in the CVT; and pre-selected dual clutches in the DCT. The final drive and differential, which apply their reduction in every gear and split wheel speeds in corners, complete the driveline picture.

Maintenance and diagnosis receive equal weight. Transmission fluids are working components, not lifetime scenery; levels are defined by temperature-specific manufacturer procedures; and the classic complaints — crunch, slip, flare, whine, shudder — each have discriminating tests that separate external causes (linkage, fluid, mounts, clutch hydraulics) from internal wear (synchromesh rings, friction packs, bearings). Worked examples make overall ratios, wheel torque, road speed and clutch capacity computable from first principles, using labelled teaching values throughout. As in every chapter, exact ratios, fluids, levels and procedures are manufacturer-specific; this chapter teaches how to reason about any of them.

## 6.2 Learning objectives

After studying this chapter you should be able to:

1. Explain why a fixed direct drive cannot meet a vehicle's road-speed and load range.
2. Define gear ratio, overall ratio and final-drive ratio, and calculate overall ratio from its parts.
3. Convert engine torque to wheel torque through a ratio, stating the efficiency assumption.
4. Relate engine speed, overall ratio and tyre circumference to road speed.
5. Describe constant-mesh manual gearing, synchromesh function and clutch torque capacity.
6. Explain torque-converter multiplication and lock-up in generic terms.
7. Describe planetary-gear ratio selection and hydraulic/electronic shift control conceptually.
8. Compare CVT and DCT ratio methods with manual and automatic transmissions.
9. Explain final-drive reduction and open-differential speed splitting.
10. Apply manufacturer-specific fluid level, condition and service discipline without generic assumptions.
11. Diagnose crunch, slip, flare, whine and shudder toward their fault families with discriminating tests.
12. Apply lifting, weight-control and hot-fluid safety rules to transmission work.

## 6.3 Key technical terminology

| Term | Meaning | Workshop example |
|---|---|---|
| Gear ratio | Input turns per output turn for one gear pair/selection | 3.60 : 1 in first gear (teaching example) |
| Overall ratio | Gear ratio multiplied by final-drive ratio | 3.60 × 3.90 ≈ 14.0 : 1 in first gear |
| Final drive | Fixed reduction after the gearbox, in every gear | 3.90 : 1 teaching example in Figure 6.2 |
| Direct drive | 1.00 : 1 selection, output at input speed | Fourth gear in the Figure 6.2 example |
| Overdrive | Ratio below 1.00 : 1, output faster than input | 0.80 : 1 fifth gear in Figure 6.2 |
| Synchromesh | Friction cones equalizing speeds before dog engagement | Wear shows as crunch on one specific shift |
| Clutch (manual) | Friction coupling connecting engine to gearbox input | Capacity sized in Worked Example 6.3 |
| Countershaft | Layshaft carrying the larger low-gear wheels | See Figure 6.1 power flow |
| Torque converter | Fluid coupling multiplying torque near stall | Automatic launch without a friction clutch |
| Planetary set | Sun, planet and ring gears combined for ratios | Members held/released by clutches and brakes |
| Differential (open) | Splits speed between wheels, equalizes torque | One wheel on ice spins freely |
| ATF / MTF | Automatic / manual transmission fluids | Specification always per manufacturer |
| Stall | Converter turbine held while impeller turns | Maximum multiplication point (generic) |
| Backlash | Small free play between meshing gear teeth | Measured against manufacturer limits only |

## 6.4 Foundational concepts: the speed–torque trade

Power is torque multiplied by angular speed, and an idealized gearbox (ignoring losses) conserves power: halve the output speed and the output torque doubles. Real gearboxes lose a few percent per mesh to friction and churning, but the principle governs everything. In first gear the worked example ratios (3.60 × 3.90 = 14.04 : 1) turn a modest 200 N·m of engine torque into ideally 2,808 N·m at the wheels — force enough to move a laden vehicle away against gravity and rolling resistance — while the wheels turn at 1/14th of engine speed. In overdrive (0.80 × 3.90 = 3.12 : 1 overall) the same engine cruises the wheels nearly three times faster per engine revolution, trading away torque the highway no longer needs in exchange for lower engine speed, noise and fuel consumption.

Figure 6.2 makes the trade visible. Low gears are long bars: high ratio, high multiplication, low road speed per engine speed. Direct drive (1.00 : 1) passes speed unchanged; overdrive bars fall short of the 1.00 line because the output genuinely outruns the input. Reverse bars look like first gear in length — the multiplication is similar — but an idler has flipped the direction. The final-drive bar stands apart with its divider because it multiplies in *every* selection; overall ratio is always the product, never the gearbox ratio alone. Two corollaries matter diagnostically. First, engine-speed-dependent symptoms (present in neutral, following rpm) live upstream of the gearbox ratios, while road-speed-dependent symptoms (following wheel speed in every gear) live downstream — a discrimination used in Section 6.11. Second, gear spacing decides how far engine speed falls on each upshift (Worked Example 6.2): the next gear must land the engine back in its strong torque band, which is why closely spaced ratios feel refined and widely spaced ones feel gappy, quite apart from brand loyalties.
Road load explains why both extremes exist. Aerodynamic drag rises with the square of speed, so cruising demands modest torque at high wheel speed; rolling resistance is roughly constant; and gradient or acceleration adds a large, sometimes dominant, term at low speed. A laden vehicle starting on a grade may need several times the wheel torque of level cruising — torque multiplication in low gears supplies exactly that peak without demanding an engine twice the size. Conversely, specifying first gear tall enough for comfortable highway speed would leave the engine unable to launch the vehicle at all. Gearbox development is therefore the art of covering a torque-demand surface that spans an order of magnitude with a finite set of ratios, each overlapping the next by enough to keep the engine in its working band (Worked Example 6.2).


![Figure 6.2 — Gear ratios and torque multiplication (illustrative example ratios only — every transmission differs)](figures/CH06_gear_ratios.png)

## 6.5 Worked examples

**Worked Example 6.1 — Overall ratio, wheel torque and road speed.** *(Generic teaching values.)* First gear 3.60 : 1, final drive 3.90 : 1, engine torque 200 N·m at the operating point. Overall ratio = 3.60 × 3.90 = **14.04 : 1**. Ideal wheel torque = 200 × 14.04 = **2,808 N·m**; allowing 85% driveline efficiency (example), ≈ **2,387 N·m** actually delivered. Road speed at 3,000 engine rpm: wheel speed = 3,000 ÷ 14.04 ≈ 214 rpm; with a tyre circumference of 2.0 m, distance = 214 × 2.0 ≈ 428 m/min ≈ **25.7 km/h**. *Interpretation:* first gear is a creeping gear by design — enormous wheel force, tiny road speed — and the numbers confirm the design intent rather than being arbitrary.

**Worked Example 6.2 — Engine-speed drop on upshift.** Using the same example ratios, an upshift from first (3.60) to second (2.10) at 6,000 rpm: road speed is unchanged, so engine speed in second = 6,000 × (2.10 ÷ 3.60) = **3,500 rpm** — a drop of 2,500 rpm. *Interpretation:* gear spacing is a comfort-and-pessaging decision as much as a mechanical one; the drop must land the engine where it can pull the taller gear without labouring, which is why final-drive choice and gear spacing are developed together.

**Worked Example 6.3 — Clutch torque capacity.** *(Teaching values.)* A single dry friction disc has two working faces. Transmissible torque = μ × clamp force × mean friction radius × number of faces. With μ = 0.35 (example), clamp force 3,500 N (example) and mean radius 0.105 m (example): T = 0.35 × 3,500 × 0.105 × 2 ≈ **257 N·m**. Against a 200 N·m engine, the safety factor is 257 ÷ 200 ≈ **1.3** — enough margin for engagement shock and wear, not so much that pedal effort becomes punishing. *Interpretation:* when a clutch slips under load, something in this product has fallen — μ (contamination, glazing, wear), clamp (spring/pressure-plate condition) or effective radius — and the formula tells the technician which evidence to gather.

## 6.6 Manual transmissions and the clutch

Figure 6.1 shows the constant-mesh principle: the input shaft (engine side, through the clutch) drives a countershaft whose gears mesh permanently with output gears. Every forward pair is always meshed; selecting a gear means locking one output gear to the output shaft. The locking is done by a sliding sleeve whose dog teeth engage the gear — but dog teeth cannot clash at mismatched speeds, so synchromesh cones first friction-match the gear to shaft speed, then the sleeve finishes the engagement silently. Crunch on one shift, with others clean, is therefore synchromesh evidence (Section 6.15), while crunch everywhere points at the common path: linkage adjustment, fluid level/condition, or clutch drag (the clutch not fully releasing, so the input shaft keeps turning when the driver expects neutral).

The clutch itself is the friction device quantified in Worked Example 6.3: a facings-covered disc clamped between flywheel and pressure plate, released by a diaphragm spring through hydraulic or cable actuation. Slip under load with a fully released pedal implicates disc condition, contamination (oil from a leaking seal is the classic), or clamp loss; drag implicates release travel, hydraulics, disc warp or pilot sticking. Linkage (rod or cable to the selector shaft) sits upstream of every internal suspicion: a misadjusted cable can mimic synchromesh failure exactly, which is why Case 6.1's evidence pack checks it first. Reverse needs its idler gear to flip output direction; it is conventionally unsynchronized or lightly synchronized and demands a full stop before engagement — grinding into reverse is operator/mechanism evidence, not necessarily internal failure.
Shift quality itself is tribology in action. Synchromesh blocker rings are friction devices designed around a specified fluid viscosity and friction behavior: oil that has sheared thin with age, or been replaced by an incorrect specification, slows synchronization and brings back crunch that no adjustment can cure, while correct fluid restores the designed friction. Cold oil drags more, which is why cold-shift complaints must be retested at operating temperature before any internal verdict — the same temperature discipline that governs automatic level checks in Section 6.10. Gear noise, by contrast, speaks in whine whose pitch follows shaft speed; a whine present in several gears at the same road speed belongs downstream (Section 6.9), while a whine confined to one loaded gear belongs to that pair's tooth condition.


![Figure 6.1 — Manual gearbox power flow through constant-mesh pairs (generic schematic; synchromesh sleeves omitted)](figures/CH06_gearbox_schematic.png)

## 6.7 Automatic transmissions: fluid coupling and planetary gears

The automatic replaces the driver's clutch leg with a torque converter: an impeller driven by the flexplate flings fluid against a turbine driving the gearbox input, with a stator redirecting flow to multiply torque when turbine speed lags impeller speed (near stall, at launch) and a lock-up clutch bridging the two mechanically at cruise for efficiency. There is no friction-disc launch wear because there is no solid contact to wear — the trade is heat, managed by fluid cooling, and the need for hydraulic pressure to operate everything downstream.

Behind the converter, one or more planetary sets provide the ratios. Each set combines a sun gear, planet carrier and ring gear; holding any member still with a brake (multi-plate clutch pack) and driving another yields a ratio, and modern automatics chain two or three sets under multi-element clutch/brake control to reach six, eight, ten or more forward ratios plus reverse. Shift execution is hydraulic (valve body, accumulators) under electronic solenoid control, increasingly adaptive: the controller learns clutch fill characteristics and trims apply pressures to keep shifts consistent as friction material ages. That adaptivity is a diagnostic consideration — a fault corrected adaptively over weeks can mask its own onset, and a repaired unit may need the manufacturer's adaptation/reset procedure before shift quality can be judged fairly. Fluid in an automatic is simultaneously hydraulic medium, friction-interface conditioner, coolant and lubricant; its level, condition and exact specification are therefore diagnostic evidence of the first rank (Section 6.10), and low level from a cooler-line leak remains the opening hypothesis in flare/slip complaints (Case 6.2).
Control has eroded the old purely hydraulic divide: pressure-regulating and shift solenoids execute software strategies, torque-converter clutch strategies manage shudder-prone lockup windows, and fault defaults (limp-home selections with fixed gears and raised line pressure) protect the unit while alerting the driver. For diagnosis the hierarchy is stable — fluid level and condition, cooler flow, electrical/solenoid command-versus-actual evidence from scan data, then internal friction-element condition — because each upper layer can imitate the layer below it. A flare caused by aerated low fluid and a flare caused by a burnt 2–3 friction pack feel identical from the driver's seat; they separate only at the fluid check and pressure evidence, in that order.


## 6.8 CVTs and dual-clutch transmissions

A belt or chain CVT varies ratio continuously: two pulley pairs change their effective diameters by axial movement, the belt rides at the diameter ratio portional to demand, and electronic control positions the engine at its efficient or requested operating point while the ratio absorbs the difference. The gains — no gear steps, engine held near best-efficiency speed — come with belt/pulley traction limits sized by clamping force and fluid friction design, which is why CVT fluid specification is unusually unforgiving and why ratio (engine-speed versus road-speed) behaviour feels different from stepped boxes. Ratio hunting or shudder evidence points first at fluid condition, clamping control and pulley/belt wear evidence per the manufacturer's test procedures, never at generic adjustments.

A dual-clutch transmission is two manual gearboxes sharing one output: odd gears on one input shaft with its clutch, even gears on a coaxial second shaft with its own clutch. Driving in third, the even side pre-selects fourth; the shift is a clutch swap, executed in milliseconds with no torque interruption. Dry-clutch DCTs (smaller torque) behave like two friction clutches and inherit their wear/drag diagnostics; wet-clutch DCTs run their clutches in fluid and add automatic-style fluid discipline. For the workshop the unifying point is that every family's *external* evidence — fluid, mounts, cooling, control signals, adaptation state — precedes internal condemnation, whatever the badge on the case.

| Family | Ratio method | Launch connection | Fluid's critical roles |
|---|---|---|---|
| Manual (MT) | Selected constant-mesh pair, synchromesh engagement | Friction clutch (dry) | Gear lubrication; synchromesh friction behavior |
| Automatic (AT) | Planetary sets, members held/driven by clutch packs | Torque converter (+ lock-up clutch) | Hydraulics, friction conditioning, cooling, lubrication |
| CVT | Belt/chain on variable-diameter pulleys (continuous) | Converter or clutch pack (design-dependent) | Traction friction at pulleys; clamping control |
| Dual-clutch (DCT) | Two layshafts, next gear pre-selected | Twin friction clutches (dry or wet) | Wet-clutch friction/cooling on wet designs; gear lubrication |

## 6.9 Final drive and differentials

The final drive is the last fixed reduction: a hypoid/worm gear pair (or chain/gear set in transaxles) applying its ratio in every forward gear (Figure 6.2). In front-wheel-drive transaxles gearbox and final drive share a casing; in longitudinal layouts a propeller shaft carries torque rearward — introducing its own joints, supports and vibration evidence (Chapter 7). The differential then splits that torque to the two wheels while allowing different wheel speeds. Its planet bevel gears walk around their spider pin whenever wheel speeds differ, which is exactly cornering; on a straight road the spider does not rotate relative to its carrier. The open differential's equal-torque character is also its famous weakness: grip exists only up to twice the traction of the *slipping* wheel, so one wheel on ice accepts all the speed and none of the progress. Limited-slip units and electronic traction control manage that limit by biasing or braking — both are torque-management layers over the same bevel-gear core, and both are diagnosed by behaviour (one-wheel spin, chatter on turns, brake-based intervention) before any casing is opened.
All-wheel-drive layouts multiply the question: a transfer case or centre differential must also apportion torque front-to-rear, whether by fixed split, viscous coupling, multi-plate clutch or a second differential, and its behaviour joins the fault matrix (binding on turns, judder at parking speeds, overheated coupling fluid). The workshop principle is unchanged — identify which element is being asked to slip, by acoustic and speed-source pattern first, and test that element by its manufacturer's procedure. Wheel-speed-dependent evidence gathered during a road test, with selection and load varied one at a time, separates gearbox, final-drive, differential and tyre sources more reliably than any single lift inspection.


## 6.10 Fluids and maintenance discipline

Manual-gearbox oil lubricates gears and synchromesh friction surfaces; automatic fluid additionally operates clutches, cools elements and conditions friction. Both degrade by heat, oxidation, wear debris and time, and both are specified exactly — viscosity grade, friction characteristics and additive package — because synchromesh cones and automatic friction packs are *designed around* their fluid's friction behaviour. Topping a gearbox with an unconfirmed "universal" product can manufacture the very crunch or shudder brought in for repair.

Level checking is procedural, not folkloric. Many automatics define correct level by fluid temperature window (read via scan-tool data where no dipstick exists) with the engine idling in a specified selector position and the vehicle level; manual boxes commonly use a fill-level plug on level ground. Sealed-for-life marketing language varies by manufacturer and duty cycle and never overrides the service schedule for the exact vehicle. Evidence habits: smell (burnt friction material), color and particles on a magnet/drain (normal fine fuzz versus chunks and glitter), cooler-line weepage, and fluid consumed by a leak all belong in the record before any internal verdict. Service intervals, fluid specifications and any adaptation procedures after fluid/filter service come from manufacturer information for the exact vehicle — this chapter asserts none of them generically.
Condition evidence deserves the same system as level evidence. A drain-magnet harvest of fine grey fuzz is normal wear made visible; bright chips, needle-roller fragments or friction-material flakes are failure debris announcing a specific element, and their quantity and material (steel versus bronze-colored friction or bushing debris) aim the next test. Automatic fluid that smells burnt has exceeded its friction-film design temperature history even if its level is correct, which shifts suspicion from supply to the slipping element that overheated it. Record fluid appearance, odor, level-procedure conditions and debris as found, photograph where workshop policy allows, and retain suspect fluid samples when warranty or dispute resolution may require them — fluid evidence is perishable the moment the system is refilled.


## 6.11 Fault matrices

| Pattern | Likely family | Discriminating test |
|---|---|---|
| Crunch on one shift only | That gear's synchromesh (after linkage, fluid, clutch-drag checks) | Pattern isolation: one gear vs all gears; drag test; linkage measurement |
| Clutch slip under load, rpm rises without road speed | Friction disc μ/clamp loss (wear, oil contamination) | Load test in top gear per procedure; inspect for seal leaks; pedal/hydraulic travel check |
| Automatic flare (rpm surges during one shift) | Low fluid/pressure or worn apply elements for that shift | Fluid level/condition per procedure; line-pressure evidence; scan-tool shift/adaptation data |
| Whine following road speed in all gears | Final drive, bearings or tyre noise | Coast vs drive comparison; lift-and-listen per procedure; tyre swap/examination |
| Vibration under load at road speed | Mounts, propeller-shaft joints/phasing, wheel balance | Visual mount/joint inspection; road-speed vs engine-speed discrimination (Ch. 7) |
| Harsh/delayed engagement | Pressure control, solenoids, adaptation state, fluid condition | Scan data for commanded vs actual pressure; fluid evidence; adaptation history |
| No Drive in any selection | Converter/pump failure, catastrophic internal damage, low fluid | Fluid level first; pressure test per procedure; stall evidence only by specified test |

## 6.12 Tools and equipment

| Tool/equipment | Use in this chapter | Boundary |
|---|---|---|
| Scan tool (transmission live data) | Ratio/slip evidence, solenoid commands, fluid temperature for level procedure | Follow enabling conditions; record conditions |
| Transmission jack + rated stands/lift | Supporting vehicle and gearbox weight safely | Never a single jack alone; rated points only |
| Pressure gauge kit (where specified) | Line-pressure evidence per manufacturer procedure | Procedure-specific; hot-fluid precautions |
| Dial indicator / torque wrench (specified values) | Backlash/runout measurement, fastener torque | Limits and torques from service information only |
| Fluid handling kit (pump, measures, clean containers) | Level/service work without contamination | Exact specification fluid only |
| PPE and spill control | Hot ATF, chemical and lifting hazards | See Section 6.13 |

## 6.13 Safety precautions

> **Warning — lifting, weight and hot fluid.** A gearbox is heavy, awkward and stored-energy-adjacent: support it with a transmission jack or suitable rated equipment before the last mounts come out, keep hands out from between casing and mating faces, and never work under a vehicle supported only by a jack. Clutch pressure plates contain a loaded diaphragm spring — treat the assembly as stored energy and follow the compression/release procedure. Automatic fluid runs at engine-coolant temperatures during level checks: expect scald risk, protect eyes and skin, and control spills immediately. Never run a driveline with wheels raised and any person positioned where a rotating shaft, tyre or vehicle movement could reach them.

Chock wheels, apply the parking brake appropriately to the procedure, and confirm stand placement on structural points before hands or tools go under. Draining hot fluid into the wrong container or onto skin converts a routine level check into an injury; the procedure's temperature window (Section 6.10) is a safety control as much as a measurement control.

## 6.14 Manufacturer-specific limitations

Every ratio in Figure 6.2, every torque in Section 6.5 and every capacity in Worked Example 6.3 is a labelled teaching example. Production ratios, final drives, converter stall characteristics, fluid specifications and service levels, backlash limits, adaptation procedures and sealed-unit policies differ by manufacturer, model and year, and the service information for the exact vehicle controls all of them. Internal repair (bearings, synchromesh, friction packs, valve bodies) falls under manufacturer procedures and specialized equipment beyond this chapter's scope; the workshop competence taught here is external evidence gathering, correct family-level diagnosis, safe removal/refitting support and verified post-repair testing — knowing precisely where generic knowledge stops.
That boundary is professional competence, not limitation: knowing that a valve-body overhaul, a planetary-set rebuild or a DCT clutch adaptation lives inside specialized procedures — with press tools, specified clearances and software routines — is what prevents well-meant generic work from converting a diagnosable fault into an undiagnosable one. The correct generic deliverable at that boundary is an evidence pack (patterns, fluids, pressures, scan records, road-test conditions) complete enough for the specialist facility to act without repeating the diagnosis, plus a verified refit and function test on return.


## 6.15 Case Study 6.1 — The crunch that was not a gearbox (simulated)

**Complaint.** A manual-gearbox hatchback crunches on the 2→3 upshift, worse when cold; all other shifts are clean. The vehicle was quoted a full gearbox overhaul elsewhere. **Evidence pack (simulated).** The crunch is confined to one shift (family evidence: that gear's synchromesh *or* anything common that expresses worst in that selection). Linkage measurement shows selector cable adjustment at the edge of its specified window (case value); fluid level correct, condition dark but particle-free; clutch releases fully with no drag on the standstill engagement test. Cable adjustment is corrected first — cheapest, external, and a required procedure step before internal suspicion — and the crunch reduces but remains on a cold 2→3 shift with a double-clutch demonstrating clean engagement. **Reasoning and resolution.** Drag-free, level-correct, adjusted: the remaining pattern is the 3rd-gear synchromesh itself (worn blocker ring in this simulated case). The overhaul scope was revised to the affected synchromesh assembly and bearings as inspected, versus the original full-unit quote, with fluid replaced to specification and post-repair shift quality verified hot and cold. **Lesson.** Single-shift crunch has a mandatory external checklist (linkage, fluid, drag) because each mimic is cheaper than internal work and each masquerades perfectly; only after the checklist does "synchromesh" become a diagnosis rather than a guess.

## 6.16 Case Study 6.2 — The flare that smelled burnt (simulated)

**Complaint.** An automatic sedan flares — engine speed surges briefly with a feeling of slipping — on the 2→3 shift, worse after a long highway run; engagement into Drive is occasionally delayed on hot starts. **Evidence pack (simulated).** A weep at a cooler-line union; fluid dark with a burnt odor; scan-tool fluid temperature 78°C (inside the case procedure's level-check window); level measured per that procedure is below specification (case values). Line-pressure evidence is low-normal; no solenoid electrical faults; adaptation history shows the controller progressively trimming shift pressure to mask the flare. **Reasoning and resolution.** Hot-worse flare plus physically low fluid plus a leak trail names the family before any internal verdict: apply pressure falls as level falls, worst when fluid is hot and thin and demand is highest. The cooler line was repaired, fluid corrected to the specified level *at procedure temperature* with the specified fluid, leaks rechecked hot, and the controller's adaptation state addressed per the manufacturer's procedure before shift quality was judged; a loaded road test reproduced clean 2→3 shifts at operating temperature. **Lesson.** In automatics, fluid level and condition are internal-diagnosis evidence, not preliminaries to it — and measuring level at the wrong temperature manufactures false verdicts in both directions.

## 6.17 Practical exercises

1. **Ratio arithmetic.** From Figure 6.2's example ratios, compute overall ratios in 1st and 5th gear with the example final drive. *Expected:* 14.04 : 1 and 3.12 : 1, with the multiplication shown.
2. **Road-speed calculation.** An engine at 2,500 rpm in direct drive (1.00 : 1) with a 3.90 : 1 final drive and 2.0 m tyre circumference: compute road speed. *Expected:* wheel speed ≈ 641 rpm; ≈ 77 km/h.
3. **Upshift drop.** At 6,000 rpm in first (3.60), compute engine speed after shifting to second (2.10) at unchanged road speed. *Expected:* 3,500 rpm; drop of 2,500 rpm, with reasoning.
4. **Crunch triage.** Three evidence packs (misadjusted linkage; clutch drag; single-gear synchromesh wear) — assign the discriminating test that separates each. *Expected:* linkage measurement, release/drag test, pattern isolation after external checks, respectively.
5. **Clutch capacity check.** With μ = 0.35, clamp 3,500 N, mean radius 0.105 m and two faces (teaching values), compute capacity and safety factor against 200 N·m. *Expected:* ≈257 N·m; factor ≈1.3.

## 6.18 Common professional mistakes

- **Condemning synchromesh before linkage, fluid and clutch-drag checks** — the external mimics are cheaper and common (Case 6.1).
- **Measuring automatic fluid level at the wrong temperature or not level** — the number produced is fiction (Case 6.2).
- **Topping gearboxes with unconfirmed universal fluids** — friction products are specified because friction elements are designed around them.
- **Judging shift quality before adaptation state is addressed after repairs** — learned corrections can mask faults and can also outlive them.
- **Chasing road-speed whine into the gearbox** — bearings, final drive and tyres live downstream and are separated by the Section 6.4 speed-source test.
- **Supporting vehicles or gearboxes inadequately during removal** — the classic preventable workshop injury pattern (Section 6.13).

## 6.19 Emerging technologies

Step counts keep rising — eight, nine and ten-speed automatics narrow ratio gaps (Worked Example 6.2's lesson industrialized) while adding apply elements the controller must coordinate. DCTs refine clutch control for smoothness at low speed, CVT belt/chain systems widen ratio coverage, and hybridized gearboxes add electric machines for torque fill, electric launch and engine-off driving — the same planetary and clutch foundations under additional control layers. Battery-electric vehicles collapse the gearbox problem almost entirely: electric motors deliver maximum torque from zero speed, so a single fixed reduction (the final-drive concept alone) serves all road speeds, a design treated with its electrical safety boundaries in Chapter 8 and requiring no multi-ratio servicing skills beyond reduction-unit fluid and inspection discipline per manufacturer. The diagnostic constants survive every trend: ratios still trade speed for torque, fluids still carry friction evidence, and external causes still precede internal verdicts.
Hybrid dedicated transmissions (DHTs) deserve a generic note: they combine a small ratio set with one or more electric machines so the engine can be held near efficient operating points or disconnected entirely in electric driving, and their clutches and planetary hardware follow the same physical logic as Sections 6.7–6.8 under additional electrical supervision. Servicing such units adds the high-voltage boundary of Chapter 8 to the mechanical discipline of this chapter; nothing here authorizes opening HV-adjacent transmission casings on a conventionally trained basis, and manufacturer information plus appropriate authorization govern every such task.


## 6.20 Chapter summary

A transmission keeps a narrow-band engine matched to a wide-band road. Manual boxes do it with constant-mesh pairs, synchromesh and a friction clutch whose capacity is simple arithmetic; automatics with a torque converter, planetary sets and fluid-borne electronic control; CVTs with pulley geometry; DCTs with twin pre-selected layshafts. The final drive multiplies in every gear, the differential splits speed while equalizing torque, and fluids — specified exactly and measured procedurally — report the health of every friction surface inside. Diagnose by pattern and speed source, check the external checklist first, respect lifting and hot-fluid boundaries, and let ratio arithmetic — not folklore — predict what a healthy gearbox should feel like.

## 6.21 Review questions

### Multiple-choice questions (choose the best answer)

1. The primary purpose of a gearbox is to:  A. increase the engine's peak power  B. store fuel for cold starts  C. cool the coolant  D. keep the engine in its useful torque band while varying wheel speed and torque.
2. A gear ratio of 3.60 : 1 means:  A. output torque is divided by 3.6  B. the input turns once per 3.6 outputs  C. the output turns once for every 3.6 input turns  D. road speed rises 3.6 times.
3. An overall ratio in first gear is obtained by:  A. multiplying gear ratio by final-drive ratio  B. adding gear ratio to final-drive ratio  C. squaring the gear ratio  D. dividing by compression ratio.
4. A 1.00 : 1 selection is called:  A. overdrive  B. stall  C. direct drive  D. reverse.
5. An overdrive ratio such as 0.80 : 1 means:  A. output speed is greater than input speed  B. no torque reaches the wheels  C. output speed is lower than input speed  D. the ratio is locked at idle.
6. A torque converter multiplies torque most strongly when:  A. the lock-up clutch is engaged  B. the vehicle coasts downhill  C. turbine speed is much lower than impeller speed near stall  D. the gearbox is in overdrive.
7. Planetary gear sets change ratio by:  A. varying belt pulley diameters  B. locking the differential  C. a carburetor venturi  D. holding or driving different members (sun, carrier, ring) with clutches and brakes.
8. Synchromesh in a manual gearbox:  A. replaces the friction clutch  B. equalizes gear and shaft speeds before engagement  C. multiplies torque 3.6 times  D. drives the final drive.
9. Clutch slip under load most commonly indicates:  A. a dirty air filter  B. incorrect spark timing  C. worn, glazed or contaminated friction faces or lost clamp force  D. low fuel pressure.
10. An open differential:  A. disconnects engine drive  B. lets the wheels rotate at different speeds with ideally equal torque  C. doubles torque to both wheels  D. locks both wheels together.
11. A CVT changes ratio by:  A. locking the torque converter  B. varying effective pulley diameters under a belt or chain  C. engaging clutch packs on planetary sets  D. changing spark timing.
12. A dual-clutch transmission shifts by:  A. torque-converter slip only  B. vacuum advance  C. pre-selecting the next gear on one shaft while the other clutch drives  D. belt and pulley movement.
13. Automatic fluid level procedures are temperature-specific because:  A. level is always correct cold  B. correct level is defined at a specified temperature by procedure  C. fluids never change volume with heat  D. all dipsticks are interchangeable.
14. Crunch confined to one shift most directly implicates:  A. wheel bearings  B. a leaking injector  C. the alternator  D. that gear's synchromesh after external checks.
15. Harsh automatic shifts direct first checks to:  A. headlamp aim  B. tyre pressures  C. spark plugs only  D. fluid level/condition and pressure-control evidence.
16. The final-drive reduction applies:  A. in every forward gear  B. only in reverse  C. to neither wheel torque nor speed  D. only in top gear.
17. Safe gearbox removal requires:  A. secure vehicle support and proper weight control of the gearbox  B. reliance on the factory jack alone  C. working under a jack-supported vehicle  D. removing every mount before supporting the unit.
18. A whine following road speed in all gears points to:  A. downstream components such as final drive, bearings or tyres  B. engine accessories only  C. the fuel pump  D. the cooling fan only.
19. Reverse in a simple manual gearbox needs an extra idler gear to:  A. reduce gear noise  B. lock the clutch  C. increase the ratio range  D. reverse the direction of output rotation.
20. A CVT holds the engine near:  A. maximum rpm at all times  B. idle speed at all times  C. zero speed when moving  D. an efficient operating speed while ratio varies smoothly.

### Short-answer questions

1. Why cannot a vehicle use a fixed 1 : 1 engine-to-wheel drive across its whole speed and load range?
2. Calculation: gear ratio 2.10, final drive 3.90, engine torque 180 N·m — find overall ratio and ideal wheel torque.
3. Explain torque-converter torque multiplication and the purpose of the lock-up clutch.
4. How does each of MT, AT, CVT and DCT select its ratios (one distinguishing mechanism each)?
5. Why does an open differential allow one wheel to spin uselessly on ice?
6. List the external checks required before condemning synchromesh for a crunch.
7. Why must automatic fluid level be measured by a temperature-specified procedure?
8. Calculation: shifting at 6,000 rpm from 3.60 to 2.10, what is the new engine speed at unchanged road speed?
9. State one benefit and one cost of overdrive top gears.
10. List the safety essentials for removing a transmission from a raised vehicle.

### Practical and analytical exercises

1. From Figure 6.2's example ratios, compute overall ratios in 1st and 5th gears and explain which suits hill starts and which suits highway cruising.
2. Compute road speed at 2,500 rpm in direct drive through a 3.90 : 1 final drive with 2.0 m tyre circumference (example values).
3. Given the simulated evidence pack (hot-flare on one shift, burnt fluid, weeping cooler line, low level at procedure temperature), write the fault-family conclusion and the ordered next actions.
4. For crunch complaints in three supplied mini-cases (linkage, clutch drag, synchromesh), state the discriminating test separating each.
5. Recompute clutch capacity for μ = 0.30, clamp 4,000 N, mean radius 0.11 m, two faces (teaching values) and the safety factor against a 200 N·m engine.

## 6.22 Answer guide (Chapter 6)

**MCQ:** 1-D, 2-C, 3-A, 4-C, 5-A, 6-C, 7-D, 8-B, 9-C, 10-B, 11-B, 12-C, 13-B, 14-D, 15-D, 16-A, 17-A, 18-A, 19-D, 20-D.
**Short answers (model points):** 1 Engine torque exists in a narrow speed band; road load/speed range is far wider — fixed drive would stall the vehicle at launch or overspeed the engine at cruise; ratios trade speed for torque both ways. 2 Overall = 2.10 × 3.90 = 8.19 : 1; ideal wheel torque = 180 × 8.19 ≈ 1,474 N·m before losses. 3 At low turbine speed the stator redirects flow to add torque reaction (multiplication near stall); lock-up clutch bridges impeller/turbine mechanically at cruise to remove slip losses and heat. 4 MT: selected constant-mesh pair + synchromesh; AT: planetary members held/driven by clutch packs under hydraulic/electronic control; CVT: pulley diameter ratio under a belt/chain; DCT: pre-selected layshaft gear on the alternate clutch. 5 Open diff delivers equal torque both sides; the low-grip wheel caps total drive at twice its limit while spinning, starving the gripping wheel. 6 Linkage/cable measurement; fluid level and condition; clutch release travel and drag test; then pattern isolation (one gear vs all). 7 Fluid expands with temperature and level marks/procedures are calibrated to a stated window; wrong temperature gives a wrong level and false internal verdicts. 8 New speed = 6,000 × 2.10 ÷ 3.60 = 3,500 rpm. 9 Benefit: lower engine speed/noise/fuel use at cruise. Cost: less wheel torque multiplication, so grades/high load may force downshift (in automatics) or labouring (in manuals). 10 Rated stands/lift points and transmission jack; weight supported before last mounts removed; hot-fluid protection; spring stored-energy respect; chocks and driveline-awareness; no person under jack-only support. **Practical/analytical:** Exercise 5 expected (teaching values): T = 0.30 × 4,000 × 0.11 × 2 = 264 N·m; factor vs 200 N·m ≈ 1.32. (Exact data-set answers follow the exercise packs issued with the workbook.)

## 6.23 References and recommended reading

- Halderman, J. D. *Automatic Transmissions and Transaxles*. Pearson. (Automatic and transaxle operation, service and diagnosis.)
- Halderman, J. D. *Automotive Technology: Principles, Diagnosis, and Repair*. Pearson. (Manual transmissions, clutches and drivetrain service.)
- Erjavec, J. *Automotive Technology: A Systems Approach*. Cengage Learning. (Transmission families and maintenance fundamentals.)
- Duffy, J. *Modern Automotive Technology*. Goodheart-Willcox. (Driveline operation and workshop procedure.)
- Heywood, J. B. *Internal Combustion Engine Fundamentals*. McGraw-Hill. (Engine operating range and vehicle performance context.)
- Manufacturer service information for the exact vehicle — controlling source for ratios, fluids, levels, pressures, adaptation procedures and internal repair specifications.

> **Chapter status.** Draft v0.1 for qualified specialist review. All ratios, torques, temperatures and case values are labelled teaching examples or simulated data; exact-vehicle service information controls every specification and procedure.

---

*End of Chapter 6 (BTS-TB-06 v0.1). Companion workbook: Unit 06. Companion presentation/video: DAY06.*
