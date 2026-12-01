// ===== R021 · Kohinoor: India se London tak ka safar (Itihaas Ke Raaz) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ITIHAAS KE RAAZ", col: '#C47832' };
const PHOTOS = { golconda: 'proof_golconda.jpg', replica: 'proof_replica.jpg', tower: 'proof_tower.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '💎', anim: 'pulse' }, hero2: { emoji: '🇬🇧', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '⛰️', anim: 'bob' }, labels: [{ text: 'KAHAN SE NIKLA? PAKKA NAHI PATA', at: 0.2, until: 's2', size: 46 }, { text: 'SHAYAD GOLCONDA', at: 's2+0.2', fill: KB.Y }],
       proof: { key: 'golconda', at: 's2+0.4', len: 4.0, label: 'ASLI PHOTO · GOLCONDA', credit: 'Bernard Gagnon · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.5], zoom: 1.3 } },
  3: { bg: 'night', hero: { emoji: '⚔️', anim: 'shake' }, labels: [{ text: '1739 · NADIR SHAH', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🏔️', at: 's2', anim: 'pulse' }, stamp: { text: 'KOH-E-NOOR = ROSHNI KA PAHAAD', at: 's2+0.5', y: 520, size: 56 } },
  4: { bg: 'sky', hero: { emoji: '🐎', anim: 'fly' }, labels: [{ text: 'AFGHAN SHASAK', at: 0.2, until: 's2' }, { text: '1813 · MAHARAJA RANJIT SINGH, LAHORE', at: 's2+0.1', fill: KB.Y, size: 46 }],
       hero2: { emoji: '👑', at: 's2', anim: 'pulse' } },
  5: { bg: 'night', hero: { emoji: '📜', anim: 'pulse', size: 200, y: 1090 }, labels: [{ text: '1849 · SANDHI, ARTICLE III', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '"RANI KO SAUNPA JAAYEGA"', at: 1.6, until: 's2', y: 620, size: 60 },
       proof: { key: 'replica', at: 's2-0.1', len: 's3-0.1', label: 'REPLICA · ASLI JAISA', credit: 'aiva. · Wikimedia · CC BY 2.0', focus: [0.5, 0.5], zoom: 1.3 },
       compare: { a: ['PEHLE', 186], b: ['AB', 105.6], unit: 'CARAT', at: 's2+0.3', y: 540 }, kya: 's3' },
  6: { bg: 'sky', proof: { key: 'tower', at: 0.3, len: 's2', label: 'TOWER OF LONDON', credit: 'Dietmar Rabich · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🏰', anim: 'bob' }, hero2: { emoji: '🇮🇳', at: 's2', anim: 'pulse' }, stamp: { text: '"YE HUMARA HAI!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
