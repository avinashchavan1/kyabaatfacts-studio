// ===== R088 · PIN code 1972 mein kyun aaya? (Bharat Ka Pehla) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "BHARAT KA PEHLA", col: '#C2185B' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '📮', anim: 'bob' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '✉️', anim: 'shake' }, labels: [{ text: '1972 SE PEHLE', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'CHITTHIYAAN BHATAKTI THIN!', at: 's2+0.3', y: 560, size: 62 } },
  3: { bg: 'yellow', hero: { emoji: '🇮🇳', anim: 'pulse' }, big: { text: '15 AUG 1972', at: 0.4, until: 's2', y: 520, size: 100, col: KB.RED },
       stamp: { text: 'POSTAL INDEX NUMBER', at: 's2+0.3', y: 560, size: 70 } },
  4: { bg: 'yellow', hero: { emoji: '🗺️', anim: 'pulse', size: 190, y: 1080 },
       list: { items: ['1 → ZONE', '2 → SUB-ZONE', '3 → SORTING ZILA', '4-6 → TUMHARA DAAKGHAR'], at: 0.4, gap: 1.2, y: 360 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🪖', anim: 'bob' }, counter: { to: 9, unit: 'ZONE', at: 0.4, dur: 0.8, y: 470, until: 's2', col: KB.RED },
       stamp: { text: 'ZONE 9 = ARMY POST!', at: 's2+0.3', y: 560, size: 78 } },
  6: { bg: 'yellow', hero: { emoji: '📦', anim: 'bob' }, labels: [{ text: 'ORDER PE PIN CODE...', at: 0.2, until: 's2' }],
       stamp: { text: '6 ANKON KA NAKSHA!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
