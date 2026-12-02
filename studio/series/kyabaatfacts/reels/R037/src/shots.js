// ===== R037 · Howrah Bridge: ek bhi nut-bolt nahi! (Desh Ke Ajoobe) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DESH KE AJOOBE", col: '#F06E28' };
const PHOTOS = { bridge: 'proof_bridge.jpg', rivets: 'proof_rivets.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '🌉', anim: 'bob' }, card: true,
       proof: { key: 'bridge', at: 's2+0.2', len: 's2+4.2', label: 'ASLI HOWRAH BRIDGE', credit: 'Bernard Gagnon · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.5], zoom: 1.3 } },
  2: { bg: 'yellow', hero: { emoji: ['🚫', '🔩'], anim: 'shake' }, labels: [{ text: 'NUT-BOLT NAHI · RIVET!', at: 0.2, fill: KB.Y }],
       proof: { key: 'rivets', at: 's2', len: 4.0, label: 'ASLI RIVETS', credit: 'Jyotirmai · Flickr · CC BY 2.0', focus: [0.46, 0.42], zoom: 1.5,
                notes: [{ x: 0.46, y: 0.42, r: 0.08, at: 1.0, text: 'YE HAI RIVET', tx: 0.5, ty: 0.12 }] } },
  3: { bg: 'sky', hero: { emoji: '🏗️', anim: 'bob' }, counter: { to: 26000, unit: 'TON STEEL', at: 0.5, dur: 1.5, until: 's2', col: KB.Y },
       stamp: { text: '~23,000 TON: TATA STEEL!', at: 's2+0.2', y: 560, size: 66 } },
  4: { bg: 'night', hero: { emoji: '⚔️', anim: 'shake' }, labels: [{ text: 'DOOSRA VISHWA YUDDH', at: 0.2, until: 's2', fill: KB.Y }],
       compare: { a: ['BHARAT (TATA)', 23000], b: ['ENGLAND', 3000], unit: 'TON', at: 's2', y: 560 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🎉', anim: 'pulse' }, labels: [{ text: '3 FEB 1943 · KHULA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DUNIYA KA 3RA SABSE LAMBA CANTILEVER', at: 's2+0.3', y: 560, size: 52 } },
  6: { bg: 'yellow', hero: { emoji: '🌉', anim: 'bob' }, labels: [{ text: 'AGLI BAAR HOWRAH BRIDGE...', at: 0.2, until: 's2' }],
       stamp: { text: '"SIRF RIVET!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
