// Scores a review with the exported v1.1.0 pipeline: same cleaning, word counts and Naive Bayes maths.
function makeScorer(M) {
  const STOP = new Set(M.stop), LEMMA = M.lemma, F = M.f, PRIOR = M.prior;
  const NEG = /\b(do|does|did|is|was|were|are|ca|could|would|should|wo|have|has|had|ai|need|must)n['’]?t\b|n['’]t\b/g;
  const WORD = /^[\p{L}\p{N}_]{2,}$/u;

  function prep(text) {
    let t = String(text ?? '').toLowerCase();
    if (!t || t === 'nan' || t === 'none') return [];
    t = t.replace(/https?:\/\/\S+|www\.\S+/g, ' ')
         .replace(/<[^>]+>/g, ' ')
         .replace(NEG, (m, g) => (g || '') + ' not')
         .replace(/\p{Nd}+/gu, ' ')
         .replace(/[^\p{L}\p{N}_\s]/gu, ' ')
         .replace(/\s+/g, ' ').trim();
    if (!t) return [];
    // the tokenizer splits a few joined forms
    t = t.replace(/\b(can)(not)\b/g, '$1 $2').replace(/\b(gim)(me)\b/g, '$1 $2')
         .replace(/\b(gon)(na)\b/g, '$1 $2').replace(/\b(got)(ta)\b/g, '$1 $2')
         .replace(/\b(lem)(me)\b/g, '$1 $2').replace(/\b(wan)(na)(?=\s)/g, '$1 $2');
    const out = [];
    for (const w of t.split(' ')) {
      if (STOP.has(w) || [...w].length < 2) continue;
      const l = LEMMA[w] || w;
      if (WORD.test(l)) out.push(l);
    }
    return out;
  }

  function predict(text) {
    const toks = prep(text);
    let a = PRIOR[0], b = PRIOR[1];
    const add = (f) => { const v = F[f]; if (v) { a += v[0]; b += v[1]; } };
    for (let i = 0; i < toks.length; i++) {
      add(toks[i]);
      if (i + 1 < toks.length) add(toks[i] + ' ' + toks[i + 1]);
    }
    const m = Math.max(a, b, 0);
    const ea = Math.exp(a - m), eb = Math.exp(b - m), ec = Math.exp(-m), s = ea + eb + ec;
    const probabilities = { negative: ea / s, neutral: eb / s, positive: ec / s };
    const label = a >= b && a >= 0 ? 'negative' : (b >= 0 ? 'neutral' : 'positive');
    return { label, confidence: probabilities[label], probabilities };
  }
  return { prep, predict, version: M.v };
}
if (typeof module !== 'undefined') module.exports = { makeScorer };
