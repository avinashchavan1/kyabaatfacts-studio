// ===== R158 · Duniya ke sabse lambe railway platforms mein: Hubballi, 1,507 m (Duniya Ke Record) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DUNIYA KE RECORD", col: '#B8860B' };
const PHOTOS = { station: 'proof_station.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: ['🚆', '💨'], card: true },
  2: { bg: 'sky', proof: { key: 'station', at: 0.3, len: 's2+0.4', label: 'ASLI · HUBBALLI (PURANI PHOTO)', credit: 'Deepak Patil · Wikimedia · CC BY-SA 3.0', focus: [0.4, 0.35], zoom: 1.4, notes: [{ x: 0.4, y: 0.42, r: 0.12, at: 1.2, text: 'PLATFORM AAGE TAK...', tx: 0.6, ty: 0.75 }] },
       hero: { emoji: '🚉', anim: 'bob' }, counter: { from: 0, to: 1507, unit: 'METRE', at: 's2+0.4', y: 640, size: 110 } },
  3: { bg: 'sky', hero: { emoji: '🏆', anim: 'pulse' }, labels: [{ text: 'MARCH 2023', at: 0.2, fill: KB.Y }],
       stamp: { text: 'GUINNESS RECORD!', at: 1.4, y: 600, size: 96 } },
  4: { bg: 'sky', hero: { emoji: '🏃', anim: 'fly' }, hero2: { emoji: '⏱️', at: 's2', anim: 'pulse' },
       big: { text: '400 M TRACK × ~4', at: 0.8, until: 's2', y: 600, size: 84, col: KB.W, stroke: 14 },
       stamp: { text: '~18 MINUTE PAIDAL!', at: 's2+0.4', y: 600, size: 84 }, kya: 's3' },
  5: { bg: 'sky', hero: ['🚆', '🚆'], labels: [{ text: 'PLATFORM 1 + 8 = EK HI!', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DO TRAINS EK SAATH!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'sky', hero: { emoji: '🥈', anim: 'bob' }, compare: { a: ['HUBBALLI', 1507], b: ['GORAKHPUR', 1366], at: 0.6, until: 's2', unit: 'M', y: 560 },
       stamp: { text: 'AB NUMBER 2!', at: 's2+0.3', y: 560, size: 100 } },
  7: { bg: 'sky', hero: { emoji: '😅', anim: 'shake' }, labels: [{ text: 'TRAIN CHHOOTNE WAALI HO...', at: 0.2, until: 's2' }],
       stamp: { text: 'AAKHRI SIRA NAHI!', at: 's2+0.3', size: 84 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
