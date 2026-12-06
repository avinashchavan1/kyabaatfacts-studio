// ===== R161 · Lohe ki cheez lakdi se zyada thandi kyun lagti hai? (Aisa Kyun?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AISA KYUN?", col: '#00897B' };
const PHOTOS = { bench: 'proof_bench.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: ['🔩', '🪵'], card: true },
  2: { bg: 'kitchen', proof: { key: 'bench', at: 0.3, len: 's2', label: 'ASLI · LOHA + LAKDI, EK HI TAAPMAAN', credit: 'Acabashi · Wikimedia · CC BY-SA 4.0', focus: [0.65, 0.55], zoom: 1.3, notes: [{ x: 0.8, y: 0.66, r: 0.1, at: 1.0, text: 'LOHA', tx: 0.8, ty: 0.88 }, { x: 0.55, y: 0.45, r: 0.1, at: 2.0, text: 'LAKDI', tx: 0.35, ty: 0.75 }] },
       hero: { emoji: '✋', anim: 'bob' }, stamp: { text: 'HAATH ZYAADA GARAM!', at: 's2+0.4', y: 560, size: 76 } },
  3: { bg: 'kitchen', hero: { emoji: '🖐️', anim: 'pulse' }, hero2: { emoji: '💨', at: 's2', anim: 'shake' },
       labels: [{ text: 'TWACHA TAAPMAAN NAHI NAAPTI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GARMI KITNI TEZ GAYI?', at: 's2+0.3', y: 560, size: 70 } },
  4: { bg: 'kitchen', hero: { emoji: ['🔩', '🪵'], y: 1010, size: 110 }, list: { items: ['LOHA: GARMI KHEENCHE', 'LAKDI: MUSHKIL SE', 'LAKDI JALDI GARAM'], times: [0.6, 2.4, 3.6], y: 560 },
       stamp: { text: 'ISLIYE THANDA LAGTA HAI!', at: 's2+0.2', y: 450, size: 64 }, kya: 's3' },
  5: { bg: 'kitchen', hero: { emoji: '📏', anim: 'bob' }, labels: [{ text: 'THERMAL EFFUSIVITY', at: 0.2, until: 's2', fill: KB.Y }],
       compare: { a: ['LOHA', 15.9], b: ['PINE LAKDI', 0.5], at: 's2+0.2', y: 500 }, big: { text: '~25-40 GUNA!', at: 's2+1.4', y: 380, size: 76, col: KB.Y, stroke: 14 } },
  6: { bg: 'kitchen', hero: { emoji: '🔥', anim: 'shake' }, labels: [{ text: 'DONO 100°C PAR?', at: 0.2, fill: KB.Y }],
       stamp: { text: 'AB LOHA ZYAADA GARAM!', at: 2.2, y: 660, size: 72 } },
  7: { bg: 'kitchen', hero: { emoji: '🥶', anim: 'shake' }, hero2: { emoji: '😏', at: 's2', anim: 'bob' }, labels: [{ text: 'LOHA THANDA LAGE...', at: 0.2, until: 's2' }],
       stamp: { text: 'TUMHARI GARMI CHURA RAHA!', at: 's2+0.3', size: 66 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
