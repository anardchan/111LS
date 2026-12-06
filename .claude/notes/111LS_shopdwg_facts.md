# 111LS - Facts mined from TREC hydraulic SHOP DRAWINGS (111LS-SD-HY-*)

Source folder: `Trec Plumbing-111LS-2026-12-04-11-26-36-870\` (PDFs). Mined by viewing the PDFs (rendered
crops) plus text layers. Citation form: (sheet, area/note). Nothing here is taken from the WRAP spec/design
dwgs except where stated. "INFERRED" = deduced from drawing graphics/context, not written as text.
Sheets examined in detail: SC-00/01/02, AS-B00, PN-G00 (overview), DS-G00, PS-G00, PS/DS/PN-L05, L05M,
PS/DS-RF, PN-RF, PS/PN-L15, PS/DS/PN-L06 (text), PS-L07 (typical apartment level). PN sheets were only skimmed
(they are penetration/sleeve sheets and carry little equipment information beyond tank/plant labels).

---------------------------------------------------------------------------------------------------

## 1. Sheet naming and title block

### 1.1 Prefix meanings (from title text in title blocks)
| Prefix | Meaning (as titled) | Example title |
|---|---|---|
| SC | Schematic (water risers/zones) | SC-00 "COLD WATER SCHEMATIC"; SC-01 "HOT WATER SCHEMATIC"; SC-02 "NON-POTABLE WATER SCHEMATIC" |
| PN | Penetrations (sleeves/builders-work penetrations; plan) | PN-G00 "GROUND - PENETRATIONS" |
| DS | Drainage (sanitary, vent, stormwater, rainwater plan) | DS-G00 "GROUND - DRAINAGE" |
| PS | Pressure (water services: CW, HW, NPCW plan) | PS-G00 "GROUND - PRESSURE" |
| AS | "Inground services" (below-slab drainage + inground water) | AS-B00 "INGROUND SERVICES" |
(AS-B00: the "B00" level code is not defined in the title; plan content is ground/inground. "AS" is not spelt
out - the title is "INGROUND SERVICES".)

### 1.2 Title block data (common to all sheets seen)
- Header: "HYDRAULIC SERVICES" / "CONSTRUCTION ISSUE" (status box). Title block address: "111 LORIMER STREET,
  DOCKLANDS VIC 3008". Project no. H1020. Sheet size A0, scale 1:100 (plans and schematics). Drawn "JB",
  checked "GR". (all sheets)
- CONTRACTOR box: TREC logo. ENGINEER box: "RDS DESIGN GROUP" logo. Revision table initials "RDS / JB".
  **NOTE:** the title block "ENGINEER" is RDS Design Group, NOT WRAP Engineering (WRAP is the design consultant per
  project brief / spec 24060). RDS appears to be the shop-drawing/design-and-document engineer for TREC.
  -> Question for Aaron: confirm role of RDS Design Group vs WRAP Engineering for the O&M cover/contact page.
- Builder: only named in a note: "SURVEY SHOWS IN-GROUND SERVICES HERE. CREMA TO REVIEW AND RESOLVE PRIOR TO
  COMMENCEMENT OF PILING IN THIS AREA." (AS-B00 / PN-G00 / DS-G00, SW of grid 3-4/C-D area). Crema = main contractor.
- Architect and client: NOT named on any hydraulic shop dwg title block. Other parties named in notes:
  "Energy Aware" (energy/ESD consultant: "42 x PV PANELS - REFER ENERGY AWARE DOCUMENTS" PS-RF/DS-RF),
  "embedded energy supplier" (HW heat-pump header sizing pending - PS-RF), "South East Water" (recycled/non-drinking
  water meter pad - PS-G00), traffic engineer (PN/AS-G00 notes), "Civil documentation" (civil engineer not named).

### 1.3 Revisions and dates of the sheets read (latest rev as filed)
| Sheet | Rev | Latest date / status | Notes |
|---|---|---|---|
| SC-00 Cold water schematic | 3 | 03.06.26 CONSTRUCTION ISSUE | rev1 08.07.25 FOR APPROVAL; rev2 20.01.26 |
| SC-01 Hot water schematic | 3 | 03.06.26 CONSTRUCTION ISSUE | same history as SC-00 |
| SC-02 Non-potable schematic | 4 | 18.06.26 CONSTRUCTION ISSUE | rev3 30.04.26 |
| AS-B00 Inground services | 6 | 24.11.25 CONSTRUCTION ISSUE | rev1 28.07.25 |
| PN-G00 Ground penetrations | 6 | 24.11.25 | (title block same dates as AS-B00) |
| DS-G00 Ground drainage | 6 | 23.11.26 CONSTRUCTION ISSUE | rev5 03.06.26; rev3 04.03.26 |
| PS-G00 Ground pressure | 3 | 03.06.26 CONSTRUCTION ISSUE | rev1 27.02.26 |
| PN-L05 / DS-L05 / PS-L05 | 3 / 5 / 6 | 24.03.26 / 29.06.26 / 17.07.26 | DS/PS-L05 had BUILDING PERMIT ISSUE at rev3/rev3 (12.05.26) |
| PN-L05M / DS-L05M / PS-L05M | 4 / 3 / 3 | 23.04.26 / 29.06.26 / 07.07.26 | rev1 27.02.26 FOR INFORMATION |
| PN-RF / DS-RF / PS-RF | 5 / 4 / 2 | 23.10.26 / 23.10.26 / 07.07.26 | PS-RF rev1 12.05.26 BUILDING PERMIT ISSUE |
| PN-L15 ("LEVEL 15-16") / PS-L15 | 5 / 2 | 05.08.26 / 24.06.26 | |
| PN-L06 / DS-L06 / PS-L06 | 5 / 5 / 3 | 07.05.26 / 17.07.26 / 24.06.26 | |
| PS-L07 ("LEVEL 07-12 - PRESSURE") | 3 | not read in detail | typical apartment pressure sheet |
All revisions are by "RDS", checked "JB". Rev dates later than the file date (e.g. DS-G00 rev 6 23.11.26) are as printed.
Note: SC-02 is rev 4 (18.06.26) but PS-L05M is rev 3 (07.07.26) and they disagree on NPCW pump duties (see section 8).

---------------------------------------------------------------------------------------------------

## 2. Building and level structure (from SC-00/01/02 level ladder; PS/DS sheets)
- Levels: Ground (G), L01-L05, L05 Mezzanine (L05M), L06 to L31, Roof (SC-00).
- Apartment counts per level written on SC-00: L01-L04 = 15 each (these levels also show "OFFICE TO APARTMENT
  CONVERSION" and office tenancies R01.11-R05.11 ø20 - see 2.1), L05 = 13, L06 = no count (amenity), L07-L23 = 14 each,
  L24-L29 = 11 each, L30 & L31 = 7 each. INFERRED total from labels (excl. L06): 60+13+238+66+14 = 391.
- L05M plant/storage-cage floor (SFL 26.900 AHD): water plant room R05M.10 "SERVICES" and R05M.11 "MECH PLENUM"
  (PS-L05M), pool plant zone, tenant storage cages. L06 SFL 30.000 = amenity level (pool, sauna, community space,
  change area) (PS/DS-L06). L07 FFL 33.820. L15 FFL 52.120. Roof plant SFL 110.450 (DS-RF/PS-RF).
- Site streets named on plans: ROGERS STREET (west side, sheets show vertical text) and BOUNDARY STREET (south side).
  The title block names "111 LORIMER STREET". The NW diagonal boundary (where the DN150 tappings arrive) carries no street
  label on the shop dwgs; INFERRED to be Lorimer Street - CONFIRM.
- Grids: A-F (rows, west to east on sheet) and 1-13, 20-23, T-Z (diagonal wing).
### 2.1 Levels 01-05 (podium) ambiguity
SC-00 shows L01-L05 with (a) office tenancy supplies "R01.11 OFFICE ... R05.11 OFFICE (ø20)", ~10 WM each, fed via
dual PRVs ø20 (450kPa) + ø40 (400kPa) per level, and (b) a pale/greyed "OFFICE TO APARTMENT CONVERSION" band with 6 apartment
meters per level on ø28/ø42 SS. SC-01 also states "OFFICE TO APARTMENT CONVERSION (TYPICAL)". PS-L05 note: "20ø CW PEX
TENANCY (OFFICE) PROVISION". PN/PS-L05 show apartment types (TYPE 1D/1E adaptable) and carpark level 5. -> INFERRED:
L01-L05 have office tenancy provisions plus apartment conversion supply; exact as-built use must be confirmed.

---------------------------------------------------------------------------------------------------

## 3. WATER

### 3.1 Authority connections and meter assemblies
| Item | Fact | Cite |
|---|---|---|
| Domestic + fire tappings | "INCOMING DUAL 150ø CW TAPPINGS" from authority main, two DN150 (fire + domestic) with divide valves per authority | SC-00 note (ground, left); AS-B00 top (grid ~22, NW boundary); PS-G00 |
| Location | Along NW (diagonal) site boundary, inside RG.05 F&B frontage: room RG.48 "WATER METER & SERVICES CUPBOARD" and RG.49 "FIRE BOOSTER ROOM" (refer arch sheet A06.533) | PS-G00 (grid 22, top centre) |
| Authority meter assemblies | "AUTHORITY METER ASSEMBLIES (DOUBLE STACKED) 2 OFF" | PS-G00; SC-00 |
| - Fire (top) | DN150 FIRE SERVICE: IV / WM / IV / SDCV / IV (isolation valves, meter, single-check/double-check valve) | PS-G00; SC-00 |
| - Domestic (bottom) | DN150 DOMESTIC CW: IV / DIRT BOX / WM / IV / STRAINER / RPZD / IV | PS-G00; SC-00 |
| Backflow device | RPZD (reduced pressure zone device) on DN150 domestic CW at the authority meter; RPZD/IV (ø20) on NPCW floor feeds and on NPCW irrigation (L05M), see 3.6 | PS-G00; PS-L05M |
| Fire booster | "FIRE BOOSTER(S) UNDER" the NW frontage / RG.49 (fire - detail by others) | AS-B00 label "FIRE BOOSTERS UNDER"; PS-G00 |
| Fire water tanks | Two "50KL FIRE WATER TANK 4m HIGH" at the Fire Services Room (RG.37), east side of ground floor | PS-G00, AS-B00 (grid ~X-Y) |
| Trap priming | "22ø CW c/w PRV AND TRAP PRIMING DEVICE" at the meter cupboard; "20ø CW FROM TRAP PRIMING DEVICE RETICULATING INGROUND" to inground drains/ORG at RL 1.7 m | PS-G00, AS-B00 |
| Inground CW | 150ø CW at RL 1.7M slab; TD/TG (ø100) inground markers along NW frontage | AS-B00 |
| Non-potable (recycled) | Separate DN50 "DOMESTIC NPCW" authority tapping on ROGERS STREET: "AUTHORITY METER ASSEMBLY DN50 DOMESTIC NPCW - IV / DIRT BOX / WM / IV / STRAINER / RPZD / IV"; "63ø NON DRINKING WATER SERVICE"; "RECYCLED WATER METER PAD AND CAGE - REFER SOUTH EAST WATER DOCUMENTATION"; "AUTHORITY WATER MAIN INTERCONNECTION (BY OTHERS)" | PS-G00 (west, near grid D-E / Rogers St); SC-02 top-left |
| Authority | South East Water: recycled ("non-drinking") water main extension in Rogers St (authority dwg 24171_w1C - not a shop dwg) | PS-G00 note; INFERRED link to 24171_w1C |
- INFERRED: NPCW in the shop drawings = non-potable cold water, supplied from South East Water recycled/non-drinking
  water main OR treated rainwater (mains backup - see 3.6). NPCW is distributed to every apartment (WC flush, laundry)
  and to irrigation/bin wash.
- Dual cold water on the Ground: TOWNS MAIN CW riser sizes on plans: 108ø SS, 88.9ø SS, 42ø SS, 22ø/28ø SS to tenancies (PS-G00).

### 3.2 Ground metered/branch supplies (PS-G00 "METERED SUPPLIES" table; SC-00 left)
| Supply | Size | Metering | Cite |
|---|---|---|---|
| RG.05 Retail F&B | 28ø CW SS | Authority-read meter (sub-main branch) ("AUTHORITY") | PS-G00 (label "RG.05 RETAIL F&B (ø28) - AUTHORITY"); SC-00 |
| Community space | 22ø CW SS | BMS pulse meter "G00.COMMUNITY-CW (1 pulse / 37.85L)" | PS-G00; SC-00 |
| Workshop | 22ø CW SS | BMS "G00.WS-CW (1 pulse / 37.85L)" (PS-G00 only; SC-00 shows EOT instead) | PS-G00 |
| Pet wash | 22ø CW SS | BMS "G00.PETWASH-CW (1 pulse/37.85L)" | PS-G00; SC-00 |
| EOT (end of trip) | 22ø SS | "G00.EOT-CW (1 pulse/37.85L)" | SC-00 only |
- Branch valve assembly for metered supplies: "IV / STR / PRV / WM / SOLENOID / IV" (strainer, PRV, meter, solenoid
  valve for BMS shut-off) at the Fire Services/IRR-PFS area east of RG.37 (PS-G00, grid ~X). 
- Ground small PRV assemblies "IV / PRV / IV (DN20)" at tenancy/community branches; "28ø CW SS TENANCY PROVISION" (RG.40 store area).
- Ground TMVs: "INWALL TMV WITH INTEGRATED PRV (20ø)" at WC/shower near RG.08 stairs/RG.39 lobby; "TMV IN CEILING SPACE (20ø)"
  at DDA bathroom / comms room RG.29 (PS-G00 SW of lift lobby). 
- L06 amenity: "COMMUNITY SPACE (ø25) - L06.COMMUNITY-CW (1 pulse / 37.85L)" (SC-00; PS-L06).

### 3.3 Main pump set and break tank (cold water)
| Item | Fact | Cite |
|---|---|---|
| Cold water break tank "CWBT" | 10,000 L capacity, 3200L x 2200W x 2200H; in R05M.10 SERVICES | PS-L05M; SC-00 |
| CWBT infill | "CW INFILL VALVE ASSEMBLY" (89ø CW towns main SS from below, F/B) | PS-L05M; SC-00 |
| Cold water pumpset "CWP" | TRIPLEX duty/duty/standby, variable speed, set point 8.8 L/s at 1220 kPa (pump outlet), unit 1900L x 1300W x 2000H; "89ø CW SS PUMP F/B" | PS-L05M; SC-00 |
| Location | Level 05 Mezzanine plant room R05M.10 (SE corner of plan, near mech plenum R05M.11, grid ~10-11/C-D) | PS-L05M |
| Pool plant | "35ø CW SS PROVISION FOR POOL PLANT & SAFETY EQUIPMENT" (1.00 L/s) at L05M pool services/ AHU zone; SC-00 "POOL PLANT (ø35)" off the CWBT outlet with infill valve assembly | PS-L05M; SC-00 |
| Misc. | "20ø CW T/A TO SERVE OUTDOOR SINK AND ELECTRIC INSTANTANEOUS HWU - FINAL LOCATION TBC" at L05M | PS-L05M |
- Make/model of pumps: NOT on shop dwgs ("REFER TO TECHNICAL DATA FOR DETAILS").
- INFERRED flow: authority DN150 -> inground ø150/108 SS -> L05M CWBT -> CWP -> 89 SS main up to L06 horizontal main and up the building.
  Static pressure printed in SC-00 at pump outlet level L05M = 1220 kPa.

### 3.4 Cold water pressure zones and PRV stations (SC-00)
Static pressure label per level (selected): G 1454, L01 1406, L05 1257, L05M 1220, L06 1189, L07 1152, L13 972, L20 762, L27 552, L29 492, L31 431, Roof 400 kPa.
Reduced zones - PRV stations are paired parallel valves (small ø and large ø) with isolation valves; set-point labels
as printed (INFERRED: the larger-bore valve carries the lower set-point so the small valve handles low flows):
| Station location | Serves | PRV labels as printed | Cite |
|---|---|---|---|
| Per level L01-L05 (office feeds) | office tenancies on each level | ø20 (450 kPa) + ø40 (400 kPa) after ø35 feed | SC-00 (each level L01-L05) |
| L13 (at L13 column, off L06/L07 upper main) | L07-L13 sub-main (ø54 SS feed) | ø25 (650 kPa) / ø50 (630 kPa) then ø25 (340 kPa) / ø50 (320 kPa) (two labelled valves each leg - INFERRED two PRVs in series) | SC-00; also SC-02 (non-potable duplicate) |
| L20 | L14-L20 sub-main | ø25 (340 kPa) / ø50 (320 kPa) | SC-00 |
| L27 | L21-L27 sub-main | ø25 (340 kPa) / ø50 (320 kPa) | SC-00 |
| L29 | L28-L29 | ø20 (500 kPa) / ø40 (480 kPa) | SC-00 |
| (none) | L30, L31 fed directly from the main | ø35 SS drop each, one isolation valve | SC-00 |
| L06 | L06 community space | ø28 SS with WM | SC-00 |
- INFERRED apartment-level zone description: L07-L13 / L14-L20 / L21-L27 / L28-L29 each have their own sub-main
  with a PRV station; L30-L31 direct. Pacific Hoseflex expansion joints (PHFV-SS1-100-50) appear in the ø89 SS main at about L11/L12,
  L20/L21 and L28/L29 (SC-00), plus ø108/ø76 joints on the HW and NPCW mains (SC-01/02: PHFV-SS1-50-50, -75-50, -100-50).
- Main riser pipe sizes (SC-00): ø108 SS (ground), ø89 SS (L05M to L31 horizontal main), ø54 SS sub-mains, ø35/ø28/ø22/ø25 apartment drops.
- Per-apartment: one isolation valve + water meter ("WM") + isolation valve + strainer/connection (SC-00 symbol: IV/WM/IV).
  Each apartment cold water meter is in the corridor/meter cupboard (see section 7).
- Pressure at apartments: SC-00 gives 340/320 kPa set-points; the SOU HW PRV is set to 450 kPa (PS-L07).

### 3.5 Hot water (SC-01, PS-RF, PS-L15)
| Item | Fact | Cite |
|---|---|---|
| Central plant | Roof: "CENTRALISED HEAT PUMPS" - 6 heat pump units (2 rows of 3 plinth pads, 2 fans each) + "HOT WATER HEAT PUMPS SUPPLIED BY OTHERS" | PS-RF; DS-RF; PN-RF |
| Heat pump plinths | "2800L x 2350W x 100H (TYPICAL)" | PN-RF |
| Storage | 11 large circular hot water tanks (5 + 6) plus 2 small "HOT WATER REHEAT TANKS - SUPPLIED BY OTHERS" on a tank plinth ("HOT WATER TANK PLINTH"); count from PS-RF graphics (INFERRED count) | PS-RF; PN-RF; DS-RF |
| Plant pipework | 89ø HP.HWF SS and 89ø CW SS headers; "56ø SS BRANCHES c/w IV (typical)" to heat pumps; "HWF at high level / services at low level"; "HWR CONNECTS TO CW SUPPLY" | PS-RF |
| Header sizing | "NOTE: FINAL HEADER & BRANCH SIZING PENDING CONFIRMATION FROM EMBEDDED ENERGY SUPPLIER" | PS-RF |
| Cold feed | Cold feed to HW plant: "HOT WATER PLANT (ø89/ø100) - RF.HWP-CW (1 pulse / 100L)" meter (IV/WM/CV/IV) from CW main at the Roof | SC-00; SC-01; PS-RF |
| HWR pump | "HWRP - HOT WATER RETURN PUMP - REFER TO TECHNICAL DATA" (duplex pumps symbol, SC-01 "HWR-P") at roof plant | PS-RF; SC-01 |
| Return riser | HWR riser 42ø HWR SS (F/B) in services riser; "HWF" flow riser 89ø -> 76ø -> 54ø -> 42ø -> 35ø SS | PS-RF; PS-L07; SC-01 |
| Reheat plant at L15 | "HWP-RH: RHEEM 613 315 WITH 3 x 6.0kW HEATING ELEMENTS" (electric storage reheat) and "HWRP-RH HOT WATER RETURN PUMP"; in the small room by Stairs 01 (labelled "HOT WATER" - room tag R13.04 on the L15 sheet, INFERRED tag copied from L13) | PS-L15; SC-01 (HWP-RH/HWR-RH-P at L15) |
| HW pressure break | HW PRV station at L15: ø76 (600 kPa / 340 kPa) and ø22 (710 kPa / 360 kPa) paired valves; HW static pressure drops to 400 kPa at L15 (below = reduced lower zone G-L15; above L16 = upper zone 883 kPa at L16) | SC-01 (L15 column) |
| Per-apartment | HW water meter ("HWM") per apartment: "IV / PRV / HWM / IV (TYPICAL)" and SOU "20ø HW PEX c/w IV & PRV (SET TO 450kPa)" | PS-L07; PS-L15; PS-L05 |
| Balancing | "IV/BV/IV (20ø) - BALANCE VALVE ASSEMBLY WITHIN RISER" on HWR riser at each level (isolation/balance/isolation) | PS-L05/L07/L15; SC-01 (IV/BV/IV at each level) |
- INFERRED: the Roof heat pump + tank plant serves upper zone; the L15 reheat tank (Rheem) re-heats the circulating return for the lower zone.
  Exact make/model of heat pumps and tanks: not on shop dwgs (supplied by others / embedded energy supplier).
- SC-01 hot water pipe sizes: ø100 Cu Type B (roof plant cold feed, SC-00), main ø89/ø76/ø54/ø42/ø35/ø28/ø22 SS.
- Hot water meter pulse: 1 pulse / 100 L (RF.HWP-CW). 

### 3.6 Non-potable (NPCW / rainwater) system (SC-02, PS-G00, PS-L05M, DS-G00)
| Item | Fact | Cite |
|---|---|---|
| Rainwater tank DIRTY "RWT-D" | 70,000 L, at Ground (below slab/loading-bay ramp, IL ~4.2-4.7 m); fed from "STORMWATER CATCHMENT (DIRTY)"; "SMART DN50 TANK DRAIN DOWN SOLENOID VALVE - discharge to civil system"; contains a pump feeding IRR-PFS | SC-02 (ground, left); DS-G00; AS-B00 "RW TANK ACCESS / SECONDARY ACCESS HATCH" |
| Rainwater tank CLEAN "RWT-C" | 60,000 L, 9200L x 4000W x 2000H, on L05M (north plant zone); "FROM FIRST FLUSH DEVICE / DIVERTER VALVE (CLEAN ROOF)"; "SMART DN25 TANK DRAIN DOWN SOLENOID VALVE"; ø300 OVERFLOW pipe to ground | SC-02 (L05M); PS-L05M |
| Irrigation pump & filtration "IRR-PFS" | single pump (duty), 1.00 L/s at 750 kPa (pump outlet); located in RG.36 SERVICES room (ground, near Fire Services Room); pressure reduction to 750 kPa; "SOLENOID VALVE (INTEGRATED INTO IRR-PFS) TO BE LINKED TO TANK LOW LEVEL ALARM" | SC-02; PS-G00 |
| NPCW pump & filtration "NPCW-PFS" | DUPLEX duty/duty, VSD. SC-02 rev4: 7.38 L/s at 1220 kPa; PS-L05M rev3: 6.00 L/s at 400 kPa, 3300L x 1500W x 1800H (CONFLICT - see section 8). Draws RWT-C -> NPCW buffer tank. "NPCW SS PROVISION FOR IRRIGATION (LEVEL 6)" 28ø NPCW | SC-02; PS-L05M |
| NPCW break tank "NPCW-BT" | 5,000 L (3200L x 1200W x 2100H) | SC-02; PS-L05M |
| NPCW buffer tank | 5,000 L (3200L x 1200W x 2100H) (PS-L05M only; stacked beside NPCW-BT) | PS-L05M |
| NPCW transfer pumps "NPCW-TP" | TRIPLEX duty/duty/standby, VSD. SC-02: 8.63 L/s at 1220 kPa; PS-L05M: 7.50 L/s at 1250 kPa; 1900L x 1300W x 2000H (CONFLICT) | SC-02; PS-L05M |
| Infill (mains back-up) | "NPCW INFILL VALVE ASSEMBLIES (TOWNS MAIN & TREATED RAINWATER - STACKED)": 76ø NPCW (towns main) SS F/B and 76ø NPCW BUFFER (PUMPED) SS F/B; "ø65 BERMAD MODEL 750-60 INFILL VALVE ASSEMBLY" on the NPCW break tank | PS-L05M; SC-02 |
| Backflow on irrigation | "IV/RPZD/IV (20ø)" on NPCW to irrigation and towns main infill at L05M | PS-L05M |
| NPCW risers | 76ø NPCW (pumped) SS risers; NPCW per-apartment WM (1 per apt); NPCW per-level duplex PRV stations at same locations as CW (L13, L20, L27, L29) - SC-02 shows the same PRV set-points (650/630 -> 340/320; 450/500) | SC-02; PS-L07/L05 |
| Uses | WC flushing and clothes-washing machine (CWM) in every apartment ("NPCW" feeds WC and CWM only in water schematic), irrigation (planters; "22ø/28ø/35ø NPCW IRRIGATION SS"), bin washes ("RESIDENTIAL BIN WASH (ø22) RG34.RES.BIN-NPCW", "COMMERCIAL BIN WASH (ø22) RG33.COM.BIN-NPCW", pulse 37.85 L), EOT (G00.EOT-NPCW) | SC-02; PS-G00; PS-L07 water schematic |
| Filtration / UV | Filtration only named ("PUMP & FILTRATION SYSTEM"). No UV, chlorination or dosing shown anywhere in the shop dwgs | SC-02 |
| First flush | "FIRST FLUSH DEVICE / DIVERTER VALVE (CLEAN ROOF)" on inlet to RWT-C; DS-G00 shows "DIVERSION VALVE (DN300)" & "(DN150)" on RW tank inlets | SC-02; DS-G00 |
- Roof outlet: clean roof rainwater (roof RWO ø100) is INFERRED to feed RWT-C via first flush; "dirty" at-grade catchment feeds RWT-D.
- NPCW tank/pump MAKES and MODELS: not on shop dwgs ("REFER TO TECHNICAL DATA FOR DETAILS").

### 3.7 Gas
- No gas service, meter or gas appliance is shown on any of the shop dwgs read (text searches for "gas/LPG" returned nothing). INFERRED all-electric (electric HW heat pumps, electric reheat, "electric instantaneous HWU").

---------------------------------------------------------------------------------------------------

## 4. DRAINAGE

### 4.1 Sanitary / vent system
- Systems and sizes (DS-G00, DS-L05/L06/L07, AS-B00): 100ø S PVC (soil), 100ø V PVC (vent), 100ø SW PVC (stormwater), 100ø TWV PVC (trade waste vent),
  150ø S/SW PVC, 225ø S/SW PVC, 65ø S PVC, 150ø V PVC, 100ø "PRESSURE PVC" (sewer pump rising line from GIT area).
  Inground: 110/160/250/315ø SW HDPE at 1:100 to 1:240; 160ø S HDPE / V HDPE; 300ø SW RCP (CL4) on east side (1:97, 1:47, 1:135).
- Fixture symbols labelled on drainage plans: WC, SHR, HB (ø40), FW (ø100 floor waste), TD, SS, RWO, RV, V, CV, DGV etc.
- Apartment stack: "SW AT 1:100 CAST IN SLAB TO DN100 DOWNPIPE (TYPICAL)" (DS-L07 balconies). Vertical sanitary stack positions (e.g. "NOT CLASH WITH SEWER STACK" note PN-L05M).
- Converge/RVASS: NOT mentioned on any shop dwg. System type must come from the TREC-HY supplier submittals (e.g. TREC-HY 0010 Vinidex Converge in the supplier folder) - not verified here.
- Pipe supports/fire collars: no fire-collar schedule or legend found on the sheets read.

### 4.2 Sewer connection / boundary trap
- Sewer boundary trap: "IOTS (ø225) - BT" (inspection opening to surface, boundary trap) on the NW/N boundary corner of the site, IL -0.384 m
  (AS-B00, north tip, near grid U/23). INFERRED connection point to the authority sewer; street not labelled. Other IOTS ø100/ø150/ø225 are
  inspection openings to surface along the inground S (sewer) lines; "IOTS (ø100) - ORG (SEALED)" = overflow relief gully (AS-B00).
- Reflux valves: "IOTS (ø150) REFLUX VALVE" labels appear at several inground sewer locations (AS-B00, centre/east of plan); exact count not verified.

### 4.3 Grease interceptor / trade waste
- "GIT" (grease interceptor trap) below ground at RG.33 COMMERCIAL BIN ROOM / RG.30 BOH STORE (south-central ground). Shop dwg label: "CAMLOCK SUCTION FOR GIT"
  (camlock pump-out point in RG.33) with 100ø PRESSURE PVC 1:80, 100ø V PVC 1:80, 100ø TWV PVC 1:80 and DGV (ø100) + CV (ø100) (discharge gate valve + non-return) at IL ~4.2-7.5 m (DS-G00). Tank volume not stated on shop dwg; spec (design only) says 2,000 L above-ground
  concrete GIT in H100/H300 but the shop dwg draws a below-ground trap with pumped discharge - CONFLICT/FLAG.
- Trade waste: TWV (trade waste vent) lines at ground; no separate trade waste schedule.

### 4.4 Pump stations
- No sewer pump station, subsoil pump station or stormwater pump station is labelled on the shop dwgs read. "SUMP" items near lifts are architectural lift-pit sumps
  ("SUMP LIFT PIT", "LIFT PIT"), not hydraulic pumps. The only pump-related drainage is the GIT pressure line above, the RWT drain-down solenoids (to civil), and
  "PUMP" labels on L05M water plant. (Verify against PN-G00 and civil drawings - not seen.)

### 4.5 Stormwater, OSD, rainwater harvesting
| Item | Fact | Cite |
|---|---|---|
| OSD tank | Below ground beside RW tanks under the loading-bay ramp. "OSD TANK INLET (DN300) - OUTLET FROM DIVERSION VALVE", "GRATED OVERFLOW TO OSD TANK BELOW", "OSD TANK ACCESS HATCH UNDER 11500 @ 1:5 (ramp)", side access hatch 850x850 opening for 600x600 hatch. Underlay labels read "32kl OSD TANK UNDER RAMP" and "70kl RW TANK UNDER RAMP" (= OSD 32,000 L; RW dirty tank 70,000 L, matching SC-02). | DS-G00, AS-B00, PS-G00 (RG.36/RG.12 area, grid 9-10/B-C) |
| RW tanks (below ground) | "RAINWATER TANK INLET (DN300)" and "(DN225)" with "DIVERSION VALVE (DN300)" / "(DN150)", "DN300 OVERFLOW AT 1:100", access cover P03.02 CLASS D with hold-down bolts & step irons | DS-G00 (loading bay, RG.33/RG.36) |
| Legal point of discharge | Not stated by name. Civil pits P01.xx-P04.xx (CLASS B/D, GP/JP = grated pit / junction pit) along Rogers St, NW and east boundaries ("REFER CIVIL DOCUMENTATION"); "FLOW CONTROL PIT (RC)" and "GROSS POLLUTANT TRAP BELOW - REFER CIVIL" on the west/Rogers St frontage; "300ø SW RCP (CL4)" run on the east boundary to "JUNCTION PIT WITH TILE INSERT (P04.01)". | AS-B00; PN-G00; DS-G00 |
| Gravity connection (south) | Planter drains PD(ø100) at Boundary Street: "PLANTER BASE TO BE RAISED TO ENABLE AN OUTLET HEIGHT AT RL 1.850m TO ACHIEVE GRAVITY STORMWATER CONNECTION" | AS-B00 (south frontage, grid 7-8) |
| Pits | Class B/D grated pits (GP) and junction pits (JP) P01.01-P04.04; trench grates ("TG ø100") and "side outlet" trench grate at loading entry | AS-B00; PN-G00 |
| Roof outlets | Roof: RWO (ø100) outlets (roughly 25-30 counted by eye across the roof; INFERRED count), RV (ø150), V (ø100) vents, TD (ø100) tundish near heat pump plant (TPR discharge) | DS-RF |
| Balcony/podium drainage | Terraces/balconies: floor wastes and 100ø SW with cast-in-slab pipes to DN100 downpipes (DS-L05/L07). Planter drains PD (ø100), balcony RDS reports (PBDB/PSR) are separate sources. | DS-L05; DS-L07 |
| Litter filters / SPEL | None labelled. GPT (gross pollutant trap) civil; "TL02 GPT" label on west frontage | AS-B00 |
| Fire collars | none shown | - |
| Subsoil drainage | none labelled | - |

---------------------------------------------------------------------------------------------------

## 5. PIPE MATERIALS (as annotated on the shop dwgs; no formal pipe-schedule legend found on the sheets read)
| Service | Material shown | Cite |
|---|---|---|
| CW, HW flow/return risers and sub-mains | "SS" = stainless steel, sizes 22-108ø (e.g. "89ø SS", "54ø SS", "42ø HWR SS") | SC-00/01, PS sheets |
| Apartment/floor distribution | "20ø CW PEX / HW PEX / NPCW PEX", "x 20ø CW BUNDLED PEX - 65ø/100ø CLIP" (bundled in corridor ceiling) | PS-L07, PS-L15 |
| Apartment branches (schematic) | 16ø to HB/SHR/BATH, 20ø to sink/dishwasher/WM/WC | PS-L07 water schematic |
| Roof/plant CW feed | ø100 Cu TYPE B (copper) at ground riser (SC-00) | SC-00 |
| Ground-level small pipes | "16ø CW PEX / TW PEX" in inwall | PS-G00 |
| Sanitary/vent/trade waste/SW above ground | PVC (100ø S, 100ø V, 100ø SW, TWV, 225ø S, 65ø S) | DS sheets |
| Inground SW/S | HDPE (110-315ø), RCP (300ø SW, CL4) | AS-B00 |
| Sewer pressure line | 100ø PRESSURE PVC | DS-G00 |
| Expansion joints | Pacific Hoseflex PHFV-SS1-xx-50 (stainless V-shape hose) | SC-00/01/02 |
| Pipe anchors / guides | PIPE ANCHOR and PIPE GUIDE symbols at each riser (SC-00/01/02) | SC |

---------------------------------------------------------------------------------------------------

## 6. TYPICAL APARTMENT LEVEL (PS-L07 "LEVEL 07-12 - PRESSURE"; L06 is amenity, not typical)
- Layout: a central corridor carries the horizontal distribution; vertical risers sit in services rooms R07.04 (SERVICES) off lifts lobby R07.05,
  stairs 01/02 at ends. Riser labels (PS-L07): "POTABLE COLD WATER RISER (e.g. LEVEL 07-12: 54/76ø ... SS F/A T/B)",
  "COLD WATER RISER LEVEL 07: 54ø CW SS F/A, 89ø CW SS F/B T/A", "HOT WATER FLOW RISER 76ø HW SS F/A T/B", "HOT WATER RETURN RISER LEVEL 07-12: 42ø HWR SS F/B T/A",
  "NON-POTABLE COLD WATER RISER LEVEL 07-12: 76ø NPCW SS F/B T/A" (F/A = from above, T/B = to below, etc.).
- Corridor take-off to each apartment: "IV / PRV / HWM / IV (TYPICAL)" on the HW branch; "SOLE OCCUPANCY UNIT SERVICES: 20ø CW PEX c/w IV AT METER CUPBOARD,
  20ø HW PEX c/w IV & PRV (SET TO 450kPa), 20ø NPCW PEX c/w IV AT METER CUPBOARD. SERVICES TO BE BEHIND CEILING ACCESS PANEL (TYPICAL)".
  Isolation valve for every apartment = IV at the meter cupboard / corridor ceiling (balance valve assembly "BALANCE VALVE ASSEMBLY TO BE BEHIND 450x450 CEILING ACCESS PANEL" - PS-L05).
- Meters: cold (WM), hot (HWM), and non-potable (NPCW WM) per apartment - SC-00/SC-01/SC-02 show a WM per apartment in each service.
  (Meter cupboard / meter position is at the apartment entry corridor, INFERRED, behind ceiling access panels as noted.)
- TMVs: the plans show a "TV" symbol (tempering valve) in each bathroom (several per apartment); water schematic shows TV on the HW feed
  to HB/SHR/BATH on the 2-bath schematic (HW + CW into the TV; tempered outlet to basin, shower, bath). Plans label TV only (type/make not given).
- Apartment fixtures on water schematic: SINK, DWM (dishwasher), LT (laundry tub), CWM (clothes washing machine), WC, HB, SHR, BATH*; isolation valve at every fixture (1-bath and 2-bath apartment schematics, PS-L07 top-right).
  WC and CWM supplied with NPCW; kitchen/laundry on CW/HW.
- Penetrations: clip sizes for bundled PEX: 50ø, 65ø, 100ø.

---------------------------------------------------------------------------------------------------

## 7. EQUIPMENT LIST (tags used on the drawings)
| Tag | Item | Location |
|---|---|---|
| (authority) | 2 x DN150 meter assemblies (fire + domestic), RPZD | RG.48 water meter cupboard, NW frontage (PS-G00) |
| (authority) | DN50 NPCW recycled-water meter + RPZD + cage | Rogers Street frontage (PS-G00) |
| FIRE BOOSTER | fire booster set | RG.49 fire booster room, NW frontage |
| 2 x 50kL fire tanks | fire water tanks 4 m high | RG.37 fire services room, ground east |
| CWBT | CW break tank 10,000 L | L05M R05M.10 |
| CWP | triplex VS pumpset 8.8 L/s at 1220 kPa | L05M R05M.10 |
| NPCW-BT / NPCW buffer | 2 x 5,000 L tanks | L05M R05M.10 |
| NPCW-TP | triplex VS transfer pumps | L05M R05M.10 |
| NPCW-PFS | duplex VS pump & filtration | L05M north plant zone (beside RWT-C) |
| RWT-C | clean rainwater tank 60,000 L | L05M |
| RWT-D | dirty rainwater tank 70,000 L | Ground, under loading-bay ramp area |
| OSD | on-site detention tank | Ground, below ramp near RWT-D |
| IRR-PFS | irrigation pump & filtration | Ground RG.36 services |
| PRV stations | CW/NPCW at L13, L20, L27, L29; HW at L15 | risers/corridor ceilings |
| HW heat pumps (x6) | centralised, by others | Roof west end |
| HW tanks (x11) + 2 reheat tanks | storage | Roof west end |
| HWRP | HW return pump(s) | Roof plant; HWRP-RH at L15 |
| HWP-RH | Rheem 613 315, 3 x 6.0 kW | L15 hot water room by Stairs 01 |
| GIT | grease interceptor trap | below RG.33 commercial bin room |
| Expansion joints | Pacific Hoseflex PHFV-SS1-100-50, 75-50, 50-50 | risers (see 3.4) |

---------------------------------------------------------------------------------------------------

## 8. DISCREPANCIES / ITEMS TO CONFIRM
1. NPCW-TP duty: SC-02 rev4 = 8.63 L/s at 1220 kPa; PS-L05M rev3 = 7.50 L/s at 1250 kPa. NPCW-PFS: SC-02 = 7.38 L/s at 1220 kPa; PS-L05M = 6.00 L/s at 400 kPa.
2. Ground metered supplies differ: SC-00 lists EOT, pet wash, community, RG.05; PS-G00 lists community, workshop, pet wash, RG.05 (EOT NPCW only on SC-02).
3. GIT: spec/design drawings = 2,000 L above-ground; shop dwg draws below-ground trap with camlock suction + pressure line (volume not shown).
4. Street name of DN150 tappings and sewer boundary trap: NW/N boundary, street not labelled (INFERRED Lorimer St). Rogers St = NPCW DN50 tapping; Boundary St = south frontage.
5. Number of HW tanks/heat pumps from graphics only; supplier docs needed (supplied by others).
6. Whether L01-L05 are currently office tenancies or apartments (SC-00/01/02 "OFFICE TO APARTMENT CONVERSION").
7. PRV set-points: L13 station shows four set-point labels (650/630 and 340/320) - read as two PRVs in series per leg; verify against commissioning data.
8. Title block ENGINEER = RDS Design Group (not WRAP).
9. No UV, chemical dosing, gas, sump pumps, SPEL filters, subsoil pumps or fire collars shown on the sheets read.
10. PN sheets (penetrations) and the other typical levels (L01-L04, L08-L31) not individually read; typical arrangement taken from PS-L07 (L07-L12), PS-L15 and PS-L05.
