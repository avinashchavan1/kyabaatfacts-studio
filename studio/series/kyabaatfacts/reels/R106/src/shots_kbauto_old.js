// ===== R106 · Chamgadad andhe hote hain? (Myth or Fact?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "MYTH OR FACT?", col: '#FF4B3E' };
const PHOTOS = { bat: 'proof_bat.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '🦇', anim: 'shake' }, card: true },
  2: { bg: 'night', hero: { emoji: '👀', anim: 'bob' }, labels: [{ text: 'HAR CHAMGADAD KI AANKHEIN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'RAAT + AAWAAZ = MYTH', at: 's2+0.3', y: 560, size: 70 } },
  3: { bg: 'night', hero: { emoji: '🔊', anim: 'pulse' }, labels: [{ text: 'ECHOLOCATION', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'CLICK... GOONJ!', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'night', proof: { key: 'bat', at: 0.3, len: 's2+1', label: 'ASLI · FRUIT BAT', credit: 'Natasha Haggard · Wikimedia · CC BY 4.0', focus: [0.5, 0.4], zoom: 1.3 },
       hero: { emoji: '🥭', anim: 'bob' }, stamp: { text: 'ULTRAVIOLET BHI DEKHTE!', at: 's2+1', y: 560, size: 64 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🦇', anim: 'bob' }, labels: [{ text: 'AANKH + AAWAAZ', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DONO KA COMBO!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'night', hero: { emoji: '🦇', anim: 'shake' }, labels: [{ text: '"BLIND AS A BAT"?', at: 0.2, until: 's2' }],
       stamp: { text: 'WOH DEKH SAKTE HAIN!', at: 's2+0.3', size: 72 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
