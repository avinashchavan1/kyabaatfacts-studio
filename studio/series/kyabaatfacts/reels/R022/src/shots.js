// ===== R022 · Mawsynram: duniya ki sabse geeli jagah (Duniya Ke Record) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DUNIYA KE RECORD", col: '#B8860B' };
const PHOTOS = { hills: 'proof_hills.jpg', knup: 'proof_knup.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '🌧️', anim: 'bob' }, card: true },
  2: { bg: 'sky', hero: { emoji: '☔', anim: 'shake' }, counter: { to: 11872, unit: 'MM / SAAL', at: 0.6, dur: 1.6, y: 650, until: 's2', col: KB.Y },
       labels: [{ text: 'WMO RECORD', at: 0.2, until: 's2' }], hero2: { emoji: '🏢', at: 's2', anim: 'bob' }, stamp: { text: '4 MANZIL DOOB JAAYE!', at: 's2+0.4', y: 560, size: 70 } },
  3: { bg: 'sea', hero: { emoji: ['🌊', '💨', '⛰️'], anim: 'bob' }, labels: [{ text: 'BAY OF BENGAL KI NAM HAWA', at: 0.2, until: 's2', size: 46 }],
       stamp: { text: 'PAHAAD SE TAKRAAYI → BAARISH!', at: 's2+0.3', y: 560, size: 56 },
       proof: { key: 'hills', at: 'end-4.2', len: 4.0, label: 'ASLI PHOTO · KHASI HILLS', credit: 'Rajesh Dutta · Wikimedia · CC BY 2.0', focus: [0.5, 0.5], zoom: 1.3 } },
  4: { bg: 'night', hero: { emoji: '⛈️', anim: 'shake' }, labels: [{ text: '17 JUNE 2022', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { to: 1003, unit: 'MM · 24 GHANTE', at: 's2', dur: 1.3, col: KB.Y }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🛡️', anim: 'bob' }, labels: [{ text: 'CHHAATA NAHI · KNUP!', at: 0.2, until: 's2+0.7', fill: KB.Y }],
       proof: { key: 'knup', at: 1.0, len: 's2+0.6', label: 'ASLI KNUP', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       stamp: { text: 'HAATH KHAALI!', at: 's2+0.7', y: 620, size: 76 } },
  6: { bg: 'sky', hero: { emoji: '🏆', anim: 'pulse' }, labels: [{ text: 'CHERRAPUNJI BHI DAAVEDAAR', at: 0.2, until: 's2' }],
       hero2: { emoji: '🌧️', at: 's2', anim: 'shake' }, stamp: { text: '"12 METER JHELTE HAIN!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
