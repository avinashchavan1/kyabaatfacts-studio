// ===== R047 · 'Rupee' ka matlab kya hai? Chaandi! (Shabdon Ki Kahani) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SHABDON KI KAHANI", col: '#3282DC' };
const PHOTOS = { coin: 'proof_coin.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🪙', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'SANSKRIT: RUPYA', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['RUPYA = SIKKA BANI CHAANDI', 'ROOP = SHAKAL, CHHAAP'], at: 's2+0.2', gap: 1.4, y: 520 } },
  3: { bg: 'yellow', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: 'SHER SHAH SURI · 1540s', at: 0.2, until: 's2', fill: KB.Y }],
       proof: { key: 'coin', at: 0.5, len: 's2-0.5', label: 'ASLI · SHER SHAH KA RUPIYA', credit: 'Drnsreedhar at English Wikipedia · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.5], zoom: 1.3 },
       counter: { to: 178, unit: 'GRAIN · ~11.6 G', at: 's2+0.3', dur: 1.2, y: 600, col: KB.RED } },
  4: { bg: 'yellow', hero: { emoji: '🏛️', anim: 'pulse' }, labels: [{ text: 'RBI: AAJ KE RUPEE KA POORVAJ', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '~500 SAAL PURAANA NAAM!', at: 's2+0.2', y: 560, size: 66 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '✏️', anim: 'shake' }, labels: [{ text: '₹ SIGN · 2010', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: 'र + R = ₹', at: 's2+0.2', y: 600, size: 110 } },
  6: { bg: 'yellow', hero: { emoji: '🪙', anim: 'bob' }, labels: [{ text: 'RUPAYE GINO...', at: 0.2, until: 's2' }],
       stamp: { text: 'CHAANDI GIN RAHE HO!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
