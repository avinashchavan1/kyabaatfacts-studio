// ===== R077 · Paani mein ungliyan sikud kyun jaati hain? (Sharir Ka Sach) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SHARIR KA SACH", col: '#D6336C' };
const PHOTOS = { fingers: 'proof_fingers.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sea', hero: { emoji: '🖐️', anim: 'bob' }, hero2: { emoji: '🧠', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sea', hero: { emoji: '🩸', anim: 'pulse' }, labels: [{ text: 'NERVOUS SYSTEM KA KAAM', at: 0.2, until: 's2', fill: KB.Y }],
       proof: { key: 'fingers', at: 's2', len: 4.0, label: 'ASLI · SIKUDI UNGLIYAAN', credit: 'Sebastian Wallroth · Wikimedia · CC BY 3.0', focus: [0.5, 0.5], zoom: 1.4 } },
  3: { bg: 'sea', hero: { emoji: '✂️', anim: 'shake' }, labels: [{ text: 'NAS KATI = NO JHURRIYAAN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1930s SE PATA HAI!', at: 's2+0.3', y: 560, size: 78 } },
  4: { bg: 'sea', hero: { emoji: '🛞', anim: 'pulse' }, labels: [{ text: 'TYRE KI DHAARIYON JAISI?', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🔵', at: 's2', anim: 'bob' }, stamp: { text: 'GEELE KANCHE TEZ!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🤔', anim: 'shake' }, labels: [{ text: '2014: KOI FAAYDA NAHI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ABHI BAS ANDAAZA!', at: 's2+0.3', y: 560, size: 80 } },
  6: { bg: 'sea', hero: { emoji: '🛁', anim: 'bob' }, labels: [{ text: 'NAHAATE WAQT SIKUDI UNGLIYAAN...', at: 0.2, until: 's2' }],
       stamp: { text: 'DIMAAG KA KAAM!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
