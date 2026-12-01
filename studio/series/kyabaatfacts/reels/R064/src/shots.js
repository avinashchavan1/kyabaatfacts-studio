// ===== R064 · Space station pe din mein 16 baar suraj ugta hai (Antriksh) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "ANTRIKSH", col: '#6E50F0' };
const PHOTOS = { station: 'proof_station.jpg', sunrise: 'proof_sunrise.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'space', hero: { emoji: '🌅', anim: 'pulse' }, card: true },
  2: { bg: 'space', proof: { key: 'station', at: 0.4, len: 4.2, label: 'ASLI · SPACE STATION', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🛰️', anim: 'fly' }, counter: { to: 28000, unit: 'KM/GHANTA!', at: 's2+0.2', dur: 1.4, y: 470, col: KB.Y } },
  3: { bg: 'space', hero: { emoji: '🌍', anim: 'pulse' }, counter: { to: 90, unit: 'MINUTE = 1 CHAKKAR', at: 0.5, dur: 1.2, y: 470, until: 's2', col: KB.Y },
       stamp: { text: 'DIN MEIN 15-16 CHAKKAR!', at: 's2+0.2', y: 560, size: 66 } },
  4: { bg: 'space', proof: { key: 'sunrise', at: 0.3, len: 's2+1.2', label: 'ASLI · SPACE SE SUNRISE', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🌗', anim: 'pulse' }, stamp: { text: 'HAR ~45 MIN: DIN → RAAT!', at: 's2+1.3', y: 560, size: 64 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '👩‍🚀', anim: 'bob' }, labels: [{ text: 'SUNITA WILLIAMS · 2024-25', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'HAZAARON SUNRISE!', at: 's2+0.2', y: 560, size: 80 } },
  6: { bg: 'space', hero: { emoji: '🌄', anim: 'pulse' }, labels: [{ text: 'TUMHARA 1 SUNRISE...', at: 0.2, until: 's2' }],
       stamp: { text: 'WAHAN KAI BAAR!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
