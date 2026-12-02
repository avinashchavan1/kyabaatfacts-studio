// ===== R016 · Kauwe tumhara chehra yaad rakhte hain (Jaanwaron Ki Duniya) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "JAANWARON KI DUNIYA", col: '#58AA32' };
const PHOTOS = { crow: 'proof_crow.jpg', eye: 'proof_eye.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🐦‍⬛', anim: 'bob' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🎭', anim: 'pulse' }, hero2: { emoji: '🐦‍⬛', at: 's2', anim: 'shake' },
       labels: [{ text: '2006 · UNIVERSITY OF WASHINGTON', at: 0.2, until: 's2' }, { text: 'PAKDA · CHHALLA · CHHODA', at: 's2+0.2', fill: KB.Y }],
       proof: { key: 'crow', at: 's2+1.4', len: 4.0, label: 'ASLI KAUWA', credit: 'Charles J. Sharp · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.35], zoom: 1.6,
                notes: [{ x: 0.52, y: 0.3, r: 0.1, at: 0.9, text: 'AMERICAN CROW', tx: 0.5, ty: 0.85 }] } },
  3: { bg: 'yellow', hero: { emoji: ['🐦‍⬛', '😱'], anim: 'shake' }, labels: [{ text: 'MASK WALE PE HAMLA!', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DOOSRA MASK? IGNORE!', at: 's2+0.1', y: 640, size: 70 } },
  4: { bg: 'night', hero: { emoji: '⏳', anim: 'pulse' }, counter: { to: 7, unit: 'SAAL BAAD BHI', at: 0.4, dur: 1.2, col: KB.Y },
       stamp: { text: 'TAB PAIDA BHI NAHI HUE THE!', at: 's2+0.1', y: 470, size: 62 }, kya: 's3' },
  5: { bg: 'sky', proof: { key: 'eye', at: 0.3, len: 's2', label: 'YE SAB YAAD RAKHTA HAI', credit: 'Ianaré Sévi · Wikimedia · CC BY-SA 3.0', focus: [0.66, 0.25], zoom: 1.6,
       notes: [{ x: 0.665, y: 0.22, r: 0.07, at: 0.9, text: 'TEZ YAADDASHT!', tx: 0.4, ty: 0.85 }] },
       hero: { emoji: '🙃', anim: 'spin', at: 's2' }, stamp: { text: 'ULTA MASK? PHIR BHI PEHCHAANA!', at: 's2+0.3', y: 560, size: 58 } },
  6: { bg: 'yellow', hero: { emoji: '🐦‍⬛', anim: 'pulse' }, hero2: { emoji: '👀', at: 's2', anim: 'bob' },
       labels: [{ text: 'KAUWE KO PARESHAN MAT KARNA', at: 0.2, until: 's2' }], stamp: { text: '"SAALON TAK YAAD!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
