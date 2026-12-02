// ===== R042 · Chenab Bridge: duniya ka sabse ooncha railway bridge (Duniya Ke Record) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DUNIYA KE RECORD", col: '#B8860B' };
const PHOTOS = { chenab: 'proof_chenab.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '🌉', anim: 'bob' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🏔️', anim: 'bob' }, counter: { to: 359, unit: 'METER UNCHA!', at: 0.6, dur: 1.3, col: KB.Y },
       proof: { key: 'chenab', at: 's2+0.2', len: 4.0, label: 'ASLI CHENAB BRIDGE', credit: 'Konkan Railway Corporation Limited · Wikimedia · GODL-India', focus: [0.54, 0.55], zoom: 1.35, notes: [{ x: 0.54, y: 0.55, r: 0.2, at: 0.4, text: 'NADI SE 359 M UPAR!', tx: 0.5, ty: 0.14 }] } },
  3: { bg: 'sky', hero: { emoji: '📏', anim: 'pulse' }, counter: { to: 1315, unit: 'METER LAMBA', at: 0.6, dur: 1.3, until: 's2', col: KB.Y },
       stamp: { text: 'STEEL ARCH: 467 METER!', at: 's2+0.2', y: 560, size: 72 } },
  4: { bg: 'night', compare: { a: ['EIFFEL TOWER', 324], b: ['CHENAB BRIDGE', 359], unit: 'M', at: 's2', y: 630 }, hero: { emoji: '🇫🇷', anim: 'bob', size: 200, y: 1110 },
       labels: [{ text: 'EIFFEL TOWER SE MILAAO...', at: 0.2, until: 's2' }], stamp: { text: '+35 METER UNCHA!', at: 's2+1.4', y: 410, size: 66 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🚆', anim: 'fly' }, labels: [{ text: 'UDHAMPUR-SRINAGAR-BARAMULLA LINE', at: 0.2, until: 's2', size: 44 }],
       stamp: { text: '2025 · UDGHAATAN', at: 's2+0.3', y: 560, size: 80 } },
  6: { bg: 'sky', hero: { emoji: '🇫🇷', anim: 'shake' }, hero2: { emoji: '🚆', at: 's2', anim: 'fly' }, labels: [{ text: 'EIFFEL KI UNCHAI?', at: 0.2, until: 's2' }],
       stamp: { text: '"HUMAARI TRAIN USSE BHI UPAR!"', at: 's2+0.3', size: 56 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
