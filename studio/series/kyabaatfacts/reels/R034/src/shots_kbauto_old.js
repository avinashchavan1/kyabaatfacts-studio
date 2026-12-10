// ===== R034 · Bharat ki pehli train: 1853, Bombay se Thane (Bharat Ka Pehla) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "BHARAT KA PEHLA", col: '#C2185B' };
const PHOTOS = { csmt: 'proof_csmt.jpg', steam: 'proof_steam.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🚂', anim: 'fly' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🚉', anim: 'bob' }, labels: [{ text: 'BORI BUNDER = AAJ KA CSMT', at: 0.2, until: 's2', fill: KB.Y }],
       proof: { key: 'csmt', at: 0.9, len: 's2-0.1', label: 'ASLI PHOTO · CSMT, MUMBAI', credit: 'PadFoot2008 · Wikimedia · CC0', focus: [0.5, 0.45], zoom: 1.3 },
       counter: { to: 34, unit: 'KM TAK', at: 's2+0.2', dur: 1.2, col: KB.Y, y: 640 } },
  3: { bg: 'yellow', hero: { emoji: '👥', anim: 'pulse' }, counter: { to: 400, unit: 'LOG', at: 0.6, dur: 1.2, until: 's2', y: 640 },
       hero2: { emoji: ['🚂', '🚂', '🚂'], at: 's2', anim: 'bob' }, stamp: { text: '3 BHAAP KE ENGINE!', at: 's2+0.3', y: 560, size: 72 },
       proof: { key: 'steam', at: 'end-3.9', len: 3.7, label: 'ASLI BHAAP KA ENGINE (PRESERVED)', credit: 'Santulan Mahanta · Flickr · CC BY 2.0', focus: [0.6, 0.45], zoom: 1.3 } },
  4: { bg: 'night', hero: { emoji: '🚂', anim: 'pulse' }, labels: [{ text: 'ENGINES KE NAAM?', at: 0.2, until: 's2' }],
       list: { items: ['SAHIB', 'SULTAN', 'SINDH'], at: 's2', gap: 0.7, y: 360 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🛤️', anim: 'bob' }, labels: [{ text: 'GREAT INDIAN PENINSULA RAILWAY', at: 0.2, until: 's2', size: 46 }],
       stamp: { text: 'PEHLI PASSENGER TRAIN!', at: 's2+0.6', y: 560, size: 70 } },
  6: { bg: 'yellow', hero: { emoji: '🚆', anim: 'fly' }, labels: [{ text: 'AGLI BAAR TRAIN MEIN...', at: 0.2, until: 's2' }],
       stamp: { text: '"SAHIB, SULTAN, SINDH!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
