// ===== R094 · Ubaasi kyun aati hai? Science ko bhi poora pata nahi! (Sharir Ka Sach) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SHARIR KA SACH", col: '#D6336C' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '🥱', anim: 'pulse' }, hero2: { emoji: '🤷', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'night', hero: { emoji: '🫁', anim: 'bob' }, labels: [{ text: "'OXYGEN KE LIYE?'", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1987: NAHI!', at: 's2+0.4', y: 560, size: 96 } },
  3: { bg: 'night', hero: { emoji: '🧠', anim: 'pulse' }, labels: [{ text: 'DIMAAG KA AC?', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '❄️', at: 's2', anim: 'pulse' }, stamp: { text: 'SHAAYAD THANDA KARTI HAI', at: 's2+0.3', y: 560, size: 64 } },
  4: { bg: 'night', hero: { emoji: '🦁', anim: 'bob' }, counter: { to: 101, unit: 'PRAJAATIYAAN', at: 0.4, dur: 1.2, y: 470, until: 's2', col: KB.Y },
       stamp: { text: 'BADA DIMAAG = LAMBI UBAASI!', at: 's2+0.3', y: 560, size: 62 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🐕', anim: 'shake' }, labels: [{ text: 'UBAASI FAILTI KYUN?', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { to: 69, unit: '% KO AA GAYI!', at: 's2+0.3', dur: 1.0, y: 470, col: KB.Y } },
  6: { bg: 'night', hero: { emoji: '🥱', anim: 'pulse' }, labels: [{ text: 'TOH... UBAASI AAI?', at: 0.2, until: 's2' }],
       stamp: { text: 'SCIENCE BHI CONFUSED!', at: 's2+0.3', size: 70 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
