// ===== R082 · Aryabhata ne 1,500 saal pehle bataya ki dharti ghoomti hai (Antriksh) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ANTRIKSH", col: '#6E50F0' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'space', hero: { emoji: '✨', anim: 'pulse' }, hero2: { emoji: '🌍', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'space', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'AARYABHAT · ~499 CE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: "SIRF 23 SAAL · 'AARYABHATIYA'", at: 's2+0.3', y: 560, size: 60 } },
  3: { bg: 'space', hero: { emoji: '🌍', anim: 'pulse' }, labels: [{ text: 'DHARTI APNI DHURI PE GHOOMTI', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🛶', at: 's2', anim: 'fly' }, stamp: { text: 'KINAARE KE PED PEECHHE!', at: 's2+0.6', y: 560, size: 64 } },
  4: { bg: 'night', hero: { emoji: '⭕', anim: 'pulse' }, big: { text: 'π ≈ 3.1416', at: 's2', y: 520, size: 120, col: KB.Y, stroke: 10 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🛰️', anim: 'fly' }, big: { text: '1975', at: 0.4, until: 's2', y: 520, size: 120, col: KB.Y, stroke: 10 },
       stamp: { text: "PEHLA SATELLITE: 'AARYABHAT'", at: 's2+0.2', y: 560, size: 60 } },
  6: { bg: 'space', hero: { emoji: '🌌', anim: 'pulse' }, labels: [{ text: 'TAARE GHOOMTE DIKHEIN...', at: 0.2, until: 's2' }],
       stamp: { text: 'DHARTI GHOOM RAHI HAI!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
