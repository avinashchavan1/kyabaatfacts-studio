// ===== R145 · Konark mein chumbak tha? (Myth or Fact?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "MYTH OR FACT?", col: '#FF4B3E' };
const PHOTOS = { konark: 'proof_konark.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'ocean', hero: { emoji: '🧲', anim: 'shake' }, card: true },
  2: { bg: 'ocean', hero: { emoji: '🧭', anim: 'shake' }, labels: [{ text: 'KAHAANI: ~52 TON CHUMBAK', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'COMPASS GADBAD!', at: 's2+0.3', y: 560, size: 90 } },
  3: { bg: 'ocean', hero: { emoji: '🌊', anim: 'bob' }, labels: [{ text: 'CHUMBAK NIKAALA → MANDIR GIRA?', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'KAHAANIYAN BHI ALAG!', at: 's2+0.3', y: 560, size: 78 } },
  4: { bg: 'ocean', hero: { emoji: '📜', anim: 'pulse' }, stamp: { text: 'KOI RECORD NAHI!', at: 0.8, y: 560, size: 100 }, kya: 's2' },
  5: { bg: 'ocean', hero: { emoji: '⚖️', anim: 'bob' }, labels: [{ text: '52 TON? 53 TON?', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'KINVADANTI KI NISHAANI', at: 's2+0.3', y: 560, size: 70 } },
  6: { bg: 'ocean', proof: { key: 'konark', at: 0.3, len: 's2+1', label: 'ASLI · KONARK SURYA MANDIR', credit: 'Subhrajyoti07 · Wikimedia · CC BY-SA 4.0', focus: [0.55, 0.58], zoom: 1.4, notes: [{ x: 0.6, y: 0.6, r: 0.12, at: 1.2, shape: 'box', text: 'PATTHAR KI NAKKASHI', tx: 0.5, ty: 0.14 }] },
       hero: { emoji: '🛞', anim: 'bob' }, stamp: { text: 'ASLI JAADU: PATTHAR KI KALA!', at: 's2+1', y: 560, size: 60 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
