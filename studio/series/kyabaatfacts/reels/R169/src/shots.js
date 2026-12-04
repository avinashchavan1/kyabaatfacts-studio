// ===== R169 · 'India' aur 'Hindustan': dono naam ek nadi se (Shabdon Ki Kahani) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SHABDON KI KAHANI", col: '#3282DC' };
const PHOTOS = { indus: 'proof_indus.jpg', indus2: 'proof_indus2.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '🌊', anim: 'bob' }, card: true },
  2: { bg: 'sky', proof: { key: 'indus', at: 0.3, len: 's2+1.4', label: 'ASLI · SINDHU NADI, LADAKH', credit: 'Bernard Gagnon · Wikimedia · CC BY-SA 4.0', focus: [0.45, 0.72], zoom: 1.45, notes: [{ x: 0.42, y: 0.75, r: 0.09, at: 1.3, text: 'YE HAI SINDHU!', tx: 0.62, ty: 0.42 }] },
       hero: { emoji: '📜', anim: 'bob' }, hero2: { emoji: '🏔️', at: 's3', anim: 'bob' }, stamp: [{ text: 'SINDHU = INDUS', at: 's2+1.5', until: 's3', y: 560, size: 88 }, { text: 'TIBET → ARAB SAAGAR', at: 's3+0.2', y: 560, size: 76 }] },
  3: { bg: 'sunset', hero: { emoji: '🏺', anim: 'bob' }, labels: [{ text: 'PURAANI PERSIAN · 2500+ SAAL PEHLE', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: 'SINDHU → HINDU', at: 0.9, until: 's2', y: 700, size: 84, col: KB.Y, stroke: 12 },
       stamp: { text: 'HINDU + STAN = HINDUSTAN!', at: 's2+0.3', y: 560, size: 62 } },
  4: { bg: 'night', hero: { emoji: '🏛️', anim: 'bob' }, labels: [{ text: 'GREEK: "H" BHI HATAAYA', at: 0.2, until: 's2', fill: KB.W }, { text: 'HERODOTUS KI KITAAB', at: 's2', until: 's3', fill: KB.W }],
       big: { text: 'HINDU → INDOS', at: 0.9, until: 's3', y: 700, size: 84, col: KB.Y, stroke: 12 },
       stamp: { text: 'INDOS → INDIA!', at: 's3+0.2', y: 560, size: 100 }, kya: 's4' },
  5: { bg: 'yellow', hero: { emoji: '📖', anim: 'bob' }, labels: [{ text: '1949 · INDIA + BHARAT OFFICIAL', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'HINDUSTAN: BOLCHAAL MEIN HIT!', at: 's2+0.3', y: 560, size: 58 } },
  6: { bg: 'sky', proof: { key: 'indus2', at: 0.1, len: 3.8, label: 'ASLI · SINDHU NADI', credit: 'Vyacheslav Argenberg · Wikimedia · CC BY 4.0', focus: [0.35, 0.65], zoom: 1.35, notes: [{ x: 0.3, y: 0.66, r: 0.08, at: 0.9, text: 'EK HI NADI!', tx: 0.6, ty: 0.85 }] },
       hero: { emoji: '🌊', anim: 'bob' }, stamp: { text: 'EK HI NADI!', at: 3.9, size: 96 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
