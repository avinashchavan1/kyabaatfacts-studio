// ===== R018 · Bijli ek jagah do baar nahi girti? (Myth or Fact?) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "MYTH OR FACT?", col: '#FF4B3E' };
const PHOTOS = { l2014: 'proof_l2014.jpg', l2019: 'proof_l2019.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '⚡', anim: 'shake' }, card: true, stamp: { text: 'BILKUL GALAT!', at: 's2+0.1', y: 690, size: 76 } },
  2: { bg: 'night', hero: { emoji: '🏙️', anim: 'bob' }, labels: [{ text: 'EMPIRE STATE BUILDING', at: 0.2 }],
       counter: { to: 23, unit: 'BAAR / SAAL', at: 's2', dur: 1.3, col: KB.Y } },
  3: { bg: 'sky', hero: { emoji: ['🏢', '📡', '🌳'], anim: 'bob' }, labels: [{ text: 'LAMBI · NUKEELI · AKELI', at: 0.2, until: 's2+0.3', fill: KB.Y }],
       stamp: { text: 'BAAR-BAAR NISHANA!', at: 's2+0.3', y: 640, size: 72 } },
  4: { bg: 'night', proof: [
         { key: 'l2014', at: 0.3, len: 's2-0.1', label: 'ASLI · NASA PAD 39B · 2014', credit: 'NASA · public domain', focus: [0.45, 0.55], zoom: 1.3,
           notes: [{ x: 0.55, y: 0.38, r: 0.1, at: 0.9, text: 'TOWER PE BIJLI!', tx: 0.45, ty: 0.9 }] },
         { key: 'l2019', at: 's2', len: 's3-0.1', label: 'WAHI PAD · 2019 · PHIR SE!', credit: 'NASA · public domain', focus: [0.5, 0.4], zoom: 1.3,
           notes: [{ x: 0.54, y: 0.36, r: 0.1, at: 0.7, text: 'PHIR SE!', tx: 0.3, ty: 0.9 }] }], kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🧍', anim: 'shake' }, counter: { to: 7, unit: 'BAAR!', at: 0.8, dur: 1.2, y: 700, until: 's2' },
       labels: [{ text: 'GUINNESS RECORD', at: 0.2, until: 's2' }], hero2: { emoji: '⛈️', at: 's2', anim: 'bob' },
       stamp: { text: 'UNCHI JAGAH SE DOOR RAHO!', at: 's2+0.2', y: 470, size: 62, col: KB.INK } },
  6: { bg: 'night', hero: { emoji: '⚡', anim: 'pulse' }, hero2: { emoji: '🏙️', at: 's2', anim: 'shake' },
       labels: [{ text: 'DO BAAR NAHI GIRTI?', at: 0.2, until: 's2' }], stamp: { text: '"EMPIRE STATE SE POOCHO!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
