// ===== R024 · ₹ symbol kisne banaya? (Kisne Banaya?) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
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
const VIS = {
  1: { bg: 'yellow', draw: (c, u, t) => r24Sign(c, u, t, 0.05), card: true },
  2: { bg: 'sky', hero: { emoji: '✏️', anim: 'shake' }, labels: [{ text: '2009 · MUKAABLA', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { to: 3000, unit: '+ DESIGN', at: 's2', dur: 1.4, col: KB.Y } },
  3: { bg: 'yellow', hero: { emoji: '🎓', anim: 'pulse' }, labels: [{ text: 'IIT BOMBAY KA STUDENT', at: 0.2, until: 's2' }],
       stamp: { text: 'D. UDAYA KUMAR', at: 0.9, until: 's2', y: 650, size: 76 }, hero2: { emoji: '🏛️', at: 's2', anim: 'bob' },
       big: { text: '15 JULY 2010', at: 's2+0.3', y: 620, size: 88, col: KB.INK } },
  4: { bg: 'night', draw: (c, u, t, sh) => r24Sign(c, u, t, 0.05, 1040, 520, u > kbT('s2', sh)),
       big: [{ text: 'र  +  R', at: 0.9, until: 's3', y: 640, size: 120, col: KB.Y }], stamp: { text: 'EK NISHAAN, DO LIPIYAN!', at: 's2+0.1', y: 470, size: 62 }, kya: 's3' },
  5: { bg: 'yellow', draw: (c, u, t) => r24Sign(c, u, t, 0.05), labels: [{ text: 'UPAR KI DO LINE?', at: 0.2, until: 's2' }],
       list: { items: ['🇮🇳 TIRANGE KI YAAD', '= BARABARI KA NISHAAN'], at: 's2+0.2', gap: 1.4, y: 560 } },
  6: { bg: 'yellow', draw: (c, u, t) => r24Sign(c, u, t, 0.05), labels: [{ text: 'AGLI BAAR ₹ LIKHO...', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '"EK STUDENT KA DESIGN!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
