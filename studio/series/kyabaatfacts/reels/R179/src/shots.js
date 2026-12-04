// ===== R179 · Chand har saal 3.8 cm door ja raha hai (Antriksh) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ANTRIKSH", col: '#6E50F0' };
const PHOTOS = { lrrr: 'proof_lrrr.jpg', moon: 'proof_moon.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'space', hero: { emoji: '🌕', anim: 'bob' }, hero2: { emoji: '💅', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'space', proof: { key: 'lrrr', at: 's2', len: 4.2, label: 'ASLI · CHAAND PAR REFLECTOR (APOLLO 14)', credit: 'NASA · public domain', focus: [0.52, 0.69], zoom: 1.6, notes: [{ x: 0.52, y: 0.7, r: 0.12, at: 1.2, text: 'YE HAI REFLECTOR!', tx: 0.5, ty: 0.32 }] },
       hero: { emoji: '🚀', anim: 'fly' }, labels: [{ text: '1969 · APOLLO 11', at: 0.2, until: 's2', fill: KB.Y }] },
  3: { bg: 'space', hero: ['🌍', '🔦', '🌕'], labels: [{ text: 'LASER JAATA HAI...', at: 0.2, until: 1.6, fill: KB.Y }],
       big: { text: '~2.5 SEC MEIN WAAPAS!', at: 1.6, until: 's2', y: 560, size: 70, col: KB.W }, stamp: { text: 'MILLIMETRE TAK SAHI!', at: 's2+0.3', y: 560, size: 74 } },
  4: { bg: 'space', hero: { emoji: '🌕', anim: 'bob' }, labels: [{ text: 'SAALON KI NAAP...', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '+3.8 CM / SAAL', at: 's2+0.3', y: 560, size: 96, col: KB.W }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🌊', anim: 'bob' }, hero2: { emoji: '🌍', at: 's2', anim: 'spin' }, labels: [{ text: 'JWAAR CHAAND KO KHEENCHTE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '100 SAAL = ~2 MS LAMBA DIN', at: 's2+0.3', y: 560, size: 60 } },
  6: { bg: 'space', hero: { emoji: '🇮🇳', anim: 'pulse' }, hero2: { emoji: '🛰️', at: 's2', anim: 'fly' }, labels: [{ text: 'CHANDRAYAAN-3 · VIKRAM', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NASA ORBITER NE PING KIYA!', at: 's2+0.3', y: 560, size: 60 } },
  7: { bg: 'space', proof: { key: 'moon', at: 0.3, len: 4.2, label: 'ASLI · HAMAARA CHAAND (NASA)', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.25, notes: [] },
       hero: { emoji: '🌕', anim: 'bob' }, stamp: { text: '3.8 CM AUR DOOR!', at: 'end-1.4', y: 560, size: 88 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
