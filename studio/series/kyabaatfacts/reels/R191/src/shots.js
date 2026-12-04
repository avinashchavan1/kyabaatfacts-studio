// ===== R191 · 29 February har 4 saal mein - par 2100 mein nahi! (Numbers Ka Jaadu) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "NUMBERS KA JAADU", col: '#37474F' };
const PHOTOS = { earth: 'proof_earth.jpg' };
function buildScenes() { return kbAutoScenes(); }
// a drawn calendar page "29 FEB" (the 📅 emoji shows "July 17"); cross: true draws a red X at a time
function calArt(c, u, t, sh, o = {}) {
  const q = backOut(map(u, 0.05, 0.5)); if (q <= 0) return;
  c.save(); c.translate(540, 1000 + Math.sin(t * 2.2) * 12); c.rotate(kbWiggle(t, 0.04, 2.4)); c.scale(q, q);
  kbPanel(c, -210, -230, 420, 460, KB.W, 34, 16);
  c.fillStyle = KB.RED; c.beginPath(); c.roundRect(-205, -225, 410, 120, [30, 30, 0, 0]); c.fill();
  text(c, o.mon ?? 'FEB', 0, -140, { size: 76, weight: 900, font: 'Montserrat', color: KB.W, shadow: 0 });
  text(c, o.day ?? '29', 0, 140, { size: 230, weight: 900, font: 'Montserrat', color: KB.INK, shadow: 0 });
  if (o.cross !== undefined) { const k = easeOut(map(u, kbT(o.cross, sh), kbT(o.cross, sh) + 0.4)); if (k > 0) { c.strokeStyle = KB.RED; c.lineWidth = 30; c.lineCap = 'round';
    c.beginPath(); c.moveTo(-170, -60); c.lineTo(-170 + 340 * k, -60 + 260 * k); c.stroke(); if (k > 0.5) { const k2 = (k - 0.5) * 2; c.beginPath(); c.moveTo(170, -60); c.lineTo(170 - 340 * k2, -60 + 260 * k2); c.stroke(); } } }
  c.restore();
  if (o.cross !== undefined) kbBurst(c, 540, 1000, u, kbT(o.cross, sh) + 0.4, 12, 260, [KB.Y, KB.W, KB.RED], 3);
}
const VIS = {
  1: { bg: 'yellow', draw: (c, u, t, sh) => calArt(c, u, t, sh, { cross: 's2+0.3' }), card: true },
  2: { bg: 'space', proof: { key: 'earth', at: 0.3, len: 4.3, label: 'ASLI · DHARTI (NASA)', credit: 'NASA · Apollo 17 · public domain', focus: [0.5, 0.5], zoom: 1.3, notes: [{ x: 0.5, y: 0.5, r: 0.3, at: 1.4, text: '1 CHAKKAR: ~365.24 DIN', tx: 0.5, ty: 0.9 }] },
       hero: { emoji: '🌍', anim: 'spin' }, stamp: { text: 'HAR 4 SAAL: +1 DIN', at: 's2+0.4', y: 560, size: 84 } },
  3: { bg: 'night', hero: { emoji: '⏱️', anim: 'pulse' }, counter: { from: 0, to: 11, unit: 'MIN / SAAL', at: 0.6, dur: 1.3, y: 520, col: KB.Y, size: 110, until: 's2' },
       stamp: { text: '400 SAAL = ~3 DIN!', at: 's2+0.4', y: 560, size: 90 } },
  4: { bg: 'yellow', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: '1582 · NAYA RULE', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['÷ 4 → LEAP YEAR', '÷ 100 → NAHI', '÷ 400 → PHIR SE LEAP!'], times: ['s2', 's2+1.4', 's2+2.8'], y: 450 } },
  5: { bg: 'yellow', hero: { emoji: '🗓️', anim: 'shake' }, list: { items: ['2000 · LEAP YEAR', '1900 · NAHI', '2100 · NAHI!'], times: [0.5, 1.8, 's2'], y: 450 }, kya: 's3' },
  6: { bg: 'sunset', hero: { emoji: '⏳', anim: 'pulse' }, labels: [{ text: '10 DIN GAAYAB!', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '4 OCT → 15 OCT', at: 's2+0.3', y: 560, size: 96, col: KB.W }, stamp: { text: '1582', at: 's2+1.5', y: 720, size: 100 } },
  7: { bg: 'yellow', draw: (c, u, t, sh) => calArt(c, u, t, sh), labels: [{ text: '2096 KE BAAD...', at: 0.2, until: 's2' }],
       stamp: { text: 'AGLI 29 FEB: 2104!', at: 's2+0.3', size: 86 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
