// ===== R173 · Ek shehar jahan 2 mahine suraj nahi ugta (Utqiagvik) (Ajeeb Duniya) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AJEEB DUNIYA", col: '#5C6BC0' };
const PHOTOS = { utq: 'proof_utq.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '🌑', anim: 'pulse' }, hero2: { emoji: '🏘️', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'night', proof: { key: 'utq', at: 0.3, len: 's2+1.2', label: 'ASLI · UTQIAGVIK, ALASKA', credit: 'Andrei from New York City/Juneau · Wikimedia · CC BY 2.0', focus: [0.5, 0.55], zoom: 1.35, notes: [{ x: 0.62, y: 0.55, r: 0.1, at: 1.3, text: 'USA KA SABSE UTTARI SHEHAR', tx: 0.5, ty: 0.85 }] },
       hero: { emoji: '🧭', anim: 'spin' }, stamp: { text: '2016 TAK: BARROW', at: 's2+1.3', y: 560, size: 84 } },
  3: { bg: 'sunset', hero: { emoji: '🌅', anim: 'bob' }, hero2: { emoji: '🌑', at: 's2', anim: 'pulse' }, labels: [{ text: '~18 NOVEMBER · SURAJ DOOBA', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '~23 JANUARY TAK NAHI!', at: 's2+0.3', y: 560, size: 76 } },
  4: { bg: 'night', hero: { emoji: '🌌', anim: 'pulse' },
       counter: { from: 0, to: 66, unit: 'DIN', at: 0.4, dur: 1.4, y: 700, col: KB.Y, size: 120 },
       stamp: { text: 'POLAR NIGHT!', at: 's2+0.1', y: 470, size: 96 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🌆', anim: 'bob' }, labels: [{ text: 'SURAJ HORIZON KE THEEK NEECHE', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '~6 GHANTE HALKI ROSHNI', at: 's2+0.3', y: 560, size: 70 } },
  6: { bg: 'sky', hero: { emoji: '☀️', anim: 'spin' }, labels: [{ text: 'GARMIYON MEIN ULTA!', at: 0.2, until: 's2', fill: KB.W }],
       counter: { from: 0, to: 83, unit: 'DIN', at: 's2', dur: 1.2, y: 700, col: KB.Y, size: 110 },
       stamp: { text: 'SURAJ DOOBTA HI NAHI!', at: 's2+1.4', y: 520, size: 70 } },
  7: { bg: 'night', hero: { emoji: '🌙', anim: 'bob' }, hero2: { emoji: '😴', at: 's2', anim: 'bob' }, labels: [{ text: 'GOOD MORNING...?', at: 0.2, until: 's2' }],
       stamp: { text: '2 MAHINE BAAD SUNRISE!', at: 's2+0.3', size: 74 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
