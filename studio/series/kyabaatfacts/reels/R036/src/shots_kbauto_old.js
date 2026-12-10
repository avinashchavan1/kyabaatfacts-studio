// ===== R036 · Sharks are older than trees (Jaanwaron Ki Duniya) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "JAANWARON KI DUNIYA", col: '#58AA32' };
const PHOTOS = { shark: 'proof_shark.jpg', fossil: 'proof_fossil.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sea', hero: { emoji: '🦈', anim: 'fly' }, hero2: { emoji: '🌳', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sea', hero: { emoji: '🦈', anim: 'fly' }, counter: { to: 45, unit: 'CRORE SAAL!', at: 0.6, dur: 1.3, col: KB.Y, until: 's2' },
       stamp: { text: 'PAKKA: ~42 CRORE SAAL', at: 's2+0.3', y: 560, size: 66 },
       proof: { key: 'shark', at: 'end-3.8', len: 3.6, label: 'ASLI SHARK', credit: 'Sharkcrew · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.5], zoom: 1.3 } },
  3: { bg: 'yellow', hero: { emoji: '🌲', anim: 'bob' }, labels: [{ text: 'PEHLA PED KAB?', at: 0.2, until: 's2' }],
       big: { text: '~38-39 CRORE SAAL', at: 's2', y: 640, size: 84, col: KB.INK },
       proof: { key: 'fossil', at: 'end-3.8', len: 3.6, label: 'ASLI FOSSIL', credit: 'Dominik Vogt · Wikimedia · CC BY-SA 3.0', focus: [0.37, 0.5], zoom: 1.5, notes: [{ x: 0.37, y: 0.5, r: 0.14, at: 0.4, text: 'SHARK KA DAANT!', tx: 0.5, ty: 0.14 }] } },
  4: { bg: 'sea', compare: { a: ['SHARK', 42], b: ['PED', 39], unit: 'CRORE SAAL', at: 0.4, y: 560, until: 's2' }, hero: { emoji: '🦈', anim: 'fly', size: 200, y: 1100 },
       hero2: { emoji: '🌿', at: 's2', anim: 'bob' }, stamp: { text: 'TAB SIRF CHHOTI KAAI!', at: 's2+0.2', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '☄️', anim: 'shake' }, labels: [{ text: 'KAI BAAR MAHAVINAASH', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: ['🦖', '🦈'], at: 's2', anim: 'bob' }, stamp: { text: 'DINOSAUR GAYE · SHARK BACHI!', at: 's2+0.4', y: 560, size: 60 } },
  6: { bg: 'sea', hero: { emoji: '🦈', anim: 'pulse' }, labels: [{ text: 'AAJ KI SHARK: ~19.5 CRORE SAAL', at: 0.2, until: 's2', size: 46 }],
       stamp: { text: '"SHARK PED SE PURANI!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
