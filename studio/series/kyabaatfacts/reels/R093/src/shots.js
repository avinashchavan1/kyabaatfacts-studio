// ===== R093 · Touchscreen dastaane pehen ke kyun nahi chalti? (Tech Ka Jaadu) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "TECH KA JAADU", col: '#00838F' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '📱', anim: 'shake' }, hero2: { emoji: '⚡', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'night', hero: { emoji: '📱', anim: 'pulse' }, labels: [{ text: 'CAPACITIVE SCREEN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KAANCH PE BIJLI KA JAAL', at: 's2+0.3', y: 560, size: 70 } },
  3: { bg: 'night', hero: { emoji: '☝️', anim: 'pulse' }, labels: [{ text: 'UNGLI = BIJLI KI SUCHAALAK', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'THODA CHARGE KHEENCHA!', at: 's2+0.3', y: 560, size: 72 } },
  4: { bg: 'night', hero: { emoji: '🧤', anim: 'shake' }, labels: [{ text: 'OONI DASTAANA = ROK', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'UNGLI GAAYAB!', at: 's2+0.3', y: 560, size: 90 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🧵', anim: 'bob' }, labels: [{ text: 'TOUCHSCREEN DASTAANE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'BIJLI WALA DHAAGA!', at: 's2+0.3', y: 560, size: 80 } },
  6: { bg: 'night', hero: { emoji: '📱', anim: 'pulse' }, labels: [{ text: 'PHONE CHHOONA NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'TUMHE MEHSOOS KARTA HAI!', at: 's2+0.3', size: 64 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
