// ===== R189 · Bungalow ka matlab: 'Bengal waala ghar' (Shabdon Ki Kahani) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SHABDON KI KAHANI", col: '#3282DC' };
const PHOTOS = { bangla: 'proof_bangla.jpg', colonial: 'proof_colonial.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🏡', anim: 'bob' }, hero2: { emoji: '🛖', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '📖', anim: 'bob' }, labels: [{ text: 'BANGLA = "OF BENGAL"', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'BENGAL STYLE GHAR!', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'jungle', proof: { key: 'bangla', at: 's3', len: 4.2, label: 'ASLI · BUNGALOW, SYLHET (BANGLADESH)', credit: 'Ejajerasul · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.55], zoom: 1.35, notes: [{ x: 0.5, y: 0.6, r: 0.16, at: 1.2, text: 'CHAUDA BARAAMDA', tx: 0.5, ty: 0.88 }] },
       hero: { emoji: '🛖', anim: 'bob' }, labels: [{ text: 'EK MANZIL · DHALAAN WAALI CHHAT', at: 0.2, until: 's2', fill: KB.Y }, { text: 'GHAAS-PHOOS = THANDA GHAR', at: 's2', until: 's3', fill: KB.W }] },
  4: { bg: 'sunset', proof: { key: 'colonial', at: 0.3, len: 4.4, label: 'ASLI · COLONIAL BUNGALOW, PRAYAGRAJ', credit: 'Adam Jones · Wikimedia · CC BY-SA 2.0', focus: [0.3, 0.55], zoom: 1.35, notes: [{ x: 0.15, y: 0.62, r: 0.13, at: 1.4, text: 'BARAAMDA', tx: 0.42, ty: 0.88 }] },
       hero: { emoji: '🏠', anim: 'bob' }, big: { text: '1600s', at: 's2', y: 560, size: 140, col: KB.W }, stamp: { text: 'ENGLISH MEIN AAYA!', at: 's2+0.8', y: 720, size: 80 } },
  5: { bg: 'sky', hero: { emoji: '🌍', anim: 'spin' }, list: { items: ['ENGLAND · ~1869', 'AMERICA', 'AUSTRALIA'], times: ['s2', 's2+1.2', 's2+2.2'], y: 430 },
       stamp: { text: 'BENGAL SE DUNIYA TAK!', at: 'end-2.3', y: 820, size: 70 }, kya: 's3' },
  6: { bg: 'yellow', hero: { emoji: '🏘️', anim: 'bob' }, stamp: { text: 'ALAG GHAR = BANGLA', at: 0.8, y: 560, size: 86 } },
  7: { bg: 'yellow', hero: { emoji: '🏡', anim: 'bob' }, labels: [{ text: '"MERA BANGLA"...', at: 0.2, until: 's2' }],
       stamp: { text: 'BENGAL WAALA GHAR!', at: 's2+0.3', size: 84 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
