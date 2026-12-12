"""Compare new outputs with an older copy and save only the pages that changed.

python changed_pages.py <old_outputs_dir>
Writes outputs/changed/changed_pages_<NN>.pdf (and a colour / B&W split of them) and prints, for every
changed page, its position in the full PDF and the page number printed on it.
"""
import os, sys
import fitz

HERE = os.path.dirname(os.path.abspath(__file__))
NEW, OLD = os.path.join(HERE, 'outputs'), sys.argv[1]
DST = os.path.join(NEW, 'changed')
os.makedirs(DST, exist_ok=True)


def look(page):
    return page.get_pixmap(dpi=60).samples


def colour(page):
    pix = page.get_pixmap(dpi=40)
    s, n = pix.samples, pix.n
    return sum(1 for i in range(0, len(s), n) if max(s[i:i + 3]) - min(s[i:i + 3]) > 40) > 0.002 * pix.width * pix.height


report = []
for f in sorted(os.listdir(NEW)):
    if not f.startswith('Internship_Report_'):
        continue
    new, old = fitz.open(os.path.join(NEW, f)), fitz.open(os.path.join(OLD, f))
    changed = [i for i in range(len(new)) if i >= len(old) or look(new[i]) != look(old[i])]
    nn = f[-6:-4]
    out = {'all': fitz.open(), 'color': fitz.open(), 'bw': fitz.open()}
    for i in changed:
        for key in ('all', 'color' if colour(new[i]) else 'bw'):
            out[key].insert_pdf(new, from_page=i, to_page=i)
    for key, doc in out.items():
        if len(doc):
            doc.save(os.path.join(DST, ('changed_pages_%s.pdf' if key == 'all' else 'changed_%s_%%s.pdf' % key) % nn))
    rows = ['  PDF page %2d  = printed page %-5s %s' % (i + 1, new[i].get_label() or '-', 'colour' if colour(new[i]) else 'B/W')
            for i in changed]
    report.append('%s (%d of %d pages changed)\n%s' % (f, len(changed), len(new), '\n'.join(rows)))
text = '\n\n'.join(report)
open(os.path.join(DST, 'changed_pages.txt'), 'w', encoding='utf-8').write(text + '\n')
print(text)
