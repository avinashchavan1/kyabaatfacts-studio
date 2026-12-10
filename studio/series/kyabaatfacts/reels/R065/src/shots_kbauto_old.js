// ===== R065 · Nepal ka jhanda chaukor kyun nahi? (Ajeeb Duniya) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AJEEB DUNIYA", col: '#5C6BC0' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
function r65Flag(c, u, t, at = 0.1, y = 960, s = 0.88) {
  const q = kbPop(u, at); if (q <= 0) return;
  c.save(); c.translate(540, y + Math.sin(t * 1.8) * 8); c.scale(q * s, q * s); c.rotate(Math.sin(t * 1.2) * 0.03);
  const P = [[-200, -260], [200, -20], [-60, -20], [200, 260], [-200, 260]];
  const path = () => { c.beginPath(); c.moveTo(P[0][0], P[0][1]); for (const p of P.slice(1)) c.lineTo(p[0], p[1]); c.closePath(); };
  c.fillStyle = '#003893'; c.save(); c.translate(10, 10); path(); c.restore(); c.lineJoin = 'round';
  c.strokeStyle = '#003893'; c.lineWidth = 34; path(); c.stroke();
  c.fillStyle = '#DC143C'; path(); c.fill();
  c.fillStyle = '#fff';
  c.beginPath(); c.arc(-120, -95, 44, 0, Math.PI); c.fill();
  c.fillStyle = '#DC143C'; c.beginPath(); c.arc(-120, -108, 40, 0, Math.PI); c.fill();
  c.fillStyle = '#fff'; c.beginPath(); c.arc(-120, -88, 24, Math.PI, 0); c.fill();
  for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6 + t * 0.4; c.beginPath(); c.moveTo(-100 + Math.cos(a) * 66, 150 + Math.sin(a) * 66); c.lineTo(-100 + Math.cos(a + 0.18) * 44, 150 + Math.sin(a + 0.18) * 44); c.lineTo(-100 + Math.cos(a - 0.18) * 44, 150 + Math.sin(a - 0.18) * 44); c.fill(); }
  c.beginPath(); c.arc(-100, 150, 40, 0, Math.PI * 2); c.fill();
  c.restore();
}
const VIS = {
  1: { bg: 'sky', draw: (c, u, t) => r65Flag(c, u, t), card: true },
  2: { bg: 'sky', draw: (c, u, t) => r65Flag(c, u, t), labels: [{ text: 'DO TRIKON, EK KE UPAR EK', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'LAAL + NEELA BORDER', at: 's2+0.2', y: 560, size: 70 } },
  3: { bg: 'sky', draw: (c, u, t) => r65Flag(c, u, t), labels: [{ text: 'UPAR CHAAND · NEECHE SURAJ', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1962 SE PEHLE CHEHRE BHI!', at: 's2+0.3', y: 560, size: 62 } },
  4: { bg: 'yellow', hero: { emoji: '📐', anim: 'shake' }, labels: [{ text: 'SAMVIDHAAN MEIN TAREEKA', at: 0.2, until: 's2', fill: KB.W }],
       counter: { to: 24, unit: 'STEPS!', at: 's2+0.2', dur: 1.0, y: 470, col: KB.RED }, stamp: { text: 'RULER + COMPASS', at: 's2+1.2', y: 680, size: 68 }, kya: 's3' },
  5: { bg: 'sky', draw: (c, u, t) => r65Flag(c, u, t), labels: [{ text: 'DO JHANDIYAAN JUDI', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '16 DEC 1962', at: 's2+0.2', y: 560, size: 96, col: KB.Y, stroke: 10 } },
  6: { bg: 'sky', draw: (c, u, t) => r65Flag(c, u, t), labels: [{ text: 'DUNIYA KE JHANDE...', at: 0.2, until: 's2' }],
       stamp: { text: 'SIRF NEPAL KA ALAG!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
