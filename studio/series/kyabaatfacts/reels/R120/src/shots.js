// ===== R120 · Bijli pehle dikhti hai, garaj baad mein - kyun? (Aisa Kyun?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AISA KYUN?", col: '#00897B' };
const PHOTOS = { bolt: 'proof_bolt.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '⚡', anim: 'shake' }, card: true },
  2: { bg: 'night', hero: { emoji: '💥', anim: 'pulse' }, labels: [{ text: 'GARAJ = HAWA KA DHAMAKA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'HAWA TEZI SE PHAILI!', at: 's2+0.3', y: 560, size: 76 } },
  3: { bg: 'night', hero: { emoji: '💡', anim: 'pulse' }, hero2: { emoji: '🔊', anim: 'shake', at: 's2' },
       labels: [{ text: 'ROSHNI: ~3 LAAKH KM / SEC', at: 0.3, until: 's2', fill: KB.Y }, { text: 'AAWAAZ: ~1 KM / 3 SEC', at: 's2+0.2', fill: KB.W }] },
  4: { bg: 'night', proof: { key: 'bolt', at: 0.3, len: 's2+1', label: 'ASLI · BIJLI', credit: 'Hansueli Krapf · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '⚡', anim: 'shake' }, stamp: { text: 'GARAJ ABHI RAASTE MEIN!', at: 's2+1', y: 560, size: 66 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '⏱️', anim: 'shake' }, labels: [{ text: 'SECOND GINO', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '÷ 3 = KM', at: 's2+0.3', y: 560, size: 130, col: KB.Y, stroke: 10 } },
  6: { bg: 'night', hero: { emoji: '🏠', anim: 'bob' }, labels: [{ text: '30 SEC YA KAM?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ANDAR JAAO!', at: 's2+0.3', size: 100 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
