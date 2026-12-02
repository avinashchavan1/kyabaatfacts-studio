// ===== R144 · Chanakya vs Nanda: one insult that changed history (Itihaas Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ITIHAAS KE RAAZ", col: '#C47832' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '👑', anim: 'shake' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '😤', anim: 'shake' }, labels: [{ text: 'NAND RAJA · MAGADH', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'CHANAKYA KI KASAM!', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'sunset', hero: { emoji: '🧑‍🎓', anim: 'bob' }, labels: [{ text: 'CHANDRAGUPTA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SIKHAAYA + SENA', at: 's2+0.3', y: 560, size: 90 } },
  4: { bg: 'sunset', hero: { emoji: '🗺️', anim: 'pulse' }, labels: [{ text: '~321 BCE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'MAURYA SAAMRAAJYA!', at: 's2+0.3', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'BAAD KI KATHAAYEIN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PAKKA DARJ: BAHUT KAM', at: 's2+0.3', y: 560, size: 72 } },
  6: { bg: 'sunset', hero: { emoji: '🧠', anim: 'bob' }, labels: [{ text: 'CHANDRAGUPTA: ASLI ITIHAAS', at: 0.2, until: 's2' }],
       stamp: { text: '2,300 SAAL BAAD BHI!', at: 's2+0.3', size: 76 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
