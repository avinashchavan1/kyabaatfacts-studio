// ===== R181 · Bread toast karne par brown kyun hoti hai? (Aisa Kyun?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AISA KYUN?", col: '#00897B' };
const PHOTOS = { toast: 'proof_toast.jpg', crust: 'proof_crust.jpg', indian: 'proof_indian.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'kitchen', hero: { emoji: '🍞', anim: 'shake' }, hero2: { emoji: '😋', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'kitchen', hero: ['🧬', '➕', '🍬'], hero2: { emoji: '🔥', at: 's2', anim: 'shake' }, labels: [{ text: 'AMINO ACID + SHAKKAR', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SATAH: BAHUT GARAM!', at: 's2+0.3', y: 560, size: 74 } },
  3: { bg: 'kitchen', proof: { key: 'toast', at: 0.3, len: 's2', label: 'ASLI · TOAST KA BHOORA RANG', credit: 'Rainer Z ... · Wikimedia · CC BY-SA 3.0', focus: [0.6, 0.5], zoom: 1.25, notes: [{ x: 0.3, y: 0.5, r: 0.13, at: 0.9, text: 'PEHLE', tx: 0.3, ty: 0.9 }, { x: 0.67, y: 0.45, r: 0.13, at: 1.8, text: 'TOAST KE BAAD', tx: 0.7, ty: 0.9 }] },
       hero: { emoji: '🍞', anim: 'bob' }, stamp: { text: 'MAILLARD REACTION!', at: 's2+0.1', y: 560, size: 80 }, kya: 's3' },
  4: { bg: 'kitchen', proof: { key: 'crust', at: 's2', len: 4.2, label: 'ASLI · BREAD KI PAPDI', credit: 'FranHogan · Wikimedia · CC BY-SA 4.0', focus: [0.4, 0.3], zoom: 1.35, notes: [{ x: 0.4, y: 0.2, r: 0.16, at: 1.2, text: 'BHOORI PAPDI = MAILLARD', tx: 0.6, ty: 0.88 }] },
       hero: { emoji: '🧪', anim: 'bob' }, labels: [{ text: 'LOUIS CAMILLE MAILLARD · 1912', at: 0.2, until: 's2', fill: KB.Y }] },
  5: { bg: 'kitchen', hero: { emoji: '🌡️', anim: 'pulse' }, hero2: { emoji: '♨️', at: 's2', anim: 'bob' }, big: { text: '140-165°C', at: 0.6, until: 's2', y: 560, size: 104, col: KB.W },
       stamp: { text: 'PAANI: SIRF 100°C!', at: 's2+0.4', y: 560, size: 84 } },
  6: { bg: 'kitchen', hero: { emoji: '⚠️', anim: 'pulse' }, hero2: { emoji: '🥇', at: 's2', anim: 'bob' }, labels: [{ text: 'ZYAADA KAALA = ZYAADA ACRYLAMIDE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SUNEHRA KAAFI HAI!', at: 's2+0.3', y: 560, size: 82 } },
  7: { bg: 'kitchen', proof: { key: 'indian', at: 0.3, len: 3.8, label: 'ASLI · TOAST (WEST BENGAL)', credit: 'Billjones94 · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.65], zoom: 1.3, notes: [{ x: 0.48, y: 0.78, r: 0.12, at: 1.2, text: 'SUNEHRE KINAARE', tx: 0.75, ty: 0.15 }] },
       hero: { emoji: '🍞', anim: 'bob' }, stamp: { text: 'JALNA NAHI, MAILLARD!', at: 'end-1.6', size: 76 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
