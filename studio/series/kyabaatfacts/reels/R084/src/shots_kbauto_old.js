// ===== R084 · Gulab jamun mein na gulab, na jamun! (Khaane Ka Itihaas) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "KHAANE KA ITIHAAS", col: '#E24682' };
const PHOTOS = { jamun: 'proof_jamun.jpg' };
function buildScenes() { return kbAutoScenes(); }
function r84Bowl(c, u, t, at = 0.1, y = 1000) {
  const q = kbPop(u, at); if (q <= 0) return;
  c.save(); c.translate(540, y + Math.sin(t * 2) * 8); c.scale(q * 1.35, q * 1.35);
  c.fillStyle = KB.INK; c.beginPath(); c.ellipse(0, 40, 250, 120, 0, 0, Math.PI); c.fill();
  c.fillStyle = '#E8C77A'; c.beginPath(); c.ellipse(0, 0, 250, 70, 0, 0, Math.PI * 2); c.fill();
  c.fillStyle = '#fff'; c.beginPath(); c.ellipse(0, 40, 236, 108, 0, 0.05, Math.PI - 0.05); c.fill();
  for (const [x, yy, r] of [[-110, -20, 70], [0, -45, 78], [110, -20, 70]]) {
    const g = c.createRadialGradient(x - r * 0.35, yy - r * 0.35, r * 0.1, x, yy, r);
    g.addColorStop(0, '#B5562A'); g.addColorStop(1, '#4A1A0C');
    c.fillStyle = g; c.strokeStyle = KB.INK; c.lineWidth = 6; c.beginPath(); c.arc(x, yy, r, 0, Math.PI * 2); c.fill(); c.stroke();
    c.fillStyle = 'rgba(255,255,255,0.55)'; c.beginPath(); c.ellipse(x - r * 0.35, yy - r * 0.4, r * 0.22, r * 0.12, -0.5, 0, Math.PI * 2); c.fill();
  }
  c.restore();
}
function r84Jamun(c, u, t, at = 0.1, y = 1000) {
  const q = kbPop(u, at); if (q <= 0) return;
  c.save(); c.translate(540, y + Math.sin(t * 2) * 8); c.scale(q * 1.35, q * 1.35);
  for (const [x, yy, rot] of [[-90, 10, -0.4], [80, 0, 0.3], [0, -60, 0.05]]) {
    c.save(); c.translate(x, yy); c.rotate(rot);
    const g = c.createRadialGradient(-20, -30, 8, 0, 0, 90); g.addColorStop(0, '#7B4E9E'); g.addColorStop(1, '#2A0F3D');
    c.fillStyle = g; c.strokeStyle = KB.INK; c.lineWidth = 6; c.beginPath(); c.ellipse(0, 0, 62, 88, 0, 0, Math.PI * 2); c.fill(); c.stroke();
    c.fillStyle = 'rgba(255,255,255,0.4)'; c.beginPath(); c.ellipse(-20, -36, 14, 24, -0.3, 0, Math.PI * 2); c.fill();
    c.restore();
  }
  c.restore();
}
const VIS = {
  1: { bg: 'yellow', draw: (c, u, t) => r84Bowl(c, u, t), card: true },
  2: { bg: 'yellow', hero: { emoji: '📖', anim: 'bob' }, big: { text: 'GUL + AAB', at: 0.4, until: 's2', y: 520, size: 110, col: KB.RED },
       stamp: { text: '= GULAB JAL!', at: 's2+0.6', y: 560, size: 90 } },
  3: { bg: 'yellow', hero: { emoji: '🌹', anim: 'pulse' }, labels: [{ text: 'CHAASHNI MEIN GULAB JAL', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: "YAHI HAI 'GULAB'!", at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'yellow', proof: { key: 'jamun', at: 0.3, len: 's2+1', label: 'ASLI · JAMUN PHAL', credit: 'Ton Rulkens · Wikimedia · CC BY-SA 2.0', focus: [0.5, 0.5], zoom: 1.3 },
       draw: (c, u, t, sh) => { if (u > kbT('s2+1', sh)) r84Jamun(c, u, t, kbT('s2+1', sh)); else r84Bowl(c, u, t); }, stamp: { text: 'SAME SIZE · SAME RANG!', at: 's2+1', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🤷', anim: 'shake' }, labels: [{ text: 'KISNE BANAAYA?', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'PAKKA KOI NAHI JAANTA!', at: 's2+0.3', y: 560, size: 70 } },
  6: { bg: 'yellow', draw: (c, u, t) => r84Bowl(c, u, t), labels: [{ text: 'AGLI BAAR GULAB JAMUN...', at: 0.2, until: 's2' }],
       stamp: { text: 'GULAB JAL WALA JAMUN!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
