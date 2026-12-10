// ===== R028 · Samosa India ka nahi, Central Asia se aaya (Khaane Ka Itihaas) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "KHAANE KA ITIHAAS", col: '#E24682' };
const PHOTOS = { samosa: 'proof_samosa.jpg', sambusa: 'proof_sambusa.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🥟', anim: 'bob' }, hero2: { emoji: '🗺️', at: 's2-0.6', anim: 'pulse' }, card: true },
  2: { bg: 'night', hero: { emoji: '📜', anim: 'pulse' }, labels: [{ text: '11VI SADI · IRAN · BEHAQI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NAAM: "SANBOSA"', at: 's2+0.2', y: 560, size: 80 },
       proof: { key: 'sambusa', at: 'end-4.0', len: 3.8, label: 'ASLI PHOTO · SAMBUSA', credit: 'Vipiak · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.5], zoom: 1.3 } },
  3: { bg: 'yellow', hero: { emoji: '🐫', anim: 'fly' }, labels: [{ text: 'BHARAT PAHUNCHA', at: 0.2, until: 's2' }], hero2: { emoji: '✍️', at: 's2', anim: 'shake' },
       list: { items: ['~1300 · AMIR KHUSRO', 'MAANS · GHEE · PYAAZ'], at: 's2+0.3', gap: 1.4, y: 560 } },
  4: { bg: 'night', hero: { emoji: '👑', anim: 'pulse' }, labels: [{ text: 'IBN BATTUTA · TUGHLAQ KA DARBAAR', at: 0.2, until: 's2', size: 44 }],
       hero2: { emoji: ['🥩', '🌰', '🥜'], at: 's2', anim: 'bob' }, stamp: { text: 'MEVE WAALA SAMOSA!', at: 's2+0.3', y: 560, size: 72 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🥔', anim: 'bob' }, labels: [{ text: 'AALOO KAB AAYA?', at: 0.2, until: 's2' }],
       stamp: { text: 'AALOO SAMOSA = BHARAT KA JUGAAD!', at: 's2+0.6', y: 520, size: 56 },
       proof: { key: 'samosa', at: 'end-3.8', len: 3.6, label: 'ASLI SAMOSA', credit: 'Xin Mei · Wikimedia · CC BY 2.0', focus: [0.5, 0.5], zoom: 1.3 } },
  6: { bg: 'yellow', hero: { emoji: ['☕', '🥟'], anim: 'bob' }, labels: [{ text: 'CHAI + SAMOSA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '"HAZAAR SAAL KA SAFAR!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
