// ===== R083 · Bhutan sirf GDP nahi, khushi bhi naapta hai (Ajeeb Duniya) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AJEEB DUNIYA", col: '#5C6BC0' };
const PHOTOS = { dzong: 'proof_dzong.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '📈', anim: 'shake' }, hero2: { emoji: '😊', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sky', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: 'CHAUTHE RAJA · 1970s', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KHUSHI > GDP!', at: 's2+0.6', y: 560, size: 96 } },
  3: { bg: 'sky', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'BHUTAN KA SAMVIDHAAN · 2008', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KHUSHI = SARKAAR KA LAKSHYA', at: 's2+0.3', y: 560, size: 58 } },
  4: { bg: 'sky', proof: { key: 'dzong', at: 0.3, len: 's2', label: 'ASLI · BHUTAN', credit: 'Bernard Gagnon · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '📋', anim: 'pulse' }, list: { items: ['SEHAT · PADHAAI', 'SAMAY · SAMAAJ', 'PARYAAVARAN ...'], at: 's2', gap: 0.7, y: 380 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '⚖️', anim: 'bob' }, labels: [{ text: 'GDP BHI NAAPTA HAI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KHUSHI BHI TAULI JAATI!', at: 's2+0.3', y: 560, size: 66 } },
  6: { bg: 'sky', hero: { emoji: '🇧🇹', anim: 'pulse' }, labels: [{ text: 'DESH KAISA CHAL RAHA?', at: 0.2, until: 's2' }],
       stamp: { text: 'LOG KHUSH HAIN?', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
