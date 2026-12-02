// ===== R101 · Biryani ki asli kahani: kahan se aayi? (Khaane Ka Itihaas) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "KHAANE KA ITIHAAS", col: '#E24682' };
const PHOTOS = { biryani: 'proof_biryani.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🍛', anim: 'pulse' }, hero2: { emoji: '🤔', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '📖', anim: 'bob' }, list: { items: ["'BIRINJ' = CHAAWAL", "'BIRYAN' = TALA / BHUNA"], at: 0.6, gap: 1.6, y: 420 } },
  3: { bg: 'yellow', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: 'LIZZIE COLLINGHAM', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'MUGHAL RASOI: PULAO + MASALA', at: 's2+0.3', y: 560, size: 58 } },
  4: { bg: 'yellow', hero: { emoji: '🙅', anim: 'shake' }, labels: [{ text: 'PUSHPESH PANT', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'IRAN SE! MUGHAL SABOOT NAHI!', at: 's2+0.3', y: 560, size: 58 }, kya: 's3' },
  5: { bg: 'yellow', proof: { key: 'biryani', at: 's2', len: 4.0, label: 'APNI WALI BIRYANI', credit: 'Dheerajk88 · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🧭', anim: 'bob' }, hero2: { emoji: '🍛', at: 's2', anim: 'pulse' }, list: { items: ['HYDERABADI', 'KOLKATA', 'MALABAR'], at: 's2', gap: 0.6, y: 380 } },
  6: { bg: 'yellow', hero: { emoji: '🍛', anim: 'pulse' }, labels: [{ text: 'KAHIN SE BHI AAYI HO...', at: 0.2, until: 's2' }],
       stamp: { text: 'BIRYANI SABKI HAI!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
