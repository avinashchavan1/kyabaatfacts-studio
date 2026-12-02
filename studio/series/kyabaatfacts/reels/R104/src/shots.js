// ===== R104 · Ullu apni gardan 270 degree ghuma sakta hai (Jaanwaron Ki Duniya) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "JAANWARON KI DUNIYA", col: '#58AA32' };
const PHOTOS = { owl: 'proof_owl.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '🦉', anim: 'shake' }, card: true },
  2: { bg: 'night', proof: { key: 'owl', at: 0.3, len: 's2+1', label: 'ASLI · ULLU', credit: 'Dominic Schulz -&gt; flamedominic@web.de · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.45], zoom: 1.3 },
       hero: { emoji: '👀', anim: 'bob' }, stamp: { text: 'AANKHEIN FIX, SIR GHOOMTA!', at: 's2+1', y: 560, size: 66 } },
  3: { bg: 'night', hero: { emoji: '🔬', anim: 'bob' }, labels: [{ text: 'JOHNS HOPKINS · 2013', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '3D SCAN!', at: 's2+0.3', y: 560, size: 96 } },
  4: { bg: 'night', hero: { emoji: '🩸', anim: 'pulse' }, labels: [{ text: 'JABDE KE NEECHE BHANDAAR', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DIMAAG KO KHOON MILTA RAHE!', at: 's2+0.3', y: 560, size: 60 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🦴', anim: 'bob' }, labels: [{ text: 'HADDIYON MEIN EXTRA JAGAH', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NASEIN NAHI KHINCHTI!', at: 's2+0.3', y: 560, size: 72 } },
  6: { bg: 'night', hero: { emoji: '🦉', anim: 'shake' }, labels: [{ text: 'ULLU PEECHHE DEKHE...', at: 0.2, until: 's2' }],
       stamp: { text: 'KHAAS DESIGN!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
