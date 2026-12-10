// ===== R100 · Duniya ka sabse chhota desh: Vatican City (Ajeeb Duniya) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AJEEB DUNIYA", col: '#5C6BC0' };
const PHOTOS = { vatican: 'proof_vatican.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '🇮🇳', anim: 'pulse' }, hero2: { emoji: '🇻🇦', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sky', proof: { key: 'vatican', at: 0.3, len: 's2+0.4', label: 'ASLI · VATICAN CITY', credit: 'lafiguradelpadre Congreso · Wikimedia · CC BY 2.0', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '📏', anim: 'pulse' }, big: { text: '0.44 KM²', at: 's2+0.5', y: 540, size: 110, col: KB.Y, stroke: 10 } },
  3: { bg: 'sky', hero: { emoji: '🇮🇳', anim: 'pulse' },
       compare: { a: ['RASHTRAPATI BHAVAN PARISAR', 130], b: ['POORA VATICAN', 44], unit: 'ha', at: 0.6, y: 430, until: 's2' },
       stamp: { text: 'LAGBHAG 3 GUNA!', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'sky', hero: { emoji: '👥', anim: 'bob' }, counter: { to: 800, unit: 'LOG (KARIB)', at: 0.4, dur: 1.2, y: 470, until: 's2', col: KB.Y },
       stamp: { text: 'ROM SE GHIRA DESH!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '📜', anim: 'bob' }, big: { text: '11 FEB 1929', at: 0.4, until: 's2+1', y: 520, size: 100, col: KB.Y, stroke: 10 },
       stamp: { text: 'LATERAN SANDHI', at: 's2+0.3', y: 680, size: 70 } },
  6: { bg: 'sky', hero: { emoji: '🇻🇦', anim: 'pulse' }, labels: [{ text: 'SABSE CHHOTA DESH...', at: 0.2, until: 's2' }],
       stamp: { text: '3 BAAR SAMA JAAYE!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
