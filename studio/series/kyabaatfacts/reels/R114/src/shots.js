// ===== R114 · Sher ki dhaariyan skin pe bhi hoti hain (Jaanwaron Ki Duniya) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "JAANWARON KI DUNIYA", col: '#58AA32' };
const PHOTOS = { tiger: 'proof_tiger.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'jungle', hero: { emoji: '🐅', anim: 'shake' }, card: true },
  2: { bg: 'jungle', hero: { emoji: '🩺', anim: 'bob' }, labels: [{ text: 'ILAAJ KE WAQT BAAL HATAAYE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'CHAMDI PE TATTOO JAISA!', at: 's2+0.3', y: 560, size: 66 } },
  3: { bg: 'jungle', hero: { emoji: '🔬', anim: 'bob' }, labels: [{ text: 'KAALI JADEIN = KAALI DHAARI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DAADHI KI CHHAAYA JAISA', at: 's2+0.3', y: 560, size: 66 } },
  4: { bg: 'jungle', proof: { key: 'tiger', at: 0.3, len: 's2+1', label: 'ASLI · BENGAL TIGER', credit: 'Charles J. Sharp · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.45], zoom: 1.25 },
       hero: { emoji: '🫆', anim: 'pulse' }, stamp: { text: 'FINGERPRINT JAISI!', at: 's2+1', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'jungle', hero: { emoji: '📷', anim: 'shake' }, labels: [{ text: 'NAGARHOLE · BANDIPUR', at: 0.2, until: 's2+2.5', fill: KB.Y }],
       big: { text: '95% SAHI!', at: 's2+2.5', y: 560, size: 120, col: KB.RED, stroke: 10 } },
  6: { bg: 'jungle', hero: { emoji: '🐅', anim: 'bob' }, labels: [{ text: 'SIRF FUR PE NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'CHAMDI TAK!', at: 's2+0.3', size: 90 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
