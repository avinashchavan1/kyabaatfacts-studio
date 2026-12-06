// ===== R182 · Radio ki kahani mein J.C. Bose ka hissa (Kisne Banaya?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "KISNE BANAYA?", col: '#7B5E3B' };
const PHOTOS = { apparatus: 'proof_apparatus.jpg', house: 'proof_house.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'tech', hero: { emoji: '📻', anim: 'shake' }, hero2: { emoji: '🇮🇳', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'night', hero: { emoji: '🏛️', anim: 'bob' }, hero2: { emoji: '🔔', at: 's2', anim: 'shake' }, labels: [{ text: '1895 · KOLKATA TOWN HALL', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '2 DEEWAAR PAAR · ~23 M!', at: 's2+0.4', y: 560, size: 66 } },
  3: { bg: 'tech', proof: { key: 'apparatus', at: 0.3, len: 4.4, label: 'ASLI · BOSE KA MICROWAVE APPARATUS', credit: 'Biswarup Ganguly · Wikimedia · CC BY-SA 3.0', focus: [0.4, 0.3], zoom: 1.35, notes: [{ x: 0.33, y: 0.2, r: 0.12, at: 1.3, text: 'BOSE KA ASLI YANTRA', tx: 0.45, ty: 0.85 }] },
       hero: { emoji: '📡', anim: 'pulse' }, big: { text: '~5 MM TARANGEIN', at: 4.8, y: 560, size: 90, col: KB.W } },
  4: { bg: 'tech', hero: { emoji: '🏅', anim: 'pulse' }, labels: [{ text: '2012 · IEEE MILESTONE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PEHLA MILLIMETRE-WAVE PRAYOG!', at: 's2+0.3', y: 560, size: 56 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🌊', anim: 'bob' }, hero2: { emoji: '⚖️', at: 's2', anim: 'pulse' }, labels: [{ text: '1901 · MARCONI · ATLANTIC PAAR', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'CREDIT PAR BAHAS!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'tech', proof: { key: 'house', at: 's2', len: 4.2, label: 'ASLI · ACHARYA BHAVAN, KOLKATA', credit: 'Biswarup Ganguly · Wikimedia · CC BY 3.0', focus: [0.5, 0.45], zoom: 1.25, notes: [{ x: 0.5, y: 0.4, r: 0.3, at: 1.3, text: 'BOSE KA GHAR, AB MUSEUM', tx: 0.5, ty: 0.85 }] },
       hero: { emoji: '🤝', anim: 'bob' }, labels: [{ text: 'PATENT? ZYAADA DILCHASPI NAHI', at: 0.2, until: 's2', fill: KB.Y }] },
  7: { bg: 'tech', hero: { emoji: '📻', anim: 'bob' }, labels: [{ text: 'MARCONI KE SAATH...', at: 0.2, until: 's2' }],
       stamp: { text: 'J.C. BOSE BHI!', at: 's2+0.3', size: 96 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
