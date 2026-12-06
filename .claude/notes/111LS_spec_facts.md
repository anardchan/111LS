# 111LS — WRAP Hydraulic Specification C1: fact sheet

Source: `24060 250919 111 Lorimer Street Docklands - Hydraulic Specification C1.pdf` (text dumps in `.claude/work/extract/111LS_raw/` and `.../111LS/`).
Page refs "p.N" = the footer "Page: N of 112" printed on each page (equals PDF page for the main body; appendices 17.x run past p.112 to PDF p.147).
**Everything below is DESIGN INTENT (consultant spec, tender/construction issue), NOT as-installed.** Where the spec contradicts itself or other sources, it is flagged **[CONFLICT]**. The spec is a D&C tender document: it uses "shall / the Contractor" wording, so equipment named is "X or approved equal" unless stated.
Where a table was garbled in text extraction (pipework schedule p.42, equipment schedule pp.94-97) I used the layout dump to reconstruct it; reconstructed rows are marked (reconstructed).

---
## 1. Document / parties

- Title: "111 Lorimer Street, 111 Lorimer Street Docklands, VIC 3008 — Hydraulic Specification". Revision **C1 (Construction Issue)**, Job No **24060**, dated **19/09/2025**. Earlier revision P1 Preliminary Issue 01/02/2024. Authors/issuers shown as SKN/JV (P1, issued SKN) and AB (C1, issued AB). (cover, Document Amendments p.2)
- Document for (client/principal): **MONNO**, Level 2, 28 Clarendon Street, Southbank VIC 3006. (Document Properties, p.2)
- Document by (hydraulic consultant): **WRAP Engineering Pty Ltd**, Level 2, 600 Church Street, Cremorne VIC 3121; ACN 612 992 720; T 03 9428 7987; E info@wrapengineering.com.au; www.wrapengineering.com.au. (cover, p.2)
  - Tender form (cl.16, p.105) gives a different WRAP address: 132 Chestnut Street, Cremorne VIC 3121. **[CONFLICT]** (address differs; use cover/Document Properties address unless told otherwise.)
  - SEW offer letter lists "WRAP Engineering E-mail: hydapplications@wrapengineering.com.au". (App. 17.2)
- Head/main contractor: **Crema** (named only as "Crema" / "Head Contractor" / "Main Contractor"; no full name or address in spec). Warranty/DLP/headworks agreed "between Crema and MONNO". (cl.2.2.2, 2.3.3, 2.7.11, 7.3.1, 14.1)
- Architect: **not named** in the spec ("the Architect" / "architect's schedule"). (cl.2.3.7, 2.7.1)
- Authorities and consultants named (cl.2.1.2, p.7):
  - Fire authority: Fire Rescue Victoria.
  - Building Surveyor (Victoria): **Floreancig Smith Building Surveyors**.
  - OH&S authority: WorkSafe Victoria.
  - Fire Engineer: **RED Fire Engineers**.
  - Electrical supply authority: Citipower.
  - Local council: Melbourne City Council.
  - **Local water supply authority: South East Water (SEW).**
  - Gas supply authority: **Multinet Gas**; gas technical regulator Energy Safe Victoria (but see Gas section — building is designed all-electric).
  - ESD consultant: **HIP V. HYPE** (HIPV).
  - Environmental Protection Authority.
- Applicable codes listed: NCC 2019 Amendment 1, AS/NZS 3500 set, AS 3688, AS 4020, AS 4552, AS 3666, Plumbing Regulations 2018, Gas Safety (Gas Installation) Regulations 2018, OH&S Act 2004, ESV Regulations. (cl.1.3, p.5)
- South East Water contacts (from connection offer, App. 17.2, dated 14 April 2025, Case 47239844, File 24PD9917, WRAP ref 24060):
  - Case officer Violeta Calle +613 9552 3582; Manager Property Development Serena Barbarich.
  - Backflow containment test results to backflow@sew.com.au.
  - Recycled water inspections: SEW Plumbing Team Leader 9552 3426 / 0409 408 310; recycledwater@sew.com.au / (03) 9552 3219.
  - Trade waste dept 9552 3662, trade.waste@sew.com.au / tradewaste@sew.com.au. SEW faults & emergencies 132 812.
  - Reticulated water/sewer extension works under file 24PD9917 Case 47211431 (Anthony Drossinis / Lanco Group 9468 9803). (App. 17.2 cl.2.5, 2.6)
- Spec section numbering skips clause 12 (11 -> 13); contents list "17 Appendices".

## 2. Building description (DESIGN INTENT)

- "A tower upon an approximate 3,406 sqm site, including apartments, retail and food and beverage tenancies on ground, and car parking on levels 1-5." (cl.1.1, p.3)
- Drawing schedule (cl.1.2, pp.3-4) shows levels: Ground, 1-31 and Roof; includes **Level 5 Mezzanine** (H305(M), H405(M)). Drawings H000-H602 (water schematics H600/H601; stormwater schematic H602; typical apartment H500/H550). Level 31 and roof level have layouts, so building ~31 storeys + roof.
- Counts used for check metering (cl.2.3.1 p.14, 2.3.2 p.14, 2.3.6 p.17): **391 apartments** (cold, hot, non-potable check meters), **5 office tenancies**, **1 F&B tenancy**. SEW offer (App.17.2 cl.2.1.1, financial conditions) is for **406 apartments, 5 offices, 1 F&B** (412 lots; 406 x 20mm drinking and recycled remote check meters). **[CONFLICT]** 391 (WRAP) vs 406 (SEW).
- No explicit "BTR" / Build-to-Rent wording in the spec. An embedded network is referenced for energy (cl.2.1.4). Spec text carries template wording for "pool area", "penthouse terraces", "townhouses", "mail room", "bin room" in acoustic table (cl.10.1-10.4 pp.89-90) — treat as generic, not as confirmed facility.
- Plant locations named: **Roof** (heat pump HW plant HWP-1, HW circulators HWCP-2); **Level 5 Mezzanine** (cold water break tank CWT-1, cold water booster CWP-1, clean rainwater pumps RWP-1, authority recycled-water break tank/back-up pump set, FFDV-1 compressor); **Ground Floor** (grease trap GIT-1, dirty rainwater pump RWP-2, FFDV-2, metering). **Level 15** has a 50 L electric HW unit HWP-2 (text reads "Level 15, &" so could be "Level 15 & ..."; layout dump shows "Level 15, &" — verify). (cl.13, pp.94-97)
- ESD targets: exceed NCC 2019 J1-3 by 10%; avg 7.5-star NatHERS; Green Star Buildings 4-star; **all-electric, no fossil fuels**; 100% renewable energy via embedded network; WELL credits; contractor to allow building tuning, commissioning and Green Star/WELL reports. (cl.2.1.4, p.7)
- Fire: designed on Fire Engineering "Performance" basis; read fire engineering assessment (cl.2.1.3). Regulation 129 (Fire Authority) requirements apply (cl.2.3).
- Fishermans Bend Framework requirements drive non-potable reuse (cl.2.3.6).
- Spec calculated demands: domestic cold water Probable Simultaneous Flow **22.0 L/s**; sewer **6,300 Loading Units**; rainwater reuse (clean) PSF **7.0 L/s**; irrigation allowance **2.0 L/s** (to be confirmed by landscape contractor); authority recycled water PSF **9.0 L/s**. (cl.2.3.1, 2.3.3, 2.3.6)

## 3. Services — specified system descriptions (DESIGN INTENT)

### 3.1 Water authority / connections / metering

- Local Water Supply Authority = **South East Water**. (cl.2.1.2 p.7; App.17)
- Drinking water: new **dual DN150 tapping** from existing water main in **Lorimer Street** (SEW offer: existing DN300 PVC-M main; divide valve with 2 x DN150 tee insertions for fire + general; PFI sheet says tapping main 225mm MSCL **[CONFLICT]** 300 PVC-M vs 225 MSCL). One tapping feeds domestic cold water, the other fire services. (cl.2.2.2 p.9, 2.3.1 p.13; App.17.1 and 17.2 cl.2.1.1)
  - SEW approvals: general supply max **23 L/s** (dual); fire service max **45 L/s** (dual). SEW is not required to ensure pressure adequate for firefighting (s.165(5) Water Act). (App.17.2 cl.2.1.1)
  - SEW NOTE: SEW recommended against servicing from the Lorimer St frontage due to future tram works (access for repair). Acknowledged on acceptance. (App.17.2 cl.2.1.10)
  - From 17 March 2025 SEW's contractor performs general-service tapping and meter assembly (not applicable where fire service incorporated). (App.17.2 p.2)
  - PFI (SEW, issued 28/01/2025, expires 28/01/2026): top water level 99 m, assumed elevation 2 m; 95th-percentile fire flow residual pressure West 85 m @0 L/s, 78 m @40, 74 @50, 71 @60; East 86 m @0, 84 @40, 83 @60; no data at 75/100 L/s. (App.17.1)
  - An on-site pressure and flow test is to be done with the fire contractor. (App.17.1)
- Main metering: new DN150 **fire service metering assemblies** (gear-shut isolation valves, magflow meter, testing ferrule, single check valve testable). SEW: 2 x DN150 electromagnetic meters (240 V direct-wired, no plug), single check valve testable downstream of meter. (cl.2.3.1 p.13; App.17.2 cl.2.1.9)
- New DN150 **domestic cold water service metering assemblies**: gear-shut isolation valves, dirt box, water meter, strainer and backflow device to AS3500 and SEW. SEW: 2 x DN150 drinking water main meters. (cl.2.3.1 p.13; App.17.2)
- Fire service table E flanges: 1 x DN150 downstream of metering for feed hydrant/suction hydrant; 1 x DN150 for combined hydrant & sprinkler; 20 mm gauge line and branches on trident for fire contractor. (cl.2.2.8 p.12)
- Recycled water (SEW Class A): single **DN50** tapping from "proposed recycled water main in **Normanby Road**" per spec cl.2.3.6 (p.17); SEW offer says 50 mm service from proposed 150 mm recycled main in **Rogers Street**, max 5 L/s single supply. **[CONFLICT]** Normanby Rd vs Rogers St. SEW recycled main/offtake being constructed under file 24PD9917 / Case 47211431; SEW will not allow connection/meter until reticulation main complete. (cl.2.2.4 p.10, 2.3.6 p.17; App.17.2 cl.2.2, 2.5)
  - Recycled/non-potable main metering assembly: DN50 with gear-shut isolation, dirt box, meter, strainer and backflow device per AS3500/SEW. (cl.2.3.6 p.17)
  - SEW mandatory recycled water inspections: Meter to Structure, Rough-In, Commissioning. Locking device on recycled meter until SEW commissioning. (App.17.2 cl.2.2.1; SEW recycled guide)
- Check meters (cl.2.3.1 p.14; 2.3.2 p.14-15; 2.3.6 p.17), all with **pulse output for BMS/EMS**, remote-read capable:

| Meter | Use | Location | Qty |
|---|---|---|---|
| Authority DN20 | Apartment cold water | Hydraulic services cupboard each floor | 391 |
| Authority DN20 | Office tenancies cold | Hydraulic services cupboard | 5 |
| Authority DN25 | F&B tenancy cold | Hydraulic services cupboard | 1 |
| Hot Water Operator DN20 | Apartment hot water | External to each apartment, above access panel | 391 |
| Authority DN20 | Apartment non-potable | Hydraulic services cupboard each floor | 391 |
| Authority DN25 | Office/commercial non-potable | Hydraulic services cupboard | 5 |
| Authority DN100 | "Clean" rainwater system backup | Level 5 Mezzanine | 1 |
| Authority DN32 | "Dirty" rainwater system backup | Ground Floor | 1 |

  - SEW offer lists 2 x 50 mm RW check meters (rainwater re-use DIRTY and rainwater tank CLEAN) - **[CONFLICT]** with spec DN100/DN32. (App.17.2 financial conditions)
  - Authority check metering manifolds in cupboards accessible from common corridor, complete with PRVs, isolation valves and a **non-metallic spacer**. (cl.2.3.1 p.14)
  - Private check meter assemblies at high level behind min **450x450 access panel**, with PRVs and isolation valves. (cl.2.3.1; 2.3.2)
  - Hot water operator metering assemblies at high level, 450x450 access panel adjacent to each apartment entry door (corridor); meters supplied by the **Hot Water Operator**, installed by contractor. (cl.2.3.2 p.15)
  - SEW: each unit/tenancy has its own meter and approved isolation valve (not a stop tap), meter tag with unit number. (App.17.2 cl.2.1.4-2.1.6)

### 3.2 Backflow prevention
- Make: **'Wilkins' RMC type or approved equivalent**; fitted with isolating valves and strainers, in-line serviceable. Types: Reduced Pressure Zone (RPZ), Double Check Valve (DCV) assembly (stainless steel replaceable seats), Vacuum Breakers (VB). (cl.7.5, 7.5.1, 7.5.2 p.75)
- Application: RPZ for cold water at property boundary; testable DCV for cold water to mechanical services and landscape; **vacuum breakers on all hose bib valves**; VBs min 300 mm above highest point served. (cl.7.5 p.75)
- Also: single check detector assembly + check meter for fire service (cl.2.2.2); backflow devices to branches serving mechanical plant areas, landscape, etc. per AS3500.1 (cl.2.2.2 p.9); backflow device downstream of recycled and rainwater supply lines at interface (SEW std cond 5.2, App.17.2).
- SEW assessment: **potentially HIGH backflow hazard**; containment BPD required at outlet of each main water meter (general and fire), at/near property boundary. **Retesting of containment BPDs required annually**; commissioning and yearly test results to be forwarded to backflow@sew.com.au (AS/NZS 2845; tested by accredited person at intervals of not more than 12 months). Owner responsible for maintaining. (App.17.2 cl.2.1.8 p.5; SEW registration form conditions p.1-2)
- Rainwater tanks supplying toilets/laundry must have approved automatic change-over device with backflow prevention; tanks must not be filled directly with potable or Class A water. (App.17.2 cl.2.4.1)
- Spec requires backflow devices certificate in O&M (cl.15.1.2 p.101-102).

### 3.3 Domestic cold water
- Reticulated from main meter to all areas; **constant-pressure in-line pump system** "pressure separated from the authority main through the use of a cold water **break tank** unless otherwise approved". (cl.2.3.1 p.13-14; 7.2 p.72)
- Booster **CWP-1** (Level 5 Mezzanine): All Purpose Pumps packaged constant-pressure set, **3 pumps arranged 2 duty / 1 standby**, in-line vertical multistage "VM-10", TEFC IEC motors, **8.8 L/s @ 1,220 kPa each, 11.0 kW, 415 V 3-ph each**, control panel remote from pumps, alarms. (cl.13.1 p.94)
  - Set features (cl.7.2.1 pp.72-73): common galvanised skid; stainless suction/discharge manifolds; per-pump isolation and NRVs; 20 mm test outlet/drain valves; liquid-filled SS pressure gauge; **60 L accumulator** with isolation valve; 4-20 mA pressure transducer; VSD inverter per pump; duty alternation, staged operation, auto fault changeover, anti-seize start cycle; low/high pressure shutdown; hydrostatic level sensor in supply tank (316 SS, 4-20 mA, 10 m cable); HMI touch screen (hours run log, event/trend logging, speed/current/pressure set point); voltage-free alarms to BMS; IP44 lockable enclosure with forced ventilation; site commissioning by All Purpose Pumps technician (start procedure, program set points, check controls/alarms, commissioning report sheet).
- Break tank **CWT-1** (Level 5 Mezzanine): 316 stainless steel externally bolted panel tank, **10,000 L effective**, "Alstore Panel Tanks and Engineering or approved equal". (cl.13.1 p.94)
  - Tanks: ID plate (purpose, maker, manufacture date), 600x600 access hatch top + external ladder, inlets/outlets/overflow, **sludge drain**, level controls, air relief vent, internal liner suitable for potable water, AS 4020 + WaterMark; 7-day static test pre-delivery; warranty per Crema-MONNO project warranty schedule. (cl.7.3.1 p.74)
- Pressure design: min 150 kPa / max static 500 kPa at outlets (cl.7.1 p.72); cold water to kitchens/toilets/utilities max **350 kPa**, min 150 kPa (cl.7.6 p.76); cold water to HW units and mech plant max 500 kPa, min **300 kPa** (cl.7.6). cl.2.3.1/4.1 state 200 kPa min at outlets and **350 kPa min to centralised hot water plant** **[CONFLICT]** (350 vs 300 kPa min to HW plant).
- **PRVs**: 'Caleffi' Series 536 adjustable or equal, inlet capability 2,500 kPa; fitted so max static pressure at any outlet is **350 kPa**. Fitted on cold water per drawings (floor branches / meter manifolds) and on the hot water branches at risers so HW pressure = cold at each level; PRVs not on the floor-level HW flow and return line; HW PRV rated 80 degC. Hot and cold pressures at tap sets equal. **Specific set-pressure per PRV is not given beyond the 350 kPa max** — see drawings. (cl.7.11.2 p.77-78; 8.6.2 p.82; 2.3.2 p.14)
- Max velocities: cold water 1.5 m/s (cl.7.1) / 2.0 m/s generally and 2.5 m/s in plant rooms (cl.7.6, 4.1); hot 1.2 m/s. **[CONFLICT]** internal inconsistency on cold water velocity.
- Valve pressure ratings: valves on cold water pump system min 2,400 kPa; mains reticulation before pump set min 1,700 kPa; general min 1,000 kPa. (cl.4.26.1 p.54)
- Valve makes: Johns Valves (isolating <=65 mm gate valves, NRVs); Keystone butterfly >65 mm; Tour & Andersson STAD/STAF balancing valves; ME Mack strainers; Dobbie/Bundenburg gauges and thermometers; Mason flexible connections; Rosemount Annubar flow devices. (cl.4.26.1-4.26.8 pp.54-55)
- Appliance protection: automatic water-stop device on flexible-hose appliances (washing machine, dishwasher, ice machine); water hammer arrestors on hot and cold lines to appliances with solenoid valves. (cl.7.8, 7.9 p.77)
- Hose taps: 20 mm anti-vandal (loose key), with isolation valve and vacuum breaker; to plant rooms, overflow relief gullies, landscape areas. External hose taps on balconies and anti-vandal hose tap in bin room for wash-down (non-potable). (cl.7.7.2 p.77; 2.2.1 p.9)
- Pipework: Type B copper, silver-brazed capillary; Rehau Class 20 PEX permitted downstream of PRV for floor branches. (cl.2.3.1 p.14; 7.6 p.76)
- Valves located on all supply lines in amenities with no dead leg > 6 m. Isolation valves so individual areas/floors can be isolated. (cl.4.27 p.56; 7.11.3 p.78)

### 3.4 Domestic hot water
- **Centralised air-sourced heat pump** hot water plant HWP-1 on the **Roof**, commercial-rated, outdoor, with electric boost. Rheem Australia "or approved equal". (cl.2.3.2 p.14; 8.3.1 p.79; 13.2 p.94)
  - HWP-1 (reconstructed): **6 x 35 kW air-to-water heat pumps**; **22 x 1,000 L stainless steel storage tanks** + **2 x 1,000 L stainless tanks with 3 x 5 kW electric elements**; delivery 65 degC @ 50 degC rise; **21,230 L first-hour delivery** with 3,539 L/h recovery @ 10 degC ambient; primary circulation pumps and BMS connection. (cl.13.2 p.94)
  - Heat pump details: COP 4.0 at 20 degC/65% RH; **R134a refrigerant**; epoxy-coated Cu/Al evaporator; marine-grade aluminium casing; AS3498 and WaterMark; sensors (tank, flow, inlet, discharge, refrigerant discharge, HP/LP transducers, evaporator coil with auto-defrost); BMS/EMS outputs. (cl.8.3.1 p.79-80)
  - Stainless tanks: 316 SS, pickled and passivated, max working pressure **850 kPa**; **TPR valve 850 kPa (900 kW relief)** with integral tundish; polyethylene insulation, stucco aluminium cladding. Enamel option: 25 mm sacrificial anode, TPR 850 kPa. (cl.8.3.1 p.80)
  - Primary circulator: **Grundfos** on separate frame. (cl.8.3.1 p.80)
  - TPR / expansion control valve relief drains in copper to tundish. (cl.8.7 p.82)
- **HWP-2**: Level 15 (per schedule) 50 L electric storage unit, 2.4 kW single phase, 65 degC, Rheem or equal (localised electric storage, AS1056, WaterMark). (cl.13.2 p.95; 8.3.2 p.80)
- Building **circulation pumps HWCP-2** (roof plant deck): Grundfos **MAGNA 25-120 N**, 2 pumps duplex duty/standby, **1.5 L/s @ 150 kPa**, 240 V 1-ph 10 A each, control panel with temperature sensor, alarm, BMS, weatherproof enclosure. (cl.13.2 p.95). Spec description (cl.8.4 p.80-81): All Purpose Pumps packaged circulation pump system; canned-motor in-line pumps; **thermostat temperature probe set to 60 degC**; dual controller duty/standby; IP56 lockable enclosure; volt-free alarm to BMS. Also "primary and secondary" hot water circulating pumps (cl.2.3.2 p.14).
- Temperatures: generate/store min **65 degC** (cl.8.1) / store min **60 degC**, supply min 65 degC (cl.8.2); cl.2.3.2 states plant generates min 65 degC and personal hygiene fixtures 43-50 degC. (cl.2.3.2 p.14; 8.1-8.2 p.79)
- HW reticulation: flow and return loop per floor; PRV on final branch off-take (not on floor flow/return). **Dead legs max 2.0 L** (AS3500.4), electrical **heat trace** where exceeded, heating dead leg to within 5 m of furthest point of use. (cl.2.3.2 pp.14-15)
- Pipework: Type B copper, silver soldered/brazed; floor flow/return loops copper; apartment branch off-takes Rehau Class 20 PEX (cl.2.3.2 p.15) / Rehau RAUTITAN droppers (cl.8.5 p.81).
- Expansion: joints at max 18 m centres, "Bestobell bellows type" (cl.8.9 p.83); Bells Microflex X-press SS bellows generally (cl.4.21 p.51).
- Automatic balancing valves, isolation valves on HW system (cl.2.3.2). Balancing valves T&A STAD/STAF (cl.4.26.4).
- BMS: plant, meters (pulse) and alarms interface to BMS/EMS. (cl.2.3.2, 8.3.1, 8.4)
- **Gas hot water**: cl.2.2.1 (p.9) lists "Centralised gas hot water plant providing hot water..." and cl.8.3 (p.79) refers to "(gas and electric)" plants. These appear to be template carry-overs; the specified plant is heat pump + electric (cl.2.3.2, 13.2). See Gas section. **[CONFLICT]**

### 3.5 Tempered / TMV
- **Thermostatic mixing valves (TMVs)** to **accessible personal hygiene fixtures**: max **43 degC**; supplied with ball isolation valves and **stainless steel lockable wall box**. Make: **FM Mattsson** or equal; stop taps, NRVs and strainers on each inlet. (cl.2.2.2 p.9; 2.2.3 p.10; 8.2, 8.8.1 p.82)
- **Tempering valves** to **residential (apartment) personal hygiene fixtures**: max **50 degC**; with ball isolation valves; make **Rye or Reliance** or equal; stainless steel box with lockable hinged cover. (cl.8.2, 8.8.2 p.83). Note cl.2.2.2 p.9 words it as "ambulant personal hygiene fixtures" for tempering valves - **[CONFLICT]** wording; cl.8.2 says "residential".
- Design limit outlet temps: non-accessible personal hygiene fixtures 50 degC; accessible 43 degC. (cl.8.1 p.79)
- Temperature test: provide at completion written temperature results at most / least / mid disadvantaged basins from the hot water plant; **notation in O&M that this testing is required on a 12-monthly basis**. (cl.8.8.3 p.83)
- Copies of TMV/tempering certification, commissioning and operational test records required on completion. (cl.8.8.1 p.83; cl.15.1.2 p.102)

### 3.6 Non-potable / rainwater reuse / recycled water
- Two systems (cl.2.3.6 pp.16-17):
  - **"Clean" system**: **60,000 L above-ground** rainwater tank + constant-pressure pump and filtration set; supplies **WC flushing and washing machine stop taps** (apartments; "WC cistern stop taps ... on ground floor" per cl.2.2.1). Roof stormwater drains to this tank via gravity (cl.2.3.5).
  - **"Dirty" system**: **70,000 L below-ground** tank + pump/filtration set; supplies **irrigation**. Fed from trafficable terraces, balconies, canopies (cl.2.3.5 p.16).
  - Back-up: authority recycled water (SEW Class A) reticulated from main meter to the **Level 5 mezzanine break tank and back-up pump set**; constant-pressure set backs up both clean and dirty systems. Automatic back-up from potable via solenoid when rainwater tank empty or pump failure, with backflow devices. (cl.2.2.4 p.10; 2.3.6 p.17)
- Rainwater pump sets: **RWP-1** Level 5 Mezzanine: horizontal multistage, 3 pumps (2 duty/1 standby), **7.21 L/s @ 1,220 kPa each**; **RWP-2** Ground Floor: horizontal multistage, 2.0 L/s @ 750 kPa each (qty TBC). Both All Purpose Pumps packaged units with filtration set, remote control panel and alarms. (cl.13.5 pp.96-97)
- Packaged set features (cl.9.2.1 pp.85-86): duplex horizontal multistage pumps (415 V); **100 micron automatic backwash screen filter** (timer controlled, BMS volt-free for backwash valve position); **2-stage cartridge filtration, 20 micron then 5 micron** polypropylene felt (rated 800 kPa) with differential pressure filter monitor and change alarm; **UV disinfection unit** (SS housing, quartz sleeve, lamp-life diagnostics); mains water change-over valve with double check backflow valve; accumulator; float level switch; galvanised skid in weatherproof Colorbond enclosure.
- Rainwater tank warranty: min **10 years** against defective materials/workmanship (cl.9.3.1 p.86). Tank 316 SS panel / fibreglass AS 2634 / PE AS 4766 options.
- Pressures: treated rainwater to WCs max 350 kPa, min 150 kPa; to irrigation solenoids max 500 kPa, min 300 kPa. Velocity max 2.0 m/s (2.5 m/s plant rooms). (cl.9.4 p.87)
- Identification: tap sets **purple**, signage "Non-potable Water Supply"/"Recycled Water. Do Not Drink"; valves marked recycled water contents; recycled pipework colour **Lilac** (see 11.5). (cl.9.5.1 p.87; 9.9 p.88; 11.5 p.92; App.17.2 SEW std cond 6)
- Washing machine taps: recycled stop tap to right of CW (hot, cold, recycled) for horizontal, or below for vertical (SEW std cond 6.2). (App.17.2)
- SEW condition: drinking water must not be used for toilet flushing, garden watering, washing down etc. while recycled supply is available. (App.17.2 std cond 5.1)

### 3.7 Sanitary drainage / sewer
- Sewer connection: **new DN225 property connection branch** to sewer main in Lorimer Street, gravity to a **new authority manhole**, with **new boundary trap and reflux valve**; branch terminates 1,000 mm clear of building (SEW build-over-easement). New authority maintenance structure designed/built by SEW-accredited consultant/contractor engaged by Principal. (cl.2.2.5 p.11; 2.3.3 p.15)
  - Sewer load 6,300 LU. (cl.2.3.3)
- System: "**fully vented modified system with air admittance valves** (AAVs)" to AS3500.2; mechanical condensate via tundishes with self-sealing devices to sanitary or stormwater. (cl.2.3.3 pp.15-16) - AAVs: **Studor** or equal, in accessible locations (cl.4.32.1 p.59). **No RVASS / Converge / Sovent-type proprietary system is named.**
- **Sewerage pump station** (in-ground; All Purpose Pumps below ground sewage pump station or equal): glass-filament-wound one-piece chamber (AS2623/AS1546.1), 600x600 galvanised cover class B, **dual IP68 submersible vortex pumps** with SS grinder head, 10 m cable, lifting chains, NRV/isolation to common rising main; dual pump controller IP56, lockable isolator, auto alternation, thermal overload, audible/visual alarm, volt-free alarm to BMS; float switches. **No tag/location given in the schedule** (commissioning report list includes "Sewer Pump Out"). (cl.5.2.1 pp.60-61; 14.2.5 p.100)
- Sewer pipework: UPVC DWV below and above ground; HDPE below ground >3 m deep; Ensign cast iron epoxy-lined with 316 SS "Norma" couplings "throughout the apartments"; Silere / Rehau Raupiano acoustic pipes for high STC. (cl.4.2 p.42; 4.5 p.44; 4.9 p.46; 5.4.1-5.4.5 p.62)
- Inspection openings at stack base, each floor level and heads of graded wastes; reflux valves at accessible location with riser and heavy-duty cast iron lid; **overflow relief gullies** external with removable grates. (cl.5.15-5.17 p.64)
- Floor wastes: **SPS** (SPS-DG100SF, stainless) set with clamping ring, weep holes, trap; bleed/trap primer arrangement to keep trap seal. Silt/bucket traps: SPS (SPS-Q200SR6-BT in garbage rooms) in bin areas and loading docks. (cl.5.13-5.14 p.63-64; 13.6 p.97)
- Stainless in-wall **M.A. Griffiths** 50 mm tundish with hinged cover for washing machine discharge (cl.4.2 p.42); heavy gauge spun brass tundishes in plant (cl.5.12 p.63).
- Stacks near ground in car parks protected by 5 mm galvanised top-hat to 1,500 mm (cl.4.24 p.53).
- Subsoil/groundwater **must not** discharge to sewer (SEW, App.17.2 cl.2.3.4). Subsoil drainage / sump pumps are civil scope (cl.2.5.4 p.19).

### 3.8 Trade waste
- Trade waste from F&B tenancy(ies) and bin storage areas: fully vented modified system with AAVs, HDPE, discharging to **grease interceptor trap**; SEW Trade Waste agreement required (applications by contractor/tenant). (cl.2.2.6 pp.11-12; 2.3.4 p.16; App.17.2 cl.2.3.2)
- **[CONFLICT]** Grease trap size/type: cl.2.3.4 states "**3,000 L below ground** grease interceptor trap ... discharging via a sewer rising main"; cl.5.3.1 "Below Ground Grease Interceptor" (inlet 100, outlet 100, vent 80, Class B cover, AS3996); equipment schedule **GIT-1: 2,000 L above-ground concrete grease interceptor trap, Ground Floor**, packaged, Class B trafficable gas-tight lids with lifting keys, All Purpose Pumps or equal. (cl.13.3 p.95)
- Trade waste pipe: **HDPE, electrofusion welded**, with fire stop collars where penetrating fire-rated elements; Geberit or Rehau or equal. (cl.2.3.4; 5.4.4 p.62; 4.2)
- Provision for hard-line clean-out of trade waste apparatus (cl.2.2.6). Future tenancy fit-out connects to this (trade waste fixtures "from future tenancy").

### 3.9 Stormwater / roof / balcony
- Roof (incl. plant zone): conventional gravity or **siphonic** system (siphonic by accredited designer - **Syfon Systems or approved equal; Geberit not equal**; performance solution signed by RBP) - roof/plant. Roof water to above-ground "clean" rainwater tank. 1 in 100 yr ARI, 5-min intensity 187 mm/h; overflow system 100% capacity. (cl.2.2.7 p.12; 2.3.5 p.16; 6.3-6.4 pp.68-69)
- Terraces, balconies, canopies: gravity to above-ground "dirty" rainwater tank. Balcony system designed to 1 in 100 yr with 100% overflow. Planter boxes: 1 in 20 yr / 5-min; slotted UPVC riser for clean-out; waterproofing and AGI drain by others. (cl.2.3.5; 6.5-6.6 p.69)
- **First-flush / tank-full diverter**: pneumatically controlled diversion valve; **diverts first 10 minutes of rainfall to civil drainage**; also on tank full/failure; fail-safe spring return diverts to civil on power loss; optical rain sensor; tank level float switches; air compressor 72 dBA @1 m. Units **FFDV-1** (Level 5 Mezzanine, compressor on plinth at L5 mezz floor) and **FFDV-2** (Ground Floor): DN225, 0.75 kW 240 V 1-ph compressor; diverter valve at high level Ground floor; All Purpose Pumps or equal; capable of operating under siphonic conditions. (cl.6.1 p.67; 6.2.1 p.68; 13.4 pp.95-96)
- Rainwater outlets: SPS. Parapet PD100CS (pedestrian, nickel bronze grate) / PD100CA (non-pedestrian, cast iron grate); roof and balcony **TIA100F2** (aluminium flat grate + membrane ring); planter box **TIA100PB** (ABS adapter, capped slotted PVC riser). Siphonic outlets HDPE or stainless. (cl.13.6 p.97; 6.7.9-6.7.10 p.70)
- Overflows (piped/non-piped): discharge to atmosphere in visible location clear of building; ultimately collected by civil drainage. SS grated covers with vermin protection to overflow pops and facade pipe outlets; sump upstand mesh leaf guards. (cl.6.1 p.67; 6.7.11-12 pp.70-71)
- **OSD / detention / SPEL / litter filters: not in this spec** (detention is civil scope: cl.2.5.4 p.19; "Stormwater quality monitoring or treatment ... forms part of civil engineering documentation": cl.2.1.2 p.6). In-ground and subsoil stormwater to the legal point of discharge is civil. No stormwater pit pumps are specified in the hydraulic spec.
- Stormwater pipework: UPVC DWV class HD (AS1254) / FRC (ADCOL SpeedDrain, Class 2) in-ground; PP-MD (Rehau RAUPIANO) for acoustic; Ensign cast iron optional. (cl.2.3.5; 4.6, 4.10; 6.7 pp.69-70)

### 3.10 Gas
- **Spec position: building is all-electric, "no fossil fuels for energy"** (cl.2.1.4 p.7), HW by electric heat pumps.
- Residual gas references (likely template carry-over, **to verify against H-drawings / shop drawings**): Gas supply authority "Multinet Gas" and ESV (cl.2.1.2 p.7); "Centralised gas hot water plant" (cl.2.2.1 p.9); HW plant "(gas and electric)" (cl.8.3 p.79); "Ventilated shaft for gas pipe riser" listed as General Building work (cl.2.5.5 p.19); "Natural Gas" row in pipe materials table (cl.4.2 p.42), copper to AS5601 (cl.4.3); "Gas Service Piping - Copper" in tender breakdown (p.106) and rates schedule (item 10, p.111); gas colour in AS1345 table (cl.11.5 p.92); ESV acceptance certificate in O&M list (cl.15.1.2 p.101).
- Conclusion for O&M: **do not describe a gas system unless a shop drawing or the as-built shows one**; raise as a question.

### 3.11 Fire services interface / penetrations
- Fire service meter and Table E flange handover only; fire protection by fire contractor (cl.2.2.8 p.12; 2.5.2 p.18). Fire services test drains by fire contractor.
- **Fire stop collars** to all PVC/HDPE pipes penetrating fire-rated floors/walls; "cast in" collars, to AS4072, tested to AS1530.4, approved by controlling authority; **equal to Promaseal collars (Promat Australia)**. Sleeves for metal pipes packed with fire-stop two-part silicone elastomer. (cl.4.25 p.53; 4.6; 4.12 p.47; 4.16 p.50; 2.3.3)
- Insulation through fire-rated elements: resin-bonded mineral wool, extends 300 mm either side; FR Armaflex (Armacell) only with Building Surveyor's prior written acceptance. (cl.4.31.3 p.57-58)

### 3.12 Acoustic lagging and insulation
- Acoustic lagging (cl.10.2 p.90): reinforced aluminium-foil faced flexible **mass-loaded vinyl min 5 kg/m2** with **25 mm convoluted foam** decoupling layer; min weighted insertion loss 25 dB(A); equal to **SOUNDLAG 4525C (Pyrotek)**; 50 mm overlap taped joints; AS1530.3 0,0,0,1; Group 3 ISO 5660-1.
- Applies to: **all sanitary drainage incl. venting, stormwater drainage, and HW/CW/rainwater pipes passing through occupancies they do not serve**; also sewer/trade waste/stormwater stacks and suspended pipework in walls/ceilings (cl.2.2.5 p.11, 2.2.6, 2.2.7; 10.2).
- Waste/downpipe clearance >= 20 mm between lagging outer edge and wall face; soil/waste/stormwater pipes fixed to concrete only, not stud walls (cl.10.3-10.4 p.90). Domestic water pipework clips with rubber inserts in wet areas. Lagging must be applied by a specialist; joints sealed with reinforced aluminised foil tape. Bostik polyurethane acoustic sealant; no acrylic.
- Noise criteria for hydraulic plant (table cl.10.1 p.89): external at window day 45 dBA, night 40 dBA (or 3 dBA above min background); corridors 43 dBA; habitable rooms/kitchens 25 dBA; non-habitable rooms 30 dBA; carpark 65 dBA; commercial 55 dBA; mail room 45; bin room 55; penthouse terraces 45 dBA. Project acoustic report takes precedence.
- Thermal insulation of **DHW pipework** (cl.4.31.2 p.57): up to 25 mm dia: pre-applied **Kemlag** or equal; 32-100 mm: **25 mm**; over 100 mm: **40 mm**; mineral fibre rigid section, foil faced, conductivity <= 0.04 W/m.degC @ 95 degC; also "**Armaflex** or approved equivalent, min R-value 0.6; branches <= 3 m may be Kemlag; joints/bends wrapped" (cl.2.3.2 p.15); NCC Part J (cl.8.10 p.83). Early Fire Hazard Indices to AS1530.3 as printed: ignitability <0, smoke developed <3, spread of flame <0, heat evolved <0 (cl.4.31.1 p.57).
- Exposed/plantroom/external insulated pipe sheathed in PVC: internal 0.75 mm gloss **green**, low smoke; external 0.75 mm UV-stable gloss **white** (Insulock or Bellis); zincanneal/0.6 mm covers where needed with removable toggle boxes for strainers, valves, flexibles (cl.4.31.4 p.58).
- Exposed copper above metal deck roofing insulated against heating/freezing (AS3500.1 Table 5.6) (cl.4.31.1). Stormwater pipes in air-conditioned areas insulated against condensation; no ozone-depleting lagging (cl.6.7.8 p.70).

## 4. Pipe and fitting MATERIALS schedule (DESIGN INTENT) — cl.4.2 p.42 (reconstructed from garbled table)

| Service | Location | Material / joint | Size (mm) |
|---|---|---|---|
| Sewer drainage | Below ground | UPVC DWV | 40-300 |
| Sewer drainage | Below ground >3 m deep | HDPE | 100-300 |
| Sanitary drainage | Above ground | UPVC DWV | 40-225 |
| Trade waste | Below and above ground | HDPE (electrofusion) | 100-225 |
| Stormwater | Above/below ground | UPVC DWV | 100-300 |
| Stormwater | Above ground cast in concrete | HDPE or UPVC DWV wrapped | up to 375 |
| Water (cold, hot, non-potable) | Below ground | Type B copper, silver soldered | 20-100 (and 50-100) |
| Water (cold, hot, non-potable) | Above ground, mains pressure | **Roll-grooved Type B copper with Victaulic couplings** (15-40 / 15-25 as printed) **[row garbled]** | see p.42 |
| Water (cold, hot, non-potable) | Above ground, mains pressure | Type B copper, silver soldered joints | 20-150 |
| Hot and cold | Rough-ins and cast in concrete | Polybutylene, polypropylene or cross-linked polyethylene, **fully retrievable where cast in structure** | (sizes garbled) |
| Natural gas | Generally | Copper Type B silver soldered (but see all-electric) | (garbled) |
| Downpipes | Above ground / cast in concrete | UPVC DWV / HDPE or UPVC DWV wrapped | 100-300 |
| Tundish | Generally | M.A. Griffiths stainless in-wall 50 mm tundish, hinged plate | 50 |

- **Not specified as a service material**: Unipress/stainless water piping (stainless 316/316L to ASTM A270 appears only as a generic material clause, cl.4.7 p.45; not scheduled in 4.2). PEX is only permitted downstream of PRVs on floor/apartment branches (Rehau Class 20; RAUTITAN for HW droppers).
- Copper: hard-drawn; **Type B up to 150 mm**, Type A 200 mm, 3.25 mm wall for 250 mm. Brazing alloy B4 (AS1167). Flare compression only <= 20 mm and not concealed. Flanges bronze/gunmetal AS2129; bronze unions <= 50 mm. (cl.4.3 pp.42-43)
- Rehau Class 20 PEX (AS2492) with **brass compression fittings AS2537** for apartment floor-level branches (cold, hot, rainwater). (cl.2.3.1 p.14; 2.3.2 p.15; 2.3.6 p.17; 7.6; 8.5; 9.4)
- UPVC: DWV AS1254 solvent-welded; stormwater class HD; in-ground extra-heavy UPVC AS1415/AS1260 installed to AS2032. (cl.2.3.3, 2.3.5, 6.7.2)
- HDPE: electrofusion sleeve couplings, Geberit/Rehau or equal. (cl.5.4.4)
- Cast iron: **Ensign** epoxy-lined above-ground system, 316 SS **Norma** couplings (EN877) - "throughout the apartments". (cl.4.5, 5.4.1)
- Acoustic: **Valsir Silere** (rubber ring) and **Rehau RAUPIANO** PP-MD for high STC. (cl.4.9, 5.4.5, 6.7.1)
- FRC: ADCOL SpeedDrain, rubber ring joints, min Class 2. ABS: Dura-Wills (900 kPa). (cl.4.8, 4.10)
- Chrome plating: all exposed pipework in occupied spaces chrome plated (AS1192 K98 CK4); exposed pipes/traps chrome plated 70/30 brass except plant. (cl.4.11 p.47; 5.9 p.63)
- Pipe supports: copper separated from supports with 4 mm PVC strip; stainless or plastic-coated clips for copper; max spacings: copper 15 mm 1.0 m, 20 mm 1.5 m, 25 mm 2.0 m, 32-65 mm 2.5 m, 65-150 3.0 m, >150 4.0 m; UPVC 1.0 m; vertical pipes clips every floor and <= 2.5 m. (cl.4.23 pp.52-53)
- Buried water pipes: min 300 mm cover (450 mm roads, 600 mm clear of building); orange marker tape 150 mm wide at 300 mm below surface; marker plates at junctions. (cl.3.3.2 p.37; 3.3.8 p.38; 4.13 p.48)
- Cast-in pipes: lagged with foamed plastics, min 12 mm space, 25 mm cover, no joints. (cl.4.13, 4.19)
- Pipe identification: stamped with AS/approval mark every 450 mm. Min 20 mm up to 2.0 m of fixture then 15 mm. (cl.4.1 p.40)
- Pipework identification (cl.11.6 p.93): self-adhesive markers "**Safetyman**" or equal, max 4 m centres, to AS1345, lettering 25 mm (<=32 mm pipe) / 40 mm (larger) showing fluid and direction.
- AS1345 colour schedule (cl.11.5 p.92): item list = Mains Pressure; Downpipes and Stormwater Drains; Sanitary Plumbing and Vents; Flusher Cold Water; Exposed fire hydrant and hosereel pipework; Natural or LP Gas; Steam Silver; CW Pumps; Electrical conduits; Plinths; Hangers/supports/hand-wheels; Valve bodies/strainers; Rainwater Reuse; Recycled Water. Colour list as extracted (columns misaligned, **not reliably mappable**): "Jade - No. G21 | Mid-Grey - No. N52 Black | Light Green | Red | Yellow Ochre | Grey | Red | Orange | Mid-Grey - No. N52 Black | Signal Red - No R13 | Green | Lilac". Clearly legible only: recycled water = **Lilac** (also purple per SEW/cl.9.5.1); mains pressure = **Jade G21**. **Verify the rest against the PDF p.92 image before using.**

## 5. Approved manufacturers / makes / models (as written in spec; "or approved equal")

| Item | Make / model | Clause (p.) |
|---|---|---|
| Cold water booster | All Purpose Pumps packaged constant pressure set; in-line vertical multistage VM-10; 3 off (2D/1S) | 7.2.1; 13.1 (p.72, 94) |
| Break tank CWT-1 | Alstore Panel Tanks & Engineering, 316 SS bolted panel, 10,000 L | 13.1 (p.94) |
| Heat pump HW plant HWP-1 | **Rheem** (6 x 35 kW air-to-water + 24 x 1,000 L SS tanks) | 8.3.1; 13.2 (p.79, 94) |
| HW circulator primary | Grundfos | 8.3.1 (p.80) |
| HW building circulators HWCP-2 | **Grundfos MAGNA 25-120 N** duplex (design); All Purpose Pumps packaged circ system (cl.8.4) | 13.2; 8.4 (p.95, 80) |
| Electric HW HWP-2 | Rheem 50 L 2.4 kW | 13.2 (p.95) |
| TMV | **FM Mattsson** | 8.8.1 (p.82) |
| Tempering valve | **Rye** or **Reliance** | 8.8.2 (p.83) |
| PRV | **Caleffi Series 536** adjustable | 7.11.2; 8.6.2 (p.77, 82) |
| Backflow | **Wilkins** RMC type (RPZ, DCV, VB) | 7.5 (p.75) |
| Valves | Johns Valves; Keystone (butterfly >65 mm) | 4.26 (p.54) |
| Balancing valves | Tour & Andersson STAD/STAF | 4.26.4 (p.55) |
| Strainers | ME Mack | 4.26.5 (p.55) |
| Gauges/thermometers | Dobbie, Bundenburg | 4.26.6 (p.55) |
| Flexible connections | Mason | 4.26.7 (p.55) |
| Flow devices | Rosemount Annubar | 4.26.8 (p.55) |
| Expansion bellows | Bells Microflex X-press; Bestobell (HW) | 4.21; 8.9 (p.51, 83) |
| Air admittance valves | Studor | 4.32.1 (p.59) |
| Fire collars | Promaseal (Promat) | 4.25 (p.53) |
| Acoustic lagging | Pyrotek SOUNDLAG 4525C | 10.2 (p.90) |
| Acoustic pipe | Valsir Silere; Rehau RAUPIANO (PP-MD) | 4.9; 5.4.5 (p.46, 62) |
| Cast iron drainage | Ensign epoxy-lined + Norma 316 SS | 4.5 (p.44) |
| PEX | Rehau Class 20 / RAUTITAN | 2.3.1; 8.5 (p.14, 81) |
| HDPE | Geberit or Rehau | 5.4.4 (p.62) |
| Floor wastes, outlets, traps | SPS (PD100CS/CA, TIA100F2, TIA100PB, DG100SF, Q200SR6-BT) | 13.6 (p.97) |
| Pump stations, grease trap, diverter, rainwater set | All Purpose Pumps | 5.2, 5.3, 6.2, 9.2 (pp.60-86) |
| Siphonic design | Syfon Systems (Geberit not equal) | 2.2.7 (p.12) |
| Tundish | M.A. Griffiths stainless in-wall 50 mm | 4.2 (p.42) |
| Roof flashing | Dektite | 5.18 (p.65) |
| Pipe insulation | Armaflex; Kemlag | 2.3.2; 4.31 (p.15, 57) |
| PVC sheathing | Insulock, Bellis | 4.31.4 (p.58) |
| Pipe markers | Safetyman | 11.6 (p.93) |
| Paint | Taubmans, Wattyl, Dulux | 11.2 (p.91) |
| Anchors | Loxin | 4.23 (p.52) |

- **Fixtures and tapware: not specified in this spec.** "Fixtures and fittings shall be supplied and installed in accordance with the architect's schedule"; must be WELS-rated to the ESD report and WaterMark certified; "Fixtures and Appliances Schedule" referenced but not part of the spec. 304 satin SS fixtures min 1.2 mm. Disabled fixtures to AS1428. (cl.2.3.7 p.18; 5.19 pp.65-66)

## 6. O&M / as-built / commissioning / testing / training / DLP / warranty requirements (KEY)

### 6.1 Operating and Maintenance manuals — cl.15 (p.101-102)
- **15.1.1** "Unless contractual documents state otherwise, **three sets** of Operation and Maintenance Manuals shall be submitted prior to practical completion."
- **15.1.2 Content and layout:** "Manuals shall be **A4 size**, bound in stiff cover plastic folders with 3 or 4 ring binders and shall include:" cover and spine with typed title "Operation and Maintenance Manual For ...."; divider tags; index; contact information (names, addresses, telephone, facsimile) for project personnel and subcontractors; general description of project and works; specific description of regulatory requirements; general descriptions of each hydraulic plant and fluid system; **design conditions for plant with description of control systems and all control instrument settings including settings of all relief valves**; directory of suppliers and installers; **copies of warranty statements from all suppliers**; detailed instructions for safe operation including starting, stopping and reset procedures when plant fails to operate; **Maintenance Schedules and Check Lists, e.g. Monthly, Quarterly, Half Yearly and Yearly** (e.g. check ball valves, washers, reflux valves, ratio and limiting valves, plant, alarms) - submit a pro forma; **Fixture & Equipment Schedules** (all fixtures, appliances, taps, valves, ball valves, level indicators and reflux valves); maintenance and periodic servicing instructions per equipment including **lubrication schedules (frequency, type, method)**; commissioning reports for each system; **typed schedule of plant** (maker's name and address, serial number, name plate data, date of purchase, date of installation; likewise for motors/ancillaries); manufacturer's literature per major plant (originals; no facsimile); schedule of pipe and flange specifications per service; **schedule of valves and fittings corresponding to identification tags**; schedule of fixtures and equipment with manufacturer's data (only relevant model data); schedule of belt drives; **schematic diagrams of each water system** (operation, major equipment, flow rates, control methods, instruments and locations); schedule of all pressure vessels; **certificates for:** pressure vessels (OH&S authority), **Energy Safe Victoria acceptance of installation**, pressure testing of pipework, manufacturer's warranties for each plant item, **temperature control devices, backflow prevention devices, pressure reduction valves**; completion of project works; additional information for specialised systems.
- Drawings to be neatly bound in **separate A4 folders**: "As Installed" pipework drawings; "As Installed" wiring diagrams; switchboard construction and component details. Drawings within manuals to be full-size originals.
- Deliverable media: one set of all As Installed drawings in **AutoCAD 2009+ .DWG on CD-ROM** within each manual set; **one set of A3 prints**; one **electronic colour copy of all manuals in Adobe PDF**. (cl.15.1.2 p.102)
- Submission staging: prototype and final O&M manuals prior to commissioning (cl.2.8 p.24); sets of manuals incl. complete as-built drawings prior to completion (cl.2.8).
- Other items to go in the manual: **Inspection and Test Plan (ITP)** (cl.2.24.2 p.31); **photographic and CCTV/video record of all underground drainage** (cl.3.5 p.39); **valve schedule** corresponding to valve tags (cl.4.26.1 p.54; 11.7 p.93); cold-water pressure test results and notation that testing is **required 12-monthly** (cl.7.13 p.78); hot-water temperature and pressure test results and 12-monthly notation (cl.8.8.3, 8.13 pp.83-84); manufacturers' directions retained (cl.2.7.7 p.21); commissioning reports (cl.14.2.5).

### 6.2 As-built drawings
- **2.10 (p.26):** hard copies approved plus electronic AutoCAD 2009+ .DWG showing the complete services as-installed: plumbing pipework, vents, stacks, offsets, traps, inspection openings, fixtures incl. sizes, invert levels, locations; water mains, branches, valves, tees, stopcocks, reticulation connections incl. sizes and locations; new work and known existing; pipe sizes, **valve numbers and materials**; concealed pipes dimensioned from walls; levels relative to floors/ceilings; underground piping with invert levels, grades, distances from boundaries/permanent buildings. Contractor to produce accurate **property sewer plans** for SEW.
- **2.9 (p.25):** keep marked-up "WORKING DRAWINGS" with deviations in **RED**, inspected weekly; progress payments may be withheld if not current.
- 2.2.1 / 2.3: "Fully dimensioned and detailed 'As-Constructed' drawings"; **provide updated property service plans to SEW** (p.9, 13).
- **Property service plans** and notices/acceptances by authorities (Gas Supply, Electrical Supply, Plumbing Authority) before completion (cl.2.8 p.24).

### 6.3 Commissioning and testing
- **2.6 / 14.2.1:** 48 hours' notice for witnessing; commissioning supervised by **factory-trained manufacturer's representative**; remain on site until operating satisfactorily; **copies of all on-site test results prior to practical completion**. (p.20, 98)
- **14.2.1.4 Electrical:** type tests to AS3439 Part 1; tong test motor currents tabulated in Commissioning Report; thermal overloads set to nameplate; cable insulation resistance tests.
- **14.2.1.5 Recommissioning:** recommission during DLP/maintenance period (rebalancing, reset set points/time parameters, fine-tune).
- **14.2.2 Testing:** all plant fully tested by the "Plumbing Industry Commission Certifier"; commissioning plan; seven days' notice before testing; solvent-cement joints cured at least **24 hours** before testing; leave joints exposed.
- **14.2.3 Test equipment:** calibrated by accredited authority; accuracy better than +-2%, resolution 1%, range >=150%, **calibration interval not more than 12 months**.
- **14.2.4 Alarm systems:** test all alarms with 48 h notice; independent inspection certification included with As Installed drawings.
- **14.2.5 Commissioning report:** capacities achieved (incl. acoustic compliance) for **Cold Water, Hot Water, Rainwater Reuse, Sewer Pump Out, Stormwater Diverter** systems. (p.100)
- **14.2.6 Certification:** before PC provide Completion Certificates and Installer's Statements; statement that system is designed, installed and operates per specification. (p.100)
- **7.13 CW hydrostatic test:** not less than **1,700 kPa or twice working pressure (greater)** for **not less than two hours**; written results at most/least/mid disadvantaged basin points; retest/trace faults. HW: same (8.13). (p.78, 84)
- **4.30 Flushing:** fill and flush with cold water and foamless detergent twice, then clean water; strainers cleaned. (p.56-57)
- **2.7.12 Compliance:** independent Certifier inspects at intervals and issues Compliance Certificate (AS3500); **self-certification not accepted**. **2.7.2:** Plumbers Certificate of Compliance before Notice of Practical Completion.
- **Drainage video survey** before PC (cl.3.5 p.39); compaction test reports (cl.3.4); photographic record of underground pipes pre-backfill.
- Tanks: 7-day continuous static test with manufacturer's written report (cl.7.3.1, 9.3.1).
- Rainwater/recycled: SEW 3 mandatory inspections (meter to structure, rough-in, commissioning); backflow commissioning by accredited tester with initial report to SEW (App.17.2).
- Authority/statutory certifications at PC: evidence of acceptance by authorities; ESV, OH&S pressure vessel certificates (cl.2.8, 15.1.2, 15.3.7).

### 6.4 Training / tuition — cl.15.2 (p.102)
- "Provide the services of a competent technician for a **minimum of one day** to instruct the operating personnel in the operation of all the systems... Use the O&M manual as a basis ... and engage manufacturers of major plant to present their advice on equipment requirements." A "**proposed tuition programme**" must be submitted before completion (cl.2.8 p.24).

### 6.5 Maintenance / DLP period — cl.2.7.10-2.7.11, 14.1, 15.3
- **Maintenance period: 52 weeks from date of issue of the Certificate of Practical Completion.** (cl.2.7.10, p.22) "Fifty-two weeks maintenance and defects liability period including essential services maintenance as designated by the building surveyor" (cl.2.2.1 p.9; 2.3 p.13).
- **Defects Liability Period: 52 weeks from Certificate of Practical Completion**; but "The particulars of the defect liability period have been agreed between Crema and MONNO. That agreement is to take precedence." (cl.2.7.11, p.22). DLP is extended per the Crema-MONNO agreement following rectification (cl.14.1 p.98). **Actual DLP/duration therefore must be confirmed from the Crema-MONNO agreement.**
- Contractor to provide names and contact numbers for emergency repairs during maintenance and DLP. (cl.2.7.10)
- During the maintenance period contractor "shall fully maintain the installation and provide all parts, materials and labour, and carry out all routine servicing and adjustments. A description of any service work carried out will be recorded in a **maintenance log book kept on the site**." (cl.2.7.10)
- **Defect rectification within seven (7) days** of written instruction from the Architect; else Principal may have work done by others at Contractor's cost. Parts replaced during DLP are further guaranteed for the specified period from date of replacement. (cl.2.7.11)
- **Call-out service: attend breakdowns within 3 hours** of notification; serviceman completes work before leaving. (cl.2.7.11) vs **"Attend site for emergency service within twenty-four hours"** (cl.15.3.4 p.103) **[CONFLICT]** (3 h vs 24 h).
- **Regular inspections at intervals not greater than two months** and full service of all plant and equipment for the DLP and maintenance period. (cl.15.3, p.102) Prepare a detailed Inspection and Service Report Form (functions and intervals). Provide a maintenance **Logbook** for the site or multiple Logbooks in major plantrooms; entries completed during DLP; **Proprietor's representative signs each entry** (cl.15.3; 15.3.8 p.104).
- **15.3.1:** supply all labour and material incl. **filter media, lubricants, consumables**, and replacement of faulty/damaged parts (except damage caused by persons outside the Contractor's control).
- **15.3.2:** maintenance during construction until manuals and operator instruction completed: daily operation, routine service, emergency visits.
- **15.3.3 Cleaning at practical completion:** switchgear/contactors (adjust); **piping strainers incl. blow-down**; **water filter replacement if resistance exceeds the mean of initial and final resistances**.
- **15.3.5 Regular maintenance** includes: attend reported defects/complaints; inspect/repair corrosion; remove rubbish/clean; inspect unsafe conditions; replace faulty parts/consumables; **check anti-vibration supports, brackets, clamps, holding-down bolts, flexible connections**; lubricate bearings; repaint damaged paintwork.
- **15.3.6 End of maintenance period service (within one month of end):** all annual work; **drain, clean and refill tanks; clean screens, strainers, drip trays**; remove/clean/inspect heat-exchanger water heads, pipes, plates, water chests; remove external scale/corrosion and repaint; **remove and replace water filter media** (at end of DLP; give notice for simultaneous final inspection).
- **15.3.7 Statutory certification:** inspect and certify all items required annually under statute (fire operation systems, boilers, **hot water plant and pressure vessels**); submit certificates.
- **14.1:** during DLP replace/fit all failed or faulty components; **detailed inspection at end of DLP**, defects rectified before final completion certificate.
- Leaks/damage/defects during installation, testing, commissioning and warranty period repaired with consequential water damage made good at nil cost (cl.4.1 p.41). Plant rooms/equipment kept clean throughout the warranty period (cl.2.22 p.31).
- Tender breakdown line items: "Twelve months' defects liability, warranty and maintenance", "Maintenance During Warranty Period", "Manuals & As-Built Drawings" (p.107).

### 6.6 Warranties
- Whole of works: "Warranty period for all materials and work covered by this specification" (cl.2.2.1 p.8) - duration = 52 weeks per cl.2.7.10/11 unless Crema-MONNO agreement says otherwise.
- **Rainwater harvesting tanks: min 10-year warranty** against defective materials or workmanship, with manufacturer's written report after 7-day static test. (cl.9.3.1 p.86)
- **Potable/break tank: minimum warranty "as described in the project warranty schedule between Crema and MONNO"** (duration not in spec). (cl.7.3.1 p.74)
- **Painting/finishes: no fade/peel/deterioration for min 3 years.** (cl.11.1 p.91)
- Manufacturer warranties for **each plant item** to be included in O&M (cl.15.1.2); "Verification of service/warranty maintenance" before completion (cl.2.8 p.24).
- Pipework supplier written confirmation that warranty applies where pipe spans between fixed points under slabs (cl.3.2.4 p.35).
- Spec does not state warranty periods for heat pumps, pumps, TMVs, etc. — obtain from supplier documents.

### 6.7 Labelling / identification
- Nameplates on all plant: engraved metal, mechanically secured: manufacturer, model, serial no., capacity, electrical characteristics, supplementary data (cl.2.15 p.28).
- Equipment nameplates: engraved two-colour 3 mm laminated plastic (Traffolyte), **white background, black 25 mm letters**, adjacent to each motor/plant/valve/controller, with plant name and site ID e.g. "Domestic Water Pump No.1", plus set points/pressures where relevant (cl.11.7 p.93). Electrical components labelled with 4 mm lettering.
- **Valves**: brass/metal identifying tags with stamped valve ID, settings and pressure limit, numbered to a **valve schedule in each plant room and in manuals** (cl.4.26.1 p.54; 11.7).
- Thermometer bulbs and gauge tappings labelled with function (cl.11.6).
- Pipe markers (Safetyman, 4 m centres, AS1345), fluid + flow direction (cl.11.6).
- Tanks: ID plate (purpose, maker, manufacture date) (cl.7.3.1, 9.3.1). Rainwater/recycled valves and hose taps signed "non-potable/recycled water", taps purple (cl.2.3.6, 9.5.1, 9.9).
- Samples required: pipe ID labels, valve labels (cl.2.11 p.26).
- Access panels sized/located on shop drawings; hinged access panels to valves, inspection openings, PRVs, concealed cisterns (cl.2.5.5 p.19; 7.11.1).

### 6.8 Spare parts
- **No spare parts schedule or spares holding is required by this spec.** Closest: contractor supplies all consumables and replacement parts during DLP (cl.15.3.1); samples of items (cl.2.11). 

## 7. Maintenance / servicing requirements per equipment item (as stated or implied)

| Item | Requirement | Clause (p.) |
|---|---|---|
| All plant | Inspections at intervals <= 2 months during DLP; full service; log entries signed | 15.3 (p.102) |
| Containment backflow devices (SEW) | Test annually by accredited tester; send results to SEW | App.17.2 cl.2.1.8 (p.5) |
| CW and HW systems | 12-monthly pressure/temperature test notation (3 disadvantaged basin points) | 7.13, 8.8.3, 8.13 (p.78, 83-84) |
| Tanks (break, rainwater) | Drain, clean, refill, clean screens at end of DLP; 600x600 hatch for cleanout; sludge drain | 15.3.6; 7.3.1 (p.103, 74) |
| Strainers | Remove/clean (blow-down) at PC and as needed | 15.3.3; 4.30 (p.103, 56) |
| Water filters / rainwater cartridges | Replace if resistance > mean of initial and final; replace media at end of DLP; DP monitor alarm | 15.3.3, 15.3.6; 9.2.1 |
| UV unit | Lamp-life diagnostics on controller (replace per manufacturer) | 9.2.1 (p.86) |
| Heat pump HW plant / pressure vessels | Annual statutory inspection/certification; heat-exchanger heads cleaned | 15.3.6-15.3.7 (p.103-104) |
| TPR valves | Tundish relief; rated 850 kPa (inspect per AS3500/manufacturer) | 8.3.1, 8.7 |
| TMVs / tempering | Lockable boxes; certification and operational test; annual temperature test | 8.8 (p.82-83) |
| Pumps | Check anti-vibration, bolts, flexibles; lubricate bearings; motor currents recorded at commissioning | 15.3.5; 14.2.1.4 |
| Stormwater diverter | Rain sensor, tank float, compressor; maintenance per manufacturer | 6.2.1 (p.68) |
| Grease trap / sewer pump station | Contractor to maintain during DLP; no frequencies stated (trade waste consent/SEW to govern) | 15.3; 5.2-5.3 |
| Test equipment | Calibration <= 12 months | 14.2.3 (p.99) |
| Gutters, outlets, overflows | Designed with "suitable access for maintenance"; leaf guards; no frequencies stated | 2.3.5 (p.16); 6.1 |
| Valves | Tagged and scheduled; accessible with access panels | 4.26.1; 7.11.1 |
| Mech. / lubrication | Lubrication schedules (frequency, type, method) to be in O&M | 15.1.2 |

- **No specific frequencies for cleaning gutters, rainwater tanks, grease trap pump-out or pit inspections are given in the spec.** Frequencies must come from manufacturers, AS3500/AS5200 and SEW trade waste consent.

## 8. Other relevant design points (for O&M description)
- Water velocity/pressures: see 3.3-3.4. Pipe min size: 20 mm to within 2 m of fixture then 15 mm. (cl.4.1)
- Access: min 450x450 access panels for meters; ceiling services with 250 mm clear space; min 2,400 mm AFFL clearance outside plantrooms. (cl.2.14 p.28)
- Seismic restraints required (AS1170.4) with certification by seismic engineer. (cl.2.13)
- Electrical interface: electrical contractor supplies power to authority main meter assembly, HW plant, NPCW pump control panel, rainwater diversion valve panel, CW pump control panel, remote-read meters. (cl.2.5.1 p.18)
- Dissimilar metals: isolating fittings between copper and steel; no copper in contact with mild steel/zinc. (cl.4.1, 4.20)
- Conventional rainwater outlets: domed galvanised cast iron grate; brass fixing bolts. (cl.6.7.10)
- Plumbing roof vent flashing: Dektite; vents 6 m from air intakes. (cl.5.3, 5.18)
- Hose cocks, landscape isolation valves left for landscape contractor (cl.2.2.4).
- Pipework colours and labelling see 4 and 6.7.

## 9. Key conflicts / items for Aaron to confirm (summary)
1. Gas: spec says all-electric but carries gas template references - confirm none installed.
2. Grease trap: 3,000 L below ground (cl.2.3.4) vs 2,000 L above ground concrete GIT-1 (cl.13.3).
3. Recycled water source street: Normanby Road (spec) vs Rogers Street (SEW).
4. Apartment count 391 (spec) vs 406 (SEW offer); rainwater backup meter sizes DN100/DN32 (spec) vs 2 x 50 mm (SEW).
5. DLP duration: 52 weeks in spec but "agreement between Crema and MONNO takes precedence" - need actual period; tank/other warranty durations also in that agreement.
6. Breakdown attendance: 3 hours (2.7.11) vs 24 hours (15.3.4).
7. Specific PRV set pressures are not in the spec (only max 350 kPa static); take from shop drawings/commissioning.
8. Sewer pump station location/tag not in equipment schedule.
9. Tempering valve application ("ambulant" in 2.2.2 vs "residential" in 8.2).
10. WRAP address difference (cover vs tender form).
