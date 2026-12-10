// ===== R046 · Ek desh jahan saal mein 13 mahine: Ethiopia (Ajeeb Duniya) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AJEEB DUNIYA", col: '#5C6BC0' };
const PHOTOS = { adey: 'proof_adey.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🗓️', anim: 'shake' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🇪🇹', anim: 'bob' }, labels: [{ text: 'ETHIOPIA · AFRICA', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '12 × 30 DIN', at: 's2+0.2', y: 600, size: 96 } },
  3: { bg: 'sky', hero: { emoji: '✨', anim: 'pulse' }, big: { text: '13VAN: PAGUME', at: 0.2, until: 's2', y: 450, size: 76 },
       counter: { to: 5, unit: 'DIN KA!', at: 0.8, dur: 1.0, y: 680, until: 's2', col: KB.RED },
       stamp: { text: 'LEAP YEAR MEIN 6!', at: 's2+0.1', y: 620, size: 72 } },
  4: { bg: 'yellow', proof: { key: 'adey', at: 0.4, len: 's2', label: 'ADEY ABEBA · NAYE SAAL KE PHOOL', credit: 'Luke Lythgoe · iNaturalist · CC BY-SA 4.0', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🎉', anim: 'pulse' }, big: { text: '11 SEPTEMBER', at: 0.4, until: 's2', y: 560, size: 84 },
       stamp: { text: '7-8 SAAL PEECHHE!', at: 's2+0.2', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🧮', anim: 'shake' }, labels: [{ text: 'PEECHHE KYUN?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GINTI ALAG HISAAB SE!', at: 's2+0.6', y: 560, size: 68 } },
  6: { bg: 'yellow', hero: { emoji: '🇪🇹', anim: 'bob' }, labels: [{ text: 'SAAL MEIN 12 MAHINE?', at: 0.2, until: 's2' }],
       stamp: { text: 'ETHIOPIA MEIN 13!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
