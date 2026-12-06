"""Read-only: dump every sheet of an .xlsx to markdown tables using only the stdlib."""
import sys, zipfile, re, xml.etree.ElementTree as ET
NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}

def col_idx(ref):
    letters = re.match(r'[A-Z]+', ref).group()
    n = 0
    for ch in letters: n = n * 26 + ord(ch) - 64
    return n - 1

def main(src, dst):
    z = zipfile.ZipFile(src)
    ss = []
    if 'xl/sharedStrings.xml' in z.namelist():
        for si in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si', NS):
            ss.append(''.join(t.text or '' for t in si.iter('{%s}t' % NS['m'])))
    wb = ET.fromstring(z.read('xl/workbook.xml'))
    rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
    rmap = {r.get('Id'): r.get('Target') for r in rels}
    out = []
    for sh in wb.find('m:sheets', NS):
        name = sh.get('name'); rid = sh.get('{%s}id' % NS['r'])
        tgt = rmap[rid].lstrip('/'); tgt = tgt if tgt.startswith('xl/') else 'xl/' + tgt
        root = ET.fromstring(z.read(tgt))
        out.append(f'\n## Sheet: {name}\n')
        merges = [m.get('ref') for m in root.iter('{%s}mergeCell' % NS['m'])]
        if merges: out.append('Merged: ' + ', '.join(merges[:60]))
        for row in root.iter('{%s}row' % NS['m']):
            vals = {}
            for c in row.findall('m:c', NS):
                v = c.find('m:v', NS); t = c.get('t')
                if t == 'inlineStr':
                    txt = ''.join(x.text or '' for x in c.iter('{%s}t' % NS['m']))
                elif v is None: continue
                elif t == 's': txt = ss[int(v.text)]
                else: txt = v.text
                f = c.find('m:f', NS)
                if f is not None and f.text: txt += f'  [=f:{f.text}]'
                vals[col_idx(c.get('r'))] = txt.replace('\n', ' / ')
            if vals:
                mx = max(vals)
                out.append(f'R{row.get("r")}: | ' + ' | '.join(vals.get(i, '') for i in range(mx + 1)) + ' |')
        # data validations (dropdown lists)
        for dv in root.iter('{%s}dataValidation' % NS['m']):
            f1 = dv.find('m:formula1', NS)
            out.append(f'[Validation {dv.get("sqref")}: {f1.text if f1 is not None else ""}]')
    open(dst, 'w', encoding='utf-8').write('\n'.join(out))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
