// ===== R150 · Seahorse: jahan papa bachche paida karte hain (Samundar Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SAMUNDAR KE RAAZ", col: '#0277BD' };
const PHOTOS = { seahorse: 'proof_seahorse.jpg', pregnant: 'proof_pregnant.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'ocean', hero: { emoji: '🐴', anim: 'fly' }, hero2: { emoji: '🍼', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'ocean', proof: { key: 'seahorse', at: 0.3, len: 's2+1.2', label: 'ASLI · SEAHORSE', credit: 'Hans Hillewaert · Wikimedia · CC BY-SA 4.0', focus: [0.55, 0.7], zoom: 1.4, notes: [{ x: 0.6, y: 0.7, r: 0.09, at: 1.2, text: 'YAHAN HOTI HAI THAILI', tx: 0.5, ty: 0.32 }] },
       hero: { emoji: '🐴', anim: 'fly' }, stamp: { text: 'BROOD POUCH = THAILI', at: 's2+1.2', y: 560, size: 74 } },
  3: { bg: 'ocean', hero: { emoji: ['💃', '🕺'], anim: 'bob' }, hero2: { emoji: '🥚', at: 's2', anim: 'pulse' }, labels: [{ text: 'PEHLE DANCE...', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'ANDE PAPA KI THAILI MEIN!', at: 's2+0.3', y: 560, size: 62 } },
  4: { bg: 'ocean', proof: { key: 'pregnant', at: 0.3, len: 's2', label: 'ASLI · PREGNANT PAPA', credit: 'Sylke Rohrlach · Wikimedia · CC BY-SA 2.0', focus: [0.53, 0.6], zoom: 1.4, notes: [{ x: 0.53, y: 0.6, r: 0.13, at: 1.0, text: 'PHOOLI THAILI = BACHCHE!', tx: 0.5, ty: 0.9 }] },
       hero: { emoji: '🫧', anim: 'bob' }, counter: { from: 0, to: 1000, unit: 'BACHCHE TAK!', at: 's2+0.2', dur: 1.8, y: 620, col: KB.Y }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🌊', anim: 'shake' }, labels: [{ text: 'SAMUNDAR MUSHKIL HAI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '200 MEIN SE < 1 BADA HOTA', at: 's2-0.6', y: 560, size: 62 } },
  6: { bg: 'sea', hero: { emoji: ['🐉', '🐟'], anim: 'fly' }, labels: [{ text: 'AKELE NAHI!', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'PIPEFISH + SEA DRAGON PAPA BHI!', at: 's2+0.3', y: 560, size: 56 } },
  7: { bg: 'ocean', hero: { emoji: ['🐴', '🏆'], anim: 'bob' }, labels: [{ text: "FATHER'S DAY PAR...", at: 0.2, until: 's2' }],
       stamp: { text: 'SABSE BADA CARD PAPA KO!', at: 's2+0.3', size: 66 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
