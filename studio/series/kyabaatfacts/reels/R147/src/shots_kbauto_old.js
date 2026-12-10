// ===== R147 · Heera aur pencil ka graphite: dono sirf carbon! (Science Wala Sach) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SCIENCE WALA SACH", col: '#20B2A6' };
const PHOTOS = { pair: 'proof_pair.jpg', graphite: 'proof_graphite.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: ['💎', '✏️'], anim: 'pulse' }, card: true },
  2: { bg: 'tech', proof: { key: 'pair', at: 0.3, len: 's2+1.2', label: 'ASLI · HEERA + GRAPHITE', credit: 'Robert M. Lavinsky · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.5], zoom: 1.25, notes: [{ x: 0.27, y: 0.62, r: 0.2, at: 1.0, text: 'HEERA', tx: 0.25, ty: 0.18 }, { x: 0.74, y: 0.5, r: 0.22, at: 2.2, text: 'GRAPHITE', tx: 0.74, ty: 0.92 }] },
       hero: { emoji: '⚛️', anim: 'spin' },
       stamp: { text: 'EK CARBON, ALAG JAAL!', at: 's2+1.3', y: 560, size: 72 } },
  3: { bg: 'night', hero: { emoji: '💎', anim: 'pulse' }, labels: [{ text: '1 ATOM = 4 PAKAD · 3D JAAL', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'SABSE SAKHT MINERAL!', at: 's2+0.3', y: 560, size: 74 } },
  4: { bg: 'tech', proof: { key: 'graphite', at: 0.3, len: 's2', label: 'ASLI · GRAPHITE (PATTHAR PAR)', credit: 'Robert M. Lavinsky · Wikimedia · CC BY-SA 3.0', focus: [0.6, 0.4], zoom: 1.5, notes: [{ x: 0.69, y: 0.43, r: 0.1, at: 1.3, text: 'CHAMAKTI PARTEIN', tx: 0.45, ty: 0.86 }] },
       hero: { emoji: '✏️', anim: 'shake' }, hero2: { emoji: '📝', at: 's2', anim: 'bob' },
       stamp: { text: 'PARTEIN FISALTI HAIN!', at: 's2+0.2', y: 560, size: 74 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🌍', anim: 'bob' }, counter: { from: 150, to: 200, unit: 'KM NEECHE', at: 1.0, dur: 1.6, y: 600, col: KB.Y, until: 's2' },
       stamp: { text: 'UPAR: GRAPHITE STHIR', at: 's2+0.3', y: 560, size: 70 } },
  6: { bg: 'yellow', hero: { emoji: '✏️', anim: 'bob' }, labels: [{ text: 'PENCIL "LEAD" MEIN LEAD?', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'NAHI! GRAPHITE + MITTI', at: 's2+0.3', y: 560, size: 70 } },
  7: { bg: 'yellow', hero: { emoji: ['✏️', '💎'], anim: 'pulse' }, labels: [{ text: 'AGLI BAAR LIKHO TOH...', at: 0.2, until: 's2' }],
       stamp: { text: 'YE BHI CARBON!', at: 's2+0.3', size: 92 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
