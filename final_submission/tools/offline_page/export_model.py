"""Export the active pipeline (models/v1.1.0) to a compact JSON the standalone page can score with.

Run from the project root:  uv run python <this file> <out.json>
"""
import json, re, sys
import joblib
import pandas as pd
from nltk.stem import WordNetLemmatizer
from src.features.text import CUSTOM_STOPWORDS, TextPreprocessor

OUT = sys.argv[1]
pipe = joblib.load('models/v1.1.0/model.joblib')
vect, nb = pipe.named_steps['vect'], pipe.named_steps['clf']
classes = list(nb.classes_)
assert classes == ['negative', 'neutral', 'positive']
flp, prior = nb.feature_log_prob_, nb.class_log_prior_

# Per-feature scores relative to the positive class (softmax only needs differences).
feats = {}
for f, i in vect.vocabulary_.items():
    feats[f] = [float('%.9g' % (flp[0, i] - flp[2, i])), float('%.9g' % (flp[1, i] - flp[2, i]))]
prior_d = [float(prior[0] - prior[2]), float(prior[1] - prior[2])]

# Word -> base form, for every word form seen in the reviews plus plural forms of vocabulary words.
lem = WordNetLemmatizer()
pre = TextPreprocessor()
df = pd.read_csv('data/raw/reviews.csv')
cols = [c for c in df.columns if c.lower() in ('title', 'review text', 'review_text', 'text')]
words = set()
for c in cols:
    for t in df[c].dropna().astype(str):
        t = t.lower()
        t = re.sub(r'[^\w\s]', ' ', re.sub(r'\d+', ' ', t))
        words.update(w for w in t.split() if len(w) >= 2)
unigrams = [f for f in vect.vocabulary_ if ' ' not in f]
for w in unigrams:
    words.update({w + 's', w + 'es', w[:-1] + 'ies' if w.endswith('y') else w + 's'})
lemma = {}
for w in words:
    if w in CUSTOM_STOPWORDS:
        continue
    l = lem.lemmatize(w)
    if l != w:
        lemma[w] = l

data = {'v': 'v1.1.0', 'stop': sorted(CUSTOM_STOPWORDS), 'lemma': lemma, 'prior': prior_d, 'f': feats}
json.dump(data, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('features', len(feats), 'lemmas', len(lemma), 'columns', cols)
