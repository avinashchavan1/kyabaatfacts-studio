// ===== R031 · Samundar ki zameen ka 70% hissa ab tak naapa hi nahi gaya (Samundar Ke Raaz) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SAMUNDAR KE RAAZ", col: '#0277BD' };
const PHOTOS = { seafloor: 'proof_seafloor.jpg', ship: 'proof_ship.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sea', hero: { emoji: ['🌕', '🔴'], anim: 'bob' }, hero2: { emoji: '🌊', at: 's2-0.6', anim: 'shake' }, card: true },
  2: { bg: 'sea', hero: { emoji: '🗺️', anim: 'pulse' }, labels: [{ text: '2025 TAK NAAPA GAYA', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { to: 27, unit: '% SIRF', at: 0.8, dur: 1.2, col: KB.Y, until: 's2' }, stamp: { text: '3/4 ANJAANA!', at: 's2+0.2', y: 560, size: 90 },
       proof: { key: 'seafloor', at: 'end-3.9', len: 3.7, label: 'ASLI · SONAR SE BANA NAQSHA', credit: 'NASA/JPL-Caltech · OMG · public domain', focus: [0.45, 0.5], zoom: 1.3,
                notes: [{ x: 0.12, y: 0.35, r: 0.1, at: 1.0, text: 'BEECH MEIN SAB ANJAANA', tx: 0.5, ty: 0.1 }] } },
  3: { bg: 'space', hero: { emoji: '📡', anim: 'shake' }, labels: [{ text: 'RADAR · LASER', at: 0.2, until: 's2' }],
       hero2: { emoji: '🌊', at: 's2+0.8', anim: 'bob' }, stamp: { text: 'PAANI ROK DETA HAI!', at: 's2+1.0', y: 560, size: 76 } },
  4: { bg: 'sea', hero: { emoji: '🚢', anim: 'bob' }, labels: [{ text: 'SONAR: AAWAAZ NEECHE...', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GOONJ = GEHRAAI!', at: 's2+0.1', y: 520, size: 80 },
       proof: { key: 'ship', at: 0.9, len: 's2-0.2', label: 'ASLI SURVEY JAHAZ', credit: 'Alex O\'Neal · Wikimedia · CC BY-SA 2.0', focus: [0.5, 0.5], zoom: 1.3 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '📈', anim: 'pulse' }, labels: [{ text: '~3% HAR SAAL', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { to: 20, unit: 'SAAL AUR!', at: 's2+0.2', dur: 1.2, col: KB.Y } },
  6: { bg: 'sea', hero: { emoji: '🔍', anim: 'shake' }, labels: [{ text: '"SAB KHOJ LIYA..."', at: 0.2, until: 's2' }],
       stamp: { text: '"SAMUNDAR KA NAQSHA BHI ADHOORA!"', at: 's2+0.3', size: 58 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
