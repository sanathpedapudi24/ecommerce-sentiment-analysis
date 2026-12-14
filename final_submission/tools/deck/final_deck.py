"""Final review deck: short plain wording, new diagrams, screenshots with simple captions."""
import copy
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.oxml.ns import qn

R = r'C:\Users\cherr\Downloads\ecommerce-sentiment-analysis\EduSkills_Internship_Report'
D, DEMO = R + r'\diagrams', R + r'\demo'
p = Presentation('src.pptx')
S = p.slides
INK = RGBColor(0x26, 0x26, 0x26)


def shape(slide, prefix):
    return next(sh for sh in slide.shapes if sh.name.startswith(prefix))


def fill(sh, spec):
    """Rebuild a text frame. spec: list of (template paragraph index | 'blank', [(text, bold), ...])."""
    paras = sh.text_frame.paragraphs
    tpl = [copy.deepcopy(pp._p) for pp in paras]
    blank = next((copy.deepcopy(pp._p) for pp in paras if not pp.text.strip()), None)
    body = paras[0]._p.getparent()
    for pp in paras:
        body.remove(pp._p)
    for t, runs in spec:
        src = blank if t == 'blank' else tpl[t]
        new = copy.deepcopy(src)
        rs = new.findall(qn('a:r'))
        for el in list(new):
            if el.tag in (qn('a:r'), qn('a:br'), qn('a:fld')):
                new.remove(el)
        end = new.find(qn('a:endParaRPr'))
        for text, bold in runs:
            base = next((r for r in rs if (r.find(qn('a:rPr')) is not None and
                                           r.find(qn('a:rPr')).get('b') == ('1' if bold else '0'))), rs[0] if rs else None)
            r = copy.deepcopy(base) if base is not None else None
            if r is None:
                from pptx.oxml import parse_xml
                r = parse_xml('<a:r xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:rPr lang="en-US"/><a:t/></a:r>')
            rpr = r.find(qn('a:rPr'))
            rpr.set('b', '1' if bold else '0')
            r.find(qn('a:t')).text = text
            if end is not None:
                end.addprevious(r)
            else:
                new.append(r)
        body.append(new)


def put(slide, path, x, y, w, h):
    """Place an image centred inside the box (x, y, w, h), keeping its shape."""
    iw, ih = Image.open(path).size
    s = min(w / iw, h / ih)
    pw, ph = iw * s, ih * s
    slide.shapes.add_picture(path, Inches(x + (w - pw) / 2), Inches(y + (h - ph) / 2), Inches(pw), Inches(ph))


def note(slide, x, y, w, h, lines, size=16):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, line in enumerate(lines):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        r = para.add_run()
        r.text = line
        r.font.size = Pt(size)
        r.font.color.rgb = INK
        para.space_after = Pt(10)


def drop_pictures(slide):
    for sh in list(slide.shapes):
        if sh.shape_type == 13 or sh.name.startswith('Rectangle: Rounded'):
            sh._element.getparent().remove(sh._element)


B, N = True, False

# 1 title: review date
for sh in S[0].shapes:
    if sh.has_text_frame:
        for pp in sh.text_frame.paragraphs:
            if pp.runs and pp.runs[0].text.startswith('November 27'):
                pp.runs[0].text = 'December 14'

# 2 abstract
ABSTRACT = (
    ', we built a system that reads customer reviews and labels each one as positive, neutral or negative. '
    'Online stores receive more reviews than anyone can read, and unhappy customers are easy to miss because only '
    'about one review in ten is negative. We used the public Women\'s E-Commerce Clothing Reviews dataset of 23,486 '
    'reviews; after removing empty and duplicate entries, 22,640 remained. Each review was cleaned, words like not and '
    'never were kept because they change the meaning, and the text was turned into word counts. We compared four '
    'models, Naive Bayes, Logistic Regression, Random Forest and Gradient Boosting, using 5-fold cross-validation and '
    'a balanced score called macro-F1. Naive Bayes gave the best result: 82.89% accuracy on reviews it had never seen, '
    'a macro-F1 of 0.6602, and 60.39% of unhappy reviews caught. It is also small and trains in seconds. The trained '
    'model runs behind a Flask web API that answers in about 24 ms. Every prediction is saved in a SQLite database, and '
    'seven SQL views feed a four-page web dashboard and a Power BI report that show the same numbers. The project shows '
    'that a simple, well-tested model can give a business a quick and reliable view of what its customers think.')
words = len(('During our three-month virtual internship at Aynstyn Technologies Private Limited' + ABSTRACT).split())
print('abstract words:', words)
assert words <= 250
ab = shape(S[1], 'Content')
fill(ab, [(0, [('During our three-month virtual internship at ', N), ('Aynstyn Technologies Private Limited', B),
               (ABSTRACT, N)])])
for r in ab.text_frame.paragraphs[0].runs:
    r.font.size = Pt(17)
ab.text_frame.paragraphs[0].alignment = 4   # justify
ab.text_frame.paragraphs[0].line_spacing = 1.1

# 3 outline: one simpler line
for pp in shape(S[2], 'Google Shape;108').text_frame.paragraphs:
    if pp.text.startswith('Business Intelligence'):
        pp.runs[0].text = 'Dashboard Reporting (Web and Power BI)'
        for r in pp.runs[1:]:
            r.text = ''

# 4 introduction
fill(shape(S[3], 'Content'), [
    (0, [('Overview of Program:', B)]),
    (3, [('Internship:  ', B), ('three months, virtual, at Aynstyn Technologies.', N)]),
    (3, [('Domain:  ', B), ('Data Science and Machine Learning.', N)]),
    (3, [('Work:  ', B), ('one full project, from raw reviews to a working app.', N)]),
    ('blank', []),
    (6, [('Objectives:', B)]),
    (7, [('To sort reviews into positive, neutral and negative.', N)]),
    (7, [('To save every result in a database and serve it through an API.', N)]),
    (7, [('To show the results on a dashboard.', N)]),
])

# 5-9: one task per slide, all in the same style (heading, sub-heading, bullets taken from slide 7)
T = [copy.deepcopy(pp._p) for pp in shape(S[6], 'Content').text_frame.paragraphs]   # 0 heading, 1 sub, 2 bullet
H, SUB, BUL = 0, 1, 2
TASKS = [
    (4, [(H, [('Task 1: Text Classification', B)]),
         (SUB, [('What it does:', B)]),
         (BUL, [('Reads a review and decides if the customer is happy, unsure or unhappy.', N)]),
         (SUB, [('How the text is prepared:', B)]),
         (BUL, [('Clean: ', B), ('lowercase, remove links, numbers and symbols.', N)]),
         (BUL, [('Keep negations: ', B), ('words like not and never stay, because they flip the meaning.', N)]),
         (BUL, [('Count words: ', B), ('turn each review into word counts the model can read.', N)])], None),
    (5, [(H, [('Task 2: Model Training', B)]),
         (SUB, [('What we did:', B)]),
         (BUL, [('Tried four models: Naive Bayes, Logistic Regression, Random Forest and Gradient Boosting.', N)]),
         (BUL, [('Tuned each one with 5-fold cross-validation on the training set.', N)]),
         (BUL, [('Picked the winner by a balanced score (macro-F1), because only 1 review in 10 is negative.', N)]),
         (BUL, [('Naive Bayes won: best score, smallest file, trains in seconds.', N)]),
         (BUL, [('A fixed random seed gives the same result on every run.', N)])], None),
    (6, [(H, [('Task 3: Database (SQLite)', B)]),
         (SUB, [('What we did:', B)]),
         (BUL, [('Four tables: reviews, predictions, model versions and top words.', N)]),
         (BUL, [('Every prediction is saved with its label, confidence and time.', N)]),
         (BUL, [('Duplicate reviews are blocked automatically.', N)]),
         (BUL, [('Seven ready-made SQL views supply the numbers for both dashboards.', N)])], None),
    (7, [(H, [('Task 4: Flask API', B)]),
         (SUB, [('What we did:', B)]),
         (BUL, [('/predict: ', B), ('send one review, get the label and confidence back.', N)]),
         (BUL, [('/predict/batch: ', B), ('score up to 100 reviews in one request.', N)]),
         (BUL, [('/health and /stats: ', B), ('check the service and see the totals.', N)]),
         (BUL, [('Bad input gets a clear error (400, 413 or 422) instead of a crash.', N)]),
         (BUL, [('Each answer comes back in about 24 ms.', N)])], None),
    (8, [(H, [('Task 5: Dashboard', B)]),
         (SUB, [('What we did:', B)]),
         (BUL, [('Four pages: overview, categories, top words and model health.', N)]),
         (BUL, [('Uses the same SQL views as Power BI, so the numbers always match.', N)])],
     DEMO + r'\dashboard_overview.png'),
]
for idx, spec, img in TASKS:
    body = shape(S[idx], 'Content')
    paras = body.text_frame.paragraphs
    host = paras[0]._p.getparent()
    for pp in paras:
        host.remove(pp._p)
    for t, runs in spec:                       # put copies of the shared templates in, then fill them
        host.append(copy.deepcopy(T[t]))
    fill(body, [(i, runs) for i, (_, runs) in enumerate(spec)])
    drop_pictures(S[idx])
    body.left, body.top, body.width = Inches(0.4), Inches(1.3), Inches(9.2)
    if img:   # only screenshots stay on these slides
        body.height = Inches(1.9)
        put(S[idx], img, 0.5, 3.35, 9.0, 3.5)
    else:
        body.height = Inches(5.3)

# title: end-semester review
for sh in S[0].shapes:
    if sh.has_text_frame:
        for pp in sh.text_frame.paragraphs:
            for r in pp.runs:
                if 'Review-II' in r.text:
                    r.text = r.text.replace('Review-II', 'End Sem Review')

# outline: task names match the slides
for pp in shape(S[2], 'Google Shape;108').text_frame.paragraphs:
    for start, new in [('Text Classification', 'Text Classification & Model Training'),
                       (' Database Integration', ' Database & Flask API')]:
        if pp.text.startswith(start):
            pp.runs[0].text = new
            for r in pp.runs[1:]:
                r.text = ''

# 10 workflow
fill(shape(S[9], 'Rectangle 6'), [
    (0, [('How it all fits together:', B)]),
    (1, [('Step 1:', B), (' Load and clean 23,486 reviews.', N)]),
    (1, [('Step 2:', B), (' Prepare the text and turn it into word counts.', N)]),
    (1, [('Step 3:', B), (' Train four models and keep the best one.', N)]),
    (1, [('Step 4:', B), (' Save reviews and predictions in SQLite.', N)]),
    (1, [('Step 5:', B), (' Serve predictions through a Flask API.', N)]),
    (1, [('Step 6:', B), (' Show the results on a dashboard.', N)]),
])

# 11 architecture
drop_pictures(S[10])
put(S[10], D + r'\system_architecture.png', 0.3, 1.05, 9.4, 5.0)
note(S[10], 0.5, 6.15, 9.0, 0.6, ['Reviews are cleaned and the model is trained once; the API then answers '
                                    'requests and the dashboard shows the results.'], size=14)

# 12-13: screenshots with plain captions
drop_pictures(S[11])
put(S[11], DEMO + r'\demo_batch.png', 0.4, 1.0, 5.6, 5.8)
note(S[11], 6.2, 2.0, 3.5, 4.0, ['We paste three real reviews and press Analyze.',
                                  'The app labels each one: positive, neutral and negative, and shows how sure it is.'])
drop_pictures(S[12])
put(S[12], DEMO + r'\demo_tricky_neutral.png', 0.4, 1.0, 5.6, 5.8)
note(S[12], 6.2, 2.0, 3.5, 4.0, ['This review praises the dress at the start and end, but complains in the middle.',
                                  'The app says positive. Mixed reviews are its weak spot.'])

# 14 numbers in plain words
for pp in shape(S[13], 'TextBox').text_frame.paragraphs:
    for old, new in [('Test accuracy', 'Correct on new reviews'), ('Macro-F1 (gate: 0.65)', 'Balanced score (target 0.65)'),
                     ('Recall on negative reviews', 'Unhappy reviews caught'), ('API response time', 'Time to answer one request')]:
        if pp.runs and pp.runs[0].text == old:
            pp.runs[0].text = new
# results only: no confusion-matrix image, numbers centred
for sh in list(S[13].shapes):
    if sh.shape_type == 13:
        sh._element.getparent().remove(sh._element)
stats = shape(S[13], 'TextBox')
stats.left, stats.top, stats.width = Inches(3.3), Inches(1.6), Inches(4.0)

# 15 accomplishments
box = shape(S[14], 'Rectangle 2')
items = [i for i, pp in enumerate(box.text_frame.paragraphs) if len(pp.runs) == 2]
t = items[0]
fill(box, [(0, [('What we achieved:', B)]), ('blank', []),
           (t, [('\u2713 ', N), ('A review classifier, tested on 3,396 reviews it had never seen.', N)]), ('blank', []),
           (t, [('\u2713 ', N), ('A database and an API that work together.', N)]), ('blank', []),
           (t, [('\u2713 ', N), ('A dashboard that shows the results in the browser and in Power BI.', N)])])

# 16 conclusion
fill(shape(S[15], 'Rectangle'), [
    (0, [('We built a working system that reads customer reviews, labels them positive, neutral or negative, saves '
          'every result and shows it on a dashboard. A simple Naive Bayes model was enough: it is right 83% of the time, '
          'catches 60% of unhappy reviews, answers in about 24 ms and is easy to explain. Its weak spot is mixed reviews '
          'that praise and complain at the same time, so better handling of those is the next step. The internship '
          'taught us that clean data, honest testing and connecting the model to a database, an API and a dashboard '
          'matter as much as the model itself.', B)]),
])
# Lustria is neither installed nor embedded, so viewers substitute it and drop characters (4, %, quotes):
# use Arial for that text everywhere
import re
for slide in S:
    for el in slide._element.iter():
        if el.get('typeface') == 'Lustria':
            el.set('typeface', 'Arial')
p.save('final.pptx')
print('ok')
