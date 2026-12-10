// ===== R103 · Agar dharti ke aar-paar surang khod ke koodo toh? (Agar Aisa Ho Toh?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AGAR AISA HO TOH?", col: '#E65100' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'space', hero: { emoji: '🌍', anim: 'pulse' }, hero2: { emoji: '⏱️', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'space', hero: { emoji: '🧪', anim: 'bob' }, labels: [{ text: 'KHAYAALI PRAYOG', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['NA HAWA', 'NA GARMI', 'SEEDHI SURANG'], at: 's2', gap: 0.8, y: 380 } },
  3: { bg: 'space', hero: { emoji: '⬇️', anim: 'shake' }, labels: [{ text: 'KENDRA TAK: TEZ!', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '⬆️', at: 's2', anim: 'bob' }, stamp: { text: 'KENDRA KE BAAD: DHEEMA', at: 's2+0.3', y: 560, size: 66 } },
  4: { bg: 'space', hero: { emoji: '📚', anim: 'bob' }, big: { text: '42 MIN?', at: 0.4, until: 's2', y: 520, size: 110, col: KB.Y, stroke: 10 },
       stamp: { text: 'ASLI DHARTI: ~38 MIN!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🎢', anim: 'bob' }, labels: [{ text: 'UPAR... NEECHE... UPAR...', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'JHOOLE KI TARAH, HAMESHA!', at: 's2+0.3', y: 560, size: 66 } },
  6: { bg: 'space', hero: { emoji: '🔥', anim: 'shake' }, labels: [{ text: 'GARAM KENDRA = NAAMUMKIN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KAAGAZ PE: 38 MINUTE!', at: 's2+0.3', size: 70 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
