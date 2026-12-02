// ===== R063 · Snakes & Ladders aur Ludo: dono India ke khel! (Kisne Banaya?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "KISNE BANAYA?", col: '#7B5E3B' };
const PHOTOS = { board: 'proof_board.jpg', court: 'proof_court.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🐍', anim: 'shake' }, hero2: { emoji: '🎲', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '🪜', anim: 'bob' }, list: { items: ['GYAN CHAUPAR', 'MOKSHA PATAM'], at: 0.6, gap: 1.6, y: 420 } },
  3: { bg: 'yellow', proof: { key: 'board', at: 0.4, len: 's2+0.3', label: 'ASLI · PURAANA GYAN CHAUPAR', credit: 'Unknown authorUnknown author · Wikimedia · Public domain', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '⚖️', anim: 'pulse' }, list: { items: ['SEEDHI = ACHHE KAAM', 'SAANP = BURAIYAN', 'AAKHRI KHAANA = MOKSHA'], at: 's2+0.3', gap: 0.9, y: 380 } },
  4: { bg: 'yellow', hero: { emoji: '🚢', anim: 'fly' }, labels: [{ text: '1800s · INGLAND', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🧒', at: 's2', anim: 'bob' }, stamp: { text: 'SABAK → BACHCHON KA KHEL!', at: 's2+0.3', y: 560, size: 64 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🎲', anim: 'shake' }, labels: [{ text: 'PACHISI → LUDO', at: 0.2, until: 's2', fill: KB.Y }],
       proof: { key: 'court', at: 's2', len: 4.0, label: 'ASLI · PACHISI COURT, FATEHPUR SIKRI', credit: 'Dirklaureyssens · Wikimedia · CC BY 3.0', focus: [0.5, 0.5], zoom: 1.3 } },
  6: { bg: 'yellow', hero: { emoji: '🐍', anim: 'shake' }, labels: [{ text: 'SAANP KAATE YA GOTI KATE...', at: 0.2, until: 's2' }],
       stamp: { text: 'KHEL INDIA KE HAIN!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
