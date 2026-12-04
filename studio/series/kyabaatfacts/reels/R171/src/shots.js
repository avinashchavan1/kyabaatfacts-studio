// ===== R171 · Pi kabhi khatam kyun nahi hota? (Numbers Ka Jaadu) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "NUMBERS KA JAADU", col: '#37474F' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'space', hero: { emoji: '🥧', anim: 'spin' }, card: true, big: { text: '3.14159265358979...', at: 's2', y: 720, size: 64, col: KB.Y, stroke: 12 } },
  2: { bg: 'space', hero: { emoji: '⭕', anim: 'spin' }, labels: [{ text: 'GHERA ÷ DIAMETER', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'HAMESHA ~3.14 = PI!', at: 's2+0.1', y: 560, size: 80 } },
  3: { bg: 'night', hero: { emoji: '✏️', anim: 'bob' }, labels: [{ text: '22/7 = SIRF KAREEB', at: 0.2, until: 's2', fill: KB.W }],
       big: [{ text: '22/7 = 3.142857...', at: 0.8, until: 's2', y: 645, size: 54, col: KB.W, stroke: 12 }, { text: 'PI = 3.141592...', at: 1.6, until: 's2', y: 725, size: 54, col: KB.Y, stroke: 12 }],
       stamp: { text: 'IRRATIONAL NUMBER!', at: 's2+0.3', y: 560, size: 80 } },
  4: { bg: 'space', hero: { emoji: '📜', anim: 'bob' }, hero2: { emoji: '♾️', at: 's2', anim: 'pulse' }, labels: [{ text: '1768 · LAMBERT KA PROOF', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'NA KHATAM, NA REPEAT!', at: 's2+0.3', y: 560, size: 76 }, kya: 's3' },
  5: { bg: 'tech', hero: { emoji: '💻', anim: 'shake' }, hero2: { emoji: '🚀', at: 's2', anim: 'fly' },
       counter: { from: 0, to: 314, unit: 'TRILLION DIGITS', at: 0.5, dur: 1.4, y: 560, until: 's2', col: KB.Y },
       stamp: { text: 'NASA: SIRF ~15 DIGITS!', at: 's2+0.3', y: 560, size: 76 } },
  6: { bg: 'space', hero: { emoji: '♾️', anim: 'pulse' }, labels: [{ text: 'PI KA AAKHIRI DIGIT?', at: 0.2, until: 's2' }],
       stamp: { text: 'KABHI KHATAM NAHI!', at: 's2+0.3', size: 86 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
