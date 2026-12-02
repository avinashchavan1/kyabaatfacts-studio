// ===== R121 · Fibre optics ke pioneer: Narinder Singh Kapany (Kisne Banaya?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "KISNE BANAYA?", col: '#7B5E3B' };
const PHOTOS = { fibre: 'proof_fibre.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'tech', hero: { emoji: '🌐', anim: 'shake' }, card: true },
  2: { bg: 'tech', hero: { emoji: '🇮🇳', anim: 'bob' }, labels: [{ text: 'NARINDER SINGH KAPANY', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'MOGA · 1926', at: 's2+0.3', y: 560, size: 96 } },
  3: { bg: 'tech', proof: { key: 'fibre', at: 0.3, len: 's2+1', label: 'ASLI · OPTICAL FIBRE', credit: 'Sunmosk · Wikimedia · CC BY 4.0', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🔬', anim: 'bob' }, stamp: { text: 'NATURE · 1954', at: 's2+1', y: 560, size: 90 } },
  4: { bg: 'tech', hero: { emoji: '📰', anim: 'pulse' }, labels: [{ text: 'SCIENTIFIC AMERICAN · 1960', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '"FIBRE OPTICS"!', at: 's2+0.3', y: 560, size: 96 }, kya: 's3' },
  5: { bg: 'tech', hero: { emoji: '🏅', anim: 'shake' }, labels: [{ text: '"FATHER OF FIBRE OPTICS"', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'PADMA VIBHUSHAN · 2021', at: 's2+0.3', y: 560, size: 70 } },
  6: { bg: 'tech', hero: { emoji: '📱', anim: 'bob' }, labels: [{ text: 'HAR VIDEO = ROSHNI', at: 0.2, until: 's2' }],
       stamp: { text: 'PUNJAB KA PANNA!', at: 's2+0.3', size: 84 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
