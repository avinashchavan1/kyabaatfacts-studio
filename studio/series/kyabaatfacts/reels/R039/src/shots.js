// ===== R039 · QR code thoda phat jaaye phir bhi scan kyun ho jaata hai? (Tech Ka Jaadu) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "TECH KA JAADU", col: '#00838F' };
const PHOTOS = { qrok: 'proof_qrok.png', qrtorn: 'proof_qrtorn.png' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '📱', anim: 'shake' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🔒', anim: 'pulse' }, labels: [{ text: 'EXTRA BACKUP DATA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ERROR CORRECTION!', at: 's2+0.1', y: 560, size: 80 } },
  3: { bg: 'sky', hero: { emoji: '📶', anim: 'bob', size: 180, y: 1120 }, list: { items: ['L · ~7%', 'M · ~15%', 'Q · ~25%', 'H · ~30% 💪'], at: 0.6, gap: 0.6, y: 360 } },
  4: { bg: 'night', proof: [
         { key: 'qrok', at: 0.3, len: 's2-0.1', label: 'HUMAARA TEST · QR CODE', credit: 'Kya Baat Facts demo', focus: [0.5, 0.5], zoom: 1.1 },
         { key: 'qrtorn', at: 's2', len: 's3-0.1', label: 'PHAT GAYA... PHIR BHI SCAN ✓', credit: 'decoded: "KYA BAAT HAI!"', focus: [0.58, 0.6], zoom: 1.2,
           notes: [{ x: 0.58, y: 0.6, r: 0.18, at: 0.5, text: 'YE HISSA GAAYAB!', tx: 0.4, ty: 0.12 }] }], kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🚗', anim: 'fly' }, labels: [{ text: 'DENSO, JAPAN · MASAHIRO HARA', at: 0.2, until: 's2', size: 46 }],
       hero2: { emoji: '⚙️', at: 's2', anim: 'spin' }, stamp: { text: '1994 · CAR KE PURZE TRACK KARNE KE LIYE', at: 's2+0.8', y: 560, size: 50 } },
  6: { bg: 'yellow', hero: { emoji: '📱', anim: 'pulse' }, labels: [{ text: 'PHATA QR BHI SCAN?', at: 0.2, until: 's2' }],
       stamp: { text: '"BACKUP CHHUPA THA!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
