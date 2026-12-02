// ===== R119 · Duniya ka sabse purana zinda ped - 4,800 saal! (Duniya Ke Record) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DUNIYA KE RECORD", col: '#B8860B' };
const PHOTOS = { bristlecone: 'proof_bristlecone.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🌲', anim: 'shake' }, card: true },
  2: { bg: 'sunset', proof: { key: 'bristlecone', at: 0.3, len: 's2+1', label: 'ASLI · BRISTLECONE PINE', credit: 'Dcrjsr · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🏔️', anim: 'bob' }, labels: [{ text: 'METHUSELAH · CALIFORNIA', at: 's2+1', fill: KB.Y }] },
  3: { bg: 'sunset', hero: { emoji: '🔍', anim: 'bob' }, labels: [{ text: 'CHHALLE GINO', at: 0.2, until: 1.7, fill: KB.Y }], stamp: { text: 'PED KAATE BINA!', at: 1.8, y: 560, size: 84 } },
  4: { bg: 'sunset', hero: { emoji: '🤫', anim: 'shake' }, labels: [{ text: 'JAGAH = GUPT', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KAUN SA? KOI NAHI JAANTA!', at: 's2+0.3', y: 560, size: 62 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🪓', anim: 'shake' }, labels: [{ text: 'NEVADA · 1964', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '~4,900 SAAL KA PED KATA', at: 's2+0.3', y: 560, size: 64 } },
  6: { bg: 'sunset', hero: { emoji: '🌲', anim: 'bob' }, labels: [{ text: 'PIRAMID SE PURANA...', at: 0.2, until: 's2' }],
       stamp: { text: 'KAHIN CHHUPA HAI!', at: 's2+0.3', size: 80 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
