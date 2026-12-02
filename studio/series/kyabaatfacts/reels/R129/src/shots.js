// ===== R129 · Button 5,000 saal pehle Sindhu ghaati mein! (Kisne Banaya?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "KISNE BANAYA?", col: '#7B5E3B' };
const PHOTOS = { button: 'proof_button.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🔘', anim: 'shake' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '🐚', anim: 'bob' }, labels: [{ text: 'MOHENJO-DARO', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'SEEP + CHHED', at: 's2+0.3', y: 560, size: 100 } },
  3: { bg: 'sunset', hero: { emoji: '👕', anim: 'shake' }, labels: [{ text: 'KAPDE BAND KARNE? SHAAYAD NAHI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'SAJAAVAT!', at: 's2+0.3', y: 560, size: 110 } },
  4: { bg: 'sunset', hero: { emoji: '📿', anim: 'pulse' }, stamp: { text: 'BUTTON = GEHNA!', at: 0.6, y: 560, size: 96 }, kya: 's2',
       proof: { key: 'button', at: 's2+0.2', len: 3.8, label: 'ASLI · HARAPPA KE SEEP GEHNE', credit: 'Gary Todd · Wikimedia · CC0', focus: [0.5, 0.5], zoom: 1.2 } },
  5: { bg: 'sunset', hero: { emoji: '🧥', anim: 'bob' }, labels: [{ text: 'KAAJ WALE BUTTON: BAAD MEIN', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '"SABSE PURAANA" BADAL SAKTA', at: 's2+0.3', y: 560, size: 60 } },
  6: { bg: 'sunset', hero: { emoji: '👔', anim: 'bob' }, labels: [{ text: 'AGLI BAAR BUTTON LAGAO...', at: 0.2, until: 's2' }],
       stamp: { text: 'SINDHU GHAATI YAAD KARO!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
