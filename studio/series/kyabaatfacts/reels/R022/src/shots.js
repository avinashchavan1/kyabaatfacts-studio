// ===== R022 · Mawsynram: duniya ki sabse geeli jagah (Duniya Ke Record) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DUNIYA KE RECORD", col: '#B8860B' };
const PHOTOS = { hills: 'proof_hills.jpg', mawsyn: 'proof_mawsyn.jpg', space: 'proof_space.jpg', falls: 'proof_falls.jpg', forest: 'proof_forest.jpg' };
const CLIPS = { monsoon: { dir: 'clip_monsoon', n: 72, fps: 12 } };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '🌧️', anim: 'bob' }, card: true,
       proof: { key: 'mawsyn', at: 's2', len: 3.7, label: 'ASLI · MAWSYNRAM', credit: 'Donvikro · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.35], zoom: 1.25, notes: [{ x: 0.27, y: 0.58, r: 0.07, at: 0.6, text: 'PAHAADI PAR IMAARAT', tx: 0.3, ty: 0.85 }, { x: 0.6, y: 0.25, r: 0.16, at: 1.6, text: 'KAALE BAADAL!', tx: 0.72, ty: 0.08 }] } },
  2: { bg: 'sky', hero: { emoji: '☔', anim: 'shake' }, counter: { to: 11872, unit: 'MM / SAAL', at: 4.5, dur: 1.4, y: 650, until: 's2', col: KB.Y },
       labels: [{ text: 'WMO RECORD', at: 4.4, until: 's2' }],
       proof: { key: 'space', at: 0.3, len: 3.9, label: 'MAWSYNRAM · AASMAAN SE (NASA)', credit: 'NASA/METI/AIST · public domain', focus: [0.57, 0.37], zoom: 1.6, notes: [{ x: 0.57, y: 0.37, r: 0.09, at: 0.7, text: 'YEH RAHA GAANV!', tx: 0.6, ty: 0.82 }] }, hero2: { emoji: '🏢', at: 's2', anim: 'bob' }, stamp: { text: '4 MANZIL DOOB JAAYE!', at: 's2+0.4', y: 560, size: 70 } },
  3: { bg: 'sea', hero: { emoji: ['🌊', '💨', '⛰️'], anim: 'bob' }, labels: [{ text: 'BAY OF BENGAL KI NAM HAWA', at: 0.2, until: 's2', size: 46 }],
       stamp: { text: 'PAHAAD SE TAKRAAYI → BAARISH!', at: 's2+0.3', y: 560, size: 56 },
       proof: [{ key: 'monsoon', at: 0.3, len: 4.2, label: 'NASA · MONSOON KE BAADAL', credit: 'NASA GPM · public domain', focus: [0.55, 0.5], zoom: 1.2, notes: [{ x: 0.5, y: 0.55, r: 0.14, at: 1.4, text: 'BAY OF BENGAL SE NAMI', tx: 0.5, ty: 0.92 }] },
              { key: 'hills', at: 'end-4.2', len: 4.0, label: 'ASLI PHOTO · KHASI HILLS', credit: 'Rajesh Dutta · Wikimedia · CC BY 2.0', focus: [0.5, 0.5], zoom: 1.3  }] },
  4: { bg: 'night', hero: { emoji: '⛈️', anim: 'shake' }, labels: [{ text: '17 JUNE 2022', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { to: 1003, unit: 'MM · 24 GHANTE', at: 0.9, dur: 1.3, until: 's2', col: KB.Y },
       proof: { key: 'falls', at: 's2', len: 4.2, label: 'KHASI HILLS · BAARISH KA PAANI', credit: 'Vikas Talwar · Wikimedia · CC BY-SA 4.0', focus: [0.85, 0.65], zoom: 1.5, notes: [{ x: 0.89, y: 0.7, r: 0.1, at: 0.7, text: 'PAHAAD SE GIRTA PAANI', tx: 0.45, ty: 0.9 }] }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🛡️', anim: 'bob' }, labels: [{ text: 'CHHAATA NAHI · KNUP!', at: 0.2, until: 's2+0.7', fill: KB.Y }],
       stamp: { text: 'HAATH KHAALI!', at: 's2+0.7', y: 620, size: 76 } },
  6: { bg: 'sky', hero: { emoji: '🏆', anim: 'pulse' }, labels: [{ text: 'CHERRAPUNJI BHI DAAVEDAAR', at: 0.2, until: 's2' }],
       proof: { key: 'forest', at: 0.3, len: 's2', label: 'CHERRAPUNJI KE JUNGLE', credit: 'Ashwin Kumar · Wikimedia · CC BY-SA 2.0', focus: [0.45, 0.4], zoom: 1.25, notes: [{ x: 0.42, y: 0.34, r: 0.14, at: 0.8, text: 'JADON KA PUL!', tx: 0.3, ty: 0.85 }] },
       hero2: { emoji: '🌧️', at: 's2', anim: 'shake' }, stamp: { text: '"12 METER JHELTE HAIN!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
