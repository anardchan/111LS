# How TREC builds Hydraulic O&M manuals (from 26B approved + Flem in-progress)

## Common skeleton (TREC house template — identical headings in 26B, Flem, 111LS draft)
Cover (project name/address, TREC ABN/address/phone/email) → Main Contractor / Hydraulics Contractor / Project Completed table →
1 Emergency & General Service Contacts (1.1 emergency table: TREC 0432 226 944, Fire Brigade, Energy Safe Vic; 1.2 TREC office 9646 2188 + after-hours contact; 1.3 Consultant contacts table (Company | Role | Tel); 1.4 DLP dates)
2 General Description & Main Isolation Points (2.1 emergency shutdown boilerplate; 2.2 cold / hot / non-potable descriptions + isolation points + materials schedule; 2.3 sanitary + materials; 2.4 stormwater + materials; 2.5 fire collars schedule; 2.6 gas)
3 Supplier listings (Tradelink, Reece, Drill Cut, All Purpose Pumps, Pro Plumbing, + project-specific)
4 Sanitary fixtures (supplied by builder, installed by TREC → Appendix 1 Fixture Schedule)
5 Trade waste arrestors (Manufacturer | Qty | Type | Location)
6 Cold water (6.1 PRVs | 6.2 CW pressure pump + break tank | 6.3 backflow devices)
7 Hot water (HW vs tempered fixtures; 7.1 plant table; 7.2 TMV/tempering valve table + set temps)
8 Non-potable (pumps, tanks, diversion valve, filtration tables)
9 Stormwater (conventional; basement/pump stations table)
10 Routine maintenance & troubleshooting (generic boilerplate: pumps, PRV, NRV/RPZ, HW heat pump, TMV, tempering valve)
11 Certificates (PIC compliance certificate images; warranties: in-ground & above-ground 6 yrs, DLP 12 months; owner responsible after DLP)
Appendices: one appendix per equipment item = manufacturer IOM/datasheet PDF pages pasted as images; commissioning reports; maintenance schedule; log book; meter numbers; PRV & TMV commissioning results; supplier docs list; as-builts.

## How resources map to appendices (26B)
| Appendix content | 26B source file(s) |
|---|---|
| Heat pump commissioning HP1/HP2 | `Comissioning CERTS/27292 809443 ... CHE-022 ... HP1/HP2.pdf` (Revere/agent reports) |
| Pump station / rainwater / diversion / battery commissioning | `Comissioning CERTS/3553x-... APP reports`, `35711 Aftercare` |
| Pump/diversion/interceptor IOMs | `APP docs/*.pdf` (APP IOMs) |
| SPEL / Atlan filter, Rehau pipe | `Supplier Docs/` |
| PRV commissioning results | `PRV Water Commissioning.xlsx/pdf` (TREC-made table) |
| TMV results / cert | `TMV Results.xlsx/pdf`, `TMV cert.pdf` |
| HW meter numbers | `HW Meter no.xlsx`, `Comissioning CERTS/26a HW meter no.pdf` |
| Maintenance schedule | `26AB - Trec Maintenance Schedule.xlsx/pdf` (TREC format: Equipment | Monthly..As Required | Result/Pass-Fail/Comments) |
| Compliance certificate | `FInal OMS/18559995 v1 - ComplianceCertificate.pdf` |
| As-builts | `AS BUILTS/ASBUILTS/*_AB.pdf` + civil as-builts |
| Stormwater asset commissioning | `_Stormwater Asset Commissioning Report_...pdf` |

Flem adds: BMS meters (RMC meter datasheets), RPZD/backflow test report (`Backflow Test.pdf`), APP IFA pump drawings (`PUMPS/`), APP pre-commissioning checklists, CxA commissioning plan, SS (stainless) press tool training certs, draft COC, fire cert.

## 26B Maintenance Schedule appendix (approved wording — reuse style)
Intro: "The procedures detailed below are a guide only. Manufacturers servicing and maintenance procedure will supersede the list below. All plumbing checks and works are to be conducted by A LICENSED PLUMBER ONLY unless it is just a visual inspection. Any general maintenance, wear and tear, inspection of pits, cleaning of pits and outlets is not covered under the defects warranty..."
DLP list: backflow 12-monthly by licensed tester; TMV 12-monthly by licensed TMV tester; tempering valves checked yearly, replaced ≤5 yrs; PRV checked 12-monthly (≤500 kPa to apartments); rainwater pumps checked 3-monthly, serviced 12-monthly; SPEL filter checked 6-monthly, cleaned 12-monthly; roof outlets checked/cleaned 3-monthly.
Tables per service (ITEM | MAINTENANCE | PERIOD): Cold water, Hot water, Sanitary drainage & fixtures, Stormwater.

## Flem specifics that show Robert's editing style
- Sections rewritten as project-specific prose (equipment counts, room names, levels served, model/serial refs from APP sales orders e.g. "All Purpose Pumps – WPS-004179-0426-1").
- Tables kept 3 columns (Item | Make/Model | Location).
- Unknown dates left as DD/MM/YYYY; certificates "TO BE ADDED AT COMPLETION OF WORKS".
- Fire Brigade 03 9662 2311; Energy Safe Victoria 03 9203 9700; WRAP Engineering Tel 9428 7987 (approved/used values).
- Supplier Documents appendix = plain list of product names matching the TREC-HY submittal PDFs.
