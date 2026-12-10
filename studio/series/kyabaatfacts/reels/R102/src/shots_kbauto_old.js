// ===== R102 · Phone vibrate hua... par hua hi nahi! (phantom vibration) (Dimaag Ka Khel) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DIMAAG KA KHEL", col: '#6A1B9A' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '📳', anim: 'shake' }, hero2: { emoji: '🤨', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'night', hero: { emoji: '👻', anim: 'bob' }, labels: [{ text: "'PHANTOM VIBRATION'", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'BHOOTIYA VIBRATION!', at: 's2+0.3', y: 560, size: 80 } },
  3: { bg: 'night', hero: { emoji: '🏥', anim: 'bob' }, labels: [{ text: 'BMJ · 2010', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { to: 68, unit: '% STAFF!', at: 's2+0.2', dur: 1.0, y: 470, col: KB.Y } },
  4: { bg: 'night', hero: { emoji: '🎓', anim: 'pulse' }, labels: [{ text: '2012 · COLLEGE STUDENTS', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { to: 90, unit: '% (KARIB)!', at: 's2', dur: 1.0, y: 470, col: KB.Y }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🧠', anim: 'pulse' }, labels: [{ text: 'PAKKA NAHI PATA', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '👖', at: 's2', anim: 'shake' }, stamp: { text: 'KAPDE KI RAGAD = VIBRATION?', at: 's2+0.6', y: 560, size: 58 } },
  6: { bg: 'night', hero: { emoji: '📳', anim: 'shake' }, labels: [{ text: 'JEB VIBRATE, PHONE CHUP...', at: 0.2, until: 's2' }],
       stamp: { text: 'WOH DIMAAG THA!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
