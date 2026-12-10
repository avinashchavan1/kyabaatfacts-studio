// ===== R086 · Blue whale: duniya ka sabse bada jaanwar, kabhi ka bhi (Samundar Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SAMUNDAR KE RAAZ", col: '#0277BD' };
const PHOTOS = { whale: 'proof_whale.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sea', hero: { emoji: '🦕', anim: 'shake' }, hero2: { emoji: '🐋', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sea', proof: { key: 'whale', at: 's2', len: 4.0, label: 'ASLI · BLUE WHALE', credit: 'Oregon State University · Flickr · CC BY-SA 2.0', focus: [0.55, 0.55], zoom: 1.3 },
       hero: { emoji: '🚌', anim: 'fly' }, counter: { to: 30, unit: 'METER+', at: 0.4, dur: 1.0, y: 470, until: 's2', col: KB.Y } },
  3: { bg: 'sea', hero: { emoji: '🐘', anim: 'bob' }, counter: { to: 190, unit: 'TON TAK!', at: 0.4, dur: 1.2, y: 470, col: KB.Y },
       stamp: { text: 'DARJANON HAATHI!', at: 's2+0.3', y: 580, size: 80 } },
  4: { bg: 'sea', hero: { emoji: '📏', anim: 'pulse' }, big: { text: '1909 · 33+ METER', at: 0.4, until: 's2', y: 520, size: 92, col: KB.Y, stroke: 10 },
       stamp: { text: 'KOI DINO ITNA BHAARI NAHI!', at: 's2+0.3', y: 560, size: 62 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🦐', anim: 'bob' }, labels: [{ text: 'KHAANA: CHHOTE KRILL', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'MUNH BHAR-BHAR KE CHHAANNA!', at: 's2+0.3', y: 560, size: 58 } },
  6: { bg: 'sea', hero: { emoji: '🐋', anim: 'bob' }, labels: [{ text: 'ITIHAAS KA SABSE BADA JAANWAR...', at: 0.2, until: 's2' }],
       stamp: { text: 'ABHI SAMUNDAR MEIN!', at: 's2+0.3', size: 70 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
