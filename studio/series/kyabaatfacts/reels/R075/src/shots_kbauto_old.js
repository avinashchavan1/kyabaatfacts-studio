// ===== R075 · Saand laal rang se bhadakta hai? Myth! (Myth or Fact?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "MYTH OR FACT?", col: '#FF4B3E' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🐂', anim: 'shake' }, hero2: { emoji: '🟥', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '👁️', anim: 'pulse' }, labels: [{ text: 'SIRF 2 TARAH KE RANG-SELLS', at: 0.2, until: 's2', fill: KB.W }],
       list: { items: ['🟥 LAAL ≈ 🟩 HARA'], at: 's2+0.2', gap: 1, y: 420 } },
  3: { bg: 'yellow', hero: { emoji: '🚩', anim: 'shake' }, labels: [{ text: 'TOH HAMLA KYUN?', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'HARKAT!', at: 's2+0.2', y: 560, size: 110 } },
  4: { bg: 'yellow', hero: { emoji: '📺', anim: 'pulse' }, labels: [{ text: 'MYTHBUSTERS · 2007', at: 0.2, until: 's2', fill: KB.W }],
       hero2: { emoji: '🧍', at: 's2', anim: 'bob' }, stamp: { text: 'LAAL KAPDA? ANDEKHA!', at: 's2+0.3', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: ['🩷', '💛'], anim: 'shake' }, labels: [{ text: 'GULAABI-PEELA KAPDA', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'UTNA HI GUSSA!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'yellow', hero: { emoji: '🐂', anim: 'shake' }, labels: [{ text: 'LAAL RANG NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'LEHRAATA KAPDA!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
