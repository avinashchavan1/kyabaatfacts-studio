// ===== R116 · Shave karne se baal ghane aate hain? (Myth or Fact?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "MYTH OR FACT?", col: '#FF4B3E' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
function r116Hair(c, u, at, blunt) {
  const q = kbPop(u, at); if (q <= 0) return;
  c.save(); c.translate(540, 1000); c.scale(q, q);
  c.fillStyle = '#F2C9A0'; c.strokeStyle = KB.INK; c.lineWidth = 8;
  c.beginPath(); c.rect(-260, 40, 520, 120); c.fill(); c.stroke();
  for (const x of [-150, 0, 150]) {
    c.fillStyle = '#3A2A1E'; c.beginPath();
    if (blunt) { c.rect(x - 14, -40, 28, 80); } else { c.moveTo(x - 14, 40); c.quadraticCurveTo(x - 8, -120, x + 6, -230); c.quadraticCurveTo(x + 4, -110, x + 14, 40); c.closePath(); }
    c.fill();
    c.fillStyle = '#8B5A3C'; c.beginPath(); c.ellipse(x, 120, 22, 34, 0, 0, 7); c.fill();
  }
  c.restore();
}
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🪒', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '🔬', anim: 'bob' }, labels: [{ text: 'MILDRED TROTTER · 1928', at: 0.2, until: 's2', fill: KB.W }],
       list: { items: ['RANG: SAME', 'BANAWAT: SAME', 'RAFTAAR: SAME'], at: 's2+0.3', y: 400 } },
  3: { bg: 'yellow', hero: { emoji: '📖', anim: 'bob' }, labels: [{ text: 'BAAD KI RESEARCH BHI', at: 0.2, until: 1.3, fill: KB.W }], stamp: { text: 'PAKKA!', at: 1.4, y: 560, size: 110 } },
  4: { bg: 'yellow', draw: (c, u, t, sh) => r116Hair(c, u, 0.1, u > kbT('s2', sh)), labels: [{ text: 'PATLI NOK...', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'MOTA KATA SIRA!', at: 's2+0.3', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🌱', anim: 'bob' }, labels: [{ text: 'RAZOR = SIRF UPAR', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'JAD KO CHHUA TAK NAHI', at: 's2+0.3', y: 560, size: 66 } },
  6: { bg: 'yellow', hero: { emoji: '🪒', anim: 'bob' }, labels: [{ text: 'GHANE? NAHI', at: 0.2, until: 's2' }],
       stamp: { text: 'BAS NOK BADLI!', at: 's2+0.3', size: 84 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
