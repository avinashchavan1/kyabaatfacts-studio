// ===== R027 · Shampoo, Jungle, Pyjama, Thug - English ne Hindi se liye shabd (Shabdon Ki Kahani) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SHABDON KI KAHANI", col: '#3282DC' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
// a word card: Hindi above, English below with an arrow
function r27Word(c, u, at, hi, en, y = 1040) {
  const q = backOut(map(u, at, at + 0.45)); if (q <= 0) return;
  c.save(); c.translate(540, y); c.scale(q, q);
  kbPanel(c, -380, -200, 760, 400, KB.W, 40, 14);
  text(c, hi, 0, -70, { size: 92, font: 'Mukta', weight: 700, color: KB.INK, shadow: 0 });
  text(c, '↓', 0, 20, { size: 64, font: 'Montserrat', weight: 900, color: KB.RED, shadow: 0 });
  text(c, en, 0, 140, { size: 96, font: 'Montserrat', weight: 900, color: KB.RED, shadow: 0 });
  c.restore();
}
const VIS = {
  1: { bg: 'yellow', hero: { emoji: ['🧴', '🌳', '👖', '🦹'], anim: 'bob' }, card: true },
  2: { bg: 'sky', draw: (c, u) => r27Word(c, u, 0.1, 'चाँपो', 'SHAMPOO'), labels: [{ text: 'MATLAB: DABAO, MAALISH KARO', at: 0.8, until: 's2', size: 46 }],
       stamp: { text: 'PEHLE MATLAB: MAALISH!', at: 's2+0.3', y: 560, size: 64 } },
  3: { bg: 'yellow', draw: (c, u) => r27Word(c, u, 0.1, 'जंगल', 'JUNGLE'), labels: [{ text: 'SANSKRIT: JANGALA', at: 0.8, until: 's2', fill: KB.Y }],
       stamp: { text: 'MATLAB: SOOKHI ZAMEEN!', at: 's2+0.3', y: 560, size: 64 } },
  4: { bg: 'night', draw: (c, u, t, sh) => { if (u < kbT('s2', sh)) r27Word(c, u, 0.1, 'पायजामा', 'PYJAMA'); else r27Word(c, u, kbT('s2', sh), 'ठग', 'THUG'); },
       labels: [{ text: 'PAY = PAIR · JAMA = KAPDA', at: 0.9, until: 's2', fill: KB.Y }], kya: 's3' },
  5: { bg: 'sky', draw: (c, u, t, sh) => { if (u < kbT('s2', sh) + 1.6) r27Word(c, u, kbT('s2', sh) - 0.2, 'बंगला', 'BUNGALOW'); else r27Word(c, u, kbT('s2', sh) + 1.6, 'लूट', 'LOOT'); },
       hero: { emoji: '📚', anim: 'bob', at: 0, y: 1040 }, hero2: { emoji: '🏠', at: 's2-0.2', disc: false, size: 1 }, labels: [{ text: 'LIST LAMBI HAI...', at: 0.2, until: 's2' }] },
  6: { bg: 'yellow', hero: { emoji: '🧴', anim: 'pulse' }, labels: [{ text: 'AGLI BAAR "SHAMPOO" SUNO...', at: 0.2, until: 's2' }],
       stamp: { text: '"YE SHABD HUMARA HAI!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
