// ===== R081 · Duniya ka pehla paper money: China (Kisne Banaya?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "KISNE BANAYA?", col: '#7B5E3B' };
const PHOTOS = { note: 'proof_note.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '👛', anim: 'bob' }, hero2: { emoji: '🇨🇳', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '🪙', anim: 'shake' }, labels: [{ text: 'LOHE KE BHAARI SIKKE', at: 0.2, until: 's2', fill: KB.W }],
       hero2: { emoji: '😩', at: 's2', anim: 'shake' }, stamp: { text: 'DHONA = SIRDARD!', at: 's2+0.2', y: 560, size: 80 } },
  3: { bg: 'yellow', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: "VYAAPAARIYON KE NOTE: 'JIAOZI'", at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'SIKKON KA VAADA!', at: 's2+0.3', y: 560, size: 80 } },
  4: { bg: 'yellow', proof: { key: 'note', at: 's2', len: 4.0, label: 'BAAD KA MING NOTE · 1300s', credit: 'Gary Lee Todd · Flickr · CC0', focus: [0.5, 0.4], zoom: 1.3 },
       hero: { emoji: '👑', anim: 'pulse' }, big: { text: '1024 · CHENGDU', at: 0.4, until: 's2', y: 520, size: 96, col: KB.RED }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🧭', anim: 'bob' }, labels: [{ text: 'MARCO POLO', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'YUROP HAIRAAN!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'yellow', hero: { emoji: '💴', anim: 'pulse' }, labels: [{ text: 'AGLI BAAR NOTE NIKAALO...', at: 0.2, until: 's2' }],
       stamp: { text: 'IDEA CHINA SE!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
