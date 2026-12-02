// ===== R140 · Konark ke pahiye: kya ye ghadi hain? (Desh Ke Ajoobe) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DESH KE AJOOBE", col: '#F06E28' };
const PHOTOS = { wheel: 'proof_wheel.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🛞', anim: 'shake' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '☀️', anim: 'pulse' }, labels: [{ text: 'KONARK · 13VI SADI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'SURYA DEV KA RATH!', at: 's2+0.3', y: 560, size: 80 } },
  3: { bg: 'sunset', proof: { key: 'wheel', at: 0.3, len: 's2+1.5', label: 'ASLI · KONARK KA PAHIYA', credit: 'Ankur Panchbudhe · Wikimedia · CC BY 2.0', focus: [0.6, 0.48], zoom: 1.3, notes: [{ x: 0.56, y: 0.47, r: 0.07, at: 1.2, text: 'AXLE', tx: 0.2, ty: 0.15 }] },
       hero: { emoji: '🛞', anim: 'bob' }, stamp: { text: '24 PAHIYE · 8+8 TEELIYAN', at: 's2+1.5', y: 560, size: 66 } },
  4: { bg: 'sunset', hero: { emoji: '🕰️', anim: 'shake' }, labels: [{ text: 'PARCHHAAIN PADHO', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'DHOOP-GHADI JAISA!', at: 's2+0.3', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🤔', anim: 'bob' }, labels: [{ text: 'KITNE PAHIYE? SROT ALAG', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'GHADI BANAANA THA? SAABIT NAHI', at: 's2+0.3', y: 560, size: 54 } },
  6: { bg: 'sunset', hero: { emoji: '🏅', anim: 'bob' }, labels: [{ text: 'UNESCO · 1984', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'PATTHAR MEIN KAMAAL!', at: 's2+0.3', size: 80 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
