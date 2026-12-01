// ===== R025 · Chandrayaan-3: India first at the Moon's south pole (Antriksh) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ANTRIKSH", col: '#6E50F0' };
const PHOTOS = { sp: 'proof_sp.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'space', hero: { emoji: '🌕', anim: 'pulse' }, hero2: { emoji: '🇮🇳', at: 's2-0.8', anim: 'bob' }, card: true },
  2: { bg: 'space', proof: { key: 'sp', at: 0.3, len: 's2+1.8', label: 'ASLI PHOTO · CHAAND KA SOUTH POLE', credit: 'NASA · LRO · public domain', focus: [0.5, 0.57], zoom: 1.6,
         notes: [{ x: 0.5, y: 0.57, r: 0.14, at: 1.0, text: 'YAHAN KABHI DHOOP NAHI', tx: 0.5, ty: 0.1 }] },
       hero: { emoji: '🧊', anim: 'pulse' }, big: { text: '-248°C', at: 1.2, until: 's2+2', y: 1330, size: 70, col: KB.Y }, stamp: { text: 'BARF MEIN PAANI?', at: 'end-2.2', y: 600, size: 76 } },
  3: { bg: 'space', hero: { emoji: '💥', anim: 'shake' }, labels: [{ text: 'AASAAN NAHI THA', at: 0.2, until: 's2' }],
       stamp: { text: 'LUNA-25 CRASH!', at: 's2+0.3', y: 560, size: 80 } },
  4: { bg: 'space', hero: { emoji: '🛰️', anim: 'fly', size: 180, y: 1120 }, labels: [{ text: 'VIKRAM UTRA · PRAGYAN NIKLA!', at: 0.3, until: 's2', fill: KB.Y }],
       list: { items: ['🇺🇸 USA', '🇷🇺 RUSSIA', '🇨🇳 CHINA', '🇮🇳 BHARAT · 4TH!'], at: 's2', gap: 0.6, y: 380 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '📍', anim: 'bob' }, labels: [{ text: 'SHIV SHAKTI POINT', at: 0.3, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🚀', at: 's2', anim: 'fly' }, stamp: { text: '23 AUGUST = NATIONAL SPACE DAY', at: 's2+0.3', y: 560, size: 58 } },
  6: { bg: 'space', hero: { emoji: '🌕', anim: 'pulse' }, labels: [{ text: 'AGLI BAAR CHAAND DEKHO...', at: 0.2, until: 's2' }],
       stamp: { text: '"SABSE PEHLE BHARAT!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
