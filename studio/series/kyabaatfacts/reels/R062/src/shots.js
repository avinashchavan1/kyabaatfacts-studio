// ===== R062 · Barf paani pe kyun tairti hai? (Aisa Kyun?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AISA KYUN?", col: '#00897B' };
const PHOTOS = { berg: 'proof_berg.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sea', hero: { emoji: '🧊', anim: 'bob' }, hero2: { emoji: '🙃', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'sea', hero: { emoji: '💧', anim: 'bob' }, labels: [{ text: 'HYDROGEN BOND = HAATH PAKADNA', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '👫', at: 's2', anim: 'shake' }, stamp: { text: 'PAAS-PAAS BHEED!', at: 's2+0.4', y: 560, size: 78 } },
  3: { bg: 'sea', hero: { emoji: '❄️', anim: 'pulse' }, labels: [{ text: 'JAMTE WAQT: 4 HAATH PAKKE', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🐝', at: 's2', anim: 'bob' }, stamp: { text: 'CHHATTE JAISA KHULA JAAL!', at: 's2+0.6', y: 560, size: 62 } },
  4: { bg: 'sea', proof: { key: 'berg', at: 0.3, len: 's2+0.6', label: 'ASLI · TAIRTA ICEBERG', credit: 'NASA · public domain', focus: [0.49, 0.5], zoom: 1.4, notes: [{ x: 0.49, y: 0.53, r: 0.08, at: 0.9, text: 'PAANI PE TAIRTI BARF', tx: 0.5, ty: 0.15 }] },
       hero: { emoji: '🧊', anim: 'bob' }, counter: { to: 9, unit: '% HALKI!', at: 0.4, dur: 1.0, y: 470, col: KB.Y }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🏞️', anim: 'bob' }, labels: [{ text: 'JHEEL UPAR SE JAMTI', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '4°C = SABSE BHAARI', at: 's2+0.3', y: 600, size: 76, col: KB.Y, stroke: 10 } },
  6: { bg: 'sea', hero: { emoji: '🥤', anim: 'bob' }, labels: [{ text: 'GILAAS MEIN BARF...', at: 0.2, until: 's2' }],
       stamp: { text: 'PAANI = BAAGI!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
