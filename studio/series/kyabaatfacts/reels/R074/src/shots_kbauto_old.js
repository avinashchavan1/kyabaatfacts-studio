// ===== R074 · Ladakh ki Magnetic Hill: gaadi upar kyun chadhti hai? (Desh Ke Ajoobe) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DESH KE AJOOBE", col: '#F06E28' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '🚗', anim: 'fly' }, hero2: { emoji: '⛰️', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🧲', anim: 'shake' }, labels: [{ text: 'MAGNETIC HILL · LEH', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: "'CHUMBAK KHEENCHTA HAI?'", at: 's2+0.2', y: 560, size: 66 } },
  3: { bg: 'sky', hero: { emoji: '🏔️', anim: 'bob' }, labels: [{ text: 'PAHAAD CHHUPAATE KSHITIJ', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '😵‍💫', at: 's2', anim: 'shake' }, stamp: { text: 'AANKHEIN CONFUSED!', at: 's2+0.3', y: 560, size: 78 } },
  4: { bg: 'sky', hero: { emoji: '📐', anim: 'pulse' }, labels: [{ text: 'DIKHTI CHADHAAI...', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🚗', at: 's2', anim: 'fly' }, stamp: { text: 'ASAL MEIN DHALAAN!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🌍', anim: 'pulse' }, labels: [{ text: "'GRAVITY HILLS' DUNIYA BHAR MEIN", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'AANKHON KA DHOKHA!', at: 's2+0.3', y: 560, size: 80 } },
  6: { bg: 'sky', hero: { emoji: '👀', anim: 'shake' }, labels: [{ text: 'PAHAADI GAADI NAHI KHEENCHTI...', at: 0.2, until: 's2' }],
       stamp: { text: 'AANKHON KO DHOKHA DETI!', at: 's2+0.3', size: 64 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
