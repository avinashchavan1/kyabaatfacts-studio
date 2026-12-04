// ===== R167 · Purani khidkiyon ka kaanch neeche mota kyun? Kaanch behta hai? (Science Wala Sach) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SCIENCE WALA SACH", col: '#20B2A6' };
const PHOTOS = { bullseye: 'proof_bullseye.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '🪟', anim: 'shake' }, card: true },
  2: { bg: 'sky', proof: { key: 'bullseye', at: 0.3, len: 's2+1.6', label: 'ASLI · CROWN GLASS KA BEECH', credit: 'b3tarev3 · Wikimedia · Public domain', focus: [0.45, 0.72], zoom: 1.5, notes: [{ x: 0.45, y: 0.73, r: 0.09, at: 1.3, text: 'BEECH KA MOTA HISSA!', tx: 0.5, ty: 0.42 }] },
       hero: { emoji: '💿', anim: 'spin' }, labels: [{ text: 'GHUMA-GHUMAAKAR GOL THAALI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'KINAARE PATLE, BEECH MOTA!', at: 's2+1.7', y: 560, size: 62 } },
  3: { bg: 'sky', hero: { emoji: '🔪', anim: 'bob' }, hero2: { emoji: '🪟', at: 's2', anim: 'bob' }, labels: [{ text: 'THAALI SE TUKDE KAATE', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'MOTI TARAF NEECHE!', at: 's2+0.3', y: 560, size: 80 } },
  4: { bg: 'night', hero: { emoji: '⛪', anim: 'bob' }, labels: [{ text: '2017 STUDY · KAANCH SAAL 1268', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: '1 nm / 1 ARAB SAAL', at: 's2+0.3', y: 660, size: 76, col: KB.Y, stroke: 12 },
       stamp: { text: 'ZYAADA SE ZYAADA!', at: 's2+1.6', y: 500, size: 66 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🧊', anim: 'pulse' }, labels: [{ text: 'JAMNE KE BAAD: BAHTA NAHI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'FLOAT GLASS · 1960s', at: 's2+0.3', y: 560, size: 76 } },
  6: { bg: 'sky', hero: { emoji: '🪟', anim: 'bob' }, labels: [{ text: 'KAANCH BAHTA NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'BANAANE WAALE KA KAMAAL!', at: 's2+0.3', size: 70 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
