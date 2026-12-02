// ===== R090 · King Cobra: duniya ka akela saanp jo ghonsla banata hai (Jaanwaron Ki Duniya) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "JAANWARON KI DUNIYA", col: '#58AA32' };
const PHOTOS = { cobra: 'proof_cobra.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sea', hero: { emoji: '🪺', anim: 'bob' }, hero2: { emoji: '🐍', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'sea', proof: { key: 'cobra', at: 0.3, len: 's2', label: 'ASLI · KING COBRA', credit: 'Hari Prasad · Wikimedia · CC BY-SA 2.0', focus: [0.57, 0.3], zoom: 1.3 },
       hero: { emoji: '📏', anim: 'pulse' }, big: { text: '5.6 METER TAK!', at: 's2', y: 520, size: 96, col: KB.Y, stroke: 10 } },
  3: { bg: 'sea', hero: { emoji: '🐍', anim: 'shake' }, labels: [{ text: "'OPHIOPHAGUS'", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '= SAANP KHAANE WALA!', at: 's2+0.2', y: 560, size: 80 } },
  4: { bg: 'sea', hero: { emoji: '🍂', anim: 'bob' }, labels: [{ text: 'SOOKHE PATTON KA GHONSLA', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🥚', at: 's2', anim: 'pulse' }, stamp: { text: '15-50 ANDE!', at: 's2+0.3', y: 560, size: 96 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🛡️', anim: 'pulse' }, labels: [{ text: 'ZABARDAST RAKHWAALI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'MIZORAM: ~1.5 M CHAUDA GHONSLA!', at: 's2+0.3', y: 560, size: 56 } },
  6: { bg: 'sea', hero: { emoji: '🐍', anim: 'bob' }, labels: [{ text: 'SABSE LAMBA ZEHREELA SAANP...', at: 0.2, until: 's2' }],
       stamp: { text: 'BACHCHON KA GHAR BANAATA!', at: 's2+0.3', size: 62 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
