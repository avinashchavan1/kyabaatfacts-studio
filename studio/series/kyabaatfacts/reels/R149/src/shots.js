// ===== R149 · 'OK' kahan se aaya? (Shabdon Ki Kahani) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SHABDON KI KAHANI", col: '#3282DC' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '👌', anim: 'pulse' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '📰', anim: 'bob', y: 1130, size: 170 }, labels: [{ text: 'BOSTON · 1830s', at: 0.2, until: 's2', fill: KB.W }],
       list: { items: ['NG = "NO GO"', 'SP = "SMALL POTATOES"', 'OK = ?'], at: 's2+0.2', gap: 1.0, y: 560 } },
  3: { bg: 'sunset', hero: { emoji: '🗞️', anim: 'shake', y: 1130, size: 170 }, labels: [{ text: '23 MARCH 1839', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: 'O.K. = OLL KORRECT', at: 's2', y: 600, size: 74, col: KB.W, stroke: 14 }, stamp: { text: '= ALL CORRECT!', at: 's2+1.6', y: 760, size: 80 }, kya: 's3' },
  4: { bg: 'night', hero: { emoji: '🗳️', anim: 'bob' }, labels: [{ text: '1840 · CHUNAAV', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'OK = OLD KINDERHOOK', at: 's2+0.3', y: 560, size: 68 } },
  5: { bg: 'night', hero: { emoji: '🤔', anim: 'bob' }, hero2: { emoji: '📚', at: 's3', anim: 'pulse' }, labels: [{ text: '100% TAY NAHI', at: 0.2, until: 's2', fill: KB.W }, { text: 'CHOCTAW "OKEH"? WEST AFRICA?', at: 's2', until: 's3', fill: KB.Y }],
       stamp: { text: 'ZYAADATAR DICTIONARY: BOSTON', at: 's3+0.3', y: 560, size: 56 } },
  6: { bg: 'yellow', hero: { emoji: '👌', anim: 'shake' }, labels: [{ text: 'JAB BHI "OK" BOLO...', at: 0.2, until: 's2' }],
       stamp: { text: '190 SAAL PURAANA MAZAAK!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
