"""One-off: apply Aaron's 09/12/2026 answers to build_maint_schedule.py (exact-string replacements, each must match once)."""
import sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
R = []
def r(a, b): R.append((a, b))

# Backflow
r("'AS 2845.3; South East Water backflow conditions', LP + ' – Backflow Prevention class', '6.3', 'Results to backflow@sew.com.au')",
  "'AS 2845.3; Watts Series RPZ Flomatic; SEW backflow conditions', LP + ' – Backflow Prevention class', '6.3', 'Results to backflow@sew.com.au')")
r("'AS 2845.3; South East Water', LP + ' – Backflow Prevention class', '6.3', 'Coordinate with fire contractor')",
  "'AS 2845.3; Watts SCVT; South East Water', LP + ' – Backflow Prevention class', '6.3', 'Coordinate with fire contractor')")
r("'AS 2845.3; South East Water', LP + ' – Backflow Prevention class', '6.3, 8.5', '')",
  "'AS 2845.3; Watts 009-AUS; South East Water', LP + ' – Backflow Prevention class', '6.3, 8.5', '')")
r("T('Test 20mm RPZDs (irrigation / towns-main infill)', 'A', 'L5 Mezzanine – R05M.10', 'Aaron (Q15)',\n  'AS 2845.3', LP + ' – Backflow Prevention class', '6.3', '')\n"
  "T('Test backflow device on rainwater sets mains back-up (if testable)', 'A', 'L5 Mezzanine / Ground RG.36', 'Aaron (Q15)',\n  'AS 2845.3; ' + APP, LP + ' – Backflow Prevention class', '6.3, 10.7', 'Device type to confirm')\n",
  "T('Test 20mm RPZDs (irrigation / towns-main infill)', 'A', 'L5 Mezzanine – R05M.10', 'Per as-builts (PS-L05M)',\n  'AS 2845.3; Watts 009-AUS', LP + ' – Backflow Prevention class', '6.3, 10.7', 'Includes mains back-up to rainwater system')\n")

# PRVs
r("'AS/NZS 3500.1; manufacturer; ' + T26, LP, '6.1, 10.2', 'Design 340/320 kPa (L29 500/480)')",
  "'AS/NZS 3500.1; Watts; ' + T26, LP, '6.1, 10.2', 'High/low-flow pairs 340/320 kPa (L29 500/480)')")
r("'AS/NZS 3500.1; manufacturer', LP, '6.1, 10.2', 'Design 450/400 kPa')",
  "'AS/NZS 3500.1; manufacturer (O3)', LP, '6.1, 10.2', 'Office cold shells; 450/400 kPa')")
r("T('Check hot water PRV station pressures', 'A', 'L15 HW riser', '1 station',\n  'AS/NZS 3500.4; manufacturer', LP, '6.1, 10.2', '')",
  "T('Check hot water PRV station pressures', 'A', 'L15 HW riser', '1 station',\n  'AS/NZS 3500.4; Watts', LP, '6.1, 10.2', '76mm / 22mm pair')")
r("'Manufacturer; ' + T26, LP, '6.1, 10.2', 'Set 450 kPa')", "'Hydroboss; ' + T26, LP, '6.1, 10.2', 'Set 450 kPa')")
r("'391 (confirm)',\n  'Hydroboss", "'Aaron (Q27)',\n  'Hydroboss")

# Hot water plant (central plant by others -> removed from TREC schedule)
r("T('Check central heat pump plant for leaks, alarms and debris around units', 'M', 'Roof', '6 heat pumps',\n  'Manufacturer (Aaron Q7)', BM, '7.1, 10.4', '')\n"
  "T('Service central heat pump plant and storage tanks', 'A', 'Roof', '1 plant',\n  'Manufacturer (Aaron Q7)', 'HW plant operator / service agent', '7.1, 10.4', 'Operator to confirm (Q7)')\n", "")
r("T('Ease temperature and pressure relief valves on storage tanks', '6M', 'Roof; L15', 'Aaron (Q7)',",
  "T('Ease temperature and pressure relief valve on reheat unit', '6M', 'L15 – hot water room', '1',")
r("T('Replace temperature and pressure relief valves', '5Y', 'Roof; L15', 'Aaron (Q7)',",
  "T('Replace temperature and pressure relief valve on reheat unit', '5Y', 'L15 – hot water room', '1',")
r("T('Flush storage tanks to remove sediment', 'A', 'Roof; L15', '–',\n  'Manufacturer', LP, '10.4', '')",
  "T('Flush reheat unit to remove sediment', 'A', 'L15 – hot water room', '1',\n  'Manufacturer – Rheem', LP, '10.4', '')")
r("'Manufacturer – Rheem', LP, '7.1, 10.4', 'Anode check per Rheem manual')",
  "'Manufacturer – Rheem', LP, '7.1, 10.4', 'Anode check per Rheem manual; scope Q25')")

# TMVs / tempering
r("T('Test and service TMVs (cold-water failure test, strainers, check valves)', 'A', 'Ground DDA / amenities; others (Q16)', 'Aaron (Q16)',\n  'AS 4032.3; manufacturer',",
  "T('Test and service TMVs (cold-water failure test, strainers, check valves)', 'A', 'Ground – common area DDA bathrooms', 'Per as-builts',\n  'AS 4032.3; AVG TMV (Watts)',")
r("T('Replace TMV wearing parts (seals, thermostat element)', '3Y', 'As above', 'Aaron (Q16)',\n  'Manufacturer', LP + ' – TMV class', '10.5', 'Interval per manufacturer')",
  "T('Replace TMV wearing parts (seals, thermostat element)', '3Y', 'As above', 'Per as-builts',\n  'AVG TMV (Watts) instructions', LP + ' – TMV class', '10.5', 'Check interval in Watts instructions')")
r("T('Check tempering valve outlet temperature and clean strainers', 'A', 'Each apartment bathroom', 'Aaron (Q16)',\n  'AS/NZS 3500.4; manufacturer; ' + T26, LP, '7.2, 10.6', '')",
  "T('Check tempering valve outlet temperature and clean strainers', 'A', 'Each apartment bathroom', '1 per bathroom',\n  'AS/NZS 3500.4; Austworld TV15LF; ' + T26, LP, '7.2, 10.6', 'Set 47–50 °C (Q24)')")
r("T('Replace tempering valves', '5Y', 'Each apartment bathroom', 'Aaron (Q16)',\n  T26 + '; manufacturer',",
  "T('Replace tempering valves', '5Y', 'Each apartment bathroom', '1 per bathroom',\n  T26 + '; Austworld',")

# Rainwater
r("T('Check diversion valve and rain sensor; clear debris', '6M', 'Diverter(s) (Q17); roof rain sensor', 'Aaron (Q17)',",
  "T('Check diversion valves and rain sensor; clear debris', '6M', 'Ground (300 + 225mm); L6 (225mm); roof sensor', '3 valves',")

# Grease, OSD, fire collars, risers
r("'1 (Q13)',", "'Aaron (Q21)',")
r("T26, LP, '9.2', 'If TREC scope (Q18)')", "T26 + '; ' + APP + ' (liner)', LP, '9.2', 'Liner by APP; structure by SG Formwork')")
r("'Competent fire safety practitioner', '2.5', 'Include in Annual ESM Report')",
  "'Competent fire safety practitioner', '2.5', 'Installed by TREC; signed off by Trueseal')")
r("T26 + '; WRAP spec cl.15.3.5', LP, '2.2.4', '')", "T26 + '; Pacific Hoseflex; WRAP spec cl.15.3.5', LP, '2.2.4', '')")
r("'Corridor ceiling access panels', '391 (confirm)',", "'Corridor ceiling access panels', 'Aaron (Q27)',")

# Header / notes
r("out.append('> - \"Aaron (Qx)\" = quantity/detail still to come from `Questions for Aaron.md`. \"391 (confirm)\" = apartment count from the WRAP spec (SEW offer says 406).')",
  "out.append('> - Updated 09/12/2026 with Aaron\\'s answers. \"Aaron (Qx)\" = still to come from `Questions for Aaron.md` (Q21 onwards). \"O3\" etc. = `Questions for Others.md`. Q27 = apartment count (WRAP spec 391 vs SEW offer 406).')\n"
  "out.append('> - The central heat pump plant on the Roof is supplied, installed and maintained by others (Aaron, Q7), so it is not in this TREC trade schedule.')")
r("out.append('| Contact Name / Phone / Email | Aaron (Q5) – name / mobile / email |')",
  "out.append('| Contact Name / Phone / Email | Robert Colangelo / 0432 226 944 / Robert.colangelo@trecplumbing.com.au |')")

bad = []
for a, b in R:
    n = t.count(a)
    if n != 1: bad.append((n, a[:100])); continue
    t = t.replace(a, b)
if bad:
    for n, a in bad: print('MATCH', n, '::', a)
    raise SystemExit('aborted, nothing written')
open(p, 'w', encoding='utf-8').write(t)
print('applied', len(R))
