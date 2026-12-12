"""Build the report for each intern, then split each PDF into colour pages and black/white pages.

Run from anywhere:  python build_all.py
Outputs go to outputs/:  Internship_Report_<Name>_<Roll>.pdf, color_<NN>.pdf, bw_<NN>.pdf
A student's own certificate is used if Header/certificate_<Roll>.png exists; otherwise the
certificate page shows an "attach here" box.
"""
import os, shutil, subprocess, tempfile
import fitz  # PyMuPDF

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'outputs')
STUDENTS = [  # (name, roll, certificate image or None)
    ('Ponnada Charan Sai', '238W1A5447', 'Header/aynstyn_certificate.png'),
    ('Neeraja Cheboyina', '238W1A5445', None),
    ('Pedapudi Sanath', '238W1A5446', None),
]
SKIP = {'outputs', '__pycache__'}
SKIP_EXT = ('.aux', '.log', '.toc', '.lof', '.lot', '.out', '.fls', '.fdb_latexmk', '.pdf')


def personalise(src, name, roll, cert):
    for f in ('Header/acknowledgement.tex', 'Header/certificate.tex', 'Header/declaration.tex',
              'Header/titlepage.tex', 'main.tex'):
        p = os.path.join(src, f)
        s = open(p, encoding='utf-8').read()
        s = (s.replace('Ponnada Charan Sai', name).replace('PONNADA CHARAN SAI', name.upper())
              .replace('238W1A5447', roll))
        open(p, 'w', encoding='utf-8').write(s)
    own = 'Header/certificate_%s.png' % roll
    cert = own if os.path.exists(os.path.join(src, own)) else cert
    body = ('\\fbox{\\includegraphics[width=0.97\\textwidth]{%s}}' % cert if cert else
            '\\fbox{\\parbox[c][0.45\\textheight][c]{0.9\\textwidth}{\\centering\\large Internship certificate to be attached here.}}')
    open(os.path.join(src, 'Header/intern_cert.tex'), 'w', encoding='utf-8').write(
        '\\begin{center}\n    \\large\\textbf{Internship Certificate}\n\\end{center}\n\\vspace{6mm}\n'
        '\\begin{center}\n%s\n\\end{center}\n' % body)
    return bool(cert)


def is_colour(page):
    """True if the page has visible colour (logos, figures, screenshots), not just black/grey."""
    pix = page.get_pixmap(dpi=40)
    s, n = pix.samples, pix.n
    coloured = sum(1 for i in range(0, len(s), n) if max(s[i:i + 3]) - min(s[i:i + 3]) > 40)
    return coloured > 0.002 * pix.width * pix.height


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, roll, cert in STUDENTS:
        tmp = tempfile.mkdtemp(prefix='report_%s_' % roll)
        for root, dirs, files in os.walk(HERE):
            dirs[:] = [d for d in dirs if d not in SKIP]
            for f in files:
                if f.endswith(SKIP_EXT) or f == 'build_all.py':
                    continue
                rel = os.path.relpath(os.path.join(root, f), HERE)
                os.makedirs(os.path.join(tmp, os.path.dirname(rel)), exist_ok=True)
                shutil.copy2(os.path.join(root, f), os.path.join(tmp, rel))
        has_cert = personalise(tmp, name, roll, cert)
        for _ in range(3):
            subprocess.run(['pdflatex', '-interaction=nonstopmode', 'main.tex'], cwd=tmp,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        log = open(os.path.join(tmp, 'main.log'), encoding='latin-1').read()
        assert '\n! ' not in log and 'Output written' in log, 'LaTeX failed for %s' % roll
        assert 'undefined references' not in log, 'undefined references for %s' % roll
        full = os.path.join(OUT, 'Internship_Report_%s_%s.pdf' % (name.replace(' ', '_'), roll))
        shutil.copy(os.path.join(tmp, 'main.pdf'), full)

        doc = fitz.open(full)
        colour = [i for i in range(len(doc)) if is_colour(doc[i])]
        bw = [i for i in range(len(doc)) if i not in colour]
        nn = roll[-2:]
        for pages, fname in ((colour, 'color_%s.pdf' % nn), (bw, 'bw_%s.pdf' % nn)):
            part = fitz.open()
            for i in pages:
                part.insert_pdf(doc, from_page=i, to_page=i)
            part.save(os.path.join(OUT, fname))
        print('%s %s: %d pages (%d colour, %d B/W)%s  colour pages: %s' % (
            name, roll, len(doc), len(colour), len(bw), '' if has_cert else '  [certificate missing]',
            ', '.join(str(i + 1) for i in colour)))
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    main()
