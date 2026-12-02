// ===== R095 · Sushruta: 2,000+ saal pehle plastic surgery (Itihaas Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ITIHAAS KE RAAZ", col: '#C47832' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '👃', anim: 'pulse' }, hero2: { emoji: '📜', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: "'SUSHRUT SAMHITA'", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '2000+ SAAL PURAANA', at: 's2+0.3', y: 560, size: 80 } },
  3: { bg: 'yellow', hero: { emoji: '👃', anim: 'bob' }, labels: [{ text: 'KATI NAAK DOBAARA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GAAL KI KHAAL SE!', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'yellow', hero: { emoji: '🏥', anim: 'pulse' }, labels: [{ text: 'ZINDA KHAAL KA TUKDA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'AAJ BHI BUNIYAADI TAREEKA!', at: 's2+0.3', y: 560, size: 62 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '⛵', anim: 'fly' }, labels: [{ text: '1790s · EAST INDIA COMPANY', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: "'INDIAN METHOD' YUROP PAHUNCHA!", at: 's2+0.3', y: 560, size: 58 } },
  6: { bg: 'yellow', hero: { emoji: '🇮🇳', anim: 'pulse' }, labels: [{ text: 'PLASTIC SURGERY KI JADEIN...', at: 0.2, until: 's2' }],
       stamp: { text: 'PRAACHEEN BHARAT!', at: 's2+0.3', size: 72 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
