// ===== R152 · Scinde Dawk: Asia ka pehla postage stamp (1852) (Bharat Ka Pehla) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "BHARAT KA PEHLA", col: '#C2185B' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '✉️', anim: 'fly' }, hero2: { emoji: '🔴', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '📜', anim: 'bob' }, hero2: { emoji: '🐫', at: 's2', anim: 'bob' }, labels: [{ text: '1840 · PENNY BLACK (DUNIYA KA PEHLA)', at: 0.2, until: 's2', fill: KB.W, size: 46 }],
       stamp: { text: '+12 SAAL · SINDH!', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'sunset', hero: { emoji: ['🐎', '🐫'], anim: 'fly' }, labels: [{ text: 'SINDH · 1850s', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'DOORI KUCH BHI · EK RATE!', at: 's2+1.2', y: 560, size: 62 } },
  4: { bg: 'sunset', hero: { emoji: '📮', anim: 'pulse' }, labels: [{ text: '1 JULY 1852', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'ASIA KA PEHLA STAMP!', at: 's2+0.2', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🕯️', anim: 'shake' }, labels: [{ text: 'KEEMAT: ½ ANNA', at: 0.2, until: 's2', fill: KB.W }],
       hero2: { emoji: '📄', at: 's3', anim: 'bob' },
       stamp: [{ text: 'LAAL MOM TOOT-TA THA!', at: 's2+0.1', until: 's3', y: 560, size: 68 }, { text: 'PHIR SAFED · PHIR NEELA', at: 's3+0.2', y: 560, size: 68 }] },
  6: { bg: 'night', hero: { emoji: '💎', anim: 'pulse' }, hero2: { emoji: '🗺️', at: 's3', anim: 'bob' }, labels: [{ text: 'SIRF 1854 TAK', at: 0.2, until: 's2', fill: KB.W }],
       stamp: [{ text: 'AAJ BAHUT RARE!', at: 's2+0.2', until: 's3', y: 560, size: 84 }, { text: 'SINDH AAJ PAKISTAN MEIN', at: 's3+0.2', y: 560, size: 62 }] },
  7: { bg: 'sunset', hero: { emoji: '🔴', anim: 'pulse' }, labels: [{ text: 'ASIA KA PEHLA STAMP...', at: 0.2, until: 's2' }],
       stamp: { text: 'LAAL MOM KA TUKDA!', at: 's2+0.3', size: 80 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
