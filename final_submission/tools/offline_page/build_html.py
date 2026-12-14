"""Build the standalone analyzer page from the app's index.html, the scorer and the exported model."""
import json, os, sys
O = os.path.dirname(os.path.abspath(__file__))
SRC = r'C:\Users\cherr\Downloads\ecommerce-sentiment-analysis\src\api\static\index.html'
OUT = sys.argv[1]

page = open(SRC, encoding='utf-8').read()
model = open(os.path.join(O, 'model.json'), encoding='utf-8').read()
scorer = open(os.path.join(O, 'scorer.js'), encoding='utf-8').read().replace(
    "if (typeof module !== 'undefined') module.exports = { makeScorer };", '')


def swap(old, new):
    global page
    assert page.count(old) == 1, old[:60]
    page = page.replace(old, new)


swap('<span class="badge" id="model">connecting…</span>\n      <a href="/dashboard" style="color:var(--accent)">Dashboard →</a>',
     '<span class="badge" id="model">model v1.1.0</span>')
swap('''  fetch("/health")
    .then((r) => r.json())
    .then((h) => { $("model").textContent = `model ${h.model_version} · db ${h.db}`; })
    .catch(() => { $("model").textContent = "API unreachable"; });
''', '')
swap('''    try {
      const res = await fetch(single ? "/predict" : "/predict/batch", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(single ? { text: texts[0] } : { texts }),
      });
      const data = await res.json();
      out.replaceChildren();
      if (!res.ok) {
        out.append(el("p", "error", data.error?.message || `Request failed (${res.status})`));
      } else {
        (single ? [data] : data.predictions).forEach((p, i) => out.append(renderResult(texts[i], p)));
      }
    } catch {
      out.replaceChildren(el("p", "error", "Could not reach the API."));
    } finally {''', '''    try {
      out.replaceChildren();
      if (texts.length > 100) {
        out.append(el("p", "error", "Please enter at most 100 reviews at a time."));
      } else {
        texts.forEach((t) => out.append(renderResult(t, SCORER.predict(t))));
      }
    } finally {''')
swap('<script>\n  const $ = (id)', '<script>\n' + scorer + '\n  const SCORER = makeScorer(' + model + ');\n  const $ = (id)')
open(OUT, 'w', encoding='utf-8').write(page)
print('wrote', OUT, os.path.getsize(OUT) // 1024, 'KB')
