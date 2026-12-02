// ===== R131 · Chewing gum 7 saal pet mein rehti hai? (Myth or Fact?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "MYTH OR FACT?", col: '#FF4B3E' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🫧', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '🍬', anim: 'bob' }, labels: [{ text: 'GUM BASE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PACHTA NAHI!', at: 's2+0.3', y: 560, size: 100 } },
  3: { bg: 'yellow', hero: { emoji: '🍽️', anim: 'shake' }, labels: [{ text: 'NA PACHNA ≠ ATAKNA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KHAANE KA RAASTA', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'yellow', hero: { emoji: '⏳', anim: 'pulse' }, big: { text: '7 SAAL ✗', at: 0.3, until: 's2', y: 560, size: 120, col: KB.RED, stroke: 10 },
       stamp: { text: 'KUCH HI DIN!', at: 's2+0.2', y: 560, size: 100 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🧒', anim: 'bob' }, labels: [{ text: 'BAHUT SAARI, BAAR-BAAR?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'THOOK DO!', at: 's2+0.3', y: 560, size: 110 } },
  6: { bg: 'yellow', hero: { emoji: '🫧', anim: 'bob' }, labels: [{ text: '7 SAAL? NAHI', at: 0.2, until: 's2' }],
       stamp: { text: 'KUCH DIN MEIN VIDAA!', at: 's2+0.3', size: 76 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
