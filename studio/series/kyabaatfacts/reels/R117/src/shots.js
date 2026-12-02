// ===== R117 · Pet ka acid pet ko hi kyun nahi gala deta? (Sharir Ka Sach) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SHARIR KA SACH", col: '#D6336C' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🧪', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '⚗️', anim: 'bob' }, labels: [{ text: 'HYDROCHLORIC ACID · pH ~1', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ZINC BHI GHUL JAAYE!', at: 's2+0.3', y: 560, size: 72 } },
  3: { bg: 'yellow', hero: { emoji: '🛡️', anim: 'pulse' }, labels: [{ text: 'BALGAM KI MOTI PARAT', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'BICARBONATE = DHAAL', at: 's2+0.3', y: 560, size: 72 } },
  4: { bg: 'yellow', hero: { emoji: '🔄', anim: 'shake' }, labels: [{ text: 'PARAT BADALTI RAHTI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '3 DIN MEIN NAYI!', at: 's2+0.3', y: 560, size: 90 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🔒', anim: 'bob' }, labels: [{ text: 'ENZYME: BAND ROOP MEIN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SURAKSHA TOOTI = ULCER', at: 's2+0.3', y: 560, size: 66 } },
  6: { bg: 'yellow', hero: { emoji: '💪', anim: 'bob' }, labels: [{ text: 'DHAATU GALAANE WALA ACID...', at: 0.2, until: 's2' }],
       stamp: { text: 'PHIR BHI SAFE!', at: 's2+0.3', size: 90 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
