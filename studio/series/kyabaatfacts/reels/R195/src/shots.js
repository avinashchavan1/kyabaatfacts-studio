// ===== R195 · Gorilla saamne tha, phir bhi aadhe logon ko nahi dikha! (Dimaag Ka Khel) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DIMAAG KA KHEL", col: '#6A1B9A' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '🦍', anim: 'bob' }, hero2: { emoji: '🙈', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'night', hero: ['🏀', '🏀'], labels: [{ text: '1999 · SIMONS & CHABRIS', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { from: 0, to: 15, unit: 'PASS?', at: 's2+0.6', dur: 2.6, y: 560, col: KB.Y, size: 110 } },
  3: { bg: 'night', hero: { emoji: '🏀', anim: 'bob' }, hero2: { emoji: '🦍', at: 's2', anim: 'fly' }, labels: [{ text: 'VIDEO KE BEECH MEIN...', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GORILLA SUIT!', at: 's2+0.2', y: 560, size: 100 } },
  4: { bg: 'night', hero: { emoji: '🙈', anim: 'pulse' }, big: { text: '~50% NE NAHI DEKHA!', at: 's2+0.4', y: 560, size: 84, col: KB.Y }, kya: 's3' },
  5: { bg: 'tech', hero: { emoji: '🧠', anim: 'pulse' }, labels: [{ text: 'INATTENTIONAL BLINDNESS', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DHYAAN = SPOTLIGHT', at: 's2+0.6', y: 560, size: 84 } },
  6: { bg: 'tech', hero: { emoji: '🩻', anim: 'bob' }, labels: [{ text: 'EXPERTS BHI!', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '48x BADA GORILLA', at: 's3', y: 560, size: 84 }, counter: { from: 0, to: 83, unit: '% NE MISS KIYA', at: 's3+1.0', dur: 1.3, y: 720, col: KB.Y, size: 84 } },
  7: { bg: 'night', hero: { emoji: '🦍', anim: 'bob' }, labels: [{ text: '"SAAMNE HI TOH THA!"', at: 0.2, until: 's2' }],
       stamp: { text: 'GORILLA BHI SAAMNE THA!', at: 's2+0.3', size: 74 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
