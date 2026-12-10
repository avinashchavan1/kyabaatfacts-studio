// ===== R070 · Shatranj ke 64 khaane aur chawal ke daane (Numbers Ka Jaadu) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "NUMBERS KA JAADU", col: '#37474F' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '♟️', anim: 'bob' }, hero2: { emoji: '🍚', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: 'PURAANI KAHAANI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'KAHAANI KIMVADANTI · GANIT SACHCHA!', at: 's2+0.3', y: 560, size: 52 } },
  3: { bg: 'yellow', hero: { emoji: '🌾', anim: 'pulse' },
       list: { items: ['1 → 2 → 4 → 8 ...', 'KHAANA 10 = 512', 'KHAANA 20 = 5,24,288'], at: 0.4, gap: 1.6, y: 380 } },
  4: { bg: 'night', hero: { emoji: '🤯', anim: 'shake' }, big: { text: '18,446,744,073,709,551,615', at: 0.4, y: 520, size: 52, col: KB.Y, stroke: 8 },
       stamp: { text: '18 KE BAAD 18 ZERO!', at: 's2+0.3', y: 620, size: 70 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '⚖️', anim: 'bob' }, labels: [{ text: 'AGAR 1 DAANA ≈ 25 MG', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: '~460 ARAB TON', at: 0.6, until: 's2', y: 690, size: 72, col: KB.RED },
       stamp: { text: '800+ SAAL KA CHAWAL!', at: 's2+0.6', y: 560, size: 74 } },
  6: { bg: 'yellow', hero: { emoji: '📈', anim: 'pulse' }, labels: [{ text: 'DOUBLING KI TAAKAT', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'PEHLE CHHOTI, PHIR BEKAABOO!', at: 's2+0.3', size: 60 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
