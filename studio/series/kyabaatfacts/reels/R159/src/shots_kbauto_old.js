// ===== R159 · Saturn paani mein tair sakta hai! (Antriksh) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ANTRIKSH", col: '#6E50F0' };
const PHOTOS = { saturn: 'proof_saturn.jpg', clouds: 'proof_clouds.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'space', hero: { emoji: '🪐', anim: 'fly' }, hero2: { emoji: '🛁', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'space', proof: { key: 'saturn', at: 0.3, len: 4.4, label: 'ASLI · SATURN (CASSINI, NASA)', credit: 'NASA · NASA · public domain', focus: [0.5, 0.58], zoom: 1.3, notes: [{ x: 0.49, y: 0.6, r: 0.2, at: 1.4, text: '~764 EARTH ANDAR!', tx: 0.5, ty: 0.24 }] },
       hero: ['🪐', '🌍'], stamp: { text: '95 GUNA BHAARI!', at: 4.8, y: 560, size: 96 } },
  3: { bg: 'space', proof: { key: 'clouds', at: 0.3, len: 's2', label: 'ASLI · SATURN KE BAADAL (NASA)', credit: 'NASA · NASA · public domain', focus: [0.5, 0.45], zoom: 1.5, notes: [{ x: 0.5, y: 0.45, r: 0.15, at: 1.4, text: 'HYDROGEN + HELIUM', tx: 0.5, ty: 0.8 }] },
       hero: { emoji: '⚖️', anim: 'pulse' }, compare: { a: ['PAANI', 1], b: ['SATURN', 0.69], at: 's2+0.3', unit: 'g/cm³', y: 520 } },
  4: { bg: 'space', hero: { emoji: '🪐', anim: 'fly' }, hero2: { emoji: '🛁', at: 's2', anim: 'bob' },
       big: { text: '~30% HALKA!', at: 0.8, until: 's2', y: 620, size: 110, col: KB.Y, stroke: 14 },
       stamp: { text: 'BADE TUB MEIN TAIREGA!', at: 's2+0.3', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🤔', anim: 'bob' }, hero2: { emoji: '🌊', at: 's2', anim: 'bob' },
       labels: [{ text: 'BAS THOUGHT EXPERIMENT', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GAS UPAR · CORE NEECHE', at: 's2+0.3', y: 560, size: 68 } },
  6: { bg: 'space', hero: { emoji: '🪐', anim: 'fly' }, labels: [{ text: 'TAIREGA NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'PAANI SE HALKA ZAROOR!', at: 's2+0.3', size: 74 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
