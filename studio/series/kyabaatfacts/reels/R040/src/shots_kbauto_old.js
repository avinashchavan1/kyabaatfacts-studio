// ===== R040 · Khud ko gudgudi kyun nahi kar sakte? (Sharir Ka Sach) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SHARIR KA SACH", col: '#D6336C' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🤣', anim: 'shake' }, hero2: { emoji: '😐', at: 's1+2.8', anim: 'bob' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🧠', anim: 'pulse' }, labels: [{ text: 'CEREBELLUM', at: 0.4, until: 's2', fill: KB.Y }],
       stamp: { text: 'PEHLE SE ANDAAZA!', at: 's2+0.2', y: 560, size: 80 } },
  3: { bg: 'yellow', hero: { emoji: '🔉', anim: 'pulse' }, labels: [{ text: 'DIMAAG PEHLE SE JAANTA HAI', at: 0.2, until: 's2', size: 48 }],
       stamp: { text: 'KOI SURPRISE NAHI!', at: 's2+0.3', y: 560, size: 76 } },
  4: { bg: 'night', hero: { emoji: '🤖', anim: 'shake' }, labels: [{ text: 'UCL KA ROBOT TEST', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['THODI DERI → THODI GUDGUDI', 'ZYADA DERI → ZYADA GUDGUDI! 🤣'], at: 's2+0.2', gap: 1.2, y: 540 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🖥️', anim: 'bob' }, labels: [{ text: 'BRAIN SCAN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KHUD KI GUDGUDI = KAM ACTIVE', at: 's2+0.3', y: 560, size: 58 } },
  6: { bg: 'yellow', hero: { emoji: '😂', anim: 'shake' }, labels: [{ text: 'AGLI BAAR GUDGUDI HO...', at: 0.2, until: 's2' }],
       stamp: { text: '"DIMAAG ANDAAZA NAHI LAGA PAAYA!"', at: 's2+0.3', size: 56 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
