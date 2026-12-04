// ===== R188 · ₹1 ka note RBI nahi, sarkar chhaapti hai! (Paise Ki Kahani) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "PAISE KI KAHANI", col: '#289650' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
// a drawn ₹1 note (no real banknote image): green note, "₹1", "GOVERNMENT OF INDIA" line, signature squiggle
function noteArt(c, u, t, sh, opt = {}) {
  const q = backOut(map(u, 0.05, 0.5)); if (q <= 0) return;
  c.save(); c.translate(540, (opt.y ?? 1000) + Math.sin(t * 2.2) * 12); c.rotate(-0.06 + kbWiggle(t, 0.03, 2.4)); c.scale(q, q);
  kbPanel(c, -330, -170, 660, 340, '#BFE3C0', 30, 16);
  c.strokeStyle = '#3E8E5A'; c.lineWidth = 6; c.beginPath(); c.roundRect(-300, -140, 600, 280, 20); c.stroke();
  text(c, '₹1', -150, 60, { size: 170, weight: 900, font: 'Montserrat', color: KB.INK, shadow: 0 });
  text(c, opt.top ?? 'GOVERNMENT OF INDIA', 120, -80, { size: 30, weight: 900, font: 'Montserrat', color: '#1F5E3A', shadow: 0 });
  c.strokeStyle = KB.INK; c.lineWidth = 5; c.beginPath(); for (let i = 0; i <= 30; i++) { const x = 40 + i * 7, y = 70 + Math.sin(i * 0.9) * 14 - i * 0.6; i ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke();
  text(c, opt.sign ?? 'FINANCE SECRETARY', 150, 120, { size: 22, weight: 800, font: 'Montserrat', color: '#1F5E3A', shadow: 0 });
  c.restore();
}
const VIS = {
  1: { bg: 'yellow', draw: noteArt, card: true },
  2: { bg: 'yellow', hero: ['🧾', '🏛️', '✍️'], list: { items: ['₹10 · ₹100 · ₹500', 'ISSUER: RBI', 'SIGN: RBI GOVERNOR'], times: [0.4, 's2', 's2+0.9'], y: 470 } },
  3: { bg: 'yellow', draw: noteArt, labels: [{ text: '₹1 · GOVERNMENT OF INDIA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SIGN: FINANCE SECRETARY!', at: 's2+0.4', y: 560, size: 66 }, kya: 's3' },
  4: { bg: 'yellow', draw: noteArt,
       labels: [{ text: 'UPAR: "GOVERNMENT OF INDIA"', at: 0.2, until: 's2', fill: KB.Y }], stamp: { text: 'BAAKI: "RESERVE BANK"', at: 's2+0.3', y: 560, size: 72, col: KB.INK } },
  5: { bg: 'sunset', hero: { emoji: '📜', anim: 'bob' }, hero2: { emoji: '🪙', at: 's2', anim: 'spin' }, big: { text: '1917', at: 0.5, y: 540, size: 140, col: KB.W },
       stamp: { text: 'METAL BACHAAO!', at: 's2+0.5', y: 680, size: 84 } },
  6: { bg: 'yellow', hero: { emoji: '🖨️', anim: 'shake' }, labels: [{ text: '1994 · CHHAPAI BAND', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '2015 · WAAPAS!', at: 's2+0.6', y: 560, size: 100 } },
  7: { bg: 'yellow', draw: noteArt, labels: [{ text: 'SIGN DEKHO...', at: 0.2, until: 's2' }],
       stamp: { text: 'RBI NAHI, SARKAAR!', at: 's2+0.3', size: 86 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
