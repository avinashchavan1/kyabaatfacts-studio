// ===== R038 · Brihadeeswarar ki parchhai zameen pe nahi padti? (Myth or Fact?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "MYTH OR FACT?", col: '#FF4B3E' };
const PHOTOS = { temple: 'proof_temple.jpg', shadow: 'proof_shadow.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🛕', anim: 'bob' }, card: true },
  2: { bg: 'sky', hero: { emoji: '👑', anim: 'pulse' }, labels: [{ text: 'RAJARAJA CHOLA · 1010', at: 0.2, until: 's2', fill: KB.Y }],
       proof: { key: 'temple', at: 0.9, len: 's2+1', label: 'ASLI BRIHADEESWARAR, THANJAVUR', credit: 'Stories Through Lense · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.4], zoom: 1.3 },
       counter: { to: 66, unit: 'METER UNCHA!', at: 's2+1.2', dur: 1.0, col: KB.Y, y: 640 } },
  3: { bg: 'yellow', hero: { emoji: '☀️', anim: 'pulse' }, labels: [{ text: 'VIGYAAN KA NIYAM', at: 0.2, until: 's2' }],
       stamp: { text: 'HAR CHEEZ KI PARCHHAAI!', at: 's2+0.1', y: 560, size: 70 } },
  4: { bg: 'sky', hero: { emoji: '🌳', anim: 'bob' }, labels: [{ text: 'TASVEERON MEIN?', at: 0.2, until: 's2' }],
       proof: { key: 'shadow', at: 0.5, len: 's2+1.5', label: 'ASLI PARCHHAAI', credit: '', focus: [0.5, 0.6], zoom: 1.3 },
       stamp: { text: 'PARCHHAAI PADTI HAI!', at: 's2', y: 520, size: 76 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🫣', anim: 'shake' }, labels: [{ text: 'GAAYAB NAHI · CHHUP JAATI HAI', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🛕', at: 's2', anim: 'pulse' }, stamp: { text: '1000+ SAAL SE KHADA!', at: 's2+0.3', y: 560, size: 72 } },
  6: { bg: 'yellow', hero: { emoji: '🌄', anim: 'bob' }, labels: [{ text: '"PARCHHAAI NAHI PADTI?"', at: 0.2, until: 's2' }],
       stamp: { text: '"SHAAM KO JAAKE DEKHO!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
