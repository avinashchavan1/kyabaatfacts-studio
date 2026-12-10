// ===== R057 · Goldfish ki memory 3 second? Myth! (Myth or Fact?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "MYTH OR FACT?", col: '#FF4B3E' };
const PHOTOS = { goldfish: 'proof_goldfish.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sea', hero: { emoji: '🐟', anim: 'bob' }, card: true },
  2: { bg: 'sea', hero: { emoji: '⏱️', anim: 'shake' }, list: { items: ['3 SECOND?', '2 SECOND?', '10 SECOND?'], at: 0.4, gap: 0.8, y: 380 } },
  3: { bg: 'sea', proof: { key: 'goldfish', at: 0.4, len: 's2', label: 'ASLI GOLDFISH', credit: 'Jackson Kusack · Wikimedia · CC0', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🕹️', anim: 'pulse' }, stamp: { text: 'LEVER DABAO = KHAANA!', at: 's2+0.2', y: 560, size: 70 } },
  4: { bg: 'sea', hero: { emoji: '⏰', anim: 'shake' }, labels: [{ text: 'DIN MEIN BAS 1 GHANTA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'THEEK USI GHANTE!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🧠', anim: 'pulse' }, labels: [{ text: 'VAIGYANIK KEHTE HAIN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1950s SE PATA HAI!', at: 's2+0.3', y: 560, size: 76 } },
  6: { bg: 'sea', hero: { emoji: '🐟', anim: 'bob' }, labels: [{ text: "'GOLDFISH JAISI YAADDAASHT'?", at: 0.2, until: 's2' }],
       stamp: { text: 'MAHINON YAAD RAKHTI HAI!', at: 's2+0.3', size: 64 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
