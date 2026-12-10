// ===== R172 · Bharat ka pehla Nobel: Rabindranath Tagore (1913) (Bharat Ka Pehla) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "BHARAT KA PEHLA", col: '#C2185B' };
const PHOTOS = { jorasanko: 'proof_jorasanko.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🏅', anim: 'pulse' }, hero2: { emoji: '✍️', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sunset', proof: { key: 'jorasanko', at: 0.3, len: 's2+0.8', label: 'ASLI · JORASANKO, KOLKATA', credit: 'Biswarup Ganguly · Wikimedia · CC BY 3.0', focus: [0.5, 0.5], zoom: 1.35, notes: [{ x: 0.5, y: 0.55, r: 0.16, at: 1.2, text: 'TAGORE KA GHAR', tx: 0.5, ty: 0.9 }] },
       hero: { emoji: '📖', anim: 'bob' }, stamp: { text: 'GITANJALI · SONG OFFERINGS', at: 's2+0.9', y: 560, size: 60 } },
  3: { bg: 'sunset', hero: { emoji: '📜', anim: 'bob' }, hero2: { emoji: '🏅', at: 's2', anim: 'spin' }, labels: [{ text: 'LONDON MEIN TAAREEFEIN', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '1913 · NOBEL (SAHITYA)!', at: 's2+0.3', y: 560, size: 70 } },
  4: { bg: 'night', hero: { emoji: '🌏', anim: 'spin' }, labels: [{ text: 'SIRF BHARAT KA PEHLA NAHI...', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'PEHLE NON-EUROPEAN!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🎶', anim: 'bob' }, hero2: { emoji: '✋', at: 's2', anim: 'shake' }, labels: [{ text: 'JANA GANA MANA + AMAR SHONAR BANGLA', at: 0.2, until: 's2', fill: KB.W, size: 44 }],
       stamp: { text: "1919 · 'SIR' LAUTAAYA", at: 's2+0.3', y: 560, size: 78 } },
  6: { bg: 'sunset', hero: { emoji: '✍️', anim: 'bob' }, labels: [{ text: 'BHARAT KA PEHLA NOBEL...', at: 0.2, until: 's2' }],
       stamp: { text: 'KAVI KI KAVITAAON SE!', at: 's2+0.3', size: 76 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
