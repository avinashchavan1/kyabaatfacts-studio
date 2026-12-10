// ===== R026 · Japan mein train 20 second jaldi gayi - aur company ne maafi maangi! (Ajeeb Duniya) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AJEEB DUNIYA", col: '#5C6BC0' };
const PHOTOS = { train: 'proof_train.jpg', shinkansen: 'proof_shinkansen.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🚆', anim: 'fly' }, hero2: { emoji: '🙇', at: 's2-0.8', anim: 'bob' }, card: true },
  2: { bg: 'sky', hero: { emoji: '⏱️', anim: 'pulse' }, labels: [{ text: '14 NOV 2017 · TOKYO KE PAAS', at: 0.2, until: 's2' }],
       big: [{ text: '9:44:40 ✓', at: 's2+0.2', until: 's2+2', y: 600, size: 86, col: KB.INK }, { text: '9:44:20 ✗', at: 's2+2', y: 600, size: 86, col: KB.RED }],
       proof: { key: 'train', at: 'end-4.0', len: 3.8, label: 'ASLI PHOTO · TSUKUBA EXPRESS', credit: 'inukkoro · Flickr · CC BY-SA 2.0', focus: [0.38, 0.55], zoom: 1.3 } },
  3: { bg: 'yellow', hero: { emoji: '📝', anim: 'shake' }, labels: [{ text: '"GEHRA KHED HAI"', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['KISI KI TRAIN NAHI CHHUTI', 'AGLI TRAIN: 4 MINUTE MEIN'], at: 's2+0.2', gap: 1.6, y: 560 } },
  4: { bg: 'night', hero: { emoji: '📋', anim: 'pulse' }, labels: [{ text: 'CONDUCTOR NE TIMETABLE NAHI DEKHA', at: 0.2, until: 's2', size: 44 }],
       stamp: { text: '20 SECOND = MAAFI!', at: 's2+0.1', y: 520, size: 80 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🚄', anim: 'fly' }, labels: [{ text: 'BULLET TRAIN?', at: 0.2, until: 's2' }],
       big: { text: '~1.6 MINUTE DERI', at: 's2+0.3', y: 620, size: 86, col: KB.INK },
       proof: { key: 'shinkansen', at: 'end-3.9', len: 3.7, label: 'ASLI PHOTO · SHINKANSEN', credit: 'Charlie fong · Wikimedia · CC BY-SA 4.0', focus: [0.72, 0.5], zoom: 1.6, notes: [{ x: 0.72, y: 0.5, r: 0.12, at: 0.9, text: 'YE RAHI BULLET TRAIN', tx: 0.45, ty: 0.85 }] } },
  6: { bg: 'yellow', hero: { emoji: '🕐', anim: 'shake' }, labels: [{ text: '"BAS 5 MINUTE..."', at: 0.2, until: 's2' }],
       hero2: { emoji: '🙇', at: 's2', anim: 'bob' }, stamp: { text: '"20 SECOND PE BHI MAAFI!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
