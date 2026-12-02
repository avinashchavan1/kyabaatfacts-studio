// ===== R124 · Jantar Mantar: pathar ki ghadi jo 2 second tak sahi time batati hai (Desh Ke Ajoobe) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DESH KE AJOOBE", col: '#F06E28' };
const PHOTOS = { samrat: 'proof_samrat.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '⏱️', anim: 'shake' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: 'SAMRAT YANTRA · JAIPUR', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'SAWAI JAI SINGH II', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'sunset', proof: { key: 'samrat', at: 0.3, len: 's2+1.5', label: 'ASLI · SAMRAT YANTRA', credit: 'Sujay25 · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '☀️', anim: 'pulse' }, stamp: { text: 'DHOOP-GHADI!', at: 's2+1.5', y: 560, size: 96 } },
  4: { bg: 'sunset', hero: { emoji: '📏', anim: 'shake' }, labels: [{ text: 'PARCHHAAIN TEZ CHALTI', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: '~2 SECOND!', at: 's2+0.3', y: 560, size: 120, col: KB.RED, stroke: 10 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🌫️', anim: 'bob' }, labels: [{ text: 'KINAARA THODA DHUNDHLA', at: 0.2, until: 's2' }],
       stamp: { text: 'UNESCO · 2010', at: 's2+0.3', y: 560, size: 96 } },
  6: { bg: 'sunset', hero: { emoji: '⏱️', anim: 'bob' }, labels: [{ text: '~300 SAAL PURAANI...', at: 0.2, until: 's2' }],
       stamp: { text: 'SURAJ SE TIME!', at: 's2+0.3', size: 90 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
