"""Generate '111LS Maintenance Schedule.md' (content for the 'Maintenance Schedule' tab of
'111 Lorimer St - Trade Maintenance Schedule Template.xlsx'). Columns match the template exactly."""
import sys

FREQ = ['Daily', 'Weekly', 'Monthly', 'Quarterly', 'Bi Annual (6 Monthly)', 'Annual', '2 Yearly', '3 Yearly',
        '5 Yearly', '10 Yearly', '15 Yearly', '25 Yearly', '30 Yearly', 'As Required']
F = {'D': 0, 'W': 1, 'M': 2, 'Q': 3, '6M': 4, 'A': 5, '2Y': 6, '3Y': 7, '5Y': 8, '10Y': 9, '15Y': 10, '25Y': 11, '30Y': 12, 'AR': 13}
COLS = ['Equipment / Description'] + FREQ + ['Row Type (H = Heading)', 'Location / Level', 'Qty',
        'Standard / Manufacturer Ref', 'Performed By (Competency)', 'O&M Manual Section', 'Comments']

LP = 'Licensed plumber'
BM = 'Building manager'
T26 = 'TREC standard (26B approved O&M)'
APP = 'Manufacturer – All Purpose Pumps'

rows = []
def H(t): rows.append((t, [], 'H', '', '', '', '', '', ''))
def T(t, f, loc, qty, ref, who, sec, com=''): rows.append((t, f.split(), '', loc, qty, ref, who, sec, com))

H('Hydraulics - Backflow Prevention Devices')
T('Test DN150 RPZD (domestic containment) and send results to South East Water', 'A', 'Ground – Water Meter & Services Cupboard RG.48', '1',
  'AS 2845.3; Watts Series RPZ Flomatic; SEW backflow conditions', LP + ' – Backflow Prevention class', '6.3', 'Results to backflow@sew.com.au')
T('Test DN150 testable single check valve (fire service)', 'A', 'Ground – RG.48', '1',
  'AS 2845.3; Watts SCVT; South East Water', LP + ' – Backflow Prevention class', '6.3', 'Coordinate with fire contractor')
T('Test DN50 RPZD (recycled water containment) and send results to South East Water', 'A', 'Rogers St – recycled water meter cage', '1',
  'AS 2845.3; Watts 009-AUS; South East Water', LP + ' – Backflow Prevention class', '6.3, 8.5', '')
T('Test 20mm RPZDs (irrigation / towns-main infill)', 'A', 'L5 Mezzanine – R05M.10', 'Per as-builts (PS-L05M)',
  'AS 2845.3; Watts 009-AUS', LP + ' – Backflow Prevention class', '6.3, 10.7', 'Includes mains back-up to rainwater system')

H('Hydraulics - Cold Water Break Tank & Booster Pump Set')
T('Check booster pump set operation, pressures, alarms and leaks', 'Q', 'L5 Mezzanine – R05M.10', '1 set (3 pumps)',
  APP + '; ' + T26, LP, '6.2, 10.1', '')
T('Service booster pump set (duty changeover, pressure tank precharge, controller, VSDs)', 'A', 'L5 Mezzanine – R05M.10', '1 set',
  APP, LP + ' / APP technician', '6.2, 10.1', '')
T('Check break tank level control, infill valve, overflow and vermin screens', 'A', 'L5 Mezzanine – R05M.10', '1',
  APP, LP, '6.2', '10,800 L effective')
T('Clean break tank', 'AR', 'L5 Mezzanine – R05M.10', '1',
  'WRAP spec cl.15.3.6; ' + APP, LP, '6.2', 'At end of DLP, then when sediment found')

H('Hydraulics - Pressure Reducing Valves')
T('Check PRV station set pressures (CW & non-potable) – L13, L20, L27, L29', 'A', 'L13, L20, L27, L29 risers', '8 stations',
  'AS/NZS 3500.1; Watts; ' + T26, LP, '6.1, 10.2', 'High/low-flow pairs 340/320 kPa (L29 500/480)')
T('Check office / tenancy PRV pressures – Levels 1 to 5', 'A', 'L01–L05', '5 stations',
  'AS/NZS 3500.1; manufacturer (O3)', LP, '6.1, 10.2', 'Office cold shells; 450/400 kPa')
T('Check hot water PRV station pressures', 'A', 'L15 HW riser', '1 station',
  'AS/NZS 3500.4; Watts', LP, '6.1, 10.2', '76mm / 22mm pair')
T('Check apartment HW PRV pressures', 'A', 'Each apartment – corridor ceiling access panel', 'Aaron (Q26)',
  'Hydroboss; ' + T26, LP, '6.1, 10.2', 'Set 450 kPa')
T('Clean PRV / line strainers', 'A', 'All PRV stations', '–',
  T26, LP, '6.1, 10.2', '')
T('Replace PRVs', '5Y', 'All PRV stations', '–',
  T26 + '; manufacturer', LP, '6.1, 10.2', 'Or as manufacturer states')

H('Hydraulics - Hot Water Plant')
T('Ease temperature and pressure relief valve on reheat unit', '6M', 'L15 – hot water room', '1',
  'AS/NZS 3500.4; manufacturer', LP, '10.4', '')
T('Replace temperature and pressure relief valve on reheat unit', '5Y', 'L15 – hot water room', '1',
  'AS/NZS 3500.4; manufacturer', LP, '10.4', 'Or as manufacturer states')
T('Flush reheat unit to remove sediment', 'A', 'L15 – hot water room', '1',
  'Manufacturer – Rheem', LP, '10.4', '')
T('Service electric reheat unit (Rheem 613 315)', 'A', 'L15 – hot water room by Stairs 01', '1',
  'Manufacturer – Rheem', LP, '7.1, 10.4', 'Anode check per Rheem manual; scope Q24')
T('Check HW circulator pump systems operation, pressure and leaks', 'Q', 'Roof; L15', '2 systems',
  APP + '; ' + T26, LP, '7.1, 10.1', '')
T('Service HW circulator pump systems', 'A', 'Roof; L15', '2 systems',
  APP + '; ' + T26, LP + ' / APP technician', '7.1, 10.1', '')
T('Check HW balancing valves – return temperatures and operation', 'A', 'HW return riser – each level', 'Each level',
  T26, LP, '2.2.2', '')
T('Replace HW balancing valves', '5Y', 'HW return riser – each level', 'Each level',
  T26, LP, '2.2.2', '')
T('Test HW temperature and pressure at most / least / mid disadvantaged outlets', 'A', 'Building', '3 outlets',
  'WRAP spec cl.8.8.3, 7.13', LP, '7.1', '12-monthly per spec')

H('Hydraulics - Tempering Valves & TMVs')
T('Test and service TMVs (cold-water failure test, strainers, check valves)', 'A', 'Ground – common area DDA bathrooms', 'Per as-builts',
  'AS 4032.3; AVG TMV (Watts)', LP + ' – TMV class', '7.2, 10.5', 'Record on TMV register')
T('Replace TMV wearing parts (seals, thermostat element)', '3Y', 'As above', 'Per as-builts',
  'AVG TMV (Watts) instructions', LP + ' – TMV class', '10.5', 'Check interval in Watts instructions')
T('Check tempering valve outlet temperature and clean strainers', 'A', 'Each apartment bathroom', '1 per bathroom',
  'AS/NZS 3500.4; Austworld TV15LF; ' + T26, LP, '7.2, 10.6', 'Set 47–50 °C')
T('Replace tempering valves', '5Y', 'Each apartment bathroom', '1 per bathroom',
  T26 + '; Austworld', LP, '10.6', '')

H('Hydraulics - Rainwater Re-use & Non-Potable System')
T('Check rainwater pumps, recycled water back-up and diversion valve operate', 'Q', 'L5 Mezzanine; Ground RG.36', '3 sets',
  APP + '; ' + T26, LP, '8, 10.7', '')
T('Service rainwater filtration & transfer system', 'A', 'L5 Mezzanine', '1',
  APP, LP + ' / APP technician', '8.1, 10.7', '')
T('Service non-potable booster pump set', 'A', 'L5 Mezzanine – R05M.10', '1 set (3 pumps)',
  APP, LP + ' / APP technician', '8.1, 10.1', '')
T('Service irrigation pump & filtration system', 'A', 'Ground – RG.36', '1',
  APP, LP + ' / APP technician', '8.1, 10.7', '')
T('Check auto-backwash filters operate', 'Q', 'L5 Mezzanine; Ground RG.36', '2',
  APP, LP, '8.4, 10.7', '')
T('Replace 20 µm / 5 µm filter cartridges', 'AR', 'L5 Mezzanine; Ground RG.36', '2 sets',
  APP, LP, '8.4, 10.7', 'When filter monitor alarms')
T('Replace UV lamp and clean quartz sleeve', 'A', 'L5 Mezzanine; Ground RG.36', '2',
  APP + ' – lamp life on UV controller', LP, '8.4, 10.7', 'Or at rated lamp hours')
T('Check diversion valves and rain sensor; clear debris', '6M', 'Ground (300 + 225mm); L6 (225mm); roof sensor', '3 valves',
  APP + '; ' + T26, LP, '8.3, 10.7', '')
T('Inspect rainwater, break and buffer tanks for sediment, level sensors and drain-down valves', 'A', 'L5 Mezzanine; Ground under ramp', '4 tanks',
  APP + '; WRAP spec cl.15.3.6', LP, '8.2', '')
T('Clean rainwater / non-potable tanks', 'AR', 'L5 Mezzanine; Ground under ramp', '4 tanks',
  APP, LP, '8.2', 'When sediment found')
T('Check recycled water signage and purple identification intact', 'A', 'All non-potable outlets', '–',
  'South East Water recycled water conditions', BM, '2.2.3, 8.5', '')

H('Hydraulics - Sanitary Drainage & Trade Waste')
T('Check boundary trap and reflux valve for blockage; lids secure', 'A', 'Ground – north boundary', '1',
  T26, LP, '2.3', 'DN225')
T('Check overflow relief gullies – grates clear and free draining', 'A', 'Ground incl. loading dock', '–',
  'AS/NZS 3500.2', LP, '2.3', '')
T('Check traps, floor wastes and water seals', 'A', 'All apartments and common areas', '–',
  T26, LP, '2.3', 'Run unused fixtures')
T('Pump out grease interceptor trap', 'AR', 'Ground – below Commercial Bin Room RG.33', 'Aaron (Q21)',
  'South East Water Trade Waste Agreement', 'Licensed liquid waste contractor', '5.1', 'Frequency per trade waste consent')

H('Hydraulics - Stormwater & Balcony Drainage')
T('Inspect, clean and flush test all balcony outlets', 'Q', 'Balconies L2–L31', 'All balconies',
  'RDS PSR 111LS-HY-PSR-01 s8.2', BM + ' / FM contractor', '2.4.2, 10.8', 'Condition of Performance Solution')
T('Clean balcony outlets more often in high-debris season', 'AR', 'Balconies L2–L31', 'All balconies',
  'RDS PSR s8.2', BM + ' / FM contractor', '10.8', 'Monthly during leaf fall / dust')
T('Check balcony outlets after severe weather', 'AR', 'Balconies L2–L31', 'All balconies',
  'RDS PSR s8.2', BM + ' / FM contractor', '10.8', 'Within 24–48 hours of storm')
T('Flush / rod balcony lines; confirm overflow performance; review regime', 'A', 'Balconies L2–L31', 'All balconies',
  'RDS PSR s8.2', LP + ' (rodding / jetting)', '10.8', 'Record in balcony log (App. 17)')
T('Check and clean roof outlets', 'Q', 'Roof', 'All outlets',
  T26, LP, '2.4.1', '')
T('Check and clean stormwater pits, grates and planter drains', 'A', 'Ground; planters', '–',
  T26, LP, '2.4.1', '')
T('Inspect and clean OSD tank and outlet', 'Q', 'Ground – below loading-bay ramp', '1',
  T26 + '; ' + APP + ' (liner)', LP, '9.2', 'Liner by APP; structure by SG Formwork')

H('Hydraulics - Fire Stopping')
T('Inspect fire collars and service penetrations', 'A', 'All fire-rated floors / walls', '–',
  'Building Regulations 2018 (Vic) Part 15 – ESM schedule', 'Competent fire safety practitioner', '2.5', 'Installed by TREC; signed off by Trueseal')

H('Hydraulics - General, Risers & Apartments')
T('Check pipe anchors, guides and seismic / expansion joints on main risers', 'A', 'All risers', '–',
  T26 + '; Pacific Hoseflex; WRAP spec cl.15.3.5', LP, '2.2.4', '')
T('Check ball / isolation valve operation', '2Y', 'All levels', '–',
  T26, LP, '2.2', '')
T('Check apartment isolation valves, meters and connections for leaks', 'A', 'Corridor ceiling access panels', 'Aaron (Q26)',
  T26, LP, '2.2', '')
T('Check flexible hose connections are watertight', 'A', 'All apartments', '–',
  T26, LP, '2.2', '')
T('Replace flexible hose connections', '3Y', 'All apartments', '–',
  T26, LP, '2.2', '')
T('Check toilet cistern inlet valves / filters, mixer cartridges and fixture filters', 'A', 'All apartments', '–',
  T26, LP, '4', '')

def esc(s): return str(s).replace('|', '/')
out = []
out.append('# 111 Lorimer Street – Trade Maintenance Schedule (content for the xlsx)\n')
out.append('> **Notes for the VA (do not copy into the xlsx)**')
out.append('> - Copy into the **Maintenance Schedule** tab of `111 Lorimer St - Trade Maintenance Schedule Template.xlsx`. The columns below are in the same order as the template (A → V), starting at row 10.')
out.append('> - Delete the three grey EXAMPLE rows (rows 10–13) first (Instructions step 7).')
out.append('> - "x" = mark the frequency column. Row Type "H" = heading row (Instructions step 2).')
out.append('> - Updated 09/12/2026 with Aaron\'s answers. "Aaron (Qx)" = still to come from `Questions for Aaron.md` (Q21 onwards). "O3" etc. = `Questions for Others.md`. Q26 = apartment count (WRAP spec 391 vs SEW offer 406).')
out.append('> - The central heat pump plant on the Roof is supplied, installed and maintained by others (Aaron, Q7), so it is not in this TREC trade schedule.')
out.append('> - "TREC standard (26B approved O&M)" = intervals taken from TREC\'s approved 26A Beetham Pde manual and maintenance schedule.')
out.append('> - O&M Manual Section numbers refer to `111LS OM.md`.')
out.append('> - Return the file in Excel format, not PDF (Instructions "Return").\n')
out.append('## Header block (yellow cells, rows 1–6)\n')
out.append('| Field | Value |\n|---|---|')
out.append('| Project | 111 Lorimer Street, Docklands |')
out.append('| Trade / System | Hydraulic Services (Plumbing) |')
out.append('| Company | TREC Plumbing |')
out.append('| Contact Name / Phone / Email | Robert Colangelo / 0432 226 944 / Robert.colangelo@trecplumbing.com.au |')
out.append('| O&M Manual Revision & Date | 1.0.0 – DD/MM/2026 (date of issue) |')
out.append('| Completed By / Date | [VA name] / DD/MM/2026 |\n')
out.append('## Maintenance Schedule rows (from row 10)\n')
out.append('| ' + ' | '.join(COLS) + ' |')
out.append('|' + '---|' * len(COLS))
for t, f, rt, loc, qty, ref, who, sec, com in rows:
    marks = [''] * len(FREQ)
    for k in f: marks[F[k]] = 'x'
    out.append('| ' + ' | '.join(esc(x) for x in [('**%s**' % t) if rt == 'H' else t] + marks + [rt, loc, qty, ref, who, sec, com]) + ' |')
out.append('')
out.append(f'*{sum(1 for r in rows if r[2] != "H")} tasks under {sum(1 for r in rows if r[2] == "H")} headings.*')
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('ok', len(rows))
