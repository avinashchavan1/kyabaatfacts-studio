// ===== R127 · Shivaji Maharaj ne samundar ke beech kila kaise banaya? (Sindhudurg) (Itihaas Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ITIHAAS KE RAAZ", col: '#C47832' };
const PHOTOS = { fort: 'proof_fort.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'ocean', hero: { emoji: '🌊', anim: 'shake' }, card: true },
  2: { bg: 'ocean', proof: { key: 'fort', at: 0.3, len: 's2+1', label: 'ASLI · SINDHUDURG', credit: 'Aparnavenugopal · Wikimedia · CC BY 3.0', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🏝️', anim: 'bob' }, stamp: { text: '25 NOV 1664', at: 's2+1', y: 560, size: 96 } },
  3: { bg: 'ocean', hero: { emoji: '⚓', anim: 'shake' }, labels: [{ text: 'KONKAN KI RAKSHA', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'VIDESHI TAAKATON KO ROKO!', at: 's2+0.3', y: 560, size: 62 } },
  4: { bg: 'ocean', hero: { emoji: '🔥', anim: 'pulse' }, labels: [{ text: 'PATTHAR + PIGHLA SEESA', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'LEHREIN BHI NA TODEIN!', at: 's2+0.3', y: 560, size: 68 }, kya: 's3' },
  5: { bg: 'ocean', hero: { emoji: '✋', anim: 'bob' }, labels: [{ text: 'HIROJI INDULKAR · 1667', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'HAATH-PAIR KE NISHAAN', at: 's2+0.3', y: 560, size: 70 } },
  6: { bg: 'ocean', hero: { emoji: '🌊', anim: 'bob' }, labels: [{ text: 'UNESCO · 2025', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'MARATHA MILITARY LANDSCAPES!', at: 's2+0.3', size: 56 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
