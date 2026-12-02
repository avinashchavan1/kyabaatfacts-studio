// ===== R089 · Agar tum bina spacesuit ke space mein chale jao toh? (Agar Aisa Ho Toh?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AGAR AISA HO TOH?", col: '#E65100' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'space', hero: { emoji: '👨‍🚀', anim: 'bob' }, hero2: { emoji: '💥', at: 's2-0.4', anim: 'shake' }, card: true },
  2: { bg: 'space', hero: { emoji: '🫥', anim: 'pulse' }, labels: [{ text: 'SPACE = VACUUM, HAWA NAHI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DIMAAG TAK OXYGEN NAHI!', at: 's2+0.3', y: 560, size: 66 } },
  3: { bg: 'space', hero: { emoji: '⏱️', anim: 'shake' }, big: { text: '10-15 SECOND', at: 0.4, until: 's2', y: 470, size: 92, col: KB.Y, stroke: 10 },
       hero2: { emoji: '😵', at: 's2', anim: 'shake' }, stamp: { text: 'BEHOSH!', at: 's2+0.2', y: 560, size: 100 } },
  4: { bg: 'space', hero: { emoji: '🎈', anim: 'pulse' }, labels: [{ text: 'KHAAL MAZBOOT HAI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'FOOLEGA, FATEGA NAHI!', at: 's2+0.3', y: 560, size: 74 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🧪', anim: 'bob' }, labels: [{ text: 'NASA · 1960s · VACUUM CHAMBER', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '~30 SEC MEIN HAWA WAPAS: THEEK!', at: 's2+0.3', y: 560, size: 54 } },
  6: { bg: 'space', hero: { emoji: '🫁', anim: 'pulse' }, labels: [{ text: 'ASLI KHATRA...', at: 0.2, until: 's2' }],
       stamp: { text: 'HAWA KHATAM, SECONDS MEIN!', at: 's2+0.3', size: 62 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
