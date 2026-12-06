"""Read-only: render PDF pages to PNG (pypdfium2). usage: render_pdf.py out_dir max_px file.pdf [file2.pdf ...]"""
import sys, os, pypdfium2 as pdfium
out, maxpx = sys.argv[1], int(sys.argv[2])
for f in sys.argv[3:]:
    pdf = pdfium.PdfDocument(f)
    base = os.path.splitext(os.path.basename(f))[0].replace('[', '').replace(']', '')
    for i in range(len(pdf)):
        pg = pdf[i]; w, h = pg.get_size()
        img = pg.render(scale=maxpx / max(w, h)).to_pil()
        img.save(os.path.join(out, f'{base}_p{i+1}.png'))
