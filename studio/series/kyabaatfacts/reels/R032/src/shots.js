// ===== R032 · Notes kaagaz ke nahi, cotton ke bane hote hain (Paise Ki Kahani) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "PAISE KI KAHANI", col: '#289650' };
const PHOTOS = { cotton: 'proof_cotton.jpg' };
function buildScenes() { return kbAutoScenes(); }
// a cartoon ₹ note (drawn, so it isn't a dollar emoji)
function r32Note(c, u, t, at = 0.05, y = 1030) {
  const q = backOut(map(u, at, at + 0.45)); if (q <= 0) return;
  c.save(); c.translate(540, y + Math.sin(t * 2.2) * 12); c.rotate(-0.06 + Math.sin(t * 1.7) * 0.03); c.scale(q, q);
  c.fillStyle = KB.INK; c.beginPath(); c.roundRect(-300 + 14, -150 + 18, 600, 300, 26); c.fill();
  c.fillStyle = '#9FD8A8'; c.strokeStyle = KB.INK; c.lineWidth = 12; c.beginPath(); c.roundRect(-300, -150, 600, 300, 26); c.fill(); c.stroke();
  c.strokeStyle = '#3E8E57'; c.lineWidth = 6; c.beginPath(); c.roundRect(-260, -112, 520, 224, 18); c.stroke();
  c.fillStyle = '#E8F6EA'; c.beginPath(); c.arc(130, 0, 80, 0, Math.PI * 2); c.fill();
  text(c, '₹', -110, 62, { size: 190, font: 'Montserrat', weight: 900, color: KB.INK, shadow: 0 });
  c.restore();
}
const VIS = {
  1: { bg: 'yellow', draw: (c, u, t, sh) => { if (u < kbT('s2', sh)) r32Note(c, u, t); }, hero: { emoji: '👕', anim: 'bob', at: 's2' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🏛️', anim: 'pulse' }, labels: [{ text: 'RBI: 100% COTTON KAAGAZ', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['AAM KAAGAZ = LAKDI 🌳', 'NOTE KA KAAGAZ = KAPAS ☁️'], at: 's2+0.2', gap: 1.6, y: 560 },
       proof: { key: 'cotton', at: 'end-3.9', len: 3.7, label: 'ASLI KAPAS', credit: 'Alabama Extension · Wikimedia · CC0', focus: [0.5, 0.5], zoom: 1.4 } },
  3: { bg: 'yellow', hero: { emoji: '🧶', anim: 'pulse' }, labels: [{ text: 'KAPAS HI KYUN?', at: 0.2, until: 's2' }],
       stamp: { text: 'MAZBOOT RESHE!', at: 's2+0.2', y: 560, size: 84 } },
  4: { bg: 'sky', hero: { emoji: '🫧', anim: 'bob' }, hero2: { emoji: '😅', at: 's2', anim: 'shake' }, labels: [{ text: 'JEB MEIN DHUL GAYA?', at: 0.2, until: 's2' }],
       stamp: { text: 'AKSAR BACH JAATA HAI!', at: 's2+0.1', y: 520, size: 72 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🖨️', anim: 'shake', size: 190, y: 1110 }, labels: [{ text: 'NOTE CHHAPTE KAHAN?', at: 0.2, until: 's2' }],
       list: { items: ['NASHIK', 'DEWAS', 'MYSURU', 'SALBONI'], at: 's2+0.2', gap: 0.6, y: 360 } },
  6: { bg: 'yellow', draw: (c, u, t) => r32Note(c, u, t), labels: [{ text: 'AGLI BAAR NOTE GINO...', at: 0.2, until: 's2' }],
       stamp: { text: '"KAPAS GIN RAHE HO!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
