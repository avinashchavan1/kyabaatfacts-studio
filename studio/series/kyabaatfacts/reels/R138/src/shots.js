// ===== R138 · Insaan ke sirf 5 senses hain? (Myth or Fact?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "MYTH OR FACT?", col: '#FF4B3E' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'tech', hero: { emoji: '🖐️', anim: 'shake' }, card: true },
  2: { bg: 'tech', hero: { emoji: '👃', anim: 'bob' }, labels: [{ text: 'MASHHOOR 5', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'AANKH BAND, NAAK CHHUO!', at: 's2+0.3', y: 560, size: 68 } },
  3: { bg: 'tech', hero: { emoji: '🤸', anim: 'shake' }, labels: [{ text: 'PROPRIOCEPTION', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '+ SANTULAN (KAAN)', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'tech', hero: { emoji: '🌡️', anim: 'pulse' }, labels: [{ text: '"CHHOONA" = KAI SENSES', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['DABAAV · TAAPMAAN', 'DARD', 'KHUJLI'], at: 's2+0.2', y: 400 }, kya: 's3' },
  5: { bg: 'tech', hero: { emoji: '💓', anim: 'pulse' }, labels: [{ text: 'INTEROCEPTION: BHOOKH, DHADKAN', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '9 SE 33 TAK', at: 's2+0.3', y: 560, size: 110, col: KB.RED, stroke: 10 } },
  6: { bg: 'tech', hero: { emoji: '🧠', anim: 'bob' }, labels: [{ text: 'SIRF 5? NAHI', at: 0.2, until: 's2' }],
       stamp: { text: 'POORI TEAM!', at: 's2+0.3', size: 100 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
