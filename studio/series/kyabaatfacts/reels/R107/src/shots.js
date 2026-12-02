// ===== R107 · Microwave khaana andar se garam nahi karta! (Tech Ka Jaadu) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "TECH KA JAADU", col: '#00838F' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'kitchen', hero: { emoji: '🍲', anim: 'shake' }, card: true },
  2: { bg: 'kitchen', hero: { emoji: '〰️', anim: 'pulse' }, labels: [{ text: '2.45 GHz', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: '2.45 ARAB / SEC', at: 's2+0.3', y: 560, size: 90 } },
  3: { bg: 'kitchen', hero: { emoji: '💧', anim: 'shake' }, labels: [{ text: 'PAANI KE KAN GHOOMTE', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'RAGAD = GARMI!', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'kitchen', hero: { emoji: '📏', anim: 'bob' }, labels: [{ text: 'SIRF 2.5–4 CM ANDAR', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'BEECH BAAD MEIN!', at: 's2+0.3', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'kitchen', hero: { emoji: '🥄', anim: 'shake' }, labels: [{ text: 'BEECH MEIN THANDA?', at: 0.2, until: 's2', fill: KB.P }],
       stamp: { text: 'HILAO YA 1 MIN RUKO', at: 's2+0.3', y: 560, size: 72 } },
  6: { bg: 'kitchen', hero: { emoji: '🍲', anim: 'bob' }, labels: [{ text: 'ANDAR SE BAAHAR? NAHI', at: 0.2, until: 's2' }],
       stamp: { text: 'BAAHAR SE ANDAR!', at: 's2+0.3', size: 80 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
