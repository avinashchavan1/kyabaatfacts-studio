// ===== R050 · Tumhari har doosri saans samundar ki den hai (Samundar Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SAMUNDAR KE RAAZ", col: '#0277BD' };
const PHOTOS = { bloom: 'proof_bloom.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sea', hero: { emoji: '🌊', anim: 'bob' }, hero2: { emoji: '🫁', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sea', hero: { emoji: '🌍', anim: 'pulse' }, labels: [{ text: 'NOAA KE MUTABIK', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { to: 50, unit: '% · SAMUNDAR SE', at: 's2+0.6', dur: 1.2, y: 620, col: KB.Y } },
  3: { bg: 'sea', hero: { emoji: '🦠', anim: 'bob' }, labels: [{ text: 'PHYTOPLANKTON', at: 0.2, until: 's2', fill: KB.Y }],
       proof: { key: 'bloom', at: 's2', len: 4.2, label: 'ASLI · SPACE SE DIKHA JHUND', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.3,
         notes: [{ x: 0.45, y: 0.5, r: 0.22, at: 1.0, text: 'YEH HARI-NEELI LEHREIN = PLANKTON', tx: 0.5, ty: 0.1 }] } },
  4: { bg: 'sea', hero: { emoji: '🔬', anim: 'shake' }, labels: [{ text: 'PROCHLOROCOCCUS', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SABSE CHHOTA, PAR SABSE ZYAADA!', at: 's2+0.6', y: 560, size: 58 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '⚖️', anim: 'bob' }, labels: [{ text: 'SACHCHI BAAT', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'BANAANE MEIN ~AADHA!', at: 's2+0.2', y: 560, size: 72 } },
  6: { bg: 'sea', hero: { emoji: '🌊', anim: 'bob' }, labels: [{ text: 'GEHRI SAANS LO...', at: 0.2, until: 's2' }],
       stamp: { text: 'THANK YOU, SAMUNDAR!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
