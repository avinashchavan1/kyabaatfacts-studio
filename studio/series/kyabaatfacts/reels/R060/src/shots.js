// ===== R060 · Kalinga ki jung ne Ashoka ko kaise badal diya (Itihaas Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ITIHAAS KE RAAZ", col: '#C47832' };
const PHOTOS = { edict: 'proof_edict.jpg', capital: 'proof_capital.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '⚔️', anim: 'shake' }, hero2: { emoji: '😔', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'night', hero: { emoji: '👑', anim: 'bob' }, big: { text: '~260 BCE', at: 0.4, until: 's2', y: 520, size: 110, col: KB.Y, stroke: 10 },
       labels: [{ text: 'KALINGA = AAJ KA ODISHA', at: 's2', fill: KB.Y }] },
  3: { bg: 'night', proof: { key: 'edict', at: 0.4, len: 4.0, label: 'ASLI · DHAULI KA SHILALEKH', credit: 'Bhajish Bharathan · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🪨', anim: 'bob' }, list: { items: ['1 LAAKH MAARE GAYE', '1.5 LAAKH BANDI'], at: 's2', gap: 1.6, y: 420 } },
  4: { bg: 'night', hero: { emoji: '💔', anim: 'pulse' }, labels: [{ text: 'SHILALEKH 13', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GALTI PATTHAR PE LIKHWAAI!', at: 's2+0.3', y: 560, size: 62 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '☸️', anim: 'pulse' }, labels: [{ text: "'DHAMMA' = ACHHA VYAVHAAR", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'POORE DESH MEIN SANDESH!', at: 's2+0.3', y: 560, size: 64 } },
  6: { bg: 'night', proof: { key: 'capital', at: 0.4, len: 's2', label: 'ASLI · SARNATH KA SHER-STAMBH', credit: 'Skirti.codes · Wikimedia · CC BY 4.0', focus: [0.5, 0.4], zoom: 1.3 },
       hero: { emoji: '🦁', anim: 'pulse' }, labels: [{ text: 'BHARAT KA RASHTRIYA CHINH', at: 0.2, until: 's2', fill: KB.Y }], stamp: { text: 'PACHHTAAYE RAJA KI NISHAANI', at: 's2+0.3', size: 58 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
