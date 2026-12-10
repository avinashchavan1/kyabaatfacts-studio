// ===== R176 · Agar tumhe achanak Everest ki choti par pahuncha diya jaaye toh? (Agar Aisa Ho Toh?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AGAR AISA HO TOH?", col: '#E65100' };
const PHOTOS = { everest: 'proof_everest.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '🏔️', anim: 'bob' }, hero2: { emoji: '⏱️', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'sky', proof: { key: 'everest', at: 0.3, len: 's2+1.0', label: 'ASLI · MOUNT EVEREST', credit: 'Fabien1309 · Wikimedia · Public domain', focus: [0.49, 0.3], zoom: 1.5, notes: [{ x: 0.49, y: 0.16, r: 0.08, at: 1.2, text: 'YE HAI CHOTI · 8,849 m', tx: 0.42, ty: 0.75 }] },
       hero: { emoji: '🫁', anim: 'pulse' }, stamp: { text: 'OXYGEN DABAAV < 1/3!', at: 's2+1.1', y: 560, size: 76 } },
  3: { bg: 'night', hero: { emoji: '🧠', anim: 'pulse' }, labels: [{ text: 'TIME OF USEFUL CONSCIOUSNESS', at: 0.2, until: 's2', fill: KB.W, size: 46 }],
       big: { text: '~2.5 - 3 MINUTE!', at: 's2+0.2', y: 725, size: 84, col: KB.Y, stroke: 12 },
       stamp: { text: 'BAS ITNA HOSH!', at: 's2+1.4', y: 500, size: 72 }, kya: 's3' },
  4: { bg: 'sky', hero: { emoji: '😵‍💫', anim: 'shake' }, hero2: { emoji: '🧗', at: 's2', anim: 'bob' }, labels: [{ text: 'ULJHAN... PHIR BEHOSHI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'HAFTON KI ACCLIMATIZATION', at: 's2+0.3', y: 560, size: 64 } },
  5: { bg: 'night', hero: { emoji: '☠️', anim: 'pulse' }, hero2: { emoji: '🫁', at: 's2', anim: 'pulse' }, labels: [{ text: '8,000 m KE UPAR', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'DEATH ZONE!', at: 's2', y: 560, size: 100 } },
  6: { bg: 'sky', hero: { emoji: '🏔️', anim: 'bob' }, hero2: { emoji: '🐢', at: 's2', anim: 'bob' }, labels: [{ text: 'ACHANAK NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'DHEERE-DHEERE PAHUNCHO!', at: 's2+0.3', size: 74 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
