// ===== R133 · Rajendra Chola: the Indian king whose navy crossed the sea (Itihaas Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ITIHAAS KE RAAZ", col: '#C47832' };
const PHOTOS = { temple: 'proof_temple.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'ocean', hero: { emoji: '🌊', anim: 'shake' }, card: true },
  2: { bg: 'ocean', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: 'RAJENDRA CHOLA I', at: 0.2, fill: KB.W }] },
  3: { bg: 'ocean', hero: { emoji: '🗺️', anim: 'bob' }, labels: [{ text: '1025 · SRIVIJAYA', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'SUMATRA · MALAYA', at: 's2+0.3', y: 560, size: 90 } },
  4: { bg: 'ocean', hero: { emoji: '🧭', anim: 'shake' }, labels: [{ text: 'KYUN? PAKKA NAHI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'INDIA ⇄ CHINA VYAPAAR!', at: 's2+0.3', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'ocean', hero: { emoji: '🏞️', anim: 'bob' }, labels: [{ text: 'GANGA TAK SENA', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'GANGAIKONDA CHOLAPURAM', at: 's2+0.3', y: 560, size: 64 } },
  6: { bg: 'ocean', proof: { key: 'temple', at: 0.3, len: 's2+1', label: 'ASLI · GANGAIKONDA CHOLAPURAM', credit: 'Ranjithpk0302 · Wikimedia · CC BY-SA 3.0', focus: [0.61, 0.62], zoom: 1.6, notes: [{ x: 0.615, y: 0.6, r: 0.1, at: 1.0, text: 'RAJENDRA KA MANDIR', tx: 0.72, ty: 0.2 }] },
       hero: { emoji: '🛕', anim: 'bob' }, stamp: { text: 'ZAMEEN + SAMUNDAR KA RAJA!', at: 's2+1', y: 560, size: 62 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
