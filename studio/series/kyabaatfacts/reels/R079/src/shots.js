// ===== R079 · Mariana Trench mein Everest daal do, phir bhi upar 2 km paani! (Duniya Ke Record) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DUNIYA KE RECORD", col: '#B8860B' };
const PHOTOS = { trieste: 'proof_trieste.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sea', hero: { emoji: '🏔️', anim: 'bob' }, hero2: { emoji: '🌊', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sea', hero: { emoji: '🗺️', anim: 'bob' }, labels: [{ text: 'CHALLENGER DEEP', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'MARIANA TRENCH · PACIFIC', at: 's2+0.2', y: 560, size: 66 } },
  3: { bg: 'sea', hero: { emoji: '📏', anim: 'pulse' },
       compare: { a: ['TRENCH KI GEHRAAI', 10935], b: ['EVEREST KI UNCHAAI', 8849], unit: 'm', at: 0.6, y: 430 } },
  4: { bg: 'sea', hero: { emoji: '🌊', anim: 'bob' }, counter: { to: 2086, unit: 'M PAANI UPAR!', at: 0.4, dur: 1.2, y: 470, until: 's2', col: KB.Y },
       stamp: { text: '1000 GUNA DABAAV!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sea', proof: { key: 'trieste', at: 's2', len: 4.0, label: 'ASLI · TRIESTE PANDUBBI', credit: 'Unknown authorUnknown author · Wikimedia · Public domain', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '⚓', anim: 'bob' }, big: { text: '23 JAN 1960', at: 0.4, until: 's2', y: 520, size: 96, col: KB.Y, stroke: 10 } },
  6: { bg: 'sea', hero: { emoji: '🏔️', anim: 'bob' }, labels: [{ text: 'SAMUNDAR KA SABSE GEHRA KONA...', at: 0.2, until: 's2' }],
       stamp: { text: 'EVEREST SE BHI GEHRA!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
