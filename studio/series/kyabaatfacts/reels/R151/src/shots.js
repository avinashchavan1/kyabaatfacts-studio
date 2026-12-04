// ===== R151 · Googol: 1 ke baad 100 zero - aur Google ka naam (Numbers Ka Jaadu) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "NUMBERS KA JAADU", col: '#37474F' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'tech', hero: { emoji: '🔍', anim: 'pulse' }, hero2: { emoji: '💯', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'tech', labels: [{ text: 'GOOGOL =', at: 0.2, until: 's2', fill: KB.W }],
       big: [{ text: '10¹⁰⁰', at: 's2', y: 640, size: 170, col: KB.Y, stroke: 16 }], stamp: { text: '1 + 100 ZERO!', at: 's2+1.0', y: 820, size: 74 } },
  3: { bg: 'sunset', hero: { emoji: '🧒', anim: 'bob' }, labels: [{ text: 'NAAM KISNE RAKHA?', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '9 SAAL KA BACHCHA!', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'tech', hero: { emoji: '📘', anim: 'bob' }, hero2: { emoji: '🔍', at: 's2', anim: 'pulse' }, labels: [{ text: '1940 · KASNER KI KITAAB', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: 'GOOGOL → GOOGLE', at: 's2+0.3', y: 600, size: 84, col: KB.W, stroke: 14 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🌌', anim: 'spin' }, labels: [{ text: 'BRAHMAAND KE ATOM ≈ 10⁸⁰', at: 0.2, fill: KB.W }],
       stamp: { text: 'GOOGOL = 10¹⁰⁰ · KAHIN BADA!', at: 's2+1.2', y: 650, size: 58 } },
  6: { bg: 'space', hero: { emoji: '♾️', anim: 'pulse' }, hero2: { emoji: '🤯', at: 's3', anim: 'shake' }, labels: [{ text: 'GOOGOL ≠ INFINITY', at: 0.2, until: 's2', fill: KB.W }, { text: 'NUMBER KABHI KHATAM NAHI', at: 's2', until: 's3', fill: KB.Y }],
       stamp: { text: 'GOOGOLPLEX = 1 + GOOGOL ZERO!', at: 's3+0.6', y: 560, size: 56 } },
  7: { bg: 'tech', hero: { emoji: '🔍', anim: 'shake' }, labels: [{ text: 'JAB BHI "GOOGLE" KARO...', at: 0.2, until: 's2' }],
       stamp: { text: '100 ZERO WAALA NUMBER!', at: 's2+0.3', size: 70 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
