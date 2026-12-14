const fs = require('fs');
const { makeScorer } = require('./scorer.js');
const S = makeScorer(JSON.parse(fs.readFileSync('model.json', 'utf8')));
const ref = JSON.parse(fs.readFileSync('ref.json', 'utf8'));
let prepDiff = 0, labelDiff = 0, maxProb = 0;
const shown = [];
for (const r of ref) {
  const tok = S.prep(r.t).join(' ');
  const p = S.predict(r.t);
  if (tok !== r.p) { prepDiff++; if (shown.length < 8) shown.push({ text: r.t.slice(0, 80), py: r.p.slice(0, 80), js: tok.slice(0, 80) }); }
  if (p.label !== r.l) labelDiff++;
  const d = Math.max(Math.abs(p.probabilities.negative - r.pr[0]), Math.abs(p.probabilities.neutral - r.pr[1]),
                     Math.abs(p.probabilities.positive - r.pr[2]));
  maxProb = Math.max(maxProb, d);
}
console.log(`reviews: ${ref.length}  cleaned-text differences: ${prepDiff}  label differences: ${labelDiff}  max probability gap: ${maxProb.toExponential(2)}`);
for (const s of shown) console.log(JSON.stringify(s));
