// ===== R059 · Rongte kyun khade hote hain? (Sharir Ka Sach) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SHARIR KA SACH", col: '#D6336C' };
const PHOTOS = { bumps: 'proof_bumps.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '😨', anim: 'shake' }, hero2: { emoji: '🌱', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🥶', anim: 'shake' }, labels: [{ text: 'HAR BAAL KE PAAS: MAANSPESHI', at: 0.2, until: 's2', fill: KB.Y }],
       proof: { key: 'bumps', at: 's2', len: 4.0, label: 'ASLI · RONGTE KHADE', credit: 'Ildar Sagdejev (Specious) · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.5], zoom: 1.4 } },
  3: { bg: 'sky', hero: { emoji: '🐈', anim: 'bob' }, labels: [{ text: 'FOOLE BAAL = GARMI', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🧍', at: 's2', anim: 'bob' }, stamp: { text: 'HUMEIN KHAAS FAAYDA NAHI', at: 's2+0.3', y: 560, size: 64 } },
  4: { bg: 'sky', hero: { emoji: '🐭', anim: 'bob' }, labels: [{ text: 'HARVARD · 2020 · CHUHON PE STUDY', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🌱', at: 's2', anim: 'pulse' }, stamp: { text: 'NAYE BAAL UGAANE MEIN MADAD!', at: 's2+0.3', y: 560, size: 60 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🔌', anim: 'shake' }, labels: [{ text: 'MAANSPESHI HATAAI...', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'EK TEAM, DO KAAM!', at: 's2+0.3', y: 560, size: 80 } },
  6: { bg: 'sky', hero: { emoji: '💪', anim: 'pulse' }, labels: [{ text: 'AGLI BAAR RONGTE KHADE HON...', at: 0.2, until: 's2' }],
       stamp: { text: 'HELPER TEAM ON DUTY!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
