// ===== R163 · Chheenk kyun aati hai? (Sharir Ka Sach) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SHARIR KA SACH", col: '#D6336C' };
const PHOTOS = { pollen: 'proof_pollen.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '🤧', anim: 'shake' }, hero2: { emoji: '💂', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sky', proof: { key: 'pollen', at: 0.3, len: 's2+0.3', label: 'ASLI · PARAAG KE DAANE (MICROSCOPE)', credit: 'Dartmouth College Electron Microscope Fa · Wikimedia · Public domain', focus: [0.5, 0.32], zoom: 1.5, notes: [{ x: 0.5, y: 0.31, r: 0.13, at: 1.3, text: 'KAANTEDAAR PARAAG!', tx: 0.5, ty: 0.7 }] },
       hero: { emoji: '👃', anim: 'pulse' }, stamp: { text: 'ALARM → DIMAAG!', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'sky', hero: { emoji: '🫁', anim: 'pulse' }, hero2: { emoji: '💨', at: 's2', anim: 'shake' },
       labels: [{ text: 'LAMBI SAANS ANDAR!', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DHAMAAKA! BAHAR!', at: 's2+0.4', y: 560, size: 90 } },
  4: { bg: 'night', hero: { emoji: '😣', anim: 'shake' }, hero2: { emoji: '😴', at: 's2', anim: 'bob' },
       labels: [{ text: 'AANKHEN APNE-AAP BAND', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NEEND MEIN CHHEENK NAHI!', at: 's2+0.3', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '☀️', anim: 'spin' }, hero2: { emoji: '🤧', at: 's2', anim: 'shake' },
       labels: [{ text: 'PHOTIC SNEEZE REFLEX', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '~10-35% LOG', at: 's2+0.2', y: 640, size: 100, col: KB.W, stroke: 14 } },
  6: { bg: 'sky', hero: { emoji: '💦', anim: 'shake' }, hero2: { emoji: '💪', at: 's2+1.5', anim: 'bob' },
       counter: { from: 0, to: 40000, unit: 'BOONDEN', at: 0.6, until: 's2', y: 640, size: 96, col: KB.W },
       stamp: { text: '~8 METRE TAK!', at: 's2+0.3', y: 560, size: 100 } },
  7: { bg: 'sky', hero: { emoji: '💂', anim: 'bob' }, labels: [{ text: 'AGLI BAAR CHHEENK...', at: 0.2, until: 's2' }],
       stamp: { text: 'GUARD DUTY PAR! KOHNI READY!', at: 's2+0.3', size: 60 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
