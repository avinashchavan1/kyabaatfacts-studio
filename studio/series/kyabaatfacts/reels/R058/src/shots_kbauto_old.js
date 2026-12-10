// ===== R058 · GPS ko sahi chalne ke liye Einstein ki theory chahiye! (Tech Ka Jaadu) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "TECH KA JAADU", col: '#00838F' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'space', hero: { emoji: '📱', anim: 'shake' }, hero2: { emoji: '🗺️', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'space', hero: { emoji: '🛰️', anim: 'fly' }, counter: { to: 20000, unit: 'KM UPAR', at: 0.5, dur: 1.4, y: 470, until: 's2', col: KB.Y },
       hero2: { emoji: '⏱️', at: 's2-1', anim: 'pulse' }, stamp: { text: 'SIGNAL KA TIME = TUMHARI JAGAH', at: 's2+0.3', y: 560, size: 54 } },
  3: { bg: 'space', hero: { emoji: '🧑‍🔬', anim: 'bob' },
       list: { items: ['TEZ RAFTAAR → −7 µs / DIN', 'KAM GRAVITY → +45 µs / DIN'], at: 0.6, gap: 3.0, y: 420 } },
  4: { bg: 'space', hero: { emoji: '⏰', anim: 'shake' }, big: { text: '+38 µs / DIN', at: 0.4, until: 's2', y: 520, size: 100, col: KB.Y, stroke: 10 },
       stamp: { text: 'ROZ ~10 KM GALAT!', at: 's2+0.3', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🛠️', anim: 'shake' }, labels: [{ text: 'RELATIVITY KA SUDHAAR', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'LAUNCH SE PEHLE DHEEMA SET!', at: 's2+0.3', y: 560, size: 60 } },
  6: { bg: 'space', hero: { emoji: '🗺️', anim: 'bob' }, labels: [{ text: 'AGLI BAAR MAP KHOLO...', at: 0.2, until: 's2' }],
       stamp: { text: 'THANK YOU, EINSTEIN!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
