// ===== R096 · Duniya ki sabse thandi jagah: −89.2°C (Duniya Ke Record) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DUNIYA KE RECORD", col: '#B8860B' };
const PHOTOS = { vostok: 'proof_vostok.jpg' };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'night', hero: { emoji: '🥶', anim: 'shake' }, hero2: { emoji: '🌡️', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'night', proof: { key: 'vostok', at: 's2', len: 4.0, label: 'ASLI · ANTARKTIKA KI BARF', credit: 'NSF/Josh Landis, employee 1999-2001 · Wikimedia · Public domain', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🧊', anim: 'bob' }, big: { text: '21 JULY 1983', at: 0.4, until: 's2', y: 520, size: 96, col: KB.Y, stroke: 10 } },
  3: { bg: 'night', hero: { emoji: '🧊', anim: 'pulse' }, compare: { a: ['GHAR KA FREEZER', 18], b: ['VOSTOK', 89.2], unit: '° MINUS', at: 0.6, y: 430, until: 's2' },
       stamp: { text: '70° SE ZYAADA THANDA!', at: 's2+0.3', y: 560, size: 72 } },
  4: { bg: 'space', hero: { emoji: '🛰️', anim: 'fly' }, labels: [{ text: 'SATELLITE SE NAAPA', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '~ −93°C', at: 's2', y: 540, size: 120, col: KB.Y, stroke: 10 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '📋', anim: 'bob' }, labels: [{ text: 'SATAH vs HAWA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SARKAARI RECORD: −89.2°C', at: 's2+0.3', y: 560, size: 66 } },
  6: { bg: 'night', hero: { emoji: '🧣', anim: 'bob' }, labels: [{ text: 'BHARAT MEIN SARDI?', at: 0.2, until: 's2' }],
       stamp: { text: 'VOSTOK: −89°C!', at: 's2+0.3', size: 80 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
