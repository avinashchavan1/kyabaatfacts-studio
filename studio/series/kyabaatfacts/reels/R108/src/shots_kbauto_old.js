// ===== R108 · Neend mein jhatka kyun lagta hai? (Sharir Ka Sach) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SHARIR KA SACH", col: '#D6336C' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '😴', anim: 'shake' }, card: true },
  2: { bg: 'night', hero: { emoji: '⚡', anim: 'pulse' }, labels: [{ text: 'HYPNIC JERK', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '60–70% LOG', at: 's2+0.3', y: 560, size: 110, col: KB.Y, stroke: 10 } },
  3: { bg: 'night', hero: { emoji: '🛌', anim: 'bob' }, labels: [{ text: 'MUSCLES DHEELI', at: 0.2, fill: KB.Y }] },
  4: { bg: 'night', hero: { emoji: '🧠', anim: 'shake' }, labels: [{ text: 'DIMAAG: "GIR RAHE HO!"', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'JHATKA = BACHAAO!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '☕', anim: 'bob' }, labels: [{ text: 'PAKKA KAARAN? ABHI NAHI', at: 0.2, until: 's2', fill: KB.P }],
       list: { items: ['CAFFEINE', 'TANAAV', 'KAM NEEND'], at: 's2+0.2', y: 430 } },
  6: { bg: 'night', hero: { emoji: '😴', anim: 'bob' }, labels: [{ text: 'NUKSAAN NAHI', at: 0.2, until: 's2' }],
       stamp: { text: 'DIMAAG NE PAKDA!', at: 's2+0.3', size: 80 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
