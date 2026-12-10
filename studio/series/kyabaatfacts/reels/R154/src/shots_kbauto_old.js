// ===== R154 · Rasgulla kiska? Bengal vs Odisha (Khaane Ka Itihaas) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "KHAANE KA ITIHAAS", col: '#E24682' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'kitchen', hero: { emoji: '🥣', anim: 'bob' }, hero2: { emoji: '🏆', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'kitchen', hero: { emoji: '🗺️', anim: 'bob' }, labels: [{ text: 'PURVI BHAARAT · SAB MAANTE', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'PAR THEEK KAHAAN? JHAGDA!', at: 's2+0.3', y: 560, size: 62 } },
  3: { bg: 'kitchen', hero: { emoji: '🥣', anim: 'pulse' }, labels: [{ text: 'BENGAL KEHTA HAI...', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '1868 · KOLKATA · NOBIN CHANDRA DAS', at: 's2+0.3', y: 560, size: 50 } },
  4: { bg: 'sunset', hero: { emoji: '🛕', anim: 'bob' }, labels: [{ text: 'ODISHA KEHTA HAI...', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'PURI MANDIR · SADIYON PURAANI?', at: 's2+0.3', y: 560, size: 56 } },
  5: { bg: 'kitchen', hero: { emoji: '🏷️', anim: 'shake' }, hero2: { emoji: ['🏷️', '🏷️'], at: 's2', anim: 'pulse' },
       stamp: [{ text: '2017 · BENGAL KO GI TAG', at: 0.6, until: 's2', y: 560, size: 66 }, { text: '2019 · ODISHA KO BHI!', at: 's2+0.3', y: 560, size: 76 }], kya: 's3' },
  6: { bg: 'kitchen', hero: { emoji: '⚖️', anim: 'bob' }, stamp: { text: 'GI = STYLE, JANM NAHI', at: 's2+0.6', y: 560, size: 70 } },
  7: { bg: 'kitchen', hero: { emoji: ['🥣', '❤️'], anim: 'bob' }, labels: [{ text: 'RASGULLA KISKA?', at: 0.2, until: 's2' }],
       stamp: { text: 'DONO KA... AUR TUMHAARA!', at: 's2+0.3', size: 70 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
