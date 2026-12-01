// ===== R035 · Agar suraj achanak bujh jaaye toh? 8 minute tak pata hi nahi chalega (Agar Aisa Ho Toh?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AGAR AISA HO TOH?", col: '#E65100' };
const PHOTOS = { sun: 'proof_sun.jpg', earth: 'proof_earth.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'space', hero: { emoji: '☀️', anim: 'pulse' }, hero2: { emoji: '🌑', at: 's2-0.7', anim: 'shake' }, card: true },
  2: { bg: 'space', hero: { emoji: '☀️', anim: 'pulse' }, labels: [{ text: 'ROSHNI KA SAFAR', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '8 MIN 20 SEC', at: 0.9, until: 's2', y: 640, size: 100, col: KB.Y },
       proof: { key: 'sun', at: 's2-0.1', len: 4.0, label: 'ASLI SURAJ · NASA SDO', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.2,
                notes: [{ x: 0.5, y: 0.5, r: 0.3, at: 1.0, text: 'YE 8 MINUTE PURANA HAI!', tx: 0.5, ty: 0.92 }] } },
  3: { bg: 'space', hero: { emoji: '🌍', anim: 'spin' }, labels: [{ text: 'GRAVITY BHI ROSHNI KI RAFTAAR SE', at: 0.2, until: 's2', size: 44 }],
       stamp: { text: '8 MINUTE TAK GHOOMTI RAHEGI!', at: 's2+0.6', y: 560, size: 60 } },
  4: { bg: 'space', hero: { emoji: '🌍', anim: 'fly' }, labels: [{ text: 'PHIR?', at: 0.2, until: 's2' }],
       proof: { key: 'earth', at: 0.6, len: 's2+0.5', label: 'ASLI DHARTI · APOLLO 8', credit: 'NASA · public domain', focus: [0.6, 0.48], zoom: 1.6, notes: [{ x: 0.6, y: 0.48, r: 0.1, at: 0.9, text: 'HUMAARI DHARTI', tx: 0.4, ty: 0.15 }] },
       stamp: { text: 'SEEDHI LINE MEIN... ANTARIKSH!', at: 's2+0.6', y: 520, size: 60 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🥶', anim: 'shake' }, labels: [{ text: 'KUCH HI DINON MEIN 0°C SE NEECHE', at: 0.2, until: 's2', size: 44 }],
       hero2: { emoji: '🌱', at: 's2', anim: 'bob' }, stamp: { text: 'KHAANE KI CHAIN PE ASAR!', at: 's2+0.6', y: 560, size: 64 } },
  6: { bg: 'yellow', hero: { emoji: '😌', anim: 'bob' }, labels: [{ text: 'SURAJ AADHI UMAR PE HAI', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '☀️', at: 's2', anim: 'pulse' }, stamp: { text: '"8 MINUTE KA SAFAR!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
