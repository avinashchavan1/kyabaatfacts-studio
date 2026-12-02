// ===== R092 · Oont kubad mein paani bharta hai? Myth! (Myth or Fact?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "MYTH OR FACT?", col: '#FF4B3E' };
const PHOTOS = { camel: 'proof_camel.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🐪', anim: 'bob' }, hero2: { emoji: '🧈', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'yellow', proof: { key: 'camel', at: 0.3, len: 's2+0.4', label: 'ASLI · OONT KA KUBAD', credit: 'Clément Bardot · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.4], zoom: 1.3 },
       hero: { emoji: '🍱', anim: 'bob' }, stamp: { text: 'KHAANE KA BHANDAAR!', at: 's2+0.5', y: 560, size: 76 } },
  3: { bg: 'yellow', hero: { emoji: '💧', anim: 'pulse' }, labels: [{ text: 'CHARBI JALI...', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'THODA PAANI BHI BANA!', at: 's2+0.3', y: 560, size: 74 } },
  4: { bg: 'yellow', hero: { emoji: '🩸', anim: 'pulse' }, labels: [{ text: 'LAAL RAKT KAN: ANDAAKAAR', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'GAADHA KHOON BHI BAHE!', at: 's2+0.3', y: 560, size: 72 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🚰', anim: 'shake' }, counter: { to: 100, unit: 'LITRE EK BAAR MEIN!', at: 's2', dur: 1.2, y: 470, col: KB.RED } },
  6: { bg: 'yellow', hero: { emoji: '🐪', anim: 'bob' }, labels: [{ text: 'KUBAD = PAANI KI TANKI?', at: 0.2, until: 's2' }],
       stamp: { text: 'NAHI, TIFFIN BOX!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
