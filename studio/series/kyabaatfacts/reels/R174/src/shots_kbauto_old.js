// ===== R174 · Idli: kya ye Indonesia se aayi? (Khaane Ka Itihaas) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "KHAANE KA ITIHAAS", col: '#E24682' };
const PHOTOS = { idli: 'proof_idli.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'kitchen', hero: { emoji: '🍚', anim: 'bob' }, hero2: { emoji: '🏝️', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'kitchen', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: '920 CE · KANNADA KITAAB', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: '"IDDALIGE"', at: 1.0, until: 's2', y: 690, size: 90, col: KB.Y, stroke: 12 },
       stamp: { text: 'SIRF URAD DAAL, CHAAWAL NAHI!', at: 's2+0.3', y: 560, size: 58 } },
  3: { bg: 'kitchen', proof: { key: 'idli', at: 0.3, len: 's2', label: 'ASLI · AAJ KI IDLI', credit: 'Shalem Pravas Valaparla · Wikimedia · CC BY-SA 4.0', focus: [0.56, 0.55], zoom: 1.4, notes: [{ x: 0.56, y: 0.53, r: 0.17, at: 1.2, text: 'CHAAWAL + KHAMEER + BHAAP', tx: 0.42, ty: 0.88 }] },
       list: { items: ['CHAAWAL', 'LAMBA FERMENTATION', 'BHAAP MEIN PAKAANA'], at: 's2', gap: 0.5, y: 560 },
       stamp: { text: '1250 KE BAAD HI!', at: 's2+1.9', y: 1000, size: 90 } },
  4: { bg: 'sunset', hero: { emoji: '👨‍🍳', anim: 'bob' }, hero2: { emoji: '⛵', at: 's2', anim: 'fly' }, labels: [{ text: 'K. T. ACHAYA KA ANDAAZA', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '800-1200 CE · INDONESIA SE?', at: 's2+0.3', y: 560, size: 62 }, kya: 's3' },
  5: { bg: 'kitchen', hero: { emoji: '🔍', anim: 'shake' }, hero2: { emoji: '🫙', at: 's2', anim: 'bob' }, labels: [{ text: '"KEDLI" KI RECIPE?', at: 0.2, until: 's2', fill: KB.W }],
       stamp: [{ text: 'AAJ TAK NAHI MILI!', at: 1.4, until: 's2', y: 650, size: 74 }, { text: 'BHAARAT MEIN BHI MUMKIN!', at: 's2+0.3', y: 560, size: 68 }] },
  6: { bg: 'kitchen', hero: { emoji: '🍚', anim: 'bob' }, labels: [{ text: 'IDLI INDONESIA SE...?', at: 0.2, until: 's2' }],
       stamp: { text: 'SHAAYAD! SIRF THEORY', at: 's2+0.3', size: 80 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
