"""One-off: apply Aaron's 09/12/2026 answers to .claude/work/om_template.md (exact-string replacements, each must match once)."""
import sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
R = []
def r(a, b): R.append((a, b))

# --- VA notes header
r("> - Text marked **[AARON]** is still unknown. It is listed in `Questions for Aaron.md` (Q-number shown). Leave a highlighted placeholder in the docx until he answers.\n> - Text marked **[CONFIRM]** is taken from the project documents, but those documents are *design / approval-issue* (WRAP spec, TREC shop drawings, All Purpose Pumps approval submittals), not as-built records. Aaron is asked to confirm these in one block question (Q1).",
  "> - **Updated 09/12/2026 with Aaron's answers to Q1–Q20.** Aaron confirmed all Q1 [CONFIRM] items, so those tags have been removed.\n"
  "> - Text marked **[AARON – Qx]** is still unknown. It is in `Questions for Aaron.md` (Q21 onwards = follow-ups of 09/12/2026). Leave a highlighted placeholder in the docx until answered.\n"
  "> - Text marked **[OTHERS – Ox]** is waiting on someone Aaron referred us to. It is in `Questions for Others.md` (O1 Crema admin, O2 Lawrence, O3 Tradelink, O4 All Purpose Pumps, O5 RDS).\n"
  "> - Text marked **[VERIFY]** was taken from a public directory listing (Aaron agreed to website numbers, Q6). Confirm before issue.")

# --- Cover
r("Email: Robert.colangelo@trecplumbing.com.au  **[AARON – Q2: keep Robert's email on the cover, or use Aaron's?]**",
  "Email: Robert.colangelo@trecplumbing.com.au")
r("| Address: | **[AARON – Q3]** |", "| Address: | **[OTHERS – O1: Crema address]** |")
r("| Project Completed: | **[AARON – Q4: DD Month 2026]** |", "| Project Completed: | **[OTHERS – O1: Practical Completion date]** |")

# --- 1.1 / 1.2 contacts (Robert, number as in approved 26B manual)
r("| | **[AARON – Q5]** | Emergencies (24 hours) |", "| | 0432 226 944 (Robert Colangelo) | Emergencies (24 hours) |")
r("*Sources: Fire Brigade and Energy Safe Victoria numbers as used in TREC's Flemington O&M;",
  "*Sources: after-hours contact = Robert (Aaron, Q5), number as in the approved 26B manual; Fire Brigade and Energy Safe Victoria numbers as used in TREC's Flemington O&M;")
r("| **[AARON – Q5: name]** | **[AARON – Q5: mobile]** |", "| Robert Colangelo | Tel 0432 226 944 |")

# --- 1.3 consultants
r("| RDS Design Group | Hydraulic Design Engineer (TREC shop drawings & balcony drainage performance solution) | **[AARON – Q6]** |",
  "| RDS Design Group | Hydraulic Design Engineer (TREC shop drawings & balcony drainage performance solution) | Tel: 0417 356 216 |")
r("| Rothelowman | Architect | **[AARON – Q6]** |", "| Rothelowman | Architect | Tel: 03 9268 6800 **[VERIFY]** |")
r("| Floreancig Smith Building Surveyors | Building Surveyor | **[AARON – Q6]** |",
  "| Floreancig Smith Building Surveyors | Building Surveyor | Tel: 03 9429 7798 **[VERIFY]** |")
r("| **[AARON – Q6: civil engineer name]** | Civil | **[AARON – Q6]** |",
  "| **[OTHERS – O1: civil engineer name]** | Civil | **[OTHERS – O1]** |")
r("Phone numbers other than WRAP are not in the project documents.*",
  "Phone numbers: WRAP and RDS from Aaron (Q6); Rothelowman and Floreancig Smith from public directory listings (architectsassist.com.au; ZoomInfo) – confirm with Crema admin (O1) or the firms' own websites before issue.*")

# --- 1.4 DLP
r("**[AARON – Q4: DD Month 2026 – DD Month 2027]**",
  "52 weeks from the date of the Certificate of Practical Completion: **[OTHERS – O1: DD Month 2026]** to **[OTHERS – O1: DD Month 2027]**.\n\n"
  "*Source: WRAP spec cl.2.7.10–2.7.11 (52 weeks from Certificate of Practical Completion; the Crema–MONNO agreement takes precedence), confirmed by Aaron (Q4b). Dates depend on the PC date from Crema admin.*")

# --- 2.2.1 / 2.2.2
r("to the water main in Lorimer Street **[CONFIRM]**.", "to the water main in Lorimer Street.")
r("(6 heat pumps with stainless steel storage tanks and 2 reheat tanks), supplied by others **[AARON – Q7: make/model and supplier/operator]**.",
  "(6 heat pumps with stainless steel storage tanks and 2 reheat tanks). **The central plant was supplied and installed by others and is maintained by others; it is not in TREC Plumbing's scope.**")
r("together with a hot water pressure reducing station at Level 15.",
  "together with a hot water pressure reducing station at Level 15 (high-flow and low-flow PRV pair, 76mm / 22mm). **[AARON – Q25: is the L15 Rheem unit in TREC's scope?]**")

# --- 2.2.4 materials
r("| PEX pipe and fittings **[AARON – Q8: brand]** |", "| Reflex PEX pipe and fittings |")
r("| **[AARON – Q8]** (Vinidex PE100 Blue Stripe pressure pipe and Vinidex PE electrofusion fittings are on the material submittals – confirm where used) |",
  "| Vinidex PE100 Blue Stripe pressure pipe with Vinidex PE electrofusion fittings |")
r("| Stainless steel V-shape flexible expansion joints **[AARON – Q8: Vitalflex (submittal 007) or Pacific Hoseflex PHFV-SS1 (shop drawings)]** |",
  "| Pacific Hoseflex stainless steel V-shape flexible expansion joints (PHFV-SS1, e.g. PHFV-SS1-100-50 on the 89mm SS main) |")
r("| Hot water thermal lagging | **[AARON – Q8]** |", "| Hot water thermal lagging | Foilflex lagging, 25mm (Drill Cut) |")
r("*Sources: shop dwgs SC-00/01/02, PS-L07; TREC-HY material submittals 002, 004, 005, 006, 007, 008, 0019, 0020.*",
  "*Sources: shop dwgs SC-00/01/02, PS-L07; TREC-HY material submittals 002, 004, 005, 006, 007, 008, 0019, 0020; Aaron (Q8 – Reflex PEX, PE in-ground, Pacific Hoseflex per shop drawings, Foilflex 25mm).*")

# --- 2.3 sanitary
r("in Lorimer Street **[CONFIRM]**. Overflow relief gullies", "in Lorimer Street. Overflow relief gullies")
r("in accordance with AS/NZS 3500.2 and South East Water requirements **[AARON – Q9: is the stack system Vinidex Converge RVASS?]**.",
  "in accordance with AS/NZS 3500.2 and South East Water requirements. The sanitary stacks use the Vinidex Converge PVC Aerator (RVASS) system.")
r("| Sanitary stacks | **[AARON – Q9]** Vinidex Converge PVC Aerator (RVASS) system |",
  "| Sanitary stacks | Vinidex Converge PVC Aerator (RVASS) system |")

# --- 2.5 fire collars
r("**[AARON – Q10]** Fire stop collars were used throughout the building complex. Cast-in and Retrofit Fire Stop Collars were used for fire stop systems.",
  "Fire stop collars were installed by TREC Plumbing throughout the building complex. Cast-in and Retrofit Fire Stop Collars were used for fire stop systems. The installation was inspected and signed off by Trueseal.")
r("| Cast-in Fire Stop Collar | **[AARON – Q10: make, sizes]** |", "| Cast-in Fire Stop Collar | **[AARON – Q22: make, sizes]** |")
r("| Retro-fit Fire Stop Collars | **[AARON – Q10: make, sizes]** |", "| Retro-fit Fire Stop Collars | **[AARON – Q22: make, sizes]** |")

# --- 2.6 gas
r("111 Lorimer Street is a GAS FREE apartment building **[CONFIRM]**.", "111 Lorimer Street is a GAS FREE apartment building.")
r("Note: the spec still contains some gas template wording, so Aaron is asked to confirm (Q1).*", "Confirmed by Aaron (Q1b).*")

# --- 3 suppliers
r("| **[AARON – Q11: add/remove suppliers for this project]** | |\n", "")
r("*All Purpose Pumps is confirmed by the 111LS submittals (quote 138270). The other rows are TREC's standard suppliers from the 26B/Flemington manuals. \"Yarra Holdings\" (26B only) has been removed pending Q11.*",
  "*Aaron confirmed these are the only suppliers for this project (Q11).*")

# --- 4 fixtures
r("supplied by **[AARON – Q12: Crema Constructions?]** and installed", "supplied by Crema Constructions and installed")
r("supplied by **[AARON – Q12]**, and installed", "supplied by Crema Constructions, and installed")

# --- 5 grease
r("| **[AARON – Q13]** | 1 **[CONFIRM]** | Grease interceptor trap, below ground, with camlock pump-out suction point – size **[AARON – Q13]** |",
  "| **[AARON – Q21]** | **[AARON – Q21]** | Grease interceptor trap with camlock pump-out suction point – size and type **[AARON – Q21]** |")
r("so Q13 asks Aaron.*", "so Aaron is asked (Q13, not yet answered – re-asked as Q21).*")

# --- 6.1 PRVs
r("| PRV stations – 25mm / 50mm (parallel pair) | **[AARON – Q14]** | CW & non-potable risers at L13 (serves L07–13), L20 (L14–20), L27 (L21–27). Design set points 340 / 320 kPa |",
  "| PRV stations – 25mm low-flow / 50mm high-flow (parallel pair) | Watts **[OTHERS – O3: model]** | CW & non-potable risers at L13 (serves L07–13), L20 (L14–20), L27 (L21–27). Set points 340 kPa (25mm) / 320 kPa (50mm) |")
r("| PRV station – 20mm / 40mm (parallel pair) | **[AARON – Q14]** | CW & non-potable riser at L29 (serves L28–29). Design set points 500 / 480 kPa |",
  "| PRV station – 20mm low-flow / 40mm high-flow (parallel pair) | Watts **[OTHERS – O3: model]** | CW & non-potable riser at L29 (serves L28–29). Set points 500 kPa (20mm) / 480 kPa (40mm) |")
r("| PRV – 20mm / 40mm | **[AARON – Q14]** | Office / tenancy feeds on Levels 1–5. Design set points 450 / 400 kPa |",
  "| PRV – 20mm low-flow / 40mm high-flow (parallel pair) | **[OTHERS – O3: make/model]** | Office tenancy (cold shell) feeds on Levels 1–5. Set points 450 kPa (20mm) / 400 kPa (40mm) |")
r("| PRV station – 76mm / 22mm (hot water) | **[AARON – Q14]** | Hot water riser at Level 15 |",
  "| PRV station – 76mm high-flow / 22mm low-flow (hot water) | Watts **[OTHERS – O3: model]** | Hot water riser at Level 15 |")
r("| PRV – 20mm (apartment hot water) | **[AARON – Q14]** | Every apartment hot water branch, behind corridor ceiling access panel. Set to 450 kPa |",
  "| PRV – 20mm (apartment hot water) | Hydroboss **[OTHERS – O3: model]** | Every apartment hot water branch, behind corridor ceiling access panel. Set to 450 kPa |")
r("| PRV – 20mm (Ground) | **[AARON – Q14]** | Ground floor tenancy / community / pet wash / EOT branch assemblies |",
  "| PRV – 20mm (Ground) | **[OTHERS – O3: make/model]** | Ground floor tenancy / community / pet wash / EOT branch assemblies |")
r("Set pressures above are the shop-drawing design settings; the as-commissioned pressures are recorded in Appendix 21.",
  "Set pressures above are the shop-drawing settings, which Aaron confirmed were set on site (Q1e). The as-commissioned pressures are recorded in Appendix 21.")
r("*Sources: shop dwgs SC-00, SC-01, SC-02, PS-L07, PS-G00.*",
  "*Sources: shop dwgs SC-00, SC-01, SC-02, PS-L07, PS-G00; Aaron (Q1e – high- and low-flow pair; Q1f – Levels 1–5 built as office tenancy cold shells only; Q14 – Watts riser PRVs, Hydroboss 20mm HW PRVs; exact models from Tradelink, O3).*")

# --- 6.2 / 6.3
r("*Sources: shop dwgs SC-00, PS-L05M; APP submittals TREC-HY-0018, 0025 **[CONFIRM]**.*",
  "*Sources: shop dwgs SC-00, PS-L05M; APP submittals TREC-HY-0018, 0025 (installed as submitted – Aaron, Q1c).*")
r("| RPZD – 150mm (domestic cold water containment) | **[AARON – Q15]** |", "| RPZD – 150mm (domestic cold water containment) | Watts Series RPZ Flomatic (DN65–DN200) |")
r("| Single check valve – 150mm (fire service, testable) | **[AARON – Q15]** |", "| Single check valve – 150mm (fire service, testable) | Watts SCVT (DN80–DN200) |")
r("| RPZD – 50mm (recycled water containment) | **[AARON – Q15]** |", "| RPZD – 50mm (recycled water containment) | Watts 009-AUS (DN15–DN50) |")
r("| RPZD – 20mm (zone protection) | **[AARON – Q15]** |", "| RPZD – 20mm (zone protection) | Watts 009-AUS (DN15–DN50) |")
r("*Sources: shop dwgs PS-G00, SC-00, SC-02, PS-L05M; WRAP spec App.17.2 cl.2.1.8.*",
  "*Sources: shop dwgs PS-G00, SC-00, SC-02, PS-L05M; WRAP spec App.17.2 cl.2.1.8; Aaron (Q15 – makes/models).*")

# --- 7.1.1
r("| Central heat pump hot water plant (6 heat pumps, storage tanks & 2 reheat tanks) | **[AARON – Q7]** (supplied by others) | Roof |",
  "| Central heat pump hot water plant (6 heat pumps, storage tanks & 2 reheat tanks) | By others – supplied, installed and maintained by others (not TREC scope) | Roof |")
r("*Sources: shop dwgs PS-RF, PS-L15, SC-01; APP submittals TREC-HY-0014, 0015 **[CONFIRM]**.*",
  "*Sources: shop dwgs PS-RF, PS-L15, SC-01; APP submittals TREC-HY-0014, 0015 (installed as submitted – Aaron, Q1c); Rheem 613 315 confirmed (Q1d); central plant by others (Q7).*")
r("For further details refer to Appendix 6: Central Hot Water Plant, Appendix 7",
  "The central heat pump plant is by others – refer to its supplier's O&M documentation (not included in this manual). For further details refer to Appendix 7")

# --- 7.2 tempered
r("Hot water is fed to the tempering valves and thermostatic mixing valves (TMVs) located in each bathroom behind an access panel **[CONFIRM]**. The tempering valves and TMVs are pre-set to **[AARON – Q16: e.g. 50 °C tempering valves / 43 °C TMVs]** and are fed",
  "Hot water is fed to the tempering valves located in each apartment bathroom behind an access panel, and to the thermostatic mixing valves (TMVs) at the common area accessible (DDA) bathrooms. The tempering valves are pre-set to 47–50 °C **[AARON – Q24: exact setting]** and the TMVs to 43 °C. Both are fed")
r("| Tempering valves | **[AARON – Q16]** | Within each apartment bathroom (access panel) |",
  "| Tempering valves | Austworld LogiValve – Hot Water System Tempering Standard Valve (TV15LF) | Within each apartment bathroom (access panel) |")
r("| Thermostatic mixing valves (with integrated PRV, 20mm) | **[AARON – Q16]** | Ground floor – in-wall at WC/showers near RG.08 / RG.39 |",
  "| Thermostatic mixing valves (with integrated PRV, 20mm) | AVG TMV (Watts) | Ground floor common area – in-wall at WC/showers near RG.08 / RG.39 |")
r("| Thermostatic mixing valves (20mm) | **[AARON – Q16]** | Ground floor – ceiling space at DDA bathroom (near RG.29) |\n| Thermostatic mixing valves | **[AARON – Q16]** | Any other accessible (DDA) bathrooms / EOT – **[AARON – Q16]** |",
  "| Thermostatic mixing valves (20mm) | AVG TMV (Watts) | Ground floor common area – ceiling space at DDA bathroom (near RG.29) |")
r("The WRAP spec (design) calls for tempering valves at max 50 °C (Rye/Reliance) and TMVs at max 43 °C (FM Mattsson) – installed makes and set temperatures to be confirmed.*",
  "Makes, temperatures and TMV locations (common area DDAs only) from Aaron (Q1g, Q16). The WRAP spec named Rye/Reliance and FM Mattsson; the installed makes above replace these.*")

# --- 8.x
r("*Sources: shop dwgs SC-02, PS-L05M, PS-G00; APP submittals TREC-HY-0020, 0021, 0024 **[CONFIRM]**.",
  "*Sources: shop dwgs SC-02, PS-L05M, PS-G00; APP submittals TREC-HY-0020, 0021, 0024 (installed as submitted – Aaron, Q1c).")
r("| In-situ rainwater tank (approx. 70,000 L) with non-potable liner | Tank by head contractor; liner by All Purpose Pumps – RWP10138270 | Below Ground Floor loading-bay ramp |",
  "| In-situ rainwater tank (70,000 L on drawings; 76 kL per Aaron **[AARON – Q23]**) with non-potable liner | Tank structure by SG Formwork; internal liner bladder by All Purpose Pumps – RWP10138270 (installed under TREC) | Below Ground Floor loading-bay ramp |")
r("*Sources: shop dwgs SC-02, PS-L05M, DS-G00; WRAP H100 (in-situ tank by head contractor); APP submittals TREC-HY-0016, 0017, 0022, 0023 **[CONFIRM]**.*",
  "*Sources: shop dwgs SC-02, PS-L05M, DS-G00; WRAP H100; APP submittals TREC-HY-0016, 0017, 0022, 0023 (installed as submitted – Aaron, Q1c); Aaron (Q18 – liner only, tank structure by SG Formwork).*")
r("| 225mm diversion valve with rain sensor (first flush) | All Purpose Pumps Hysave – HYD.225D.RS.00 | **[AARON – Q17: location(s) and quantity]**; rain sensor at roof |",
  "| 300mm diversion valve (x1) | All Purpose Pumps **[OTHERS – O4: model]** | Ground Floor |\n"
  "| 225mm diversion valve with rain sensor (first flush) (x1) | All Purpose Pumps Hysave – HYD.225D.RS.00 | Ground Floor |\n"
  "| 225mm diversion valve with rain sensor (first flush) (x1) | All Purpose Pumps Hysave – HYD.225D.RS.00 | Level 6 |")
r("*Sources: APP submittal TREC-HY-0019; shop dwgs SC-02 / DS-G00 show diverter valves but not as one clear schedule.*",
  "*Sources: APP submittal TREC-HY-0019 (225mm); quantities and locations from Aaron (Q17). There is no submittal for the 300mm valve – model and datasheet requested from All Purpose Pumps (O4).*")
r("| DN50 recycled (Class A) water meter assembly with RPZD | South East Water / **[AARON – Q15]** |",
  "| DN50 recycled (Class A) water meter assembly with RPZD | South East Water meter / Watts 009-AUS RPZD |")

# --- 9.2
r("Provided and installed the stormwater connections to the in-situ rainwater tank and the on-site detention (OSD) tank, both below the Ground Floor loading-bay ramp.",
  "Provided and installed the stormwater connections to the in-situ rainwater tank and the on-site detention (OSD) tank, both below the Ground Floor loading-bay ramp. The tank structures were built by SG Formwork; the internal liner bladders to both tanks were supplied by All Purpose Pumps and installed under TREC Plumbing's scope.")
r("| On-site detention tank (approx. 32,000 L) | **[AARON – Q18: by TREC or civil/head contractor?]** | Below Ground Floor loading-bay ramp |",
  "| On-site detention tank (approx. 32,000 L) | Tank structure by SG Formwork; internal liner bladder by All Purpose Pumps – RWP10138270 | Below Ground Floor loading-bay ramp |")
r("| In-situ rainwater tank (approx. 70,000 L) | See Section 8.2 |", "| In-situ rainwater tank (see Section 8.2 – volume **[AARON – Q23]**) | See Section 8.2 |")
r("*No stormwater, sewer or subsoil pump stations are shown on the TREC shop drawings (Q18 confirms).*",
  "*There are no stormwater, sewer or subsoil pump stations on this project (Aaron, Q18).*")

# --- 10.4
r("*(Replaces \"Hot Water System (Revere)\" – the 111LS heat pump plant is supplied by others and its make is not yet confirmed, so the Revere-specific text has been made general. Replace with the manufacturer's text once Q7 is answered.)*\n\nAlthough the heat pump hot water plant normally needs little attention,",
  "*(Replaces \"Hot Water System (Revere)\".)*\n\n**The central heat pump hot water plant on the Roof was supplied and installed by others and is maintained by others. It is not part of TREC Plumbing's scope, and its maintenance is not covered by this manual – refer to the plant supplier's O&M documentation.**\n\n"
  "The general guidance below applies to the Level 15 electric reheat unit (Rheem 613 315) **[AARON – Q25]**. Refer to the Rheem literature (Appendix 7).\n\nAlthough the hot water plant normally needs little attention,")
r("All ongoing maintenance must be completed by a licensed contractor in accordance with the manufacturer's literature (Appendix 6). Ongoing maintenance of the central plant is to be arranged with the hot water plant operator / embedded network provider **[AARON – Q7]**.",
  "All ongoing maintenance must be completed by a licensed contractor in accordance with the manufacturer's literature (Appendix 7).")
r("- Keep the heat pump units and surrounds clear of debris, leaves and obstructions to air flow; clean the evaporator coils as recommended by the manufacturer.\n", "")

# --- 10.5 TMV note
r("## 10.5 Thermostatic Mixing Valve (unchanged – check against installed TMV make, Q16)\n",
  "## 10.5 Thermostatic Mixing Valve (template text)\n\n"
  "*VA note (do not copy): the installed TMVs are AVG TMVs (Watts). The text below is TREC's template text, and its \"Maintenance Schedule\" table uses Zip part numbers, which do not apply. Replace that table with the spare parts and service intervals from the Watts \"Installation Instructions – TMV\" (Appendix 9), or delete it.*\n")

# --- 11
r("TO BE ADDED AT COMPLETION OF WORKS **[AARON – Q19: Compliance Certificate(s)]**", "TO BE ADDED AT COMPLETION OF WORKS (Aaron, Q19)")
r("Practical Completion of works and commencement of warranty period are as per attached Signed Compliance certificates below.\n- All in ground sewer / stormwater works – start **[AARON – Q4]** and end **[AARON – Q4]**\n- All Above ground plumbing works – start **[AARON – Q4]** and end **[AARON – Q4]**\n- DLP period is 12 months beginning **[AARON – Q4]** and ending **[AARON – Q4]**",
  "The 6-year warranty period starts on the date the Certificate of Compliance is signed, as per the attached signed Compliance Certificates below.\n"
  "- All in ground sewer / stormwater works – 6 years, start (Compliance Certificate signed) **[at completion]** and end **[at completion]**\n"
  "- All Above ground plumbing works – 6 years, start (Compliance Certificate signed) **[at completion]** and end **[at completion]**\n"
  "- DLP period is 52 weeks from the Certificate of Practical Completion, beginning **[OTHERS – O1]** and ending **[OTHERS – O1]**")
r("*Note: the WRAP spec (cl.2.7.11) gives a 52-week DLP but says the Crema–MONNO agreement takes precedence; it also requires",
  "*Sources: Aaron (Q4b, Q4c). The WRAP spec (cl.2.7.11) gives a 52-week DLP and says the Crema–MONNO agreement takes precedence; it also requires")

# --- Appendices
r("| 1 | Fixture Schedule | **[AARON – Q12]** – builder/architect fixture & tapware schedule (use the `Fixtures_Fittings_Table.docx` layout) |",
  "| 1 | Fixture Schedule | Crema fixture & tapware schedules (apartments and common areas) – download from Aconex **[OTHERS – O2: Lawrence]** (use the `Fixtures_Fittings_Table.docx` layout) |")
r("| 2 | Pressure Reducing Valves | **[AARON – Q14]** – manufacturer datasheets |",
  "| 2 | Pressure Reducing Valves | Watts (riser) and Hydroboss (20mm HW) tech data – from Tradelink **[OTHERS – O3]** |")
r("| 3 | Backflow Prevention Devices | **[AARON – Q15]** – manufacturer datasheets |",
  "| 3 | Backflow Prevention Devices | [PDF] download from wattsau.com.au: Series RPZ Flomatic datasheet; SCVT Specification Sheet; 009-AUS Specification Sheet + Installation Instructions (links in `Questions for Others.md`, Part B) |")
r("| 6 | Central Hot Water Plant (Heat Pumps & Storage) | **[AARON – Q7]** – by others |",
  "| 6 | Central Hot Water Plant (Heat Pumps & Storage) | Not included – supplied, installed and maintained by others (Aaron, Q7). Keep the appendix as a one-line note, or remove it and renumber |")
r("| 7 | Level 15 Reheat Unit (Rheem 613 315) | **[AARON – Q7]** – Rheem datasheet / manual |",
  "| 7 | Level 15 Reheat Unit (Rheem 613 315) | Rheem 613 series datasheet / owner's manual (download from rheem.com.au) **[AARON – Q25]** |")
r("| 9 | Tempering Valves & TMVs | **[AARON – Q16]** – manufacturer datasheets |",
  "| 9 | Tempering Valves & TMVs | [PDF] Austworld TV15LF spec sheet (austworld.com.au); Watts TMV Specification Sheet + Installation Instructions (wattsau.com.au) – links in `Questions for Others.md`, Part B |")
r("| 15 | Rainwater Diversion Valve (First Flush) | [PDF] `...\\Samples TREC-HY\\TREC - HY - 0019 Rain Sensor First Flush.pdf` |",
  "| 15 | Rainwater Diversion Valve (First Flush) | [PDF] `...\\Samples TREC-HY\\TREC - HY - 0019 Rain Sensor First Flush.pdf` (225mm) + 300mm valve datasheet **[OTHERS – O4]** |")
r("| 16 | Grease Interceptor Trap | **[AARON – Q13]** |", "| 16 | Grease Interceptor Trap | **[AARON – Q21]** |")
r("| 17 | Balcony Drainage Performance Solution & Maintenance Log | [PDF] `Trec Plumbing-111LS-...\\111LS-HY-PSR-01[B].pdf` – pages 19–20 (Section 8.2) and 69–70 (Appendix E log template); optionally the full report |",
  "| 17 | Balcony Drainage Performance Solution & Maintenance Log | [PDF] `Trec Plumbing-111LS-...\\111LS-HY-PSR-01[B].pdf` – pages 19–20 (Section 8.2), 54–66 (Appendix C – Allproof VRT65.88 performance test report) and 69–70 (Appendix E log template); optionally the full report |")
r("| 18 | Fire Collars | **[AARON – Q10]** |", "| 18 | Fire Collars | Datasheets + Trueseal inspection / sign-off **[AARON – Q22]** |")
r("| 19 | Commissioning Reports | **[AARON – Q19]** – All Purpose Pumps commissioning reports (CW booster, NPCW booster, rainwater filtration, irrigation, diversion, HW circulators); heat pump commissioning |",
  "| 19 | Commissioning Reports | At completion (Aaron, Q19) – All Purpose Pumps commissioning reports (CW booster, NPCW booster, rainwater filtration, irrigation, diversion, HW circulators) **[OTHERS – O4]**. Heat pump commissioning: N/A, not TREC scope |")
r("| 20 | Backflow Test Reports (RPZD) | **[AARON – Q19]** |", "| 20 | Backflow Test Reports (RPZD) | At completion (Aaron, Q19) |")
r("| 21 | Pressure Reducing Valves (Commissioning Report) | **[AARON – Q19]** –", "| 21 | Pressure Reducing Valves (Commissioning Report) | At completion (Aaron, Q19) –")
r("| 22 | TMV and Tempering Valves (Commissioning Report) | **[AARON – Q19]** –", "| 22 | TMV and Tempering Valves (Commissioning Report) | At completion (Aaron, Q19) –")
r("| 23 | Hot Water Meter Numbers | **[AARON – Q19]** –", "| 23 | Hot Water Meter Numbers | At completion (Aaron, Q19) –")
r("| 27 | As-Builts | **[AARON – Q20]** |", "| 27 | As-Builts | Latest construction-issue shop drawings for now (Aaron, Q20); final set at completion |")

# --- Appendix 26 list
r("- Vitalflex Seismic Expansion Joints V-Shape Hose – `TREC - HY - 007 ...`",
  "- Pacific Hoseflex Vitalflex Seismic Expansion Joints V-Shape Hose – `TREC - HY - 007 ...` *(this is a Pacific Hoseflex document; the shop drawings call up PHFV-SS1 – see Q26)*")
r("- Allproof VRT65.88 balcony outlet – **[AARON – Q20: datasheet]**\n- PEX pipe system – **[AARON – Q8]**",
  "- Allproof VRT65.88 balcony outlet – PSR Appendix C test report (Appendix 17). Manufacturer datasheet, if wanted: **[OTHERS – O5: RDS]**\n"
  "- Reflex PEX Water Systems – Technical & Installation Guide (same document as the Flemington O&M; download from the Reflex website or ask Tradelink/Reece) **[AARON – Q26]**\n"
  "- Foilflex Lagging 25mm – brochure and TDS from the \"product downloads\" on https://www.drillcut.au/products/foilflex-lagging-25mm")
r("At handover, ask All Purpose Pumps for the final Installation / Operation manuals and commissioning reports (Q19).",
  "At handover, ask All Purpose Pumps (jordan.m@appumps.com.au, aftercare@appumps.com.au) for the final Installation / Operation manuals and commissioning reports (O4).")
r("**[AARON – Q20]** Final as-built drawings. Until then,", "Final as-built drawings at completion. Until then (Aaron, Q20),")

bad = []
for a, b in R:
    n = t.count(a)
    if n != 1: bad.append((n, a[:90])); continue
    t = t.replace(a, b)
if bad:
    for n, a in bad: print('MATCH', n, '::', a)
    raise SystemExit('aborted, nothing written')
open(p, 'w', encoding='utf-8').write(t)
print('applied', len(R))
