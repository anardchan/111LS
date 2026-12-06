"""Read-only: dump a .docx (paragraphs + tables, in body order) to markdown-ish text."""
import sys, docx
from docx.table import Table
from docx.text.paragraph import Paragraph

def iter_block(doc):
    body = doc.element.body
    for child in body.iterchildren():
        tag = child.tag.split('}')[-1]
        if tag == 'p':
            yield Paragraph(child, doc)
        elif tag == 'tbl':
            yield Table(child, doc)

def cell_text(c):
    return ' / '.join(p.text.strip() for p in c.paragraphs if p.text.strip()).replace('|', '\|')

def main(src, dst):
    d = docx.Document(src)
    out = []
    for b in iter_block(d):
        if isinstance(b, Paragraph):
            t = b.text.strip()
            st = b.style.name if b.style is not None else ''
            if not t:
                # note embedded objects / images
                xml = b._p.xml
                if 'w:object' in xml or 'o:OLEObject' in xml:
                    out.append('[EMBEDDED OBJECT]')
                elif 'graphicData' in xml:
                    out.append('[IMAGE]')
                continue
            if st.startswith('Heading'):
                lvl = st.replace('Heading', '').strip() or '1'
                lvl = int(lvl) if lvl.isdigit() else 1
                out.append('\n' + '#' * lvl + ' ' + t)
            else:
                out.append(f'{t}' + (f'   {{style:{st}}}' if st not in ('Normal', 'Body Text') else ''))
        else:
            out.append('')
            for i, r in enumerate(b.rows):
                cells = []
                prev = None
                for c in r.cells:
                    if prev is not None and c._tc is prev:
                        continue
                    prev = c._tc
                    cells.append(cell_text(c))
                out.append('| ' + ' | '.join(cells) + ' |')
                if i == 0:
                    out.append('|' + '---|' * len(cells))
            out.append('')
    # headers/footers
    for s in d.sections:
        for p in s.header.paragraphs:
            if p.text.strip(): out.append('[HEADER] ' + p.text.strip())
        for p in s.footer.paragraphs:
            if p.text.strip(): out.append('[FOOTER] ' + p.text.strip())
    open(dst, 'w', encoding='utf-8').write('\n'.join(out))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
