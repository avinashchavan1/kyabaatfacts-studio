// ===== R186 · Bhikaji Cama: 1907 mein videsh mein lehraya Bharat ka jhanda (Itihaas Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ITIHAAS KE RAAZ", col: '#C47832' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🚩', anim: 'fly' }, hero2: { emoji: '🇮🇳', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '🇩🇪', anim: 'bob' }, hero2: { emoji: '🎤', at: 's2', anim: 'pulse' }, labels: [{ text: '22 AUG 1907 · STUTTGART', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'AKAAL + ANGREZI RAAJ', at: 's2+0.4', y: 560, size: 72 } },
  3: { bg: 'sunset', hero: { emoji: '🚩', anim: 'fly' }, labels: [{ text: '"FLAG OF INDIAN INDEPENDENCE"', at: 0.4, until: 's2', fill: KB.Y }],
       stamp: { text: 'VIDESH MEIN PEHLI BAAR!', at: 's2+0.3', y: 560, size: 70 }, kya: 's3' },
  4: { bg: 'sunset', hero: ['🟩', '🟨', '🟥'], hero2: { emoji: '🇮🇳', at: 's2', anim: 'pulse' }, labels: [{ text: 'HARA · PEELA · LAAL', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'TIRANGE SE PEHLE!', at: 's2+0.3', y: 560, size: 84 } },
  5: { bg: 'sunset', hero: { emoji: '🏛️', anim: 'bob' }, hero2: { emoji: '📍', at: 'end-1.6', anim: 'pulse' }, stamp: { text: 'ASLI JHANDA: PUNE MEIN!', at: 1.0, y: 560, size: 70 } },
  6: { bg: 'night', hero: { emoji: '🧳', anim: 'bob' }, hero2: { emoji: '🕯️', at: 's2', anim: 'pulse' }, labels: [{ text: 'EUROPE MEIN NIRVAASAN · 1935 TAK', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '1861 - 1936', at: 's2+0.4', y: 560, size: 96, col: KB.W } },
  7: { bg: 'sunset', hero: { emoji: '🇮🇳', anim: 'bob' }, labels: [{ text: 'TIRANGA DEKHO TOH...', at: 0.2, until: 's2' }],
       stamp: { text: '1907 · BHIKAJI CAMA!', at: 's2+0.3', size: 84 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
