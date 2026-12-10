// ===== R071 · Anandibai Joshi: Bharat ki pehli mahila doctors mein se ek (Bharat Ka Pehla) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "BHARAT KA PEHLA", col: '#C2185B' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '👩‍⚕️', anim: 'pulse' }, hero2: { emoji: '🇺🇸', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🏡', anim: 'bob' }, labels: [{ text: 'ANANDIBAI JOSHI · 1865', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KAM UMAR MEIN SHAADI', at: 's2+0.2', y: 560, size: 70 } },
  3: { bg: 'sea', hero: { emoji: '🚢', anim: 'fly' }, labels: [{ text: '1883 · JAHAAZ SE AMERICA', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🏫', at: 's2', anim: 'bob' }, stamp: { text: "WOMAN'S MEDICAL COLLEGE", at: 's2+0.3', y: 560, size: 64 } },
  4: { bg: 'sky', hero: { emoji: '🎓', anim: 'pulse' }, big: { text: '11 MARCH 1886', at: 0.4, until: 's2', y: 520, size: 96, col: KB.Y, stroke: 10 },
       stamp: { text: 'MD DOCTOR · SIRF 21 SAAL!', at: 's2+0.3', y: 560, size: 64 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🕯️', anim: 'bob' }, labels: [{ text: 'FEB 1887', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🚪', at: 's2', anim: 'pulse' }, stamp: { text: 'LAAKHON KE LIYE RAASTA KHOLA', at: 's2+0.3', y: 560, size: 58 } },
  6: { bg: 'sky', hero: { emoji: '👩‍⚕️', anim: 'pulse' }, labels: [{ text: 'MAHILA DOCTOR DEKHO...', at: 0.2, until: 's2' }],
       stamp: { text: 'ANANDIBAI KO YAAD KARO!', at: 's2+0.3', size: 64 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
