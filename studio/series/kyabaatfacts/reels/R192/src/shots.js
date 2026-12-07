// ===== R192 · Bharat ka pehla ATM: 1987, Mumbai (Bharat Ka Pehla) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "BHARAT KA PEHLA", col: '#C2185B' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'tech', hero: { emoji: '🏧', anim: 'pulse' }, card: true },
  2: { bg: 'tech', hero: { emoji: '🏦', anim: 'bob' }, labels: [{ text: 'HSBC · 1987', at: 0.2, until: 1.15, fill: KB.Y }],
       stamp: { text: 'ANDHERI EAST, MUMBAI', at: 1.2, y: 560, size: 70 } },
  3: { bg: 'sky', hero: { emoji: '💷', anim: 'bob' }, labels: [{ text: 'DUNIYA KA PEHLA: 20 SAAL PEHLE', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '27 JUNE 1967', at: 's2', y: 540, size: 100, col: KB.INK }, stamp: { text: 'ENFIELD, LONDON', at: 's2+1.2', y: 700, size: 76 } },
  4: { bg: 'tech', hero: { emoji: '👨‍🔧', anim: 'bob' }, hero2: { emoji: '⛰️', at: 's2', anim: 'pulse' }, labels: [{ text: 'JOHN SHEPHERD-BARRON', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'JANAM: SHILLONG, 1925!', at: 's2+0.8', y: 560, size: 74 }, kya: 's3' },
  5: { bg: 'tech', hero: { emoji: '🎫', anim: 'shake' }, labels: [{ text: 'CARD? THA HI NAHI!', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['TOKEN DAALO', 'NUMBER DABAO', 'CASH LO!'], times: ['s2', 's2+1.0', 's2+2.0'], y: 450 } },
  6: { bg: 'jungle', hero: { emoji: '🏥', anim: 'bob' }, hero2: { emoji: '🏧', at: 's2', anim: 'pulse' }, labels: [{ text: '2021 · SHILLONG', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'AAKHIR ATM AAYA!', at: 's2+0.4', y: 560, size: 84 } },
  7: { bg: 'tech', hero: { emoji: '🏧', anim: 'bob' }, labels: [{ text: '1987, MUMBAI...', at: 0.2, until: 's2' }],
       stamp: { text: 'INVENTOR: SHILLONG!', at: 's2+0.6', size: 80 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
