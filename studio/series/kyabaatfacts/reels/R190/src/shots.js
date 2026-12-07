// ===== R190 · Coral: paudha nahi, jaanwar hai! (Samundar Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SAMUNDAR KE RAAZ", col: '#0277BD' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'ocean', hero: { emoji: '🪸', anim: 'bob' }, hero2: { emoji: '🔬', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'ocean', hero: { emoji: '🌿', anim: 'bob' }, hero2: { emoji: '🪸', at: 's2', anim: 'shake' }, labels: [{ text: 'PAUDHE JAISA? DAALIYAN?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DHOKHA!', at: 's2+0.3', y: 560, size: 120 } },
  3: { bg: 'ocean', hero: { emoji: '🔬', anim: 'bob' }, labels: [{ text: 'POLYP = CHHOTA JAANWAR', at: 0.2, until: 's2', fill: KB.Y }], big: { text: 'KUCH MM!', at: 's2', y: 560, size: 110, col: KB.Y } },
  4: { bg: 'night', hero: { emoji: '🪼', anim: 'fly' }, hero2: { emoji: '🌙', at: 's2', anim: 'bob' }, labels: [{ text: 'JELLYFISH KE RISHTEDAAR!', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'RAAT KA SHIKAARI!', at: 's2+0.5', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'ocean', hero: { emoji: '☀️', anim: 'spin' }, hero2: { emoji: '🦠', at: 's2', anim: 'pulse' }, labels: [{ text: 'PAUDHA KAHAAN?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ANDAR ALGAE = RANG + KHAANA', at: 's3', y: 560, size: 58 } },
  6: { bg: 'sunset', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'PAUDHA? PATTHAR?', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '1700s', at: 's2', y: 540, size: 140, col: KB.W }, stamp: { text: 'JAANWAR!', at: 's2+1.0', y: 700, size: 110 } },
  7: { bg: 'ocean', hero: { emoji: '🐠', anim: 'fly' }, labels: [{ text: 'CORAL REEF', at: 0.2, until: 's2', fill: KB.Y }], compare: { a: ['SAMUNDAR MEIN JAGAH', 0.1], b: ['SEA SPECIES KA GHAR', 25], at: 's2', y: 520, unit: '%' } },
  8: { bg: 'ocean', hero: { emoji: '🪸', anim: 'bob' }, labels: [{ text: 'PAUDHA NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'JAANWARON KA SHEHER!', at: 's2+0.3', size: 80 } },
  9: { cta: true },
};
const SHOTS = kbAuto(VIS);
