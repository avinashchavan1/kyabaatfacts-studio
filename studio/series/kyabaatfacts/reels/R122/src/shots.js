// ===== R122 · Space mein awaaz kyun nahi hoti? (Antriksh) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ANTRIKSH", col: '#6E50F0' };
const PHOTOS = { perseus: 'proof_perseus.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'space', hero: { emoji: '😱', anim: 'shake' }, card: true },
  2: { bg: 'space', hero: { emoji: '🔊', anim: 'pulse' }, labels: [{ text: 'AAWAAZ = KAMPAN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'HAWA · PAANI · DEEWAAR', at: 's2+0.1', y: 560, size: 70 } },
  3: { bg: 'space', hero: { emoji: '🌌', anim: 'bob' }, labels: [{ text: 'SPACE = LAGBHAG KHAALI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'AAWAAZ NAHI CHALTI!', at: 's2+0.3', y: 560, size: 76 } },
  4: { bg: 'space', proof: { key: 'perseus', at: 0.3, len: 's2+1', label: 'ASLI · PERSEUS CLUSTER (NASA)', credit: 'NASA · public domain', focus: [0.51, 0.49], zoom: 1.3, notes: [{ x: 0.51, y: 0.49, r: 0.09, at: 1.0, text: 'BLACK HOLE YAHAN', tx: 0.5, ty: 0.14 }] },
       hero: { emoji: '🕳️', anim: 'pulse' }, stamp: { text: 'BLACK HOLE KI AAWAAZ!', at: 's2+1', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🎵', anim: 'shake' }, labels: [{ text: '57 OCTAVE NEECHE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NASA NE UPAR KIYA!', at: 's2+0.3', y: 560, size: 80 } },
  6: { bg: 'space', hero: { emoji: '🎤', anim: 'bob' }, labels: [{ text: 'SPACE ZYAADATAR KHAAMOSH...', at: 0.2, until: 's2' }],
       stamp: { text: 'BLACK HOLE GAATA HAI!', at: 's2+0.3', size: 74 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
