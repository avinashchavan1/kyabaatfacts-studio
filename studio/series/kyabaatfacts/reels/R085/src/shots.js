// ===== R085 · Gaana dimaag mein atak kyun jaata hai? (earworm) (Dimaag Ka Khel) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DIMAAG KA KHEL", col: '#6A1B9A' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '🎵', anim: 'shake' }, hero2: { emoji: '🍬', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'night', hero: { emoji: '🐛', anim: 'bob' }, labels: [{ text: "'EARWORM' = KAAN KA KEEDA", at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🧠', at: 's2', anim: 'pulse' }, stamp: { text: 'APNE AAP BAJTA SANGEET!', at: 's2+0.3', y: 560, size: 64 } },
  3: { bg: 'night', hero: { emoji: '🔁', anim: 'pulse' }, list: { items: ['CHHOTA', 'SEEDHA', 'BAAR-BAAR', 'JAANA-PEHCHAANA'], at: 0.4, gap: 1.0, y: 360 } },
  4: { bg: 'night', hero: { emoji: '🍬', anim: 'shake' }, labels: [{ text: 'READING UNIVERSITY · 2015', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1/3 KAM BAJA!', at: 's2+0.3', y: 560, size: 96 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🤐', anim: 'bob' }, labels: [{ text: "'MAN MEIN GUNGUNAANA' BUSY", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GAANA RUK GAYA!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'night', hero: { emoji: '🎧', anim: 'bob' }, labels: [{ text: 'GAANA NA NIKLE?', at: 0.2, until: 's2' }],
       stamp: { text: 'CHEWING GUM TRY KARO!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
