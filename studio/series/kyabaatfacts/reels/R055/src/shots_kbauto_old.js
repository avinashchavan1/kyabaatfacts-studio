// ===== R055 · Flamingo gulabi kyun hote hain? Khaane ki wajah se! (Jaanwaron Ki Duniya) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "JAANWARON KI DUNIYA", col: '#58AA32' };
const PHOTOS = { chick: 'proof_chick.jpg', flock: 'proof_flock.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sea', hero: { emoji: '🦩', anim: 'bob' }, hero2: { emoji: '🦐', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sea', proof: { key: 'chick', at: 0.4, len: 4.0, label: 'ASLI · GREY BACHCHA', credit: 'Eric Kilby · Wikimedia · CC BY-SA 2.0', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🥚', anim: 'bob' }, labels: [{ text: 'PAIDA HOTE HI: GREY!', at: 0.2, fill: KB.Y }] },
  3: { bg: 'sea', hero: { emoji: '🦐', anim: 'bob' }, labels: [{ text: 'KAAI + JHEENGE = CAROTENOIDS', at: 0.2, until: 's2', fill: KB.Y }],
       proof: { key: 'flock', at: 's2', len: 4.0, label: 'ASLI · GULABI JHUND', credit: 'Yerpo · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.5], zoom: 1.3 } },
  4: { bg: 'sea', hero: { emoji: '🍼', anim: 'pulse' }, labels: [{ text: "MAA + PAPA: 'CROP MILK'", at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🤍', at: 's2', anim: 'shake' }, stamp: { text: 'MUMMY-PAPA FEEKE!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🦩', anim: 'pulse' }, labels: [{ text: 'BACHCHA KHUD KHAANE LAGA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GULABI WAPAS!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'sea', hero: { emoji: '🦩', anim: 'bob' }, labels: [{ text: 'FLAMINGO SACH MEIN...', at: 0.2, until: 's2' }],
       stamp: { text: 'JO KHAATA, WAHI DIKHTA!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
