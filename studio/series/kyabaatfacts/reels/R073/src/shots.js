// ===== R073 · Haathi aaine mein khud ko pehchaan lete hain (Jaanwaron Ki Duniya) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "JAANWARON KI DUNIYA", col: '#58AA32' };
const PHOTOS = { elephant: 'proof_elephant.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '🐘', anim: 'bob' }, hero2: { emoji: '🪞', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🐕', anim: 'shake' }, labels: [{ text: 'BAHUT KAM JAANWAR', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: "'YEH KAUN HAI?'", at: 's2+0.2', y: 560, size: 84 } },
  3: { bg: 'sky', proof: { key: 'elephant', at: 0.4, len: 's2', label: 'ASLI · ASIAN ELEPHANT', credit: 'Yathin S Krishnappa · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.45], zoom: 1.3 },
       hero: { emoji: '🪞', anim: 'pulse' }, big: { text: '2.5 METER UNCHA AAINA', at: 's2', y: 470, size: 70, col: KB.Y, stroke: 10 } },
  4: { bg: 'sky', hero: { emoji: '🐘', anim: 'bob' }, labels: [{ text: "SIR PE NISHAAN · 'HAPPY'", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'APNA NISHAAN CHHUA!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🦍', anim: 'bob' }, hero2: { emoji: '🐬', at: 's2-1', anim: 'bob' },
       labels: [{ text: 'BADE BANDAR · DOLPHIN · HAATHI', at: 0.2, until: 's2', fill: KB.Y }], stamp: { text: 'MIL-JULKAR RAHNE WALE!', at: 's2+0.3', y: 560, size: 66 } },
  6: { bg: 'sky', hero: { emoji: '🪞', anim: 'pulse' }, labels: [{ text: 'AGLI BAAR AAINA DEKHO...', at: 0.2, until: 's2' }],
       stamp: { text: 'HAATHI BHI PEHCHAANTA HAI!', at: 's2+0.3', size: 62 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
