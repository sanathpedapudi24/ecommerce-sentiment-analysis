"""Paper-orchestra style figures (draw.io) for the report, following rice_fl_paperorchestra.drawio.

Style rules copied from the reference: white canvas, very light pastel rounded panels per stage,
white rounded cards with a coloured outline, orange = server, violet trapezoid = model,
solid blue = request/data path, dashed grey = offline/broadcast, flame = trainable,
snowflake = frozen, Helvetica, no caption inside the image.
"""
import html, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]                      # report diagrams folder
ICON = json.load(open(os.path.join(HERE, 'icons.json')))
SERVER, FLAME, SNOW = ICON['0'], ICON['1'], ICON['3']

LAV = ('#F4F2FD', '#B3A8EE')   # panel fill, stroke
MINT = ('#EEF8F2', '#8FCDAE')
PEACH = ('#FFF6EE', '#F0C49C')
ORANGE, BLUE, GREY, VIOLET, INK, MUTED = '#E07B2E', '#1F6FC5', '#6B6B6B', '#6C63E6', '#1A1A1A', '#6B6B6B'
GREEN, RED = '#2E9E6A', '#B4423A'
F = 'fontFamily=Helvetica;html=1;'


class Fig:
    def __init__(self, name, w, h):
        self.name, self.w, self.h, self.cells, self.n = name, w, h, [], 0

    def _id(self):
        self.n += 1
        return 'c%d' % self.n

    def _v(self, style, x, y, w, h, value=''):
        self.cells.append('<mxCell id="%s" value="%s" style="%s" vertex="1" parent="1">'
                          '<mxGeometry x="%g" y="%g" width="%g" height="%g" as="geometry"/></mxCell>'
                          % (self._id(), html.escape(value, quote=True), style, x, y, w, h))

    def panel(self, x, y, w, h, colors, title, icon=None):
        self._v(F + 'rounded=1;absoluteArcSize=1;arcSize=34;fillColor=%s;strokeColor=%s;strokeWidth=1.6;' % colors, x, y, w, h)
        tx = x + 20
        if icon:
            self.icon(icon, x + 18, y + 12, 24, 27)
            tx = x + 52
        self.text(tx, y + 10, title, 22, INK, bold=True, align='left', w=w - 40, h=32)

    def text(self, x, y, s, size, color, bold=False, align='center', w=200, h=24):
        self._v(F + 'text;align=%s;verticalAlign=middle;fontSize=%s;fontColor=%s;fontStyle=%d;whiteSpace=nowrap;spacing=0;'
                % (align, size, color, 1 if bold else 0), x, y, w, h, s)

    def card(self, x, y, w, h, title, sub='', stroke=BLUE, fill='#ffffff', tcolor=INK, scolor=MUTED, sw=1.8, size=18, plain=False):
        v = html.escape(title) if plain else '<b>%s</b>' % html.escape(title)
        if sub:
            v += '<br><span style="font-size:16px;color:%s">%s</span>' % (scolor, html.escape(sub))
        self._v(F + 'rounded=1;absoluteArcSize=1;arcSize=18;whiteSpace=wrap;align=center;verticalAlign=middle;'
                'fontSize=%s;fontColor=%s;fillColor=%s;strokeColor=%s;strokeWidth=%s;spacing=4;' % (size, tcolor, fill, stroke, sw),
                x, y, w, h, v)

    def trap(self, x, y, w, h, title, sub=''):
        v = '<b>%s</b>' % html.escape(title)
        if sub:
            v += '<br><span style="font-size:16px">%s</span>' % html.escape(sub)
        self._v(F + 'shape=trapezoid;perimeter=trapezoidPerimeter;flipV=1;size=0.12;whiteSpace=wrap;fillColor=%s;'
                'strokeColor=none;fontColor=#ffffff;fontSize=19;' % VIOLET, x, y, w, h, v)

    def icon(self, b64, x, y, w, h):
        self._v(F + 'shape=image;imageAspect=0;aspect=fixed;image=data:image/svg+xml,%s;' % b64, x, y, w, h)

    def table(self, x, y, w, name, rows, color=BLUE):
        self._v(F + 'rounded=1;absoluteArcSize=1;arcSize=14;fillColor=%s;strokeColor=%s;strokeWidth=1.8;'
                'fontColor=#ffffff;fontSize=19;fontStyle=1;' % (color, color), x, y, w, 36, name)
        body = '<br>'.join(rows)
        h = 14 + 22 * len(rows)
        self._v(F + 'rounded=1;absoluteArcSize=1;arcSize=14;whiteSpace=wrap;align=left;verticalAlign=top;spacingLeft=12;'
                'spacingTop=6;fontSize=16;fontColor=%s;fillColor=#ffffff;strokeColor=%s;strokeWidth=1.8;' % (INK, color),
                x, y + 30, w, h, body)
        return y + 30 + h

    def edge(self, pts, color=GREY, dashed=False, width=2.2):
        (sx, sy), (tx, ty), mid = pts[0], pts[-1], pts[1:-1]
        st = (F + 'edgeStyle=none;rounded=0;endArrow=block;endFill=1;endSize=7;strokeColor=%s;strokeWidth=%s;'
              % (color, width)) + ('dashed=1;dashPattern=7 5;' if dashed else '')
        arr = ''.join('<mxPoint x="%g" y="%g"/>' % p for p in mid)
        self.cells.append('<mxCell id="%s" style="%s" edge="1" parent="1"><mxGeometry relative="1" as="geometry">'
                          '<mxPoint x="%g" y="%g" as="sourcePoint"/><mxPoint x="%g" y="%g" as="targetPoint"/>%s'
                          '</mxGeometry></mxCell>' % (self._id(), st, sx, sy, tx, ty,
                                                      '<Array as="points">%s</Array>' % arr if arr else ''))

    def save(self):
        xml = ('<mxfile host="app.diagrams.net"><diagram id="%s" name="%s"><mxGraphModel dx="%d" dy="%d" grid="0" '
               'page="1" pageScale="1" pageWidth="%d" pageHeight="%d" math="0" shadow="0"><root><mxCell id="0"/>'
               '<mxCell id="1" parent="0"/>%s</root></mxGraphModel></diagram></mxfile>'
               % (self.name, self.name, self.w, self.h, self.w, self.h, ''.join(self.cells)))
        src = os.path.join(OUT, 'src', self.name + '.drawio')
        open(src, 'w', encoding='utf-8').write(xml)
        png = os.path.join(OUT, self.name + '.png')
        subprocess.run([r'C:\Program Files\draw.io\draw.io.exe', '-x', '-f', 'png', '-s', '3', '-b', '6',
                        '-o', png, src], check=True, capture_output=True)
        print('rendered', self.name)


COL = [31 + i * 192 for i in range(5)]          # five columns, cards 170 wide
CW = 170


def mid(i):
    return COL[i] + CW / 2


# ---------------- Figure: system architecture ----------------
f = Fig('system_architecture', 1000, 586)
f.panel(16, 16, 968, 162, LAV, 'Stage 1 · Offline training')
f.panel(16, 194, 968, 180, PEACH, 'Stage 2 · Serving', icon=SERVER)
f.panel(16, 390, 968, 180, MINT, 'Stage 3 · Reporting')
y1, y2, y3, ch = 70, 266, 462, 90
f.card(COL[0], y1, CW, ch, 'Kaggle reviews', '23,486 rows · CSV', stroke=GREY)
f.card(COL[1], y1, CW, ch, 'Cleaning', 'pandas · 22,640 kept')
f.card(COL[2], y1, CW, ch, 'TextPreprocessor', 'negation-aware NLP')
f.trap(COL[3], y1, CW, ch, 'BoW + MNB', 'tuned, 5-fold CV')
f.icon(FLAME, COL[3] + CW - 22, y1 - 12, 30, 30)
f.card(COL[4], y1, CW, ch, 'model.joblib', 'registry · v1.1.0')
f.icon(SNOW, COL[4] + CW - 22, y1 - 12, 30, 30)
for i in range(4):
    f.edge([(COL[i] + CW + 2, y1 + 45), (COL[i + 1] - 4, y1 + 45)])
f.card(COL[1], y2, CW, ch, 'SQLite', '4 tables · 7 views')
f.card(COL[2], y2, CW * 2 + 22, ch, 'Flask REST API', '/predict · /predict/batch · /stats', stroke=ORANGE)
f.card(COL[4], y2, CW, ch, 'ModelService', 'model loaded once', stroke=ORANGE)
f.card(COL[1], y3, CW, ch, 'Power BI', '4-page report', stroke=GREEN)
f.card(COL[2], y3, CW * 2 + 22, ch, 'Web pages', 'review analyzer · dashboard', stroke=GREEN)
f.card(COL[4], y3, CW, ch, 'User', 'browser', stroke=GREY)
f.edge([(mid(1), y1 + ch + 2), (mid(1), y2 - 4)])                       # cleaned reviews -> SQLite
f.text(mid(1) + 10, y1 + ch + 44, 'reviews', 16, MUTED, align='left', w=90)
f.edge([(mid(4), y1 + ch + 2), (mid(4), y2 - 4)], BLUE)                 # model.joblib -> ModelService
f.text(mid(4) + 10, y1 + ch + 44, 'load once', 16, BLUE, align='left', w=90)
f.edge([(COL[4] - 2, y2 + 45), (COL[3] + CW + 4, y2 + 45)], BLUE)       # ModelService -> Flask (prediction)
f.edge([(COL[2] - 2, y2 + 45), (COL[1] + CW + 4, y2 + 45)])             # Flask -> SQLite (save)
f.edge([(mid(2) + 96, y2 + ch + 2), (mid(2) + 96, y3 - 4)], BLUE)       # Flask -> web pages
f.text(mid(2) + 106, y2 + ch + 44, 'JSON', 16, BLUE, align='left', w=60)
f.edge([(mid(1), y2 + ch + 2), (mid(1), y3 - 4)], GREY, dashed=True)    # SQLite -> Power BI
f.text(mid(1) + 10, y2 + ch + 44, 'CSV export', 16, MUTED, align='left', w=100)
f.edge([(COL[4] - 2, y3 + 45), (COL[3] + CW + 4, y3 + 45)], BLUE)       # user -> web pages
f.save()

# ---------------- Figure: ML pipeline ----------------
C4 = [24 + i * 244 for i in range(4)]
W4 = 220
f = Fig('ml_pipeline', 1000, 372)
f.panel(12, 12, 976, 164, LAV, 'Data preparation')
f.panel(12, 192, 976, 164, MINT, 'Model selection and release')
ya, yb, ch = 66, 246, 90
f.card(C4[0], ya, W4, ch, 'Cleaned corpus', '22,640 reviews', stroke=GREY)
f.card(C4[1], ya, W4, ch, 'Stratified split', '70 / 15 / 15, seed 42')
f.card(C4[2], ya, W4, ch, 'TextPreprocessor', 'keeps negation words')
f.card(C4[3], ya, W4, ch, 'Vectorize', 'BoW · TF-IDF, 1-2 grams')
for i in range(3):
    f.edge([(C4[i] + W4 + 2, ya + 45), (C4[i + 1] - 4, ya + 45)])
f.trap(C4[3], yb, W4, ch, '4 candidates', 'NB · LR · RF · HGB')
f.icon(FLAME, C4[3] + W4 - 22, yb - 12, 30, 30)
f.card(C4[2], yb, W4, ch, 'Select', '5-fold CV · val macro-F1')
f.card(C4[1], yb, W4, ch, 'Release gates', 'test macro-F1 0.6602', stroke=ORANGE)
f.card(C4[0], yb, W4, ch, 'model.joblib', 'v1.1.0 + metadata.json')
f.icon(SNOW, C4[0] + W4 - 22, yb - 12, 30, 30)
f.edge([(C4[3] + W4 / 2, ya + ch + 2), (C4[3] + W4 / 2, yb - 4)], BLUE)
f.text(C4[3] + W4 / 2 + 10, ya + ch + 30, 'features', 16, BLUE, align='left', w=90)
for i in (3, 2, 1):
    f.edge([(C4[i] - 2, yb + 45), (C4[i - 1] + W4 + 4, yb + 45)], BLUE)
f.edge([(C4[1] + W4 / 2, ya + ch + 2), (C4[1] + W4 / 2, yb - 4)], GREY, dashed=True)
f.text(C4[1] + W4 / 2 + 10, ya + ch + 30, 'test set, used once', 16, MUTED, align='left', w=170)
f.save()

# ---------------- Figure: database schema ----------------
f = Fig('database_schema', 1000, 470)
f.panel(12, 12, 976, 270, LAV, 'SQLite database (sentiment.db)')
yt = 64
b1 = f.table(C4[0], yt, W4, 'reviews', ['<b>PK</b> review_id', 'review_text', 'rating (1-5)', 'true_label',
                                        'department_name', 'split', 'content_hash (UQ)'])
b2 = f.table(C4[1], yt, W4, 'predictions', ['<b>PK</b> prediction_id', '<b>FK</b> review_id', 'predicted_label',
                                            'confidence (0-1)', 'class probabilities', '<b>FK</b> model_version',
                                            'source (api / batch)'])
b3 = f.table(C4[2], yt, W4, 'model_runs', ['<b>PK</b> model_version', 'algorithm', 'params_json', 'metrics_json',
                                           'data_hash', 'trained_at', 'is_active (one = 1)'], color=ORANGE)
b4 = f.table(C4[3], yt, W4, 'term_stats', ['<b>PK</b> stat_id', '<b>FK</b> model_version', 'label', 'term',
                                           'weight', 'rank'])
f.edge([(C4[1] - 2, yt + 18), (C4[0] + W4 + 4, yt + 18)], BLUE)         # predictions -> reviews
f.edge([(C4[1] + W4 + 2, yt + 18), (C4[2] - 4, yt + 18)], BLUE)         # predictions -> model_runs
f.edge([(C4[3] - 2, yt + 18), (C4[2] + W4 + 4, yt + 18)], BLUE)         # term_stats -> model_runs
f.panel(12, 298, 976, 160, MINT, 'Seven reporting views')
views = ['vw_sentiment_overview', 'vw_sentiment_by_department', 'vw_rating_vs_predicted', 'vw_negative_reviews',
         'vw_model_performance', 'vw_api_usage', 'vw_top_terms']
for k, v in enumerate(views):
    r, c = divmod(k, 4)
    f.card(C4[c], 350 + r * 52, W4, 40, v, stroke=GREEN, sw=1.4, size=15, plain=True)
f.card(C4[3], 350 + 52, W4, 40, 'read by both dashboards', stroke=GREEN, fill=GREEN, tcolor='#ffffff', sw=1.4, size=15)
for i, b in ((1, b2),):
    f.edge([(C4[i] + W4 / 2, b + 2), (C4[i] + W4 / 2, 346)], GREY)
f.save()

# ---------------- Figure: API request flow ----------------
f = Fig('api_architecture', 1000, 440)
f.panel(16, 16, 968, 408, PEACH, 'Flask application', icon=SERVER)
y1, y2, ch = 70, 250, 90
f.card(COL[0], y1, CW, ch, 'Client', 'browser · curl', stroke=GREY)
f.card(COL[1], y1, CW, ch, 'before_request', 'start timer', stroke=ORANGE)
f.card(COL[2], y1, CW, ch, 'Route', 'POST /predict', stroke=ORANGE)
f.card(COL[3], y1, CW, ch, 'Validate', 'type · length · size', stroke=ORANGE)
f.card(COL[4], y1, CW, ch, 'JSON error', '400 · 413 · 422', stroke=RED, fill='#FDF0EF')
for i in range(3):
    f.edge([(COL[i] + CW + 2, y1 + 45), (COL[i + 1] - 4, y1 + 45)], BLUE)
f.edge([(COL[3] + CW + 2, y1 + 45), (COL[4] - 4, y1 + 45)], RED, dashed=True)
f.card(COL[3], y2, CW, ch, 'ModelService', 'predict', stroke=ORANGE)
f.icon(SNOW, COL[3] + CW - 22, y2 - 12, 30, 30)
f.card(COL[2], y2, CW, ch, 'SQLite', 'save prediction')
f.card(COL[1], y2, CW, ch, 'after_request', 'log · model header', stroke=ORANGE)
f.card(COL[0], y2, CW, ch, 'Response', 'label + probabilities', stroke=GREEN)
f.edge([(mid(3), y1 + ch + 2), (mid(3), y2 - 4)], BLUE)
f.text(mid(3) + 10, y1 + ch + 44, 'valid', 16, BLUE, align='left', w=60)
for i in (3, 2, 1):
    f.edge([(COL[i] - 2, y2 + 45), (COL[i - 1] + CW + 4, y2 + 45)], BLUE)
f.edge([(mid(4), y1 + ch + 2), (mid(4), y2 + ch + 36), (mid(1), y2 + ch + 36), (mid(1), y2 + ch + 4)], RED, dashed=True)
f.text(mid(4) + 10, y1 + ch + 44, 'invalid', 16, RED, align='left', w=80)
f.save()
