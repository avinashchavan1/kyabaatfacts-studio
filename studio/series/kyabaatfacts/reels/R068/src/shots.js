// ===== R068 · Dimaag khud dard mehsoos nahi karta (Dimaag Ka Khel) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DIMAAG KA KHEL", col: '#6A1B9A' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '🧠', anim: 'pulse' }, hero2: { emoji: '🚫', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'night', hero: { emoji: '📡', anim: 'bob' }, labels: [{ text: 'NOCICEPTORS = DARD KE SENSOR', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🧠', at: 's2', anim: 'pulse' }, stamp: { text: 'DIMAAG MEIN: ZERO!', at: 's2+0.3', y: 560, size: 80 } },
  3: { bg: 'night', hero: { emoji: '🏥', anim: 'bob' }, labels: [{ text: 'MAREEZ JAAGTA HUA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'AWAKE BRAIN SURGERY', at: 's2+0.3', y: 560, size: 72 } },
  4: { bg: 'night', hero: { emoji: '🗣️', anim: 'shake' }, labels: [{ text: 'OPERATION KE DAURAN BAAT!', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ZAROORI HISSE SURAKSHIT!', at: 's2+0.3', y: 560, size: 64 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🤕', anim: 'shake' }, labels: [{ text: 'SIRDARD KAHAN SE?', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['MENINGES (PARTEIN)', 'KHOON KI NASEIN'], at: 's2+0.3', gap: 1.4, y: 420 } },
  6: { bg: 'night', hero: { emoji: '🧠', anim: 'pulse' }, labels: [{ text: 'JO HAR DARD MEHSOOS KARE...', at: 0.2, until: 's2' }],
       stamp: { text: 'APNA DARD NAHI!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
