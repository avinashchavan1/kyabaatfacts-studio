// ===== R066 · Namaste ka asli matlab kya hai? (Shabdon Ki Kahani) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SHABDON KI KAHANI", col: '#3282DC' };
const PHOTOS = { hands: 'proof_hands.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🙏', anim: 'pulse' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '📜', anim: 'bob' }, big: { text: 'NAMAH + TE', at: 0.4, until: 's2', y: 520, size: 104, col: KB.RED },
       stamp: { text: '= AAPKO PRANAAM!', at: 's2+0.6', y: 560, size: 80 } },
  3: { bg: 'yellow', proof: { key: 'hands', at: 0.4, len: 's2+0.6', label: 'ANJALI MUDRA', credit: 'Veit Zahlaus · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🙏', anim: 'pulse' }, labels: [{ text: "'ANJ' = SAMMAAN", at: 's2', fill: KB.W }] },
  4: { bg: 'sky', hero: { emoji: '🦠', anim: 'shake' }, labels: [{ text: '2020 · CORONA', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🙏', at: 's2', anim: 'pulse' }, stamp: { text: 'HANDSHAKE NAHI, NAMASTE!', at: 's2+0.3', y: 560, size: 64 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🤝', anim: 'shake' }, hero2: { emoji: '🙏', at: 's2', anim: 'pulse' }, labels: [{ text: 'NA CHHOONA, NA BOLNA', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'BAS HAATH JODO!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'yellow', hero: { emoji: '🙏', anim: 'pulse' }, labels: [{ text: 'AGLI BAAR NAMASTE KARO...', at: 0.2, until: 's2' }],
       stamp: { text: "'AAPKO PRANAAM!'", at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
