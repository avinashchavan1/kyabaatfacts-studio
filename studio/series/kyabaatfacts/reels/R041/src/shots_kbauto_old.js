// ===== R041 · Lothal: duniya ka sabse purana dockyard Gujarat mein (Itihaas Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ITIHAAS KE RAAZ", col: '#C47832' };
const PHOTOS = { dock: 'proof_dock.jpg', lothal: 'proof_lothal.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sea', hero: { emoji: '🛶', anim: 'fly' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '⛏️', anim: 'shake' }, labels: [{ text: 'HARAPPA SABHYATA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SABSE PURAANE GYAAT DOCK MEIN SE EK', at: 's2+0.6', y: 560, size: 52 } },
  3: { bg: 'sea', hero: { emoji: '🧱', anim: 'pulse' }, counter: { to: 200, unit: 'METER LAMBA', at: 0.6, dur: 1.2, until: 's2', col: KB.Y },
       proof: { key: 'dock', at: 's2-0.3', len: 4.0, label: 'ASLI LOTHAL DOCKYARD', credit: 'Sanjunath S · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.5], zoom: 1.3 } },
  4: { bg: 'night', hero: { emoji: '🔬', anim: 'pulse' }, labels: [{ text: 'SIRF TANK THA?', at: 0.2, until: 's2' }],
       hero2: { emoji: ['🦠', '🧂'], at: 's2', anim: 'bob' }, stamp: { text: 'SAMUNDAR KA PAANI THA!', at: 's2+0.6', y: 520, size: 70 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🌊', anim: 'shake' }, labels: [{ text: '~1900 BCE · BHAYANAK BAADH', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KABHI DOBARA NAHI BANA', at: 's2+0.2', y: 560, size: 66 },
       proof: { key: 'lothal', at: 'end-3.8', len: 3.6, label: 'ASLI LOTHAL', credit: 'Jashjashjash · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.5], zoom: 1.3 } },
  6: { bg: 'sea', hero: { emoji: '🚢', anim: 'bob' }, labels: [{ text: 'AGLI BAAR BANDARGAAH DEKHO...', at: 0.2, until: 's2' }],
       stamp: { text: '"4,000 SAAL PEHLE BHI DOCKYARD!"', at: 's2+0.3', size: 56 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
