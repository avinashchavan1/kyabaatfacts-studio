// ===== R162 · Pehli vaccine: Edward Jenner aur gaay ki chechak (1796) (Kisne Banaya?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "KISNE BANAYA?", col: '#7B5E3B' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '💉', anim: 'shake' }, hero2: { emoji: '🐄', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '🦠', anim: 'pulse' }, labels: [{ text: 'CHECHAK (SMALLPOX)', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '~30% MAUT', at: 1.2, until: 's2', y: 690, size: 96, col: KB.W, stroke: 14 },
       counter: { from: 0, to: 30, unit: 'CRORE TAK (1900s)', at: 's2+0.3', y: 620, size: 84, col: KB.Y } },
  3: { bg: 'sunset', hero: ['🐄', '🛡️'], labels: [{ text: 'KAUPOX = HALKI BEEMAARI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'CHECHAK NAHI HOTI?!', at: 's2+0.3', y: 560, size: 80 } },
  4: { bg: 'sunset', hero: { emoji: '🖐️', anim: 'bob' }, hero2: { emoji: '💉', at: 's2', anim: 'pulse' }, labels: [{ text: '14 MAY 1796', at: 0.2, until: 's2', fill: KB.Y }, { text: 'JAMES PHIPPS · 8 SAAL', at: 's2', until: 's3', fill: KB.Y }],
       stamp: { text: 'BEEMAARI HUI HI NAHI!', at: 's3', y: 560, size: 76 }, kya: 's4' },
  5: { bg: 'sunset', hero: { emoji: '🐄', anim: 'bob' }, labels: [{ text: 'GAAY KA NAAM: BLOSSOM', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: 'VACCA = GAAY', at: 's2+0.6', y: 620, size: 96, col: KB.W, stroke: 14 }, stamp: { text: 'VACCA → VACCINE!', at: 'end-2', y: 450, size: 80 } },
  6: { bg: 'sunset', hero: { emoji: '👨‍🌾', anim: 'bob' }, hero2: { emoji: '🌍', at: 's2', anim: 'spin' },
       labels: [{ text: '1774 · BENJAMIN JESTY', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1980: CHECHAK KHATAM!', at: 's2+1.5', y: 560, size: 80 } },
  7: { bg: 'sunset', hero: { emoji: '💉', anim: 'bob' }, hero2: { emoji: '🐄', at: 's2', anim: 'shake' }, labels: [{ text: 'AGLI BAAR VACCINE...', at: 0.2, until: 's2' }],
       stamp: { text: 'THANK YOU, BLOSSOM!', at: 's2+0.3', size: 84 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
