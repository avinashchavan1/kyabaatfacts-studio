// ===== R125 · Ungliyan chatkaane se arthritis hota hai? (Myth or Fact?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "MYTH OR FACT?", col: '#FF4B3E' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '✋', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '🫲', anim: 'shake' }, hero2: { emoji: '🫱', anim: 'bob', at: 's2' }, labels: [{ text: 'DR DONALD UNGER', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DAAYAN: KABHI NAHI!', at: 's2+0.3', y: 560, size: 76 } },
  3: { bg: 'yellow', hero: { emoji: '🏆', anim: 'pulse' }, labels: [{ text: 'GATHIYA? DONO MEIN NAHI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'IG NOBEL · 2009', at: 's2+0.3', y: 560, size: 90 } },
  4: { bg: 'yellow', hero: { emoji: '📊', anim: 'shake' }, labels: [{ text: '2011 · 215 LOG', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GATHIYA UTNA HI!', at: 's2+0.3', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🫧', anim: 'pulse' }, labels: [{ text: '"CHAT" = GAS KA BULBULA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PAR SOOJAN ZYAADA', at: 's2+0.3', y: 560, size: 76 } },
  6: { bg: 'yellow', hero: { emoji: '✋', anim: 'bob' }, labels: [{ text: 'GATHIYA? NAHI LAGTA', at: 0.2, until: 's2' }],
       stamp: { text: 'ZYAADA MAT KARO!', at: 's2+0.3', size: 84 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
