// ===== R139 · Ek company jiske paas apni army thi - East India Company (Itihaas Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ITIHAAS KE RAAZ", col: '#C47832' };
const PHOTOS = { eic: 'proof_eic.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🪙', anim: 'shake' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: '31 DEC 1600 · CHARTER', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'MASAALE · KAPAAS · CHAAY', at: 's2+0.3', y: 560, size: 66 } },
  3: { bg: 'sunset', hero: { emoji: '⚔️', anim: 'shake' }, labels: [{ text: 'VYAAPAAR SE YUDDH TAK', at: 0.2, fill: KB.Y }],
       proof: { key: 'eic', at: 0.3, len: 3.8, label: 'ASLI · EIC KA DAFTAR, LONDON', credit: 'Thomas Hosmer Shepherd · Wikimedia · Public domain', focus: [0.5, 0.5], zoom: 1.15 } },
  4: { bg: 'sunset', hero: { emoji: '🛡️', anim: 'pulse' }, labels: [{ text: '1800s KI SHURUAAT', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '~2.5 LAAKH SENA!', at: 's2+0.2', y: 560, size: 100, col: KB.RED, stroke: 10 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: 'ZYAADATAR SAINIK BHAARATEEY', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1858 RAJ · 1874 KHATAM', at: 's2+0.3', y: 560, size: 70 } },
  6: { bg: 'sunset', hero: { emoji: '🌶️', anim: 'bob' }, labels: [{ text: 'MASAALE BECHNE AAYI...', at: 0.2, until: 's2' }],
       stamp: { text: 'RAAJ KARNE LAGI!', at: 's2+0.3', size: 86 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
