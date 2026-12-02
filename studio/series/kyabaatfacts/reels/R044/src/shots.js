// ===== R044 · Shatranj ka janm India mein - Chaturanga (Kisne Banaya?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "KISNE BANAYA?", col: '#7B5E3B' };
const PHOTOS = { chess: 'proof_chess.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '♟️', anim: 'bob' }, card: true },
  2: { bg: 'sky', hero: { emoji: '📜', anim: 'pulse' }, labels: [{ text: '~6THI SADI · UTTAR BHARAT', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'CHATURANGA = SENA KE 4 ANG', at: 's2+0.2', y: 560, size: 62 } },
  3: { bg: 'yellow', hero: { emoji: ['🚶', '🐎', '🐘', '🛞'], anim: 'bob' }, labels: [{ text: 'PAIDAL · GHUDSAWAAR · HAATHI · RATH', at: 0.2, until: 's2', size: 42 }],
       stamp: { text: 'HAATHI → AAJ KA BISHOP!', at: 's2+0.6', y: 560, size: 66 },
       proof: { key: 'chess', at: 'end-3.8', len: 3.6, label: 'AAJ KA CHESS · ISI SE NIKLA', credit: 'Wilfredor · Wikimedia · CC0', focus: [0.5, 0.5], zoom: 1.3 } },
  4: { bg: 'night', hero: { emoji: '🗺️', anim: 'pulse' }, list: { items: ['🇮🇳 CHATURANGA', '🇮🇷 SHATRANJ', '🕌 ARAB DUNIYA', '🇪🇸 SPAIN → DUNIYA'], at: 0.5, gap: 0.8, y: 360 },
       kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🧐', anim: 'shake' }, labels: [{ text: 'ITIHAASKAARON MEIN BAHAS', at: 0.2, until: 's2' }],
       stamp: { text: 'SABSE PURAANE ZIKR: BHARAT', at: 's2+0.3', y: 560, size: 64 } },
  6: { bg: 'yellow', hero: { emoji: '♟️', anim: 'pulse' }, labels: [{ text: 'AGLI BAAR SHATRANJ KHELO...', at: 0.2, until: 's2' }],
       stamp: { text: '"YE KHEL HUMAARE YAHAN SE GAYA!"', at: 's2+0.3', size: 56 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
