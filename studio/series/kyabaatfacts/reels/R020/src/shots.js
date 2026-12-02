// ===== R020 · Hichki kyun aati hai? (Sharir Ka Sach) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SHARIR KA SACH", col: '#D6336C' };
const PHOTOS = { soda: 'proof_soda.jpg', pig: 'proof_pig.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '😮', anim: 'shake' }, card: true, counter: { to: 68, unit: 'SAAL!', at: 0.5, dur: 1.2, y: 690, until: 's2' } },
  2: { bg: 'sky', hero: { emoji: '🫁', anim: 'pulse' }, labels: [{ text: 'DIAPHRAGM', at: 0.4, until: 's2+0.2', fill: KB.Y }], stamp: { text: 'HAR SAANS MEIN UPAR-NEECHE', at: 's2+0.2', y: 620, size: 60, col: KB.INK } },
  3: { bg: 'yellow', hero: { emoji: '💨', anim: 'fly' }, hero2: { emoji: '🗣️', at: 's2', anim: 'shake' },
       labels: [{ text: 'JHATKA! HAWA ANDAR', at: 0.2, until: 's2' }], stamp: { text: 'HIC!', at: 'end-1.2', y: 640, size: 140 } },
  4: { bg: 'sky', hero: { emoji: ['🍛', '🥤', '🥶'], anim: 'bob', y: 1110 }, labels: [{ text: 'JHATKA KYUN?', at: 0.2, until: 's2' }],
       list: { items: ['ZYADA KHANA', 'COLD DRINK', 'HAWA NIGALNA', 'THANDA-GARAM', 'EXCITEMENT'], at: 's2+0.1', gap: 0.75, y: 380 },
       proof: { key: 'soda', at: 'end-4.2', len: 4.0, label: 'BUBBLES = HAWA', credit: 'Andrew The Professor · Flickr · CC BY 2.0', focus: [0.5, 0.5], zoom: 1.4 } },
  5: { bg: 'night', proof: { key: 'pig', at: 0.3, len: 's2-0.1', label: '1922: SUAR TAULTE HUE SHURU HUI', credit: 'Kelly Hau Photography · Flickr · CC BY 2.0', focus: [0.62, 0.55], zoom: 1.3 },
       hero: { emoji: '⏳', anim: 'pulse' }, counter: { to: 43, unit: 'CRORE HICHKIYAN', at: 's2', dur: 1.3, col: KB.Y }, kya: 's3' },
  6: { bg: 'yellow', hero: { emoji: '🩺', anim: 'bob' }, labels: [{ text: '48 GHANTE+ ? DOCTOR!', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '😮', at: 's2', anim: 'shake' }, stamp: { text: '"68 SAAL JHELI THI!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
