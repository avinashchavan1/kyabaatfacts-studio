// ===== R170 · Samundar ke paani mein ghula hai karodon ton sona! (Samundar Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SAMUNDAR KE RAAZ", col: '#0277BD' };
const PHOTOS = { gold: 'proof_gold.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'ocean', hero: { emoji: '🌊', anim: 'bob' }, hero2: { emoji: '🪙', at: 's2', anim: 'spin' }, card: true },
  2: { bg: 'ocean', hero: { emoji: '📱', anim: 'bob' }, labels: [{ text: 'INTERNET PAR: ~2 CRORE TON?', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'PURAANA ANDAAZA!', at: 's2+0.3', y: 560, size: 88 } },
  3: { bg: 'sea', hero: { emoji: '🧪', anim: 'shake' }, labels: [{ text: '1988 KE BAAD · SAAF MEASUREMENTS', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: '~1000X ZYAADA THE!', at: 1.2, until: 's2', y: 690, size: 80, col: KB.Y, stroke: 12 },
       stamp: { text: 'SAMPLE MEIN GANDAGI!', at: 's2+0.3', y: 560, size: 76 } },
  4: { bg: 'ocean', proof: { key: 'gold', at: 0.3, len: 's2', label: 'ASLI · SONE KA DALA', credit: 'Robert M. Lavinsky · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.45], zoom: 1.4, notes: [{ x: 0.5, y: 0.45, r: 0.14, at: 1.2, text: 'ASLI SONA', tx: 0.5, ty: 0.85 }] },
       counter: { from: 0, to: 15000, unit: 'TON?', at: 's2+0.1', dur: 1.2, y: 700, until: 's3', col: KB.Y },
       hero: { emoji: '🌊', anim: 'bob' }, stamp: { text: '10 CRORE TON PAANI = 1 GRAM!', at: 's2+1.4', y: 510, size: 54 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '⚗️', anim: 'bob' }, hero2: { emoji: '🏳️', at: 's2', anim: 'shake' }, labels: [{ text: '1920s · FRITZ HABER KI KOSHISH', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'BAHUT KAM SONA!', at: 's2+0.3', y: 560, size: 90 } },
  6: { bg: 'ocean', hero: { emoji: '🌊', anim: 'bob' }, labels: [{ text: 'SONA GHULA TO HAI...', at: 0.2, until: 's2' }],
       stamp: { text: 'SASTA TAREEKA NAHI!', at: 's2+0.3', size: 84 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
