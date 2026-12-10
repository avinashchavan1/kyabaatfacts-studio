// ===== R029 · Kela ek berry hai, strawberry nahi! (Science Wala Sach) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SCIENCE WALA SACH", col: '#20B2A6' };
const PHOTOS = { straw: 'proof_straw.jpg', banana: 'proof_banana.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: ['🍌', '🍓'], anim: 'bob' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🌸', anim: 'pulse' }, labels: [{ text: 'BERRY = EK ANDASHAY + GOODA + BEEJ ANDAR', at: 0.2, until: 's2', size: 40 }],
       hero2: { emoji: '🍌', at: 's2', anim: 'bob' }, stamp: { text: 'KELA = BERRY ✓', at: 's2+0.2', y: 560, size: 80, col: KB.INK },
       proof: { key: 'banana', at: 'end-3.9', len: 3.7, label: 'ASLI KELA · ANDAR SE', credit: 'Mohanramus · Wikimedia · CC BY 4.0', focus: [0.5, 0.5], zoom: 1.4 } },
  3: { bg: 'yellow', hero: { emoji: ['🍇', '🍊', '🍅'], anim: 'bob' }, labels: [{ text: 'YE BHI BERRY!', at: 0.2, until: 's2+0.1', fill: KB.Y }],
       stamp: { text: 'TAMATAR BHI!', at: 's2+0.1', y: 620, size: 90 } },
  4: { bg: 'night', proof: { key: 'straw', at: 0.4, len: 's2+1.4', label: 'ASLI STRAWBERRY · CLOSE-UP', credit: 'atramos · Wikimedia · CC BY 2.0', focus: [0.5, 0.5], zoom: 1.7,
         notes: [{ x: 0.5, y: 0.5, r: 0.06, at: 1.2, text: 'BEEJ NAHI · FAL!', tx: 0.5, ty: 0.12 }] },
       hero: { emoji: '🍓', anim: 'pulse' }, counter: { to: 200, unit: 'CHHOTE FAL!', at: 's2+1.5', dur: 1.0, col: KB.Y, y: 640 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🍓', anim: 'shake' }, labels: [{ text: 'LAAL GOODA = PHOOL KA HISSA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ASLI BERRY NAHI!', at: 's2+0.2', y: 560, size: 80 } },
  6: { bg: 'yellow', hero: { emoji: '🍌', anim: 'pulse' }, labels: [{ text: 'AGLI BAAR KELA KHAAO...', at: 0.2, until: 's2' }],
       stamp: { text: '"WAAH, BERRY!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
