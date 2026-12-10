// ===== R045 · Mangal laal kyun hai? Us par zang lagi hai! (Antriksh) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ANTRIKSH", col: '#6E50F0' };
const PHOTOS = { globe: 'proof_globe.jpg', drill: 'proof_drill.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'space', hero: { emoji: '🔴', anim: 'pulse' }, hero2: { emoji: '🔩', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'space', hero: { emoji: '🪨', anim: 'bob' }, labels: [{ text: 'CHATTAANON MEIN LOHA', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['LOHA', '+ PAANI + HAWA', '= ZANG (IRON OXIDE)'], at: 's2+0.2', gap: 1.1, y: 380 } },
  3: { bg: 'space', proof: { key: 'globe', at: 0.4, len: 's2+1.0', label: 'ASLI · MANGAL KI PHOTO', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.3,
         notes: [{ x: 0.5, y: 0.5, r: 0.2, at: 1.2, text: 'POORA GRAH DHOOL SE DHAKA', tx: 0.5, ty: 0.1 }] },
       hero: { emoji: '🌪️', anim: 'shake' }, stamp: { text: 'DHOOL KI AANDHIYAAN!', at: 's2+1.1', y: 560, size: 72 } },
  4: { bg: 'space', hero: { emoji: '🕳️', anim: 'bob' }, labels: [{ text: 'CURIOSITY ROVER · 2013', at: 0.2, until: 's2', fill: KB.Y }],
       proof: { key: 'drill', at: 's2', len: 4.0, label: 'ASLI · CURIOSITY KA CHHED', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.6,
         notes: [{ x: 0.5, y: 0.5, r: 0.1, at: 1.0, text: 'ANDAR GREY!', tx: 0.5, ty: 0.12 }] },
       stamp: { text: 'LAAL BAS UPAR KI DHOOL!', at: 's3-0.6', y: 520, size: 62 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '💧', anim: 'bob' }, labels: [{ text: '2025 STUDY', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KABHI PAANI THA!', at: 's2+0.3', y: 560, size: 74 } },
  6: { bg: 'night', hero: { emoji: '🔴', anim: 'pulse' }, labels: [{ text: 'RAAT KA LAAL MANGAL', at: 0.2, until: 's2' }],
       stamp: { text: 'ZANG KI CHAADAR!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
