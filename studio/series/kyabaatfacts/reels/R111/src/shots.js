// ===== R111 · Samundar khaara kyun hai, nadiyaan meethi kyun? (Aisa Kyun?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AISA KYUN?", col: '#00897B' };
const PHOTOS = { delta: 'proof_delta.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'ocean', hero: { emoji: '🌊', anim: 'shake' }, card: true },
  2: { bg: 'ocean', hero: { emoji: '🌧️', anim: 'bob' }, labels: [{ text: 'BAARISH + CHATTAAN', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'KHANIJ GHUL GAYE!', at: 's2+0.3', y: 560, size: 80 } },
  3: { bg: 'ocean', proof: { key: 'delta', at: 0.3, len: 's2+1', label: 'ASLI · GANGA DELTA (NASA)', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🏞️', anim: 'bob' }, stamp: { text: 'NAYA PAANI = MEETHI', at: 's2+1', y: 560, size: 72 } },
  4: { bg: 'ocean', hero: { emoji: '☀️', anim: 'pulse' }, labels: [{ text: 'PAANI UDA, NAMAK RAHA', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'KARODON SAAL!', at: 's2+0.3', y: 560, size: 90 }, kya: 's3' },
  5: { bg: 'ocean', hero: { emoji: '🌋', anim: 'bob' }, labels: [{ text: 'GARAM JHARNE', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: '~3.5% NAMAK', at: 's2+0.3', y: 560, size: 120, col: KB.RED, stroke: 10 } },
  6: { bg: 'ocean', hero: { emoji: '🧂', anim: 'shake' }, labels: [{ text: 'NADI LAATI HAI...', at: 0.2, until: 's2' }],
       stamp: { text: 'SAMUNDAR RAKHTA HAI!', at: 's2+0.3', size: 76 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
