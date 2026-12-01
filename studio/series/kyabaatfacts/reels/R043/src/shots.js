// ===== R043 · Aasmaan neela aur sunset naarangi kyun? (Aisa Kyun?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AISA KYUN?", col: '#00897B' };
const PHOTOS = { limb: 'proof_limb.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '☀️', anim: 'pulse' }, hero2: { emoji: '🌇', at: 's2-0.8', anim: 'bob' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🌈', anim: 'pulse' }, labels: [{ text: 'SAFED ROSHNI = SAARE RANG', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '💨', at: 's2', anim: 'fly' }, stamp: { text: 'HAWA BIKHER DETI HAI!', at: 's2+0.3', y: 560, size: 74 } },
  3: { bg: 'sky', hero: { emoji: '🔵', anim: 'pulse' }, labels: [{ text: 'NEELI LEHREIN CHHOTI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'RAYLEIGH SCATTERING', at: 's2+0.6', y: 560, size: 70 } },
  4: { bg: 'night', proof: { key: 'limb', at: 0.5, len: 's2+1.2', label: 'ASLI · SPACE SE SUNSET', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.4,
         notes: [{ x: 0.5, y: 0.55, r: 0.14, at: 1.0, text: 'NAARANGI PATTI!', tx: 0.5, ty: 0.12 }] },
       hero: { emoji: '🌅', anim: 'bob' }, stamp: { text: 'NEELA BIKHRA · LAAL-NAARANGI BACHA!', at: 's2+1.3', y: 520, size: 54 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🟣', anim: 'shake' }, labels: [{ text: 'BAINGANI KYUN NAHI?', at: 0.2, until: 's2' }],
       list: { items: ['SURAJ SE BAINGANI KAM AATI', 'AANKHEIN NEELA ZYADA PAKADTI'], at: 's2+0.2', gap: 1.6, y: 560 } },
  6: { bg: 'sky', hero: { emoji: '☁️', anim: 'bob' }, labels: [{ text: 'AGLI BAAR NEELA AASMAAN...', at: 0.2, until: 's2' }],
       stamp: { text: '"BIKHRI HUI DHOOP!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
