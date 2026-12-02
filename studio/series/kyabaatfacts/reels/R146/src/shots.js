// ===== R146 · Bajirao: the general who, it's said, never lost a battle (Itihaas Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ITIHAAS KE RAAZ", col: '#C47832' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🐎', anim: 'shake' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '🚩', anim: 'bob' }, labels: [{ text: 'PESHWA · 1720', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SIRF ~20 SAAL KE!', at: 's2+0.3', y: 560, size: 90 } },
  3: { bg: 'sunset', hero: { emoji: '⚔️', anim: 'shake' }, labels: [{ text: 'PALKHED · 1728', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'RASAD KAATI, NIZAM HAARA!', at: 's2+0.3', y: 560, size: 64 } },
  4: { bg: 'sunset', hero: { emoji: '⚡', anim: 'pulse' }, labels: [{ text: 'BIJLI JAISI GHUDSAVAAR SENA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1737 · DILLI KE BAAHAR!', at: 's2+0.3', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🤔', anim: 'bob' }, labels: [{ text: '"KABHI NAHI HAARE" = KHYAATI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'RAVERKHEDI · 1740', at: 's2+0.3', y: 560, size: 80 } },
  6: { bg: 'sunset', hero: { emoji: '🗺️', anim: 'bob' }, labels: [{ text: 'SIRF 20 SAAL...', at: 0.2, until: 's2' }],
       stamp: { text: 'NAKSHA BADAL DIYA!', at: 's2+0.3', size: 84 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
