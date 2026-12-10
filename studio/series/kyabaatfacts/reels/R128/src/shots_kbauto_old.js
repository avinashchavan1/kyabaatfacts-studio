// ===== R128 · Railway patri ke beech pathar kyun bichhe hote hain? (Aisa Kyun?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AISA KYUN?", col: '#00897B' };
const PHOTOS = { ballast: 'proof_ballast.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '🚆', anim: 'shake' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🏋️', anim: 'bob' }, labels: [{ text: 'BALLAST', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1: VAZAN PHAILAAO', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'sky', hero: { emoji: '🛤️', anim: 'bob' }, labels: [{ text: 'SLEEPERS KO PAKDO', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '2: KHISAKNE NA DO', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'sky', proof: { key: 'ballast', at: 0.3, len: 's2+1', label: 'ASLI · BALLAST', credit: 'August Geyler · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🪨', anim: 'shake' }, stamp: { text: 'NUKEELE = LOCK!', at: 's2+1', y: 560, size: 90 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🌧️', anim: 'bob' }, labels: [{ text: '3: PAANI NIKLE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PAUDHE NAHI UGTE', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'sky', hero: { emoji: '🚆', anim: 'bob' }, labels: [{ text: 'MAAMOOLI PATTHAR...', at: 0.2, until: 's2' }],
       stamp: { text: 'BADA KAAM!', at: 's2+0.3', size: 100 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
