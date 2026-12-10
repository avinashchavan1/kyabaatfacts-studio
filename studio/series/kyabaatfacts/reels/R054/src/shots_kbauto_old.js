// ===== R054 · Agar duniya ke saare log ek saath jump karein toh? (Agar Aisa Ho Toh?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AGAR AISA HO TOH?", col: '#E65100' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '🦘', anim: 'shake' }, hero2: { emoji: '🌍', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🏃', anim: 'bob' }, labels: [{ text: 'JUMP = DHARTI KO DHAKKA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NEWTON KA 3RA NIYAM!', at: 's2+0.6', y: 560, size: 72 } },
  3: { bg: 'space', hero: { emoji: '🌍', anim: 'pulse', size: 300 }, labels: [{ text: 'HUM SAB vs DHARTI', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '10 LAKH CRORE GUNA!', at: 's2+0.3', y: 600, size: 78, col: KB.Y, stroke: 10 } },
  4: { bg: 'space', hero: { emoji: '⚛️', anim: 'pulse' }, labels: [{ text: 'XKCD · RANDALL MUNROE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'EK ATOM SE BHI KAM!', at: 's2+0.3', y: 560, size: 78 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🌍', anim: 'bob' }, hero2: { emoji: '🚌', at: 's2', anim: 'fly' }, labels: [{ text: 'WAPAS APNI JAGAH', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ASLI PROBLEM: GHAR WAPSI!', at: 's2+0.6', y: 560, size: 64 } },
  6: { bg: 'sky', hero: { emoji: '🦘', anim: 'shake' }, labels: [{ text: 'JITNA MARZI JUMP KARO...', at: 0.2, until: 's2' }],
       stamp: { text: 'DHARTI KO PATA BHI NAHI!', at: 's2+0.3', size: 64 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
