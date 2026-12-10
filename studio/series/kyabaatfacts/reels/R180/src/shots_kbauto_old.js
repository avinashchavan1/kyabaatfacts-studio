// ===== R180 · Nilgiri tahr: sirf Western Ghats mein milne waala jaanwar (Jaanwaron Ki Duniya) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "JAANWARON KI DUNIYA", col: '#58AA32' };
const PHOTOS = { tahr: 'proof_tahr.jpg', eravikulam: 'proof_eravikulam.jpg', male: 'proof_male.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'jungle', hero: { emoji: '🐐', anim: 'bob' }, hero2: { emoji: '⛰️', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'jungle', proof: { key: 'tahr', at: 0.3, len: 4.4, label: 'ASLI · NILGIRI TAHR', credit: 'Shino jacob koottanad · Wikimedia · CC BY-SA 4.0', focus: [0.62, 0.42], zoom: 1.4, notes: [{ x: 0.73, y: 0.36, r: 0.07, at: 1.3, text: 'PEECHHE MUDE SEENG', tx: 0.45, ty: 0.85 }] },
       hero: { emoji: '🐐', anim: 'bob' }, stamp: { text: 'TAMIL NADU KA RAAJYA PASHU!', at: 'end-1.8', y: 560, size: 60 } },
  3: { bg: 'jungle', proof: { key: 'eravikulam', at: 0.3, len: 4.2, label: 'ASLI · ERAVIKULAM KE PAHAAD', credit: 'Mike Prince · Wikimedia · CC BY 2.0', focus: [0.35, 0.3], zoom: 1.3, notes: [{ x: 0.36, y: 0.25, r: 0.12, at: 1.3, text: 'KHADI CHATTAANEIN', tx: 0.62, ty: 0.8 }] },
       hero: { emoji: '🧗', anim: 'bob' }, big: { text: '1,200 - 2,600 M', at: 4.6, until: 'end-1.4', y: 560, size: 88, col: KB.W }, stamp: { text: 'CHATTAAN KA KHILAADI!', at: 'end-1.4', y: 560, size: 70 } },
  4: { bg: 'jungle', hero: { emoji: '🧬', anim: 'spin' }, hero2: { emoji: '🐑', at: 's2', anim: 'pulse' }, labels: [{ text: 'NAAM: TAHR... DNA: ?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'BHED KA RISHTEDAAR!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'jungle', proof: { key: 'male', at: 's2', len: 4.2, label: 'ASLI · ERAVIKULAM MEIN TAHR', credit: 'A. J. T. Johnsingh, WWF-India and NCF · Wikimedia · CC BY-SA 4.0', focus: [0.4, 0.45], zoom: 1.3, notes: [{ x: 0.36, y: 0.42, r: 0.11, at: 1.3, text: 'NAR TAHR · SADDLEBACK', tx: 0.3, ty: 0.2 }] },
       hero: { emoji: '📉', anim: 'shake' }, hero2: { emoji: '📈', at: 's2', anim: 'pulse' }, labels: [{ text: '1900s KE AAKHIR: KUCHH SAU', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '2025: 2,600+ !', at: 'end-1.4', y: 560, size: 96 } },
  6: { bg: 'night', hero: { emoji: '⚠️', anim: 'pulse' }, stamp: { text: 'ENDANGERED', at: 0.6, y: 560, size: 104 } },
  7: { bg: 'jungle', hero: { emoji: '🐐', anim: 'bob' }, labels: [{ text: 'DUNIYA MEIN KAHIN AUR? NAHI!', at: 0.2, until: 's2' }],
       stamp: { text: 'SIRF WESTERN GHATS!', at: 's2+0.3', size: 80 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
