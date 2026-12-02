// ===== R030 · Dimaag sharir ki 20% energy kha jaata hai (Dimaag Ka Khel) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DIMAAG KA KHEL", col: '#6A1B9A' };
const PHOTOS = { neurons: 'proof_neurons.jpg', brain: 'proof_brain.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🧠', anim: 'pulse' }, card: true },
  2: { bg: 'sky', hero: { emoji: '⚖️', anim: 'bob' }, labels: [{ text: '70 KG INSAAN → ~1.4 KG DIMAAG', at: 0.2, until: 's2', size: 46 }],
       compare: { a: ['VAZAN', 2], b: ['ENERGY', 20], unit: '%', at: 's2', y: 600 },
       proof: { key: 'brain', at: 'end-3.9', len: 3.7, label: 'ASLI DIMAAG', credit: 'Edeh Sophia · Wikimedia · CC0', focus: [0.5, 0.5], zoom: 1.3 } },
  3: { bg: 'night', hero: { emoji: '⚡', anim: 'shake' }, labels: [{ text: 'ENERGY KAHAN JAATI HAI?', at: 0.2, until: 's2' }],
       stamp: { text: 'ARABON NEURON · SIGNAL!', at: 's2+0.2', y: 520, size: 64 },
       proof: { key: 'neurons', at: 's2+1.2', len: 3.8, label: 'ASLI NEURONS · MICROSCOPE SE', credit: 'NASA/JSC · NASA · public domain', focus: [0.5, 0.5], zoom: 1.4 } },
  4: { bg: 'sky', hero: { emoji: '😴', anim: 'bob' }, labels: [{ text: 'AARAAM MEIN BHI?', at: 0.2, until: 's2' }],
       counter: { to: 20, unit: '% OXYGEN!', at: 's2', dur: 1.2, col: KB.Y }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '💪', anim: 'pulse' }, labels: [{ text: 'INSAAN KI SABSE BADI TAAKAT', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🍛', at: 's2', anim: 'bob' }, stamp: { text: 'PET BHARA HONA CHAHIYE!', at: 's2+0.3', y: 560, size: 66 } },
  6: { bg: 'yellow', hero: { emoji: '🧠', anim: 'shake' }, labels: [{ text: '"DIMAAG MAT KHAAO!"', at: 0.2, until: 's2' }],
       stamp: { text: '"DIMAAG KHUD SABSE ZYADA KHAATA HAI!"', at: 's2+0.3', size: 54 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
