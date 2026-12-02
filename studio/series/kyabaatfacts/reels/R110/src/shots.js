// ===== R110 · Insaan ka khoda sabse gehra gaddha: 12 km (Kola) (Duniya Ke Record) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DUNIYA KE RECORD", col: '#B8860B' };
const PHOTOS = { cap: 'proof_cap.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'space', hero: { emoji: '🕳️', anim: 'shake' }, card: true },
  2: { bg: 'space', hero: { emoji: '🇷🇺', anim: 'bob' }, labels: [{ text: 'KOLA · RUSSIA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DHARTI KI PARAT SAMJHO!', at: 's2+0.3', y: 560, size: 64 } },
  3: { bg: 'space', hero: { emoji: '⛏️', anim: 'shake' }, counter: { from: 0, to: 12262, unit: 'M', at: 0.4, dur: 1.6, until: 's2', y: 560, col: KB.Y, size: 120 },
       stamp: { text: 'SIRF 23 CM CHAUDA', at: 's2+0.3', y: 560, size: 80 } },
  4: { bg: 'space', hero: { emoji: '🦠', anim: 'pulse' }, labels: [{ text: '~6 KM NEECHE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PLANKTON FOSSIL!', at: 's2+0.3', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🌡️', anim: 'shake' }, big: { text: '~180 °C', at: 0.3, until: 's2', y: 560, size: 130, col: KB.RED, stroke: 10 },
       stamp: { text: 'KHUDAI BAND!', at: 's2+0.3', y: 560, size: 90 } },
  6: { bg: 'space', proof: { key: 'cap', at: 0.3, len: 's2+1', label: 'ASLI · KOLA KA DHAKKAN', credit: 'Rakot13 · Wikimedia · CC BY-SA 3.0', focus: [0.49, 0.56], zoom: 1.6, notes: [{ x: 0.49, y: 0.56, r: 0.13, at: 0.4, text: 'YAHI HAI KUAN!', tx: 0.5, ty: 0.15 }] },
       hero: { emoji: '🔩', anim: 'bob' }, stamp: { text: '"WELL TO HELL" = JHOOTH', at: 's2+1', y: 560, size: 62 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
