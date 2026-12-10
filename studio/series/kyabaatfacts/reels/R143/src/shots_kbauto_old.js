// ===== R143 · Dinosaurs aur insaan saath rehte the? (Myth or Fact?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "MYTH OR FACT?", col: '#FF4B3E' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'jungle', hero: { emoji: '🦖', anim: 'shake' }, card: true },
  2: { bg: 'jungle', hero: { emoji: '☄️', anim: 'shake' }, labels: [{ text: '~6.6 KAROD SAAL PEHLE', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'ASTEROID!', at: 's2+0.3', y: 560, size: 110 } },
  3: { bg: 'jungle', hero: { emoji: '🧍', anim: 'bob' }, big: { text: '~3 LAAKH SAAL', at: 0.6, y: 560, size: 90, col: KB.RED, stroke: 10 } },
  4: { bg: 'jungle', hero: { emoji: '🕛', anim: 'pulse' }, labels: [{ text: 'POORA SAMAY = 1 DIN', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'INSAAN: AAKHRI ~6 MINUTE!', at: 's2+0.3', y: 560, size: 64 }, kya: 's3' },
  5: { bg: 'jungle', hero: { emoji: '🐦', anim: 'shake' }, hero2: { emoji: '🐁', at: 's2', anim: 'bob' }, labels: [{ text: 'PAKSHI = ZINDA DINOSAUR!', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'HAMAARE POORVAJ BHI THE', at: 's2+0.3', y: 560, size: 66 } },
  6: { bg: 'jungle', hero: { emoji: '🐦', anim: 'bob' }, labels: [{ text: 'T-REX SE MULAAKAAT? NAHI', at: 0.2, until: 's2' }],
       stamp: { text: 'BALCONY PE RISHTEDAAR!', at: 's2+0.3', size: 70 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
