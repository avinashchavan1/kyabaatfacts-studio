// ===== R099 · Chand pe footprints hazaaron saal tak rahenge - kyun? (Antriksh) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ANTRIKSH", col: '#6E50F0' };
const PHOTOS = { boot: 'proof_boot.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'space', hero: { emoji: '👣', anim: 'pulse' }, hero2: { emoji: '🌕', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'space', proof: { key: 'boot', at: 0.3, len: 's2+1.2', label: 'ASLI · APOLLO 11 KA NISHAAN, 1969', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🌬️', anim: 'shake' }, stamp: { text: 'NA AANDHI, NA BAARISH!', at: 's2+1.3', y: 560, size: 70 } },
  3: { bg: 'space', hero: { emoji: '☄️', anim: 'fly' }, labels: [{ text: 'PEHLE SOCHA: LAAKHON SAAL', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NASA 2016: ZYAADA ULKAAPIND!', at: 's2+0.3', y: 560, size: 60 } },
  4: { bg: 'space', hero: { emoji: '⏳', anim: 'pulse' }, labels: [{ text: 'DHOOL ULAT-PALAT', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: 'DASIYON HAZAAR SAAL', at: 's2', y: 540, size: 76, col: KB.Y, stroke: 10 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'LIKHE ITIHAAS SE BHI LAMBA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'BAHUT LAMBE WAQT TAK!', at: 's2+0.3', y: 560, size: 74 } },
  6: { bg: 'space', hero: { emoji: '👣', anim: 'pulse' }, labels: [{ text: 'INSAAN KE PEHLE KADAM...', at: 0.2, until: 's2' }],
       stamp: { text: 'AAJ BHI WAHIN!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
