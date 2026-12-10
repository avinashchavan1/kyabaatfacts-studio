// ===== R123 · Cockroach bina sar ke hafte bhar zinda! (Jaanwaron Ki Duniya) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "JAANWARON KI DUNIYA", col: '#58AA32' };
const PHOTOS = { roach: 'proof_roach.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '🪳', anim: 'shake' }, card: true },
  2: { bg: 'night', proof: { key: 'roach', at: 's2', len: 's2+3', label: 'ASLI · COCKROACH', credit: 'Insects Unlocked · Wikimedia · CC0', focus: [0.64, 0.62], zoom: 1.5, notes: [{ x: 0.67, y: 0.66, r: 0.13, at: 1.0, text: 'BADAN SE SAANS', tx: 0.35, ty: 0.22 }] },
       hero: { emoji: '👃', anim: 'bob' }, labels: [{ text: 'MUNH-NAAK SE SAANS? NAHI', at: 0.2, until: 's2', fill: KB.Y }], stamp: { text: 'SPIRACLES!', at: 's2+3.7', y: 560, size: 100 } },
  3: { bg: 'night', hero: { emoji: '🩸', anim: 'bob' }, labels: [{ text: 'KHOON KA DABAAV KAM', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GHAAV BAND!', at: 's2+0.3', y: 560, size: 96 } },
  4: { bg: 'night', hero: { emoji: '🧠', anim: 'shake' }, labels: [{ text: 'NERVOUS SYSTEM POORE SHAREER MEIN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SIR KI ZAROORAT NAHI!', at: 's2+0.3', y: 560, size: 72 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '💧', anim: 'pulse' }, labels: [{ text: 'AAKHIR MEIN?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PYAAS!', at: 's2+0.2', y: 560, size: 130 } },
  6: { bg: 'night', hero: { emoji: '🪳', anim: 'bob' }, labels: [{ text: 'CHOT SE NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'PYAAS SE!', at: 's2+0.3', size: 110 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
