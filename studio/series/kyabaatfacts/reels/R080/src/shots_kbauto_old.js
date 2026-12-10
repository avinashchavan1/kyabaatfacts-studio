// ===== R080 · Machhar kuch logon ko zyada kyun kaatte hain? (Aisa Kyun?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AISA KYUN?", col: '#00897B' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '🦟', anim: 'shake' }, hero2: { emoji: '👃', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'night', hero: { emoji: '🔬', anim: 'bob' }, labels: [{ text: 'ROCKEFELLER UNIVERSITY · 2022', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KHAAL KI GANDH KA TEST', at: 's2+0.3', y: 560, size: 70 } },
  3: { bg: 'night', hero: { emoji: '🧲', anim: 'shake' }, labels: [{ text: "'MACHHAR MAGNET' LOG", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'CARBOXYLIC ACID ZYAADA!', at: 's2+0.3', y: 560, size: 64 } },
  4: { bg: 'night', hero: { emoji: '⏳', anim: 'pulse' }, labels: [{ text: 'SAALON TAK WAISA HI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'MAGNET HO, TOH MAGNET HI!', at: 's2+0.3', y: 560, size: 62 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🦠', anim: 'bob' }, labels: [{ text: 'BACTERIA + KHAAL KA TEL', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'RISHTA HAI, SABOOT ABHI NAHI', at: 's2+0.3', y: 560, size: 58 } },
  6: { bg: 'night', hero: { emoji: '🦟', anim: 'shake' }, labels: [{ text: 'MACHHAR TUMSE PYAAR KARTE?', at: 0.2, until: 's2' }],
       stamp: { text: 'KHAAL KI KEMISTRY!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
