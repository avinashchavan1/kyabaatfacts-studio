// ===== R165 · Garam paani thande se jaldi jamta hai? (Mpemba) (Myth or Fact?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "MYTH OR FACT?", col: '#FF4B3E' };
const PHOTOS = { freezer: 'proof_freezer.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sea', hero: ['♨️', '🧊'], card: true },
  2: { bg: 'sea', hero: { emoji: '📜', anim: 'bob', y: 1080, size: 140 }, list: { items: ['ARASTU (ARISTOTLE)', 'FRANCIS BACON', 'DESCARTES'], times: [0.8, 's2', 's2+1.2'], y: 560 } },
  3: { bg: 'sea', proof: { key: 'freezer', at: 0.3, len: 's2', label: 'ASLI · GHAR KA FREEZER', credit: 'Philsacor · Wikimedia · CC0', focus: [0.45, 0.45], zoom: 1.35, notes: [{ x: 0.4, y: 0.5, r: 0.2, at: 1.2, text: 'MPEMBA NE BHI FRIDGE USE KIYA', tx: 0.5, ty: 0.85 }] },
       hero: { emoji: '🍦', anim: 'bob' }, labels: [{ text: '1963 · TANZANIA', at: 's2', fill: KB.Y }], stamp: { text: 'AISA KYUN?', at: 's2+1.2', y: 680, size: 100 } },
  4: { bg: 'sea', hero: { emoji: '🧪', anim: 'shake', y: 1080, size: 140 }, list: { items: ['25°C PAANI: DER SE', '~90°C PAANI: PEHLE!'], times: ['s2+0.6', 's2+2.2'], y: 600 },
       stamp: { text: 'MPEMBA EFFECT!', at: 's3-0.6', y: 450, size: 90 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🔍', anim: 'bob' }, labels: [{ text: '2016 · BURRIDGE & LINDEN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'THOS SABOOT NAHI!', at: 's2+0.3', y: 560, size: 90 } },
  6: { bg: 'sea', hero: { emoji: '💧', anim: 'pulse', y: 1080, size: 140 }, labels: [{ text: '2024 · CHHOTI BOONDEN', at: 0.2, until: 's2', fill: KB.Y }], list: { items: ['SUPERCOOLING', 'GHULI GAS', 'BARTAN'], times: ['s2', 's2+0.8', 's2+1.6'], y: 560 } },
  7: { bg: 'sea', hero: { emoji: '🤷', anim: 'bob' }, labels: [{ text: 'KABHI-KABHI, SHAAYAD...', at: 0.2, until: 's2' }],
       stamp: { text: 'PAKKA NAHI! BAHAS JAARI!', at: 's2+0.3', size: 70 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
