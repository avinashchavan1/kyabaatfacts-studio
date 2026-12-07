// ===== R153 · Iceland mein machhar nahi the... phir 2025 mein mil gaye! (Ajeeb Duniya) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AJEEB DUNIYA", col: '#5C6BC0' };
const PHOTOS = { iceland: 'proof_iceland.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '🦟', anim: 'fly' }, hero2: { emoji: '😱', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🌍', anim: 'spin', y: 1130, size: 150 }, labels: [{ text: 'MACHHAR: LAGBHAG HAR JAGAH', at: 0.2, until: 's2', fill: KB.W }],
       list: { items: ['ANTARCTICA · NAHI', 'KUCH DWEEP · NAHI', 'ICELAND · NAHI!'], at: 's2', gap: 1.0, y: 560 } },
  3: { bg: 'night', hero: { emoji: '❄️', anim: 'spin' }, hero2: { emoji: '🧊', at: 's3', anim: 'shake' }, labels: [{ text: 'PAKKA NAHI PATA · EK THEORY', at: 0.2, until: 's2', fill: KB.W }],
       stamp: [{ text: 'JAMO · PIGHLO · JAMO!', at: 's2+0.3', until: 's3', y: 560, size: 76 }, { text: 'MACHHAR JAAGE... PHIR JAME', at: 's3+0.2', y: 560, size: 62 }] },
  4: { bg: 'sky', proof: { key: 'iceland', at: 0.3, len: 's2', label: 'ASLI · SARDI MEIN ICELAND (NASA)', credit: 'NASA · public domain', focus: [0.35, 0.5], zoom: 1.35, notes: [{ x: 0.28, y: 0.46, r: 0.06, at: 1.2, text: 'KJOS · YAHAN MILE', tx: 0.32, ty: 0.78 }] },
       hero: { emoji: '🔎', anim: 'pulse' }, labels: [{ text: 'OCT 2025 · KJOS', at: 's2', until: 's2+0.6', fill: KB.W }],
       counter: { from: 0, to: 3, unit: 'MACHHAR!', at: 's2+0.3', dur: 1.0, y: 620, col: KB.Y }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🚢', anim: 'bob' }, stamp: { text: 'SHAAYAD JAHAAZ SE AAYE', at: 's2+0.2', y: 560, size: 66 } },
  6: { bg: 'sky', hero: { emoji: '☀️', anim: 'spin' }, hero2: { emoji: '🤷', at: 's2', anim: 'bob' }, labels: [{ text: 'GARMI 2026 · 0 NAYE MACHHAR', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'RUKENGE? PATA NAHI!', at: 's2+0.3', y: 560, size: 78 } },
  7: { bg: 'sky', hero: { emoji: ['🦟', '🛏️'], anim: 'bob' }, labels: [{ text: 'ICELAND PHIR MACHHAR-FREE?', at: 0.2, until: 's2' }],
       stamp: { text: 'MACHHARDAANI READY!', at: 's2+0.3', size: 78 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
