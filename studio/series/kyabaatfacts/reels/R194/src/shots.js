// ===== R194 · Tandoori chicken aur butter chicken: Delhi ke ek dhaabe ki kahaani (Khaane Ka Itihaas) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "KHAANE KA ITIHAAS", col: '#E24682' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'kitchen', hero: ['🍗', '🍛'], card: true },
  2: { bg: 'sunset', hero: { emoji: '🏠', anim: 'bob' }, labels: [{ text: 'PESHAWAR · 1947 SE PEHLE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'MOTI MAHAL', at: 's2+0.3', y: 560, size: 100 } },
  3: { bg: 'kitchen', hero: { emoji: '🔥', anim: 'shake' }, labels: [{ text: 'TANDOOR = ROTI KE LIYE THA', at: 0.2, until: 's2', fill: KB.Y }], stamp: { text: 'TANDOORI CHICKEN!', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'sunset', hero: { emoji: '🚂', anim: 'fly' }, hero2: { emoji: '🏙️', at: 's2', anim: 'bob' }, labels: [{ text: '1947 · BANTWAARA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DARYAGANJ, DELHI', at: 's2+0.3', y: 560, size: 84 } },
  5: { bg: 'kitchen', hero: { emoji: '🍗', anim: 'bob' }, hero2: { emoji: '🧈', at: 's1+2.5', anim: 'pulse' }, labels: [{ text: 'BACHA CHICKEN + TAMATAR + MAKHAN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'BUTTER CHICKEN!', at: 's2+0.2', y: 560, size: 96 }, kya: 's3' },
  6: { bg: 'yellow', hero: { emoji: '⚖️', anim: 'shake' }, labels: [{ text: 'SACH YA DAAVA?', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '2024 · DELHI HIGH COURT!', at: 's2+1.6', y: 560, size: 70 } },
  7: { bg: 'kitchen', hero: { emoji: '🍛', anim: 'bob' }, labels: [{ text: 'EK DHAABE KI KAHAANI...', at: 0.2, until: 's2' }], stamp: { text: 'CASE COURT MEIN!', at: 's2+0.3', y: 560, size: 84 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
