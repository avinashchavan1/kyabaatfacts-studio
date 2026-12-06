// ===== R160 · Hummingbird ulta bhi ud sakti hai (Jaanwaron Ki Duniya) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "JAANWARON KI DUNIYA", col: '#58AA32' };
const PHOTOS = { hover: 'proof_hover.jpg', wings: 'proof_wings.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'jungle', hero: { emoji: '🐦', anim: 'fly' }, hero2: { emoji: '⏪', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'jungle', proof: { key: 'hover', at: 0.3, len: 's2+0.2', label: 'ASLI · HUMMINGBIRD', credit: 'USFWS Mountain-Prairie · Wikimedia · Public domain', focus: [0.62, 0.35], zoom: 1.4, notes: [{ x: 0.62, y: 0.32, r: 0.15, at: 1.2, text: 'SIRF ~3 GRAM!', tx: 0.45, ty: 0.75 }] },
       hero: { emoji: '🪶', anim: 'bob' }, counter: { from: 0, to: 80, unit: 'BAAR / SECOND', at: 's2+0.4', y: 640, size: 96, col: KB.Y } },
  3: { bg: 'jungle', hero: { emoji: '🐦', anim: 'shake' }, labels: [{ text: 'WOODSTAR', at: 0.2, fill: KB.Y }],
       counter: { from: 0, to: 99, unit: 'BAAR / SECOND!', at: 1.0, y: 680, size: 96, col: KB.Y } },
  4: { bg: 'jungle', proof: { key: 'wings', at: 0.3, len: 's2', label: 'ASLI · PANKH KA KAMAAL', credit: 'Joshua Tree National Park · Wikimedia · Public domain', focus: [0.74, 0.48], zoom: 1.7, notes: [{ x: 0.73, y: 0.5, r: 0.1, at: 1.4, text: 'KANDHE SE GHOOMTE PANKH', tx: 0.45, ty: 0.8 }] },
       hero: ['⬆️', '⏸️', '⬇️'], stamp: { text: 'AAGE · PEECHE · RUKO!', at: 's2+0.2', y: 560, size: 72 }, kya: 's3' },
  5: { bg: 'jungle', hero: { emoji: '♾️', anim: 'spin' }, labels: [{ text: 'HAWA MEIN 8 KA AAKAAR', at: 0.2, until: 's2', fill: KB.Y }],
       compare: { a: ['NEECHE', 75], b: ['UPAR', 25], at: 's2+0.2', unit: '%', y: 500 } },
  6: { bg: 'jungle', hero: { emoji: '❤️', anim: 'pulse' }, counter: { from: 0, to: 1260, unit: 'DHADKAN / MINUTE', at: 0.8, y: 620, size: 90, col: KB.Y } },
  7: { bg: 'jungle', hero: { emoji: '🌺', anim: 'bob' }, hero2: { emoji: '🐦', at: 's2', anim: 'fly' }, labels: [{ text: 'MUDNA? ZAROORAT NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'BAS ULTA UD JAAO!', at: 's2+0.3', size: 84 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
