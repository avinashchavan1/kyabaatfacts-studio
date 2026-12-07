// ===== R185 · Gaajar khaane se andhere mein dikhne lagta hai? (Myth or Fact?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "MYTH OR FACT?", col: '#FF4B3E' };
const PHOTOS = { carrots: 'proof_carrots.jpg', field: 'proof_field.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '🥕', anim: 'shake' }, hero2: { emoji: '✈️', at: 's2', anim: 'fly' }, card: true },
  2: { bg: 'kitchen', proof: { key: 'carrots', at: 0.3, len: 's2', label: 'ASLI · GAAJAR', credit: 'Evan-Amos · Wikimedia · Public domain', focus: [0.3, 0.6], zoom: 1.3, notes: [{ x: 0.22, y: 0.65, r: 0.14, at: 1.2, text: 'ORANGE = BETA-CAROTENE', tx: 0.6, ty: 0.85 }] },
       hero: { emoji: '🥕', anim: 'bob' }, hero2: { emoji: '👁️', at: 's2', anim: 'pulse' }, labels: [{ text: 'BETA-CAROTENE → VITAMIN A', at: 's2', until: 's2+2', fill: KB.Y }],
       stamp: { text: 'KAMI = RATAUNDHI', at: 's2+2', y: 560, size: 84 } },
  3: { bg: 'night', hero: { emoji: '🥕', anim: 'bob' }, hero2: { emoji: '🙅', at: 's2', anim: 'shake' }, labels: [{ text: 'VITAMIN A POORA HAI?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KOI SUPER-POWER NAHI!', at: 's2+0.3', y: 560, size: 74 }, kya: 's3' },
  4: { bg: 'night', hero: { emoji: '✈️', anim: 'fly' }, hero2: { emoji: '📡', at: 's2', anim: 'pulse' }, labels: [{ text: 'WWII · RAAT KI LADAAI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: [{ text: 'ASLI RAAZ: RADAR!', at: 's2+0.3', until: 'end-2.2', y: 560, size: 84 }, { text: '"CAT\'S EYES"', at: 'end-2.2', y: 560, size: 96 }] },
  5: { bg: 'night', hero: { emoji: '📜', anim: 'bob' }, hero2: { emoji: '🤔', at: 's2', anim: 'pulse' }, labels: [{ text: 'POSTER: GAAJAR = BLACKOUT MEIN NAZAR', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PAKKA SABOOT? NAHI', at: 's2+0.3', y: 560, size: 80 } },
  6: { bg: 'kitchen', proof: { key: 'field', at: 0.2, len: 3.8, label: 'ASLI · TAAZA GAAJAR', credit: 'domdomegg · Wikimedia · CC BY 4.0', focus: [0.5, 0.5], zoom: 1.3, notes: [] },
       hero: { emoji: '💪', anim: 'pulse' }, stamp: { text: 'SEHAT KE LIYE BADHIYA!', at: 'end-0.8', y: 560, size: 70 } },
  7: { bg: 'night', hero: { emoji: '🥕', anim: 'bob' }, hero2: { emoji: '🔦', at: 's2', anim: 'shake' }, labels: [{ text: 'GAAJAR KHAAO...', at: 0.2, until: 's2' }],
       stamp: { text: 'ANDHERE MEIN? TORCH!', at: 's2+0.3', size: 80 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
