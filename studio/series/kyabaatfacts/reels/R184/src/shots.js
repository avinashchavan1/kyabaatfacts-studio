// ===== R184 · Majuli: duniya ke sabse bade river islands mein se ek (Desh Ke Ajoobe) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DESH KE AJOOBE", col: '#F06E28' };
const PHOTOS = { river: 'proof_river.jpg', wet: 'proof_wet.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sea', hero: { emoji: '🏝️', anim: 'bob' }, hero2: { emoji: '🗺️', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sea', proof: { key: 'river', at: 0.3, len: 's2', label: 'ASLI · MAJULI: KHEKUTIA NADI', credit: 'Udit Kapoor · Wikimedia · CC BY-SA 4.0', focus: [0.35, 0.6], zoom: 1.3, notes: [{ x: 0.35, y: 0.62, r: 0.14, at: 1.3, text: 'MACHHLI KE JAAL', tx: 0.6, ty: 0.75 }] },
       hero: { emoji: '🌊', anim: 'bob' }, stamp: { text: '2016: PEHLA DWEEP ZILA!', at: 's2+0.2', y: 560, size: 72 } },
  3: { bg: 'sea', labels: [{ text: '1500s · SANKARDEV · SATRA', at: 0.2, until: 's2', fill: KB.Y }],
       hero: { emoji: '🛕', anim: 'bob' }, hero2: { emoji: '🥁', at: 's2', anim: 'shake' }, stamp: { text: 'UNESCO TENTATIVE LIST · 2004', at: 's2+1.2', y: 560, size: 56 } },
  4: { bg: 'sea', hero: { emoji: '🏆', anim: 'pulse' }, hero2: { emoji: '🇧🇷', at: 's2', anim: 'bob' }, labels: [{ text: 'GUINNESS: SABSE BADA!', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SABSE BADON MEIN SE EK!', at: 's2+1.2', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'sea', proof: { key: 'wet', at: 0.3, len: 's2', label: 'ASLI · MAJULI KE PAANI WAALE MAIDAAN', credit: 'Dhrubazaan Photography · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.4], zoom: 1.3, notes: [{ x: 0.3, y: 0.3, r: 0.14, at: 1.3, text: 'NADI AUR ZAMEEN', tx: 0.6, ty: 0.8 }] },
       hero: { emoji: '🌧️', anim: 'shake' }, hero2: { emoji: '🏝️', at: 's2', anim: 'pulse' }, labels: [{ text: '1790s: ~1,300 SQ KM', at: 's2', until: 'end-1.8', fill: KB.Y }],
       stamp: { text: 'KATAAV SE SIKUDTA!', at: 'end-1.8', y: 560, size: 80 } },
  6: { bg: 'sea', hero: { emoji: '🏝️', anim: 'bob' }, labels: [{ text: 'DWEEP = SIRF SAMUNDAR? NAHI!', at: 0.2, until: 's2' }],
       stamp: { text: 'NADI KE BEECH MAJULI!', at: 's2+0.3', size: 76 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
