// ===== R148 · ₹10 ke sikke: kai design, sab asli! (Paise Ki Kahani) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "PAISE KI KAHANI", col: '#289650' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: ['🪙', '🪙'], anim: 'spin' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '🪙', anim: 'spin', y: 1130, size: 170 }, labels: [{ text: 'PEHLA ₹10 SIKKA · 2005', at: 0.2, until: 's2', fill: KB.W }],
       list: { items: ['2005 · PEHLA DESIGN', '2008 · LINES WALA', '2011 · ₹ NISHAAN'], at: 's2', gap: 1.2, y: 560 } },
  3: { bg: 'night', hero: { emoji: '📱', anim: 'shake' }, hero2: { emoji: '🙅', at: 's2', anim: 'shake' }, labels: [{ text: 'AFWAAH: "YE NAKLI HAI!"', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'DUKAANDAAR: "NAHI LENGE"', at: 's2+0.3', y: 560, size: 62 } },
  4: { bg: 'sunset', hero: { emoji: '🏦', anim: 'pulse' }, labels: [{ text: 'RBI · JAN 2018', at: 0.2, until: 's2', fill: KB.W }],
       counter: { from: 1, to: 14, unit: 'DESIGN', at: 's2', dur: 1.4, y: 720, col: KB.Y, until: 's2+2.4' },
       stamp: { text: 'SAB LEGAL TENDER!', at: 's2+2.4', y: 560, size: 88 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🏦', anim: 'bob' }, hero2: { emoji: '👆', at: 's2', anim: 'pulse' }, labels: [{ text: 'HAR BRANCH MEIN LO!', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '2019 · CHHOOKAR PEHCHAANO', at: 's2+0.3', y: 560, size: 62 } },
  6: { bg: 'yellow', hero: { emoji: '🪙', anim: 'spin' }, labels: [{ text: '"YE SIKKA NAKLI HAI"?', at: 0.2, until: 's2' }],
       stamp: { text: 'RBI: YE ASLI HAI!', at: 's2+0.3', size: 90 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
