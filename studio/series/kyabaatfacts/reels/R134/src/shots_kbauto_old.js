// ===== R134 · Rani ki Vav: Rs 100 ke note wali baori (Desh Ke Ajoobe) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DESH KE AJOOBE", col: '#F06E28' };
const PHOTOS = { vav: 'proof_vav.jpg' };
function buildScenes() { return kbAutoScenes(); }
function r134Note(c, u, t, at = 0.05, y = 980) {
  const q = backOut(map(u, at, at + 0.45)); if (q <= 0) return;
  c.save(); c.translate(540, y + Math.sin(t * 2.2) * 12); c.rotate(-0.06 + Math.sin(t * 1.7) * 0.03); c.scale(q, q);
  c.fillStyle = KB.INK; c.beginPath(); c.roundRect(-300 + 14, -150 + 18, 600, 300, 26); c.fill();
  c.fillStyle = '#C9B6E8'; c.strokeStyle = KB.INK; c.lineWidth = 12; c.beginPath(); c.roundRect(-300, -150, 600, 300, 26); c.fill(); c.stroke();
  c.strokeStyle = '#7E62B5'; c.lineWidth = 6; c.beginPath(); c.roundRect(-260, -112, 520, 224, 18); c.stroke();
  c.fillStyle = '#EFE7FA'; c.beginPath(); c.arc(150, 0, 80, 0, Math.PI * 2); c.fill();
  text(c, '100', -90, 50, { size: 150, font: 'Montserrat', weight: 900, color: KB.INK, shadow: 0 });
  c.restore();
}
const VIS = {
  1: { bg: 'sunset', draw: (c, u, t) => r134Note(c, u, t), card: true },
  2: { bg: 'sunset', proof: { key: 'vav', at: 0.3, len: 's2+1.5', label: 'ASLI · RANI KI VAV', credit: 'Bernard Gagnon · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🪜', anim: 'bob' }, stamp: { text: '100 RUPAYE · 2018', at: 's2+1.5', y: 560, size: 84 } },
  3: { bg: 'sunset', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: '11VI SADI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'RANI UDAYAMATI (PARAMPARA)', at: 's2+0.3', y: 560, size: 60 } },
  4: { bg: 'sunset', hero: { emoji: '🌊', anim: 'shake' }, labels: [{ text: 'BAADH + GAAD', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '1940s TAK CHHUPI!', at: 's2+0.3', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🔍', anim: 'bob' }, labels: [{ text: '500+ BADI MOORTIYAN', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'UNESCO · 2014', at: 's2+0.3', y: 560, size: 96 } },
  6: { bg: 'sunset', hero: { emoji: '👛', anim: 'bob' }, labels: [{ text: 'BATUE KI TASVEER...', at: 0.2, until: 's2' }],
       stamp: { text: 'KABHI MITTI MEIN THI!', at: 's2+0.3', size: 74 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
