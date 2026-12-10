// ===== R142 · Rani Lakshmibai: 1857 ki sherni (Itihaas Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ITIHAAS KE RAAZ", col: '#C47832' };
const PHOTOS = { fort: 'proof_fort.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🗡️', anim: 'shake' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '👧', anim: 'bob' }, labels: [{ text: 'MANIKARNIKA · VARANASI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '1828 YA 1835?', at: 's2+0.3', y: 560, size: 96 } },
  3: { bg: 'sunset', proof: { key: 'fort', at: 0.3, len: 's2+1.5', label: 'ASLI · JHANSI KA KILA', credit: 'Bangakhiladi · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '👑', anim: 'bob' }, stamp: { text: 'GOD LIYA BETA: NAAMANZOOR', at: 's2+1.5', y: 560, size: 62 } },
  4: { bg: 'sunset', hero: { emoji: '📜', anim: 'shake' }, labels: [{ text: 'DOCTRINE OF LAPSE · 1854', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'HAAR NAHI MAANI!', at: 's2+0.3', y: 560, size: 90 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🐎', anim: 'shake' }, labels: [{ text: '1857 KA VIDROH', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'GWALIOR · JUNE 1858', at: 's2+0.3', y: 560, size: 80 } },
  6: { bg: 'sunset', hero: { emoji: '🗡️', anim: 'bob' }, labels: [{ text: '"MAIN APNI JHANSI NAHI DOONGI"', at: 0.2, until: 's2' }],
       stamp: { text: 'AAKHRI SAANS TAK!', at: 's2+0.3', size: 84 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
