// ===== R178 · Duniya ka sabse bada cricket stadium: Ahmedabad (Duniya Ke Record) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DUNIYA KE RECORD", col: '#B8860B' };
const PHOTOS = { aerial: 'proof_aerial.jpg', gallery: 'proof_gallery.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '🏟️', anim: 'pulse' }, hero2: { emoji: '🏏', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'sky', proof: { key: 'aerial', at: 0.3, len: 's2+1.2', label: 'ASLI · NARENDRA MODI STADIUM', credit: 'Brihaspati · Wikimedia · CC BY-SA 4.0', focus: [0.62, 0.5], zoom: 1.35, notes: [{ x: 0.62, y: 0.5, r: 0.3, at: 1.2, text: 'MOTERA, AHMEDABAD', tx: 0.35, ty: 0.9 }] },
       hero: { emoji: '🏗️', anim: 'bob' }, labels: [{ text: '2015: PURAANA TOOTA', at: 's2+1.2', until: 's2+2.2', fill: KB.Y }], stamp: { text: '5 SAAL MEIN BANA!', at: 's2+2.2', y: 560, size: 84 } },
  3: { bg: 'sky', proof: { key: 'gallery', at: 0.3, len: 4.2, label: 'ASLI · ANDAR KA NAZAARA', credit: 'A Cricket Premi · Wikimedia · CC BY-SA 4.0', focus: [0.54, 0.5], zoom: 1.4, notes: [{ x: 0.54, y: 0.48, r: 0.08, at: 1.4, shape: 'box', text: 'YAHAN 11 PITCHES', tx: 0.5, ty: 0.82 }] },
       hero: { emoji: '🏏', anim: 'shake' }, counter: { from: 0, to: 63, unit: 'ACRE', at: 4.5, dur: 1.0, until: 'end-1.6', y: 560, col: KB.INK }, stamp: { text: '11 PITCH · 4 DRESSING ROOM', at: 'end-1.6', y: 600, size: 58 } },
  4: { bg: 'sky', hero: { emoji: '🏆', anim: 'pulse' }, compare: { a: ['MELBOURNE (MCG)', 100024], b: ['AHMEDABAD', 132000], at: 0.6, until: 's2+1.6', y: 480 },
       stamp: { text: 'AHMEDABAD AAGE!', at: 's2+1.6', y: 560, size: 90 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '📖', anim: 'bob' }, labels: [{ text: 'GUINNESS: 1,10,000 SEATS', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PHIR BHI NO. 1!', at: 's2+0.3', y: 560, size: 100 } },
  6: { bg: 'night', hero: { emoji: '🏆', anim: 'pulse' }, list: { items: ['2023 WORLD CUP FINAL', '2026 T20 WORLD CUP FINAL'], times: [0.6, 's2'], y: 480 } },
  7: { bg: 'sky', hero: { emoji: '🇮🇳', anim: 'bob' }, labels: [{ text: 'SABSE BADA STADIUM?', at: 0.2, until: 's2' }],
       stamp: { text: 'INDIA, AHMEDABAD!', at: 's2+0.3', size: 88 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
