// ===== R187 · Pahadon par paani 100°C se pehle ubal jaata hai (Science Wala Sach) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SCIENCE WALA SACH", col: '#20B2A6' };
const PHOTOS = { boil: 'proof_boil.jpg', everest: 'proof_everest.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '🏔️', anim: 'bob' }, hero2: { emoji: '♨️', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'sky', proof: { key: 'boil', at: 0.3, len: 4.3, label: 'ASLI · UBALTA PAANI', credit: 'Markus Schweiss · Wikimedia · CC BY-SA 3.0', focus: [0.45, 0.5], zoom: 1.4, notes: [{ x: 0.45, y: 0.5, r: 0.16, at: 1.4, text: 'BULBULE = BHAAP!', tx: 0.5, ty: 0.86 }] },
       hero: { emoji: '🌊', anim: 'bob' }, labels: [{ text: 'SAMUNDAR LEVEL · 100°C', at: 4.7, until: 's3', fill: KB.Y }],
       stamp: { text: 'UPAR: HAWA PATLI, DABAAV KAM!', at: 's3+0.2', y: 560, size: 56 } },
  3: { bg: 'sky', hero: { emoji: '🏘️', anim: 'bob' }, labels: [{ text: 'LEH · ~3,500 M', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { from: 100, to: 88, unit: '°C', at: 's2', dur: 1.4, y: 640, col: KB.Y, size: 130 } },
  4: { bg: 'night', proof: { key: 'everest', at: 0.2, len: 4.4, label: 'ASLI · MOUNT EVEREST', credit: 'Carsten.nebel · Wikimedia · CC BY-SA 3.0', focus: [0.48, 0.3], zoom: 1.5, notes: [{ x: 0.48, y: 0.19, r: 0.08, at: 1.4, text: 'CHOTI · 8,849 M', tx: 0.72, ty: 0.6 }] },
       hero: { emoji: '🏔️', anim: 'bob' }, counter: { from: 100, to: 70, unit: '°C', at: 4.7, dur: 1.2, y: 520, col: KB.Y, size: 120 }, stamp: { text: 'SIRF ~70°C!', at: 'end-2.2', y: 680, size: 96 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🥔', anim: 'shake' }, labels: [{ text: 'KHAANA DHEERE PAKTA HAI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'RAAT BHAR UBLE, PHIR BHI KADAK!', at: 's2+1.2', y: 560, size: 54 } },
  6: { bg: 'kitchen', hero: { emoji: '🍲', anim: 'pulse' }, labels: [{ text: 'PRESSURE COOKER = HERO', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { from: 100, to: 120, unit: '°C', at: 's2+1.0', dur: 1.4, y: 640, col: KB.INK, size: 130 } },
  7: { bg: 'sky', hero: { emoji: '🏔️', anim: 'bob' }, labels: [{ text: 'PAANI JALDI UBLE...', at: 0.2, until: 's2' }],
       stamp: { text: 'KHAANA DER SE PAKE!', at: 's2+0.3', size: 84 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
