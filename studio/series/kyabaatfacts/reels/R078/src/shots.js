// ===== R078 · Sher Shah Suri: 5 saal ka raja, sadiyon ki virasat (Itihaas Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ITIHAAS KE RAAZ", col: '#C47832' };
const PHOTOS = { coin: 'proof_coin.jpg', tomb: 'proof_tomb.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '👑', anim: 'pulse' }, hero2: { emoji: '🛣️', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '⚔️', anim: 'shake' }, labels: [{ text: 'SHER SHAH SURI', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '1540 · DILLI', at: 's2+0.3', y: 560, size: 104, col: KB.RED } },
  3: { bg: 'yellow', hero: { emoji: '🛣️', anim: 'bob' }, labels: [{ text: "'SADAK-E-AZAM'", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '= GRAND TRUNK ROAD!', at: 's2+0.3', y: 560, size: 78 } },
  4: { bg: 'yellow', hero: { emoji: '🏨', anim: 'bob' }, labels: [{ text: 'HAR KUCH DOORI PE SARAI', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🐎', at: 's2', anim: 'fly' }, stamp: { text: 'GHODON SE DAUDTI KHABAR!', at: 's2+0.3', y: 560, size: 64 }, kya: 's3' },
  5: { bg: 'yellow', proof: { key: 'coin', at: 0.3, len: 's2', label: 'ASLI · SHER SHAH KA RUPIYA', credit: 'Drnsreedhar · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🕯️', anim: 'bob' }, big: { text: '1545 · KALINJAR', at: 's2', y: 520, size: 96, col: KB.RED } },
  6: { bg: 'yellow', proof: { key: 'tomb', at: 0.2, len: 's2+1', label: 'ASLI · SHER SHAH KA MAQBARA, SASARAM', credit: 'Nandanupadhyay · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🛣️', anim: 'bob' }, stamp: { text: '5 SAAL, SADIYON KI VIRAASAT!', at: 's2+1', size: 58 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
