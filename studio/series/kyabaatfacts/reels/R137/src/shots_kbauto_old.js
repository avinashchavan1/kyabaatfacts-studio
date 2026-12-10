// ===== R137 · Barren Island: India ka ikloota active jwalamukhi (Desh Ke Ajoobe) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DESH KE AJOOBE", col: '#F06E28' };
const PHOTOS = { barren: 'proof_barren.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'ocean', hero: { emoji: '🌋', anim: 'shake' }, card: true },
  2: { bg: 'ocean', proof: { key: 'barren', at: 0.3, len: 's2+1.5', label: 'ASLI · BARREN ISLAND (NASA)', credit: 'NASA · public domain', focus: [0.45, 0.22], zoom: 1.5, notes: [{ x: 0.45, y: 0.14, r: 0.06, at: 1.2, text: 'JWAALAAMUKHI + RAAKH!', tx: 0.55, ty: 0.45 }] },
       hero: { emoji: '🏝️', anim: 'bob' }, stamp: { text: 'DAKSHIN ASIA KA AKELA!', at: 's2+1.5', y: 560, size: 68 } },
  3: { bg: 'ocean', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'PEHLA VISFOT · 1787', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'PHIR LAMBI NEEND', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'ocean', hero: { emoji: '🔥', anim: 'shake' }, labels: [{ text: '1991 · PHIR JAAGA', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '~6 MAHINE!', at: 's2+0.3', y: 560, size: 110 }, kya: 's3' },
  5: { bg: 'ocean', hero: { emoji: '💨', anim: 'bob' }, labels: [{ text: '2017 · 2022 · 2025', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'KOI INSAAN NAHI RAHTA', at: 's2+0.3', y: 560, size: 70 } },
  6: { bg: 'ocean', hero: { emoji: '🌋', anim: 'bob' }, labels: [{ text: 'SAMUNDAR KE BEECH...', at: 0.2, until: 's2' }],
       stamp: { text: 'CHUPCHAAP DHUAAN!', at: 's2+0.3', size: 84 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
