// ===== R168 · Notes par ubhre nishaan kyun? Na dekh paane waalon ke liye (Paise Ki Kahani) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "PAISE KI KAHANI", col: '#289650' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '👆', anim: 'pulse' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '🖐️', anim: 'bob' }, labels: [{ text: 'HALKE SE CHHOO KE DEKHO', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'INTAGLIO = UBHRI SYAAHI!', at: 's2+0.3', y: 560, size: 66 } },
  3: { bg: 'yellow', hero: { emoji: '🔺', anim: 'spin' }, hero2: { emoji: '⚪', at: 's2', anim: 'pulse' }, labels: [{ text: 'UBHRA PEHCHAAN NISHAAN', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'HAR NOTE KA ALAG SHAPE!', at: 's2+0.3', y: 560, size: 66 } },
  4: { bg: 'night', hero: { emoji: '🤚', anim: 'bob' }, labels: [{ text: 'KINAARON PAR TIRCHHI LINES', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: '/ / / /', at: 's2', y: 680, size: 110, col: KB.Y, stroke: 12 },
       stamp: { text: 'BINA DEKHE PEHCHAAN!', at: 's2+1.4', y: 520, size: 72 }, kya: 's3' },
  5: { bg: 'tech', hero: { emoji: '📏', anim: 'bob' }, hero2: { emoji: '📱', at: 's2', anim: 'pulse' }, labels: [{ text: 'ALAG SIZE · ALAG RANG', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '2020 · MANI APP', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'yellow', hero: { emoji: '👀', anim: 'bob' }, labels: [{ text: 'UBHRE NISHAAN CHHOO KE DEKHNA...', at: 0.2, until: 's2' }],
       stamp: { text: 'AANKHON KA KAAM!', at: 's2+0.3', size: 84 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
