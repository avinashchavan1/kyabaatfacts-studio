// ===== R112 · USB banane wali team mein ek Indian - Ajay Bhatt (Kisne Banaya?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "KISNE BANAYA?", col: '#7B5E3B' };
const PHOTOS = { usb: 'proof_usb.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'tech', hero: { emoji: '💻', anim: 'shake' }, card: true },
  2: { bg: 'tech', hero: { emoji: '🇮🇳', anim: 'bob' }, hero2: { emoji: '🖥️', at: 's2+2.2' }, labels: [{ text: 'AJAY BHATT · VADODARA', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '1990 · INTEL', at: 's2+2.2', y: 560, size: 90 } },
  3: { bg: 'tech', hero: { emoji: '🖨️', anim: 'shake' }, hero2: { emoji: '🖱️', anim: 'bob', at: 's1+0.6' }, labels: [{ text: 'HAR CHEEZ KA ALAG PLUG', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'GADBAD!', at: 's2+0.3', y: 560, size: 100 } },
  4: { bg: 'tech', proof: { key: 'usb', at: 0.3, len: 's2+1', label: 'ASLI · USB PLUG', credit: 'George Shuklin · Wikimedia · Public domain', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '💻', anim: 'bob' }, stamp: { text: 'USB 1.0 · JAN 1996!', at: 's2+1', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'tech', hero: { emoji: '🆓', anim: 'pulse' }, labels: [{ text: 'ROYALTY: ZERO', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'SABKE LIYE FREE!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'tech', hero: { emoji: '💻', anim: 'bob' }, labels: [{ text: 'AGLI BAAR USB LAGAO...', at: 0.2, until: 's2' }],
       stamp: { text: 'VADODARA KO YAAD KARO!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
