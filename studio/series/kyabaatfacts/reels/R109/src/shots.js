// ===== R109 · Nalanda: kya library sach mein 3 mahine jali? (Itihaas Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ITIHAAS KE RAAZ", col: '#C47832' };
const PHOTOS = { ruins: 'proof_ruins.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '📚', anim: 'shake' }, card: true },
  2: { bg: 'sunset', proof: { key: 'ruins', at: 0.3, len: 's2+1', label: 'ASLI · NALANDA KE KHANDAHAR', credit: 'Sumitsurai · Wikimedia · CC BY-SA 4.0', focus: [0.52, 0.45], zoom: 1.2 },
       hero: { emoji: '🎓', anim: 'bob' }, labels: [{ text: 'UNESCO · 2016', at: 's2+1', fill: KB.W }] },
  3: { bg: 'sunset', hero: { emoji: '⚔️', anim: 'shake' }, labels: [{ text: '~1200 · HAMLA', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'DHEERE-DHEERE VEERAAN', at: 's2+0.3', y: 560, size: 66 } },
  4: { bg: 'sunset', hero: { emoji: '📜', anim: 'pulse' }, labels: [{ text: '3 MAHINE AAG = BAAD KI KAHANI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'NALANDA KA NAAM TAK NAHI!', at: 's2+0.3', y: 560, size: 60 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🧘', anim: 'bob' }, labels: [{ text: 'DHARMASVAMIN · ~1235', at: 0.2, until: 's2', fill: KB.W }],
       big: [{ text: '90 SAAL KE GURU', at: 's2+0.3', y: 520, size: 70, col: KB.INK }, { text: '+ ~70 CHHAATR', at: 's2+0.6', y: 610, size: 70, col: KB.RED }] },
  6: { bg: 'sunset', hero: { emoji: '🔍', anim: 'shake' }, labels: [{ text: 'PATAN: SACH', at: 0.2, until: 's2' }],
       stamp: { text: '3 MAHINE AAG? SAABIT NAHI', at: 's2+0.3', size: 62 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
