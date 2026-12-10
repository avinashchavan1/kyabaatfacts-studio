// ===== R051 · Gandhi ji ki photo notes pe kab aayi? (Paise Ki Kahani) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "PAISE KI KAHANI", col: '#289650' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
function r51Note(c, u, t, at = 0.05, y = 1030, mark = '👓', col = '#C9B8E8') {
  const q = backOut(map(u, at, at + 0.45)); if (q <= 0) return;
  c.save(); c.translate(540, y + Math.sin(t * 2.2) * 12); c.rotate(-0.06 + Math.sin(t * 1.7) * 0.03); c.scale(q, q);
  c.fillStyle = KB.INK; c.beginPath(); c.roundRect(-300 + 14, -150 + 18, 600, 300, 26); c.fill();
  c.fillStyle = col; c.strokeStyle = KB.INK; c.lineWidth = 12; c.beginPath(); c.roundRect(-300, -150, 600, 300, 26); c.fill(); c.stroke();
  c.strokeStyle = 'rgba(20,18,58,0.35)'; c.lineWidth = 6; c.beginPath(); c.roundRect(-260, -112, 520, 224, 18); c.stroke();
  c.fillStyle = 'rgba(255,255,255,0.75)'; c.beginPath(); c.arc(130, 0, 92, 0, Math.PI * 2); c.fill();
  kbSticker(c, mark, 130, 0, 150, 1, 0, false);
  text(c, '₹', -130, 62, { size: 190, font: 'Montserrat', weight: 900, color: KB.INK, shadow: 0 });
  c.restore();
}
const VIS = {
  1: { bg: 'yellow', draw: (c, u, t) => r51Note(c, u, t), card: true },
  2: { bg: 'sky', hero: { emoji: '🦁', anim: 'pulse' }, labels: [{ text: '1949 · ₹1 KA NOTE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ASHOK STAMBH!', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'yellow', hero: { emoji: '🎂', anim: 'bob' }, labels: [{ text: '1969 · 100VIN JAYANTI', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🏡', at: 's2+1.2', anim: 'bob' }, stamp: { text: 'PEHLI BAAR NOTE PE!', at: 's2+0.2', y: 560, size: 74 } },
  4: { bg: 'yellow', draw: (c, u, t) => r51Note(c, u, t), labels: [{ text: '1996 · MAHATMA GANDHI SERIES', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1946 KI ASLI PHOTO SE!', at: 's2+0.2', y: 600, size: 70 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '📸', anim: 'pulse' }, labels: [{ text: 'VICEROY HOUSE · 1946', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🪞', at: 's2', anim: 'shake' }, stamp: { text: 'MIRROR KIYA HUA!', at: 's2+0.3', y: 560, size: 78 } },
  6: { bg: 'yellow', draw: (c, u, t) => r51Note(c, u, t), labels: [{ text: 'AGLI BAAR NOTE NIKAALO...', at: 0.2, until: 's2' }],
       stamp: { text: '1946 KI MUSKAAN!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
