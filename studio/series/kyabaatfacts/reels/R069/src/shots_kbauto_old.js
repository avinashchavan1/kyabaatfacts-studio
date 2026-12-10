// ===== R069 · Duniya ka sabse bada jharna samundar ke andar hai! (Samundar Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SAMUNDAR KE RAAZ", col: '#0277BD' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sea', hero: { emoji: '🌊', anim: 'bob' }, hero2: { emoji: '🤿', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sea', hero: { emoji: '🗺️', anim: 'bob' }, labels: [{ text: 'GREENLAND ↔ ICELAND', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DENMARK STRAIT CATARACT', at: 's2+0.2', y: 560, size: 62 } },
  3: { bg: 'sea', hero: { emoji: '🧊', anim: 'bob' }, labels: [{ text: 'THANDA = BHAARI', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '⬇️', at: 's2', anim: 'shake' }, stamp: { text: 'GEHRAAI MEIN GIRTA HAI!', at: 's2+0.6', y: 560, size: 64 } },
  4: { bg: 'sea', hero: { emoji: '📏', anim: 'pulse' },
       compare: { a: ['DENMARK STRAIT', 3505], b: ['ANGEL FALLS', 979], unit: 'm', at: 0.8, y: 430, until: 's2+0.2' }, stamp: { text: '3 GUNA SE ZYAADA!', at: 's2+0.3', y: 560, size: 78 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🏆', anim: 'pulse' }, counter: { to: 5000000, unit: 'M³ / SECOND', at: 0.5, dur: 1.6, y: 470, col: KB.Y },
       stamp: { text: 'GUINNESS: SABSE BADA!', at: 's2+0.3', y: 600, size: 70 } },
  6: { bg: 'sea', hero: { emoji: '👀', anim: 'shake' }, labels: [{ text: 'DHARTI KA SABSE BADA JHARNA...', at: 0.2, until: 's2' }],
       stamp: { text: 'KISI NE DEKHA HI NAHI!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
