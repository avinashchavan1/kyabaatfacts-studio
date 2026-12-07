// ===== R023 · Pyaaz kaatne pe aansu kyun aate hain? (Aisa Kyun?) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AISA KYUN?", col: '#00897B' };
const PHOTOS = { onion: 'proof_onion.jpg', cells: 'proof_cells.jpg', knife: 'proof_knife.jpg', gas: 'proof_gas.jpg', goggles: 'proof_goggles.jpg' };
const CLIPS = { cellsclip: { dir: 'clip_cellsclip', n: 72, fps: 12 } };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🧅', anim: 'bob' }, hero2: { emoji: '😭', at: 's2-0.6', anim: 'shake' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🧅', anim: 'pulse' }, labels: [{ text: 'KOSHIKAON MEIN SULFUR', at: 0.2, until: 's2' }],
       hero2: { emoji: '🔪', at: 's2', anim: 'shake' }, stamp: { text: 'KOSHIKAYEIN PHATI!', at: 's2+0.4', y: 560, size: 70 },
       proof: [{ key: 'cellsclip', at: 0.4, len: 's2', label: 'ASLI KOSHIKAYEIN · MICROSCOPE SE', credit: 'Gabe Classon · Wikimedia · CC0', focus: [0.45, 0.5], zoom: 1.3, notes: [{ x: 0.42, y: 0.42, r: 0.11, at: 1.2, text: 'EK KOSHIKA', tx: 0.45, ty: 0.92 }] },
              { key: 'knife', at: 's2', len: 4.2, label: 'CHAAKU CHALA!', credit: 'HungryHuy · Wikimedia · CC BY 2.0', focus: [0.62, 0.42], zoom: 1.3, notes: [{ x: 0.72, y: 0.45, r: 0.1, at: 0.8, text: 'YAHAN KOSHIKAYEIN PHATI', tx: 0.42, ty: 0.9 }] }] },
  3: { bg: 'night', hero: { emoji: '💨', anim: 'fly' }, labels: [{ text: 'DOOSRA ENZYME → GAS', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: 'PROPANETHIAL S-OXIDE', at: 's2+0.2', y: 600, size: 64, col: KB.Y },
       proof: { key: 'gas', at: 0.6, len: 3.8, label: 'YEH HAI WOH GAS (3D MODEL)', credit: 'Ben Mills · Wikimedia · public domain', focus: [0.7, 0.55], zoom: 1.2, notes: [{ x: 0.82, y: 0.59, r: 0.08, at: 1.2, text: 'SULFUR = JALAN', tx: 0.45, ty: 0.92 }] } },
  4: { bg: 'sky', hero: { emoji: '👀', anim: 'shake' }, hero2: { emoji: '😭', at: 's2', anim: 'pulse' },
       labels: [{ text: 'GAS → AANKHEIN', at: 0.2, until: 's2' }], stamp: { text: 'AANSU = SAFAAI!', at: 's2+0.3', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🔬', anim: 'bob' }, labels: [{ text: 'JAPAN KE SCIENTISTS NE KHOJA', at: 0.2, fill: KB.Y }],
       proof: [{ key: 'cells', at: 0.3, len: 3.7, label: 'PYAAZ KI KOSHIKAYEIN · PAAS SE', credit: 'loganrickert · Wikimedia · CC BY 2.0', focus: [0.5, 0.5], zoom: 1.4 }, { key: 'onion', at: 's2-0.2', len: 4.0, label: 'ASLI PYAAZ', credit: 'Daniel Paullll · Wikimedia · CC BY-SA 4.0', focus: [0.4, 0.62], zoom: 1.3  }] },
  6: { bg: 'yellow', hero: { emoji: ['🔪', '🥽'], anim: 'bob' }, labels: [{ text: 'TEZ CHAAKU · CHASHMA', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🧅', at: 's2', anim: 'shake' }, stamp: { text: '"PYAAZ KA KEMIKAL HAMLA!"', at: 's2+0.3' },
       proof: { key: 'goggles', at: 0.5, len: 's2', label: 'CHASHMA = NO AANSU', credit: 'Jacek Halicki · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.55], zoom: 1.15, notes: [{ x: 0.5, y: 0.6, r: 0.16, at: 0.9, text: 'GAS ROKE!', tx: 0.5, ty: 0.95 }] } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
