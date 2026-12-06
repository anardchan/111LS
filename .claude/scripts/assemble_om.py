"""Assemble '111LS OM.md' from the authored template, copying unchanged boilerplate sections
verbatim from the text dump of the read-only '111LS OM.docx'.
Markers in the template:  {{COPY:<start heading text>|<stop heading text>}}
usage: python assemble_om.py <template.md> <docx_dump.md> <out.md>
"""
import re, sys

tpl, dump, out = sys.argv[1:4]
src = open(dump, encoding='utf-8').read().splitlines()

def find(h, start=0):
    for i in range(start, len(src)):
        if re.match(r'^#+ ' + re.escape(h) + r'\s*$', src[i].strip()):
            return i
    raise SystemExit(f'heading not found: {h}')

def clean(lines, demote):
    res = []
    for ln in lines:
        s = ln.rstrip()
        m = re.match(r'^(#+) (.*)$', s)
        if m:
            res.append('#' * (len(m.group(1)) + demote) + ' ' + m.group(2)); continue
        if s.endswith('{style:List Paragraph}'):
            s = '- ' + s.replace('{style:List Paragraph}', '').strip()
        s = re.sub(r'\s*\{style:[^}]*\}$', '', s)
        if s in ('[IMAGE]', '[EMBEDDED OBJECT]'):
            continue
        # bold the in-text sub-labels used by the TREC template
        if s in ('Maintenance', 'Troubleshooting', 'Repairs', 'Reassembly', 'Maintenance Schedule:',
                 'Maintenance Schedule', 'Annual Maintenance Procedure'):
            s = f'**{s}**'
        res.append(s)
    # insert blank lines so plain paragraphs don't merge; keep list items and table rows contiguous
    out, prev = [], None
    for s in res:
        kind = 'list' if s.startswith('- ') else 'table' if s.startswith('|') else 'blank' if not s else 'para'
        if prev is not None and kind != 'blank' and prev != 'blank' and not (kind == prev and kind in ('list', 'table')):
            out.append('')
        out.append(s); prev = kind
    return out

def copy(m):
    a, b = m.group(1).split('|')
    i = find(a); j = find(b, i + 1)
    level = len(src[i].split(' ')[0])
    return '\n'.join(clean(src[i + 1:j], 1)).strip()  # template supplies the numbered heading

text = open(tpl, encoding='utf-8').read()
text = re.sub(r'\{\{COPY:([^}]*)\}\}', copy, text)
open(out, 'w', encoding='utf-8').write(text)
print('written', out)
