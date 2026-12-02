// ===== R113 · Sugar cube jitna neutron star = 1 arab ton! (Antriksh) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ANTRIKSH", col: '#6E50F0' };
const PHOTOS = { crab: 'proof_crab.jpg' };
function buildScenes() { return kbAutoScenes(); }
function r113Cube(c, u, at = 0.1) {
  const q = kbPop(u, at); if (q <= 0) return;
  c.save(); c.translate(540, 960 + Math.sin(u * 2.2) * 8); c.scale(q, q); c.rotate(Math.sin(u * 1.3) * 0.05);
  const s = 150, d = 70;
  c.lineJoin = 'round'; c.lineWidth = 10; c.strokeStyle = KB.INK;
  c.fillStyle = '#FFFFFF'; c.beginPath(); c.rect(-s, -s + d / 2, 2 * s, 2 * s); c.fill(); c.stroke();
  c.fillStyle = '#F2F0FA'; c.beginPath(); c.moveTo(-s, -s + d / 2); c.lineTo(-s + d, -s - d / 2); c.lineTo(s + d, -s - d / 2); c.lineTo(s, -s + d / 2); c.closePath(); c.fill(); c.stroke();
  c.fillStyle = '#E3E0F0'; c.beginPath(); c.moveTo(s, -s + d / 2); c.lineTo(s + d, -s - d / 2); c.lineTo(s + d, s - d / 2); c.lineTo(s, s + d / 2); c.closePath(); c.fill(); c.stroke();
  c.fillStyle = '#D8D4EA'; for (let i = 0; i < 26; i++) { const x = ((i * 97) % 260) - 130, y = ((i * 61) % 260) - 130 + d / 2; c.fillRect(x, y, 9, 9); }
  c.restore();
}
const VIS = {
  1: { bg: 'space', draw: (c, u) => r113Cube(c, u, 0.1), card: true },
  2: { bg: 'space', proof: { key: 'crab', at: 0.3, len: 's2+1', label: 'ASLI · CRAB NEBULA (NASA)', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '💥', anim: 'pulse' }, stamp: { text: 'SUPERNOVA KE BAAD', at: 's2+1', y: 560, size: 72 } },
  3: { bg: 'space', hero: { emoji: '☀️', anim: 'bob' }, labels: [{ text: 'SURAJ SE 2× TAK BHAAR', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '~20 KM GEND!', at: 's2+0.3', y: 560, size: 110, col: KB.Y, stroke: 10 } },
  4: { bg: 'space', hero: { emoji: '⛰️', anim: 'shake' }, labels: [{ text: '1 SUGAR CUBE = 1 PAHAAD', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '1 ARAB TON!', at: 's2+0.2', y: 560, size: 120, col: KB.RED, stroke: 10 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🌀', anim: 'shake' }, labels: [{ text: 'PSR J1748-2446ad', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { from: 0, to: 43000, unit: '/ MIN', at: 's2+0.2', dur: 1.4, y: 560, col: KB.Y, size: 110 } },
  6: { bg: 'space', draw: (c, u) => r113Cube(c, u, 0.1), labels: [{ text: 'EK SUGAR CUBE...', at: 0.2, until: 's2' }],
       stamp: { text: 'PAHAAD JITNA BHAARI!', at: 's2+0.3', size: 74 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
