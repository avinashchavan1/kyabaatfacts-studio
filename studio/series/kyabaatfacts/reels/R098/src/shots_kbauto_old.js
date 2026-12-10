// ===== R098 · Zero kisne diya? Brahmagupta ke niyam (Kisne Banaya?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "KISNE BANAYA?", col: '#7B5E3B' };
const PHOTOS = { bakhshali: 'proof_bakhshali.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', big: { text: '0', at: 0.1, y: 1000, size: 360, col: KB.INK }, card: true },
  2: { bg: 'yellow', hero: { emoji: '🪨', anim: 'bob' }, labels: [{ text: 'BABYLON · MAYA', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: "SIRF 'KHAALI JAGAH'", at: 's2+0.3', y: 560, size: 76 } },
  3: { bg: 'yellow', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'BRAHMAGUPTA · 628', at: 0.2, until: 's2', fill: KB.W }],
       list: { items: ['N + 0 = N', 'N × 0 = 0'], at: 's2', gap: 1.4, y: 420 } },
  4: { bg: 'yellow', proof: { key: 'bakhshali', at: 0.4, len: 's2+1', label: 'BAKHSHALI PAANDULIPI', credit: 'National Geographic · Wikimedia · Public domain', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '⚫', anim: 'pulse' }, stamp: { text: '3RI-4THI SADI?', at: 's2+1', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '⚖️', anim: 'bob' }, labels: [{ text: 'TAAREEKH PE BAHAS', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: '• → 0', at: 's2+0.2', y: 560, size: 150, col: KB.RED } },
  6: { bg: 'yellow', big: { text: '0', at: 0.1, y: 1000, size: 360, col: KB.INK }, labels: [{ text: 'JAB BHI ZERO DEKHO...', at: 0.2, until: 's2' }],
       stamp: { text: 'BHARAT KA TOHFA!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
