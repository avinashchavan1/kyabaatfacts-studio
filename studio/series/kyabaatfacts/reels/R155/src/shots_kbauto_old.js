// ===== R155 · Ek shabd baar-baar bolo, ajeeb lagne lagta hai (semantic satiation) (Dimaag Ka Khel) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DIMAAG KA KHEL", col: '#6A1B9A' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'tech', hero: { emoji: '🗣️', anim: 'shake' }, hero2: { emoji: '😵', at: 's2', anim: 'spin' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '🥄', anim: 'shake', y: 1140, size: 140 },
       list: { items: ['CHAMMACH', 'CHAMMACH', 'CHAMMACH...'], at: 0.4, gap: 0.7, y: 520 }, stamp: { text: 'AJEEB LAGA NA?', at: 's2', y: 900, size: 84 } },
  3: { bg: 'tech', hero: { emoji: '🧠', anim: 'pulse' }, big: { text: 'SEMANTIC SATIATION', at: 0.6, y: 660, size: 72, col: KB.W, stroke: 14 },
       stamp: { text: '1962 · McGILL UNIVERSITY', at: 's2+0.6', y: 480, size: 70 } },
  4: { bg: 'tech', hero: { emoji: '🔊', anim: 'shake' }, hero2: { emoji: '👀', at: 's2', anim: 'pulse' }, labels: [{ text: 'MATLAB → SIRF AAWAAZ', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'GHOORNE SE BHI!', at: 's2+0.3', y: 560, size: 90 }, kya: 's3' },
  5: { bg: 'tech', hero: { emoji: '🧠', anim: 'bob' }, hero2: { emoji: '😴', at: 's2+1.2', anim: 'bob' }, labels: [{ text: 'EK EXPLANATION', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'BRAIN CELLS THAK GAYE!', at: 's2+1.2', y: 560, size: 70 } },
  6: { bg: 'sky', hero: { emoji: '⏳', anim: 'spin' }, hero2: { emoji: '😌', at: 's2', anim: 'bob' }, labels: [{ text: 'KUCH DER KA HAI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'MATLAB WAAPAS!', at: 's2+0.3', y: 560, size: 90 } },
  7: { bg: 'yellow', hero: { emoji: '🗣️', anim: 'shake' }, labels: [{ text: 'SHABD AJEEB LAGE?', at: 0.2, until: 's2' }],
       stamp: { text: 'BAAR-BAAR TOH NAHI BOLA?', at: 's2+0.3', size: 66 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
