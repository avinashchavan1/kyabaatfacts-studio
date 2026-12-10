// ===== R193 · Singapore mein chewing gum bechna mana hai (Ajeeb Duniya) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AJEEB DUNIYA", col: '#5C6BC0' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🍬', anim: 'shake' }, hero2: { emoji: '🚫', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '🛃', anim: 'bob' }, labels: [{ text: '3 JAN 1992', at: 0.2, fill: KB.Y }],
       list: { items: ['IMPORT: BAND', 'BIKRI: BAND'], times: [1.4, 2.6], y: 640 } },
  3: { bg: 'tech', hero: { emoji: '🛗', anim: 'bob' }, hero2: { emoji: '🚇', at: 's2-1.5', anim: 'shake' }, labels: [{ text: 'LIFT BUTTON · CHAABI KA CHHED', at: 0.2, until: 's2-1.5', fill: KB.Y }],
       stamp: { text: 'TRAIN DOOR SENSOR!', at: 's2-1.4', y: 560, size: 80 } },
  4: { bg: 'sunset', hero: { emoji: '😮', anim: 'pulse' }, labels: [{ text: 'TWIST...', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['CHABAANA: MANA NAHI', 'LAANA: MANA', 'BECHNA: MANA'], times: ['s2', 's2+1.6', 's2+2.4'], y: 450 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🦷', anim: 'bob' }, hero2: { emoji: '💊', at: 's2', anim: 'pulse' }, labels: [{ text: '2004 · CHHOOT', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DOCTOR / PHARMACIST SE', at: 's2+1.0', y: 560, size: 66 } },
  6: { bg: 'yellow', hero: { emoji: '🎤', anim: 'bob' }, hero2: { emoji: '🍌', at: 's2', anim: 'shake' }, labels: [{ text: 'CREATIVITY RUKEGI?', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '"TRY A BANANA!"', at: 's2+1.6', y: 560, size: 96 } },
  7: { bg: 'sunset', hero: { emoji: '🍬', anim: 'bob' }, labels: [{ text: 'CHABAANA MANA NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'BECHNA MANA HAI!', at: 's2+0.3', size: 90 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
