// ===== R118 · Hampi: kabhi duniya ke sabse bade shehron mein se ek (Itihaas Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ITIHAAS KE RAAZ", col: '#C47832' };
const PHOTOS = { chariot: 'proof_chariot.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🛕', anim: 'shake' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: 'VIJAYANAGARA', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'HAMPI, KARNATAKA', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'sunset', hero: { emoji: '🌍', anim: 'shake' }, labels: [{ text: '~1500', at: 0.2, until: 1.6, fill: KB.W }],
       stamp: { text: 'NO. 2 · BEIJING KE BAAD!', at: 1.8, y: 560, size: 70 } },
  4: { bg: 'sunset', hero: { emoji: '👥', anim: 'pulse' }, labels: [{ text: 'VIDESHI YAATRIYON KA ANDAAZA', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '~5 LAAKH LOG!', at: 's2+0.3', y: 560, size: 96 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '⚔️', anim: 'shake' }, labels: [{ text: 'TALIKOTA · 1565', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'SHEHAR TABAAH', at: 's2+0.3', y: 560, size: 90 } },
  6: { bg: 'sunset', proof: { key: 'chariot', at: 0.3, len: 's2+1', label: 'ASLI · HAMPI', credit: 'Ram Nagesh Thota · Wikimedia · CC BY-SA 4.0', focus: [0.6, 0.55], zoom: 1.25, notes: [{ x: 0.52, y: 0.69, r: 0.07, at: 1.0, text: 'PATTHAR KA RATH', tx: 0.3, ty: 0.12 }] },
       hero: { emoji: '🪨', anim: 'bob' }, stamp: { text: 'UNESCO · 1986', at: 's2+1', y: 560, size: 90 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
