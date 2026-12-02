// ===== R141 · Cheeni bachchon ko hyper banati hai? (Myth or Fact?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "MYTH OR FACT?", col: '#FF4B3E' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🍭', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '🔬', anim: 'bob' }, labels: [{ text: '1995 · KAI STUDIES MILAAYI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'CHEENI YA NAKLI? PATA NAHI!', at: 's2+0.3', y: 560, size: 60 } },
  3: { bg: 'yellow', hero: { emoji: '📊', anim: 'shake' }, stamp: { text: 'KOI ASAR NAHI!', at: 1.0, y: 560, size: 100 } },
  4: { bg: 'yellow', hero: { emoji: '🥤', anim: 'pulse' }, labels: [{ text: 'MAA KO BATAAYA: "CHEENI"', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DRINK MEIN CHEENI THI HI NAHI!', at: 's2+0.3', y: 560, size: 56 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🦷', anim: 'bob' }, labels: [{ text: 'CHHOTA ASAR? KHAARIJ NAHI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ZYAADA CHEENI = BURI', at: 's2+0.3', y: 560, size: 78 } },
  6: { bg: 'yellow', hero: { emoji: '🎉', anim: 'shake' }, labels: [{ text: 'CHEENI NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'PARTY KA MAZAA!', at: 's2+0.3', size: 90 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
