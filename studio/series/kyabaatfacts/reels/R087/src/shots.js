// ===== R087 · Kisi number ko zero se bhaag kyun nahi kar sakte? (Numbers Ka Jaadu) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "NUMBERS KA JAADU", col: '#37474F' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '🧮', anim: 'shake' }, hero2: { emoji: '⚠️', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '➗', anim: 'pulse' }, big: { text: '10 ÷ 2 = 5', at: 0.4, until: 's2', y: 520, size: 110, col: KB.RED },
       stamp: { text: 'KYUNKI 5 × 2 = 10', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'yellow', hero: { emoji: '🤔', anim: 'shake' }, big: { text: '? × 0 = 10', at: 0.4, until: 's2', y: 520, size: 110, col: KB.RED },
       stamp: { text: 'KUCH BHI × 0 = 0!', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'night', hero: { emoji: '🚫', anim: 'pulse' }, labels: [{ text: 'AISA KOI NUMBER NAHI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'UNDEFINED!', at: 's2+0.3', y: 560, size: 100 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'BRAHMAGUPTA · 628', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '0 ÷ 0 = 0? GALAT!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'night', hero: { emoji: '🧮', anim: 'bob' }, labels: [{ text: "CALCULATOR: 'ERROR'", at: 0.2, until: 's2' }],
       stamp: { text: 'BAS IMAANDAAR HAI!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
