// ===== R024 · ₹ symbol kisne banaya? (Kisne Banaya?) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;
const KB_LOOK = 'vox';                                  // cut-paper editorial look (owner, 7 Dec 2026)                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "KISNE BANAYA?", col: '#7B5E3B' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
// the ₹ sign drawn big (type, not an emoji)
function r24Sign(c, u, t, at, y = 1040, size = 520, hl = false) {
  const q = backOut(map(u, at, at + 0.45)); if (q <= 0) return;
  c.save(); c.translate(540, y + Math.sin(t * 2) * 10); c.scale(q, q); kbSticker(c, '', 0, 0, 280, 1, 0, true);
  text(c, '₹', 0, size * 0.33, { size, font: 'Montserrat', weight: 900, color: hl ? KB.RED : KB.INK, shadow: 0 });
  c.restore();
}
// vox: paper design cards fanning out (the 2009 contest entries)
function r24Cards(c, u, t, at) {
  const n = 7;
  for (let i = 0; i < n; i++) {
    const q = backOut(map(u, at + i * 0.18, at + i * 0.18 + 0.4)); if (q <= 0) continue;
    const ang = (i - (n - 1) / 2) * 0.16 + Math.sin(t * 0.8 + i) * 0.02, x = 540 + (i - (n - 1) / 2) * 70, y = 960 + Math.abs(i - (n - 1) / 2) * 18;
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(q, q); voxShadow(c, 20, 10, 0.45); c.fillStyle = i % 3 === 1 ? VOX.SKY : VOX.CREAM;
    c.fillRect(-120, -160, 240, 320); c.shadowColor = 'transparent';
    c.strokeStyle = i % 3 === 1 ? VOX.NAVY2 : VOX.TERRA; c.lineWidth = 9; c.lineCap = 'round'; c.beginPath();   // a hand-drawn squiggle "design"
    const r = rng(i * 13 + 2); c.moveTo(-60, -40); for (let k = 0; k < 5; k++) c.quadraticCurveTo(-60 + r() * 120, -80 + r() * 160, -60 + r() * 120, -60 + r() * 140); c.stroke();
    c.fillStyle = VOX.NAVY2; c.font = '800 26px Montserrat'; c.textAlign = 'center'; c.fillText('#' + (i * 431 + 17), 0, 130); c.restore();
  }
}
// vox: paper र (left) and R (right) slide together into ₹
function r24Merge(c, u, t, at, join) {
  const k0 = map(u, at, join), k = k0 * k0 * (3 - 2 * k0), q = backOut(map(u, at, at + 0.4)); if (q <= 0) return;
  const bob = Math.sin(t * 1.6) * 8;
  const letter = (ch, font, x, col, ink, rot) => { c.save(); c.translate(x, 1040 + bob); c.rotate(rot); c.scale(q, q); voxShadow(c, 24, 12, 0.5);
    c.fillStyle = col; c.fillRect(-150, -190, 300, 380); c.shadowColor = 'transparent'; c.fillStyle = ink; c.font = font; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(ch, 0, 10); c.restore(); };
  letter('र', '700 300px Mukta', 540 - 230 * (1 - k) - 70 * k, VOX.TERRA, VOX.PAPER, -0.08 * (1 - k));
  letter('R', '900 280px Montserrat', 540 + 230 * (1 - k) + 70 * k, VOX.SKY, VOX.NAVY2, 0.08 * (1 - k));
  const f = map(u, join, join + 0.5); if (f > 0) { c.save(); c.globalAlpha = f; c.translate(540, 1040 + bob); c.scale(0.9 + 0.1 * backOut(f), 0.9 + 0.1 * backOut(f)); voxShadow(c, 30, 14, 0.55);
    c.fillStyle = VOX.CREAM; c.beginPath(); c.arc(0, 0, 210, 0, Math.PI * 2); c.fill(); c.shadowColor = 'transparent'; c.fillStyle = VOX.NAVY2; c.font = '900 300px Montserrat'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('₹', 0, 14); c.restore(); }
}
const VIS = {
  1: { bg: 'yellow', draw: (c, u, t) => r24Sign(c, u, t, 0.05), card: true },
  2: { bg: 'sky', draw: (c, u, t) => r24Cards(c, u, t, 0.6), labels: [{ text: '2009 · MUKAABLA', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { to: 3000, unit: '+ DESIGN', at: 's2', dur: 1.4, col: KB.Y } },
  3: { bg: 'yellow', hero: { emoji: '🎓', anim: 'pulse' }, labels: [{ text: 'IIT BOMBAY KA STUDENT', at: 0.2, until: 's2' }],
       stamp: { text: 'D. UDAYA KUMAR', at: 0.9, until: 's2', y: 650, size: 76 }, hero2: { emoji: '🏛️', at: 's2', anim: 'bob' },
       big: { text: '15 JULY 2010', at: 's2+0.3', y: 620, size: 88, col: KB.INK } },
  4: { bg: 'night', draw: (c, u, t, sh) => r24Merge(c, u, t, 0.6, kbT('s2', sh) - 0.4),
       big: [{ text: 'HINDI र  +  ENGLISH R', at: 0.9, until: 's2', y: 600, size: 70, col: KB.Y }], stamp: { text: 'EK NISHAAN, DO LIPIYAN!', at: 's2+0.1', y: 560, size: 62 }, kya: 's3' },
  5: { bg: 'yellow', draw: (c, u, t) => r24Sign(c, u, t, 0.05), labels: [{ text: 'UPAR KI DO LINE?', at: 0.2, until: 's2' }],
       list: { items: ['🇮🇳 TIRANGE KI YAAD', '= BARABARI KA NISHAAN'], at: 's2+0.2', gap: 1.4, y: 560 } },
  6: { bg: 'yellow', draw: (c, u, t) => r24Sign(c, u, t, 0.05), labels: [{ text: 'AGLI BAAR ₹ LIKHO...', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '"EK STUDENT KA DESIGN!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
