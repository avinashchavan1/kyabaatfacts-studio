// ===== R177 · Phone ka 'night mode' andhere mein kaise dekhta hai? (Tech Ka Jaadu) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "TECH KA JAADU", col: '#00838F' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '📱', anim: 'shake' }, hero2: { emoji: '📸', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'night', hero: { emoji: '🌃', anim: 'bob' }, labels: [{ text: 'ANDHERA = KAM ROSHNI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NOISE: CHHOTE DAANE!', at: 's2+0.3', y: 560, size: 74 } },
  3: { bg: 'tech', hero: { emoji: '📸', anim: 'pulse' }, counter: { from: 1, to: 15, unit: 'PHOTOS', at: 0.6, dur: 1.6, until: 's2', y: 560, col: KB.W },
       stamp: { text: '6 SECOND KI ROSHNI!', at: 's2+0.3', y: 560, size: 76 } },
  4: { bg: 'tech', hero: ['🖼️', '➕', '🖼️'], hero2: { emoji: '✨', at: 's2', anim: 'pulse' }, labels: [{ text: 'MILAAO + AUSAT NIKAALO', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SAAF, CHAMAKDAAR PHOTO!', at: 's2+0.4', y: 560, size: 66 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🤚', anim: 'shake' }, stamp: [{ text: 'HILNA MAT!', at: 0.4, until: 's2', y: 560, size: 110 }],
       list: { items: ['HAATH STHIR = LAMBI PHOTO', 'HAATH HILA = CHHOTI PHOTO'], at: 's2+0.3', gap: 1.4, y: 480 } },
  6: { bg: 'tech', hero: { emoji: '⏳', anim: 'spin' }, labels: [{ text: 'IPHONE NIGHT MODE BHI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KUCHH SECOND LAGTE HAIN!', at: 's2+0.3', y: 560, size: 64 } },
  7: { bg: 'night', hero: { emoji: '🌙', anim: 'bob' }, labels: [{ text: 'ANDHERE MEIN DEKHTA NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'KAI PHOTOS JODTA HAI!', at: 's2+0.3', size: 76 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
