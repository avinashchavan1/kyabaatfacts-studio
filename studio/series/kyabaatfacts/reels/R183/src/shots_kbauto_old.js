// ===== R183 · Plane mein kaan kyun band ho jaate hain? (Sharir Ka Sach) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SHARIR KA SACH", col: '#D6336C' };
const PHOTOS = { clouds: 'proof_clouds.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '✈️', anim: 'fly' }, hero2: { emoji: '🥱', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sky', hero: { emoji: '👂', anim: 'bob' }, labels: [{ text: 'PARDE KE PEECHHE: MIDDLE EAR', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '~3.5 CM KI NALI', at: 's2+0.3', y: 560, size: 92, col: KB.INK } },
  3: { bg: 'sky', proof: { key: 'clouds', at: 0.3, len: 's2', label: 'ASLI · BAADALON KE OOPAR', credit: 'Harry Knight · Wikimedia · CC0', focus: [0.3, 0.7], zoom: 1.25, notes: [{ x: 0.15, y: 0.85, r: 0.08, at: 1.3, text: 'OOPAR = DABAAV KAM', tx: 0.55, ty: 0.5 }] },
       hero: { emoji: '✈️', anim: 'fly' }, hero2: { emoji: '🎈', at: 's2', anim: 'pulse' }, stamp: { text: 'HAWA PHAILTI, PHIR SIKUDTI!', at: 's2+0.2', y: 560, size: 62 } },
  4: { bg: 'sky', hero: { emoji: '👂', anim: 'shake' }, hero2: { emoji: '😮', at: 's2', anim: 'pulse' }, labels: [{ text: 'ANDAR ≠ BAAHAR = KAAN BAND', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NIGLO... POP!', at: 's2+0.4', y: 560, size: 104 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🛫', anim: 'fly' }, hero2: { emoji: '🍬', at: 's2', anim: 'bob' }, labels: [{ text: 'UDAAN + UTARTE SAMAY', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['CHEWING GUM / TOFFEE', 'PAANI KA GHOONT', 'BACHCHE: BOTTLE / CHUSNI'], at: 's2+0.2', gap: 1.1, y: 430 } },
  6: { bg: 'night', hero: { emoji: '🤧', anim: 'shake' }, hero2: { emoji: '🩺', at: 's2', anim: 'bob' }, labels: [{ text: 'ZUKAAM = ZYAADA DARD', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DARD ZYAADA? DOCTOR!', at: 's2+0.3', y: 560, size: 76 } },
  7: { bg: 'sky', hero: { emoji: '✈️', anim: 'fly' }, labels: [{ text: 'KAAN BAND? HAWA KA DABAAV!', at: 0.2, until: 's2' }],
       stamp: { text: 'EK GHOONT... POP!', at: 's2+0.3', size: 92 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
