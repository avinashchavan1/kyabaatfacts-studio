// ===== R136 · Takshashila: duniya ki sabse purani universities mein se ek (Itihaas Ke Raaz) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ITIHAAS KE RAAZ", col: '#C47832' };
const PHOTOS = { taxila: 'proof_taxila.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🎓', anim: 'shake' }, card: true },
  2: { bg: 'sunset', proof: { key: 'taxila', at: 0.3, len: 's2+1.5', label: 'ASLI · TAXILA', credit: 'ClicksByMohammadOmer · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🗺️', anim: 'bob' }, stamp: { text: 'GANDHARA', at: 's2+1.5', y: 560, size: 100 } },
  3: { bg: 'sunset', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'JAATAK KATHAAYEIN', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'MASHHOOR GURU!', at: 's2+0.3', y: 560, size: 96 } },
  4: { bg: 'sunset', hero: { emoji: '🧠', anim: 'shake' }, labels: [{ text: 'CHANAKYA (KAHA JAATA HAI)', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'PADHA BHI, PADHAAYA BHI!', at: 's2+0.3', y: 560, size: 68 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🤔', anim: 'bob' }, labels: [{ text: '"UNIVERSITY"? BAHAS HAI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'GURU + SHISHYA', at: 's2+0.3', y: 560, size: 90 } },
  6: { bg: 'sunset', hero: { emoji: '🏅', anim: 'bob' }, labels: [{ text: 'UNESCO · 1980', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'SHIKSHA KI BHOOMI!', at: 's2+0.3', size: 80 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
