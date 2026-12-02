// ===== R105 · Shani Shingnapur: jahan gharon mein darwaze nahi (Desh Ke Ajoobe) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DESH KE AJOOBE", col: '#F06E28' };
const PHOTOS = { shani: 'proof_shani.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🏠', anim: 'shake' }, card: true },
  2: { bg: 'sunset', proof: { key: 'shani', at: 0.3, len: 's2+1', label: 'ASLI · SHANI SHINGNAPUR', credit: 'K.Venkataramana · Wikimedia · CC0', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🛕', anim: 'bob' }, labels: [{ text: 'AHMEDNAGAR, MAHARASHTRA', at: 's2+1', fill: KB.Y }] },
  3: { bg: 'sunset', hero: { emoji: '🔓', anim: 'shake' }, labels: [{ text: 'SHANI DEV KI RAKSHA (MAANYATA)', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NA DARWAZE, NA TAALE!', at: 's2+0.3', y: 560, size: 72 } },
  4: { bg: 'sunset', hero: { emoji: '🏦', anim: 'pulse' }, labels: [{ text: 'UCO BANK · 2011', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '"LOCKLESS" BRANCH!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '⚖️', anim: 'bob' }, labels: [{ text: 'ZERO CRIME? POORA SACH NAHI', at: 0.2, until: 's2', fill: KB.P }],
       stamp: { text: 'KUCH CHORIYAN HUI', at: 's2+0.3', y: 560, size: 76 } },
  6: { bg: 'sunset', hero: { emoji: '🤝', anim: 'bob' }, labels: [{ text: 'BINA DARWAZON KA GAANV', at: 0.2, until: 's2' }],
       stamp: { text: 'BHAROSA!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
