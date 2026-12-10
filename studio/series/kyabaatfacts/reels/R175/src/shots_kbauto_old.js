// ===== R175 · Sapne zyaadatar bhool kyun jaate hain? (Dimaag Ka Khel) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DIMAAG KA KHEL", col: '#6A1B9A' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '💭', anim: 'pulse' }, hero2: { emoji: '🤔', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'night', hero: { emoji: '😴', anim: 'bob' }, hero2: { emoji: '📅', at: 's2', anim: 'bob' }, labels: [{ text: '~90 MIN KA CHAKKAR · REM', at: 0.2, until: 's2', fill: KB.W }],
       counter: { from: 0, to: 2, unit: 'SAPNE / HAFTA', at: 's2+0.3', dur: 1.0, y: 640, col: KB.Y, size: 90 } },
  3: { bg: 'space', hero: { emoji: '🧠', anim: 'pulse' }, hero2: { emoji: '🫥', at: 's2', anim: 'bob' }, labels: [{ text: 'NOREPINEPHRINE (NORADRENALINE)', at: 0.2, until: 's2', fill: KB.W, size: 46 }],
       stamp: { text: 'REM MEIN GAAYAB!', at: 's2+0.3', y: 560, size: 88 } },
  4: { bg: 'night', hero: { emoji: '🎬', anim: 'bob' }, hero2: { emoji: '⏺️', at: 's2', anim: 'pulse' }, labels: [{ text: 'PAKKI MEMORY MEIN SAVE?', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'RECORD DABAAYA HI NAHI!', at: 's2+0.3', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '⏰', anim: 'shake' }, hero2: { emoji: '📓', at: 's2', anim: 'bob', y: 1090, size: 200 }, labels: [{ text: 'SAPNE KE BEECH YA BAAD JAAGO', at: 0.2, until: 's2', fill: KB.W }],
       list: { items: ['AJEEB SAPNA', 'TEZ SAPNA', 'LIKHA HUA SAPNA'], at: 's2+0.3', gap: 0.6, y: 520 } },
  6: { bg: 'sky', hero: { emoji: '✍️', anim: 'bob' }, labels: [{ text: 'KAL KA SAPNA YAAD RAKHNA HAI?', at: 0.2, until: 's2' }],
       stamp: { text: 'JAAGTE HI LIKH DAALO!', at: 's2+0.3', size: 78 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
