// ===== R097 · Hawai jahaz zyaadatar safed kyun hote hain? (Aisa Kyun?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AISA KYUN?", col: '#00897B' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '✈️', anim: 'fly' }, card: true },
  2: { bg: 'sky', hero: { emoji: '☀️', anim: 'pulse' }, labels: [{ text: 'KAARAN 1: DHOOP LAUTAAO', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'JAHAZ THANDA RAHE!', at: 's2+0.3', y: 560, size: 80 } },
  3: { bg: 'sky', hero: { emoji: '🛩️', anim: 'fly' }, list: { items: ['PLASTIC', 'FIBERGLASS', 'CARBON FIBER'], at: 0.4, gap: 0.8, y: 380 } },
  4: { bg: 'sky', hero: { emoji: '🔍', anim: 'pulse' }, labels: [{ text: 'KAARAN 2: SAAF DIKHE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DARAAR, DENT, TEL: TURANT!', at: 's2+0.3', y: 560, size: 64 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🎨', anim: 'bob' }, labels: [{ text: 'KAM FEEKA PADTA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PAISE BACHTE!', at: 's2+0.3', y: 560, size: 90 } },
  6: { bg: 'sky', hero: { emoji: '✈️', anim: 'fly' }, labels: [{ text: 'SAFED JAHAZ =', at: 0.2, until: 's2' }],
       stamp: { text: 'THANDA · SURAKSHIT · SASTA!', at: 's2+0.3', size: 60 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
