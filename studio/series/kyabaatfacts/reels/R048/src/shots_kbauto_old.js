// ===== R048 · Chai India mein popular kaise hui? Ek ad campaign se! (Khaane Ka Itihaas) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "KHAANE KA ITIHAAS", col: '#E24682' };
const PHOTOS = { garden: 'proof_garden.jpg', chai: 'proof_chai.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '☕', anim: 'bob' }, hero2: { emoji: '🤷', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🌿', anim: 'bob' }, labels: [{ text: 'ASSAM KE JUNGLE', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '1823', at: 's2+0.2', y: 600, size: 120, col: KB.RED } },
  3: { bg: 'sky', proof: { key: 'garden', at: 0.4, len: 's2', label: 'ASLI · ASSAM KA CHAI BAAGAN', credit: 'Bidyut Gogoi · Wikimedia · CC BY 2.0', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🚢', anim: 'fly' }, counter: { to: 90, unit: '% FASAL VIDESH!', at: 's2+0.2', dur: 1.2, y: 620, col: KB.RED } },
  4: { bg: 'yellow', hero: { emoji: '🚂', anim: 'fly' }, labels: [{ text: '1930s · TEA CAMPAIGN', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['STATION PE MUFT CHAI', 'BANANE KE POSTER', 'CHAI VANS'], at: 's2', gap: 1.0, y: 380 },
       stamp: { text: 'LAT LAG GAYI!', at: 's3-0.5', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'yellow', proof: { key: 'chai', at: 's2', len: 4.0, label: 'APNI WALI CHAI', credit: 'Navaneethpp · Wikimedia · CC BY 4.0', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🥛', anim: 'bob' }, labels: [{ text: 'INDIAN STYLE', at: 0.2, until: 's2', fill: KB.Y }] },
  6: { bg: 'yellow', hero: { emoji: '☕', anim: 'bob' }, labels: [{ text: 'CUTTING CHAI...', at: 0.2, until: 's2' }],
       stamp: { text: 'AD CAMPAIGN KA KAMAAL!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
