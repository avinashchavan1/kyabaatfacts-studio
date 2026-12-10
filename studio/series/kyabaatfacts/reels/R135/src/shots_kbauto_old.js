// ===== R135 · Shuturmurg ret mein sar chhupata hai? (Myth or Fact?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "MYTH OR FACT?", col: '#FF4B3E' };
const PHOTOS = { ostrich: 'proof_ostrich.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🪶', anim: 'shake' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '🥚', anim: 'bob' }, labels: [{ text: 'PED PE GHONSLA? NAHI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'ZAMEEN MEIN GADDHA', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'sunset', proof: { key: 'ostrich', at: 0.3, len: 's2+1.5', label: 'ASLI · SHUTURMURG', credit: 'Fischchen · Wikimedia · CC BY-SA 3.0', focus: [0.25, 0.7], zoom: 1.45, notes: [{ x: 0.24, y: 0.76, r: 0.13, at: 1.2, text: 'ANDE!', tx: 0.3, ty: 0.25 }] },
       hero: { emoji: '🔄', anim: 'shake' }, stamp: { text: 'ANDE PALATNA!', at: 's2+1.2', y: 560, size: 96 } },
  4: { bg: 'sunset', hero: { emoji: '🔭', anim: 'bob' }, stamp: { text: 'DOOR SE: "SIR RET MEIN!"', at: 0.8, y: 560, size: 70 }, kya: 's2' },
  5: { bg: 'sunset', hero: { emoji: '🏃', anim: 'shake' }, labels: [{ text: 'LET KAR CHHUPNA', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'YA TEZ DAUD!', at: 's2+0.3', y: 560, size: 96 } },
  6: { bg: 'sunset', hero: { emoji: '🥚', anim: 'bob' }, labels: [{ text: 'SIR CHHUPAANA? NAHI', at: 0.2, until: 's2' }],
       stamp: { text: 'ANDON MEIN BUSY!', at: 's2+0.3', size: 86 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
