// ===== R052 · Kaagaz ko 42 baar modo toh chand tak pahunch jaaye! (Numbers Ka Jaadu) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "NUMBERS KA JAADU", col: '#37474F' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'space', hero: { emoji: '📄', anim: 'shake' }, hero2: { emoji: '🌕', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '📄', anim: 'bob' }, big: { text: '0.1 MM', at: 0.4, until: 's2', y: 520, size: 120, col: KB.RED },
       stamp: { text: 'HAR FOLD = DOUBLE!', at: 's2+0.2', y: 560, size: 80 } },
  3: { bg: 'sky', hero: { emoji: '🚀', anim: 'fly' },
       list: { items: ['10 FOLD → ~10 CM', '20 FOLD → ~105 M (QUTUB SE UNCHA)', '30 FOLD → ~107 KM (SPACE!)'], at: 0.3, gap: 2.2, y: 380 } },
  4: { bg: 'space', hero: { emoji: '🌕', anim: 'pulse' }, counter: { to: 439805, unit: 'KM · 42 FOLD', at: 0.4, dur: 2.0, y: 470, col: KB.Y },
       big: { text: 'CHAAND: 3,84,400 KM', at: 's2', y: 600, size: 64, col: '#fff', stroke: 10 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🧻', anim: 'bob' }, labels: [{ text: 'ASLI RECORD · 2002', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { to: 12, unit: 'FOLD!', at: 0.6, dur: 1.0, y: 620, until: 's2', col: KB.RED },
       stamp: { text: '1.2 KM LAMBA TOILET PAPER!', at: 's2+0.3', y: 560, size: 60 } },
  6: { bg: 'space', hero: { emoji: '📈', anim: 'pulse' }, hero2: { emoji: '🌕', at: 's2', anim: 'pulse' }, labels: [{ text: 'DOUBLING KA JAADU', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '42 KADAM = CHAAND!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
