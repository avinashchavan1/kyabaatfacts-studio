// ===== R076 · Wi-Fi ka 'Fi' kisi cheez ka short form nahi hai! (Tech Ka Jaadu) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "TECH KA JAADU", col: '#00838F' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '📶', anim: 'pulse' }, hero2: { emoji: '🤯', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'night', hero: { emoji: '😴', anim: 'bob' }, big: { text: 'IEEE 802.11b DIRECT SEQUENCE', at: 0.4, y: 520, size: 52, col: KB.Y, stroke: 8 },
       stamp: { text: 'KAUN YAAD RAKHE?', at: 's2+0.3', y: 620, size: 76 } },
  3: { bg: 'night', hero: { emoji: '🏢', anim: 'bob' }, labels: [{ text: 'BRANDING COMPANY: INTERBRAND', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { to: 10, unit: 'NAAM SUJHAAYE', at: 's2+0.2', dur: 0.8, y: 470, col: KB.Y } },
  4: { bg: 'night', hero: { emoji: '🎵', anim: 'pulse' }, labels: [{ text: 'HI-FI → WI-FI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: "'KOI MATLAB NAHI!'", at: 's2+0.3', y: 560, size: 88 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🏷️', anim: 'shake' }, labels: [{ text: 'BAAD MEIN JUDI TAGLINE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'CONFUSION SHURU!', at: 's2+0.3', y: 560, size: 80 } },
  6: { bg: 'night', hero: { emoji: '🔑', anim: 'bob' }, labels: [{ text: 'WI-FI KA PASSWORD?', at: 0.2, until: 's2' }],
       stamp: { text: 'NAAM KA MATLAB: ZERO!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
