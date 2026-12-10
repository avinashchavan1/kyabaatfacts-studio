// ===== R061 · Statue of Unity: 182 meter, duniya ki sabse oonchi murti (Duniya Ke Record) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DUNIYA KE RECORD", col: '#B8860B' };
const PHOTOS = { statue: 'proof_statue.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'sky', hero: { emoji: '🇮🇳', anim: 'pulse' }, hero2: { emoji: '🗽', at: 's2+1.2', anim: 'bob' }, card: true },
  2: { bg: 'sky', proof: { key: 'statue', at: 0.4, len: 's2+1', label: 'ASLI · STATUE OF UNITY, GUJARAT', credit: 'Veera.sj · Wikimedia · CC0', focus: [0.5, 0.35], zoom: 1.3 },
       hero: { emoji: '🇮🇳', anim: 'bob' }, big: { text: '31 OCT 2018', at: 's2+1', y: 520, size: 96, col: KB.Y, stroke: 10 } },
  3: { bg: 'sky', hero: { emoji: '📏', anim: 'pulse' },
       compare: { a: ['STATUE OF UNITY', 182], b: ['STATUE OF LIBERTY', 93], unit: 'm', at: 0.6, y: 430 } },
  4: { bg: 'sky', hero: { emoji: '🔭', anim: 'bob' }, counter: { to: 153, unit: 'M UPAR GALLERY', at: 0.4, dur: 1.2, y: 470, until: 's2', col: KB.Y },
       stamp: { text: 'MURTI KE SEENE SE NAZAARA!', at: 's2+0.3', y: 560, size: 62 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🏆', anim: 'pulse' }, labels: [{ text: 'PEHLE: SPRING TEMPLE BUDDHA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '~54 M SE AAGE!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'sky', hero: { emoji: '🇮🇳', anim: 'pulse' }, labels: [{ text: 'DUNIYA KI SABSE UNCHI MURTI...', at: 0.2, until: 's2' }],
       stamp: { text: 'HAMARE BHARAT MEIN!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
