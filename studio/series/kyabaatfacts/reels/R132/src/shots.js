// ===== R132 · Tumhara dil roz lagbhag 1 lakh baar dhadakta hai (Sharir Ka Sach) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SHARIR KA SACH", col: '#D6336C' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '❤️', anim: 'pulse' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '💓', anim: 'pulse' }, labels: [{ text: '60–100 / MINUTE', at: 0.2, until: 's2', fill: KB.W }],
       counter: { from: 0, to: 100000, at: 's2+0.3', dur: 1.6, y: 560, col: KB.RED, size: 120 } },
  3: { bg: 'yellow', hero: { emoji: '🩸', anim: 'shake' }, big: { text: '~7,000 LITRE / DIN', at: 0.6, y: 560, size: 78, col: KB.RED, stroke: 10 } },
  4: { bg: 'yellow', hero: { emoji: '⏳', anim: 'bob' }, labels: [{ text: 'POORI ZINDAGI', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: '250 CRORE+!', at: 's2+0.2', y: 560, size: 120, col: KB.RED, stroke: 10 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '💪', anim: 'shake' }, labels: [{ text: 'KABHI CHHUTTI NAHI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'KASRAT · KHAANA · NEEND', at: 's2+0.3', y: 560, size: 66 } },
  6: { bg: 'yellow', hero: { emoji: '❤️', anim: 'pulse' }, labels: [{ text: 'YEH REEL DEKHTE-DEKHTE...', at: 0.2, until: 's2' }],
       stamp: { text: 'DARJANON DHADKANEIN!', at: 's2+0.3', size: 90 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
