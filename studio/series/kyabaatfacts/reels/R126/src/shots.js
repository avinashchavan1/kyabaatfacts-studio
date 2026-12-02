// ===== R126 · Ek cell mein 2 meter lamba DNA! (Sharir Ka Sach) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SHARIR KA SACH", col: '#D6336C' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'tech', hero: { emoji: '🧬', anim: 'shake' }, card: true },
  2: { bg: 'tech', hero: { emoji: '📖', anim: 'bob' }, labels: [{ text: 'SHAREER KI KITAAB', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '~6 ARAB AKSHAR', at: 's2+0.3', y: 560, size: 100, col: KB.RED, stroke: 10 } },
  3: { bg: 'tech', hero: { emoji: '🔬', anim: 'bob' }, labels: [{ text: 'KHEENCHO = ~2 METRE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '5–10 MICROMETRE MEIN!', at: 's2+0.3', y: 560, size: 70 } },
  4: { bg: 'tech', hero: { emoji: '🧵', anim: 'shake' }, labels: [{ text: 'MODO, LAPETO, PHIR LAPETO', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'CHHOTI REELON PAR!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'tech', hero: { emoji: '☀️', anim: 'pulse' }, labels: [{ text: 'POORE SHAREER KA DNA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SURAJ TAK, KAI BAAR!', at: 's2+0.3', y: 560, size: 76 } },
  6: { bg: 'tech', hero: { emoji: '🧬', anim: 'bob' }, labels: [{ text: 'HAR CHHOTI KOSHIKA MEIN...', at: 0.2, until: 's2' }],
       stamp: { text: '2 METRE KA TUM!', at: 's2+0.3', size: 90 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
