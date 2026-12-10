// ===== R164 · Golconda qila: neeche taali bajao, upar sunai de (Desh Ke Ajoobe) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DESH KE AJOOBE", col: '#F06E28' };
const PHOTOS = { fort: 'proof_fort.jpg', dome: 'proof_dome.jpg', top: 'proof_top.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '👏', anim: 'shake' }, hero2: { emoji: '🏰', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sunset', proof: { key: 'fort', at: 0.3, len: 4.4, label: 'ASLI · GOLCONDA QILA (UPAR SE)', credit: 'Joydeep · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.6], zoom: 1.3, notes: [{ x: 0.55, y: 0.6, r: 0.18, at: 1.3, text: 'GRANITE KA QILA', tx: 0.5, ty: 0.9 }] },
       hero: { emoji: '🏰', anim: 'bob' }, labels: [{ text: '1518 · QUTB SHAHI', at: 4.8, until: 's2+1.5', fill: KB.Y }], stamp: { text: '~5 KM GHERA!', at: 's2+1.6', y: 600, size: 96 } },
  3: { bg: 'sunset', hero: { emoji: '🐘', anim: 'shake' }, hero2: { emoji: '🛡️', at: 's2', anim: 'pulse' },
       counter: { from: 0, to: 87, unit: 'BURJ', at: 0.6, until: 's2', y: 640, size: 100, col: KB.W },
       stamp: { text: 'HAATHI-ROK KEELEN!', at: 's2+0.3', y: 560, size: 80 } },
  4: { bg: 'sunset', proof: { key: 'dome', at: 0.3, len: 's2+0.3', label: 'ASLI · GUMBAD KI CHHAT (ENTRANCE)', credit: 'Kuldeepburjbhalaike · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.48], zoom: 1.4, notes: [{ x: 0.5, y: 0.48, r: 0.12, at: 1.3, text: 'YAHAN TAALI!', tx: 0.5, ty: 0.75 }] },
       hero: ['👏', '⛰️'], stamp: { text: '~1 KM DOOR SUNAI?!', at: 's2+0.4', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sunset', proof: { key: 'top', at: 0.3, len: 's2', label: 'ASLI · UPAR BARADARI (BALA HISAR)', credit: 'Bernard Gagnon · Wikimedia · CC BY-SA 3.0', focus: [0.6, 0.35], zoom: 1.3, notes: [{ x: 0.6, y: 0.33, r: 0.16, at: 1.2, text: 'SABSE UPAR · BALA HISAR', tx: 0.4, ty: 0.85 }] },
       hero: { emoji: '🤔', anim: 'bob' }, stamp: { text: 'KOI VAIGYANIK MAAP NAHI', at: 's2+0.2', y: 560, size: 66 } },
  6: { bg: 'sunset', hero: { emoji: '⚔️', anim: 'shake' }, labels: [{ text: '1687 · AURANGZEB', at: 0.2, fill: KB.Y }],
       stamp: { text: '8 MAHINE KI GHERABANDI!', at: 2.4, y: 680, size: 70 } },
  7: { bg: 'sunset', hero: { emoji: '👏', anim: 'shake' }, hero2: { emoji: '👂', at: 's2', anim: 'pulse' }, labels: [{ text: 'GOLCONDA JAAO TOH...', at: 0.2, until: 's2' }],
       stamp: { text: 'SUNAI DI?', at: 's2+0.3', size: 110 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
