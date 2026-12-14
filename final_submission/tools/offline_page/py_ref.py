"""Reference outputs from the real Python pipeline for every review, for comparing with the page."""
import json, sys
import joblib
import pandas as pd

pipe = joblib.load('models/v1.1.0/model.joblib')
df = pd.read_csv('data/raw/reviews.csv')
texts = []
for _, r in df.iterrows():
    for v in (r['Review Text'], r['Title']):
        if isinstance(v, str) and v.strip():
            texts.append(v.strip())
texts += ["Didn't fit at all, cannot recommend", "I wanna love it but it's gotta go back", "<b>Great</b> dress!! www.x.com 10/10",
          "Not bad", "never again", "Café-style top — très chic"]
prep = pipe.named_steps['preprocessor'].transform(texts)
probs = pipe.predict_proba(texts)
labels = pipe.predict(texts)
json.dump([{'t': t, 'p': p, 'l': l, 'pr': [float(x) for x in pr]} for t, p, l, pr in zip(texts, prep, labels, probs)],
          open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False)
print(len(texts))
