// ===== R166 · Razia Sultan: Delhi ki pehli mahila sultan (Itihaas Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ITIHAAS KE RAAZ", col: '#C47832' };
const PHOTOS = { coin: 'proof_coin.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '👑', anim: 'pulse' }, hero2: { emoji: '🪙', at: 's2', anim: 'spin' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '🏰', anim: 'bob' }, labels: [{ text: '1231 · DELHI RAZIA KE HAATH', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'WAARIS? (KAHA JAATA HAI)', at: 's2+0.3', y: 560, size: 64 } },
  3: { bg: 'sunset', hero: { emoji: '🗡️', anim: 'shake' }, hero2: { emoji: '📣', at: 's2', anim: 'pulse' },
       labels: [{ text: 'SAUTELA BHAI RAJA · SAAZISH!', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NOV 1236 · GADDI PAR!', at: 's2+1.4', y: 560, size: 78 } },
  4: { bg: 'sunset', proof: { key: 'coin', at: 0.3, len: 's2+0.6', label: 'ASLI · RAZIA KA SIKKA', credit: 'Drnsreedhar at English Wikipedia · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.5], zoom: 1.3, notes: [{ x: 0.75, y: 0.5, r: 0.22, at: 1.3, text: 'RAZIA KE NAAM KA SIKKA', tx: 0.5, ty: 0.92 }] },
       hero: { emoji: '👑', anim: 'pulse' }, stamp: { text: 'SULTANA NAHI, SULTAN!', at: 's2+0.6', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🪙', anim: 'spin', y: 1080, size: 140 }, hero2: { emoji: '🐘', at: 's2', anim: 'bob', y: 1080, size: 140 }, labels: [{ text: '1237-38 · SIKKON PAR SIRF RAZIA', at: 0.2, until: 's2', fill: KB.Y }], list: { items: ['PARDA CHHODA', 'CHOGA + TOPI', 'HAATHI PAR SAWAARI'], times: ['s2', 's2+1.2', 's2+2.6'], y: 560 } },
  6: { bg: 'night', hero: { emoji: '⚔️', anim: 'shake' }, labels: [{ text: 'TURK AMEER NARAAZ', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'APRIL 1240 · GADDI GAYI', at: 's2+0.3', y: 560, size: 72 } },
  7: { bg: 'sunset', hero: { emoji: '👑', anim: 'pulse' }, labels: [{ text: '4 SAAL SE KAM...', at: 0.2, until: 's2' }],
       stamp: { text: 'HAMESHA: SULTAN RAZIA!', at: 's2+0.3', size: 76 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
