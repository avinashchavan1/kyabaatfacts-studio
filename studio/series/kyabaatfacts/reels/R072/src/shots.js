// ===== R072 · Agar chand gayab ho jaaye toh? (Agar Aisa Ho Toh?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AGAR AISA HO TOH?", col: '#E65100' };
const PHOTOS = { moon: 'proof_moon.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '🌕', anim: 'pulse' }, hero2: { emoji: '🌍', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'night', hero: { emoji: '🌑', anim: 'bob' }, labels: [{ text: 'RAATEIN: BAHUT ANDHERI', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '✨', at: 's2', anim: 'pulse' }, stamp: { text: 'BAS TAARE!', at: 's2+0.2', y: 560, size: 90 } },
  3: { bg: 'sea', hero: { emoji: '🌊', anim: 'bob' }, labels: [{ text: 'JWAAR-BHAATA = CHAAND', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '☀️', at: 's2', anim: 'pulse' }, stamp: { text: 'LEHREIN CHHOTI!', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'space', hero: { emoji: '🌍', anim: 'shake' }, big: { text: '23.5° JHUKAAV', at: 0.4, until: 's2', y: 520, size: 96, col: KB.Y, stroke: 10 },
       stamp: { text: 'MAUSAM PAAGAL!', at: 's2+0.3', y: 560, size: 90 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🥵', anim: 'shake' }, hero2: { emoji: '🥶', at: 's2-1', anim: 'shake' },
       labels: [{ text: 'GARMI · SARDI · HIMYUG?', at: 0.2, until: 's2', fill: KB.Y }], stamp: { text: 'CHAAND KAHIN NAHI JA RAHA!', at: 's2+0.3', y: 560, size: 62 } },
  6: { bg: 'night', proof: { key: 'moon', at: 0.2, len: 's2+1.4', label: 'ASLI · APOLLO 11 SE CHAAND', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🌕', anim: 'pulse' }, labels: [{ text: 'AGLI BAAR CHAAND DEKHO...', at: 0.2, until: 's2' }],
       stamp: { text: 'THANK YOU, CHAAND!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
