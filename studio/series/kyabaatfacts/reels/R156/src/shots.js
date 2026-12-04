// ===== R156 · Agar tum Mars par jao toh tumhara wazan kitna hoga? (Agar Aisa Ho Toh?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AGAR AISA HO TOH?", col: '#E65100' };
const PHOTOS = { globe: 'proof_globe.jpg', surface: 'proof_surface.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'space', hero: { emoji: '⚖️', anim: 'pulse' }, hero2: { emoji: '🔴', at: 's2', anim: 'spin' }, card: true },
  2: { bg: 'space', proof: { key: 'globe', at: 0.3, len: 4.0, label: 'ASLI · MANGAL GRAH (NASA)', credit: 'NASA · public domain', focus: [0.5, 0.6], zoom: 1.3, notes: [{ x: 0.52, y: 0.62, r: 0.14, at: 1.2, text: 'VALLES MARINERIS GHAATI', tx: 0.5, ty: 0.9 }] },
       hero: { emoji: ['🌍', '🔴'], anim: 'bob' }, compare: { a: ['DHARTI · BHAAR', 100], b: ['MANGAL · BHAAR', 11], at: 4.4, unit: '%' } },
  3: { bg: 'space', hero: { emoji: '🧲', anim: 'shake' }, labels: [{ text: 'WAZAN = KHINCHAAV', at: 0.2, until: 's2', fill: KB.W }],
       counter: { from: 100, to: 38, unit: '% GRAVITY', at: 's2+0.3', dur: 1.6, y: 640, col: KB.Y } },
  4: { bg: 'space', hero: { emoji: '⚖️', anim: 'pulse' }, labels: [{ text: 'DHARTI PAR: 60 KG', at: 0.2, until: 's2', fill: KB.W }],
       counter: { from: 60, to: 23, unit: 'KG (MANGAL)', at: 's2', dur: 1.6, y: 640, col: KB.Y }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🧍', anim: 'bob' }, labels: [{ text: 'SHAREER WAHI!', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'MASS SAME · KHINCHAAV KAM', at: 's2+0.3', y: 560, size: 62 } },
  6: { bg: 'space', proof: { key: 'surface', at: 0.3, len: 4.0, label: 'ASLI · MANGAL KI ZAMEEN (NASA)', credit: 'NASA · public domain', focus: [0.5, 0.6], zoom: 1.3, notes: [{ x: 0.45, y: 0.7, r: 0.12, at: 1.0, text: 'YAHAN 38% GRAVITY', tx: 0.5, ty: 0.3 }] },
       hero: { emoji: '🌕', anim: 'bob', y: 1130, size: 150 }, list: { items: ['DHARTI · 100%', 'MANGAL · ~38%', 'CHAAND · ~17%'], at: 4.4, gap: 0.6, y: 520 } },
  7: { bg: 'space', hero: { emoji: ['🚀', '😄'], anim: 'bob' }, labels: [{ text: 'WAZAN KAM KARNA HAI?', at: 0.2, until: 's2' }],
       stamp: { text: 'MANGAL CHALO... PET SAATH!', at: 's2+0.3', size: 66 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
