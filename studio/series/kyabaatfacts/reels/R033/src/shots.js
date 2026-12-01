// ===== R033 · Sirf 23 log, aur 50% chance ki do ka birthday same! (Numbers Ka Jaadu) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "NUMBERS KA JAADU", col: '#37474F' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
// 23 people as dots on a circle; `k` (0..1) draws that share of the 253 pair-lines
function r33Pairs(c, u, t, at, k, y = 970, R = 230) {
  const q = backOut(map(u, at, at + 0.45)); if (q <= 0) return;
  const P = [...Array(23)].map((_, i) => { const a = -Math.PI / 2 + i * Math.PI * 2 / 23; return [540 + Math.cos(a) * R * q, y + Math.sin(a) * R * q]; });
  const pairs = []; for (let i = 0; i < 23; i++) for (let j = i + 1; j < 23; j++) pairs.push([i, j]);
  const n = Math.floor(pairs.length * k);
  c.save(); c.strokeStyle = rgba(KB.RED, 0.35); c.lineWidth = 2.5;
  for (let m = 0; m < n; m++) { const [i, j] = pairs[m]; c.beginPath(); c.moveTo(...P[i]); c.lineTo(...P[j]); c.stroke(); }
  c.restore();
  P.forEach(([x, yy], i) => { c.fillStyle = i === 4 || i === 15 ? KB.RED : KB.W; c.strokeStyle = KB.INK; c.lineWidth = 6; c.beginPath(); c.arc(x, yy + Math.sin(t * 3 + i) * 3, 22, 0, Math.PI * 2); c.fill(); c.stroke(); });
}
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🎂', anim: 'bob' }, card: true },
  2: { bg: 'sky', draw: (c, u, t, sh) => r33Pairs(c, u, t, 0.05, u < kbT('s2', sh) ? 22 / 253 : Math.min(1, 22 / 253 + (u - kbT('s2', sh)) / 3)),
       labels: [{ text: 'SIRF TUMHARA BIRTHDAY? NAHI!', at: 0.2, until: 's2', size: 48 }, { text: 'HAR KOI · HAR KISI SE', at: 's2+0.1', fill: KB.Y }] },
  3: { bg: 'sky', draw: (c, u, t) => r33Pairs(c, u, t, 0.05, 1), labels: [{ text: '23 LOG = KITNI JODIYAN?', at: 0.2, until: 's2' }],
       counter: { to: 253, unit: 'JODIYAN!', at: 's2', dur: 1.2, col: KB.Y, y: 640 } },
  4: { bg: 'night', draw: (c, u, t) => r33Pairs(c, u, t, 0.05, 1), labels: [{ text: 'KAHIN NA KAHIN MATCH...', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '50.7%', at: 's2+0.1', y: 640, size: 130, col: KB.Y }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '👥', anim: 'pulse' }, labels: [{ text: '70 LOG HON TO?', at: 0.2, until: 's2' }],
       big: { text: '99.9%', at: 's2+0.1', y: 700, size: 140, col: KB.RED }, stamp: { text: 'LAGBHAG PAKKA!', at: 's2+1.2', y: 460, size: 70 } },
  6: { bg: 'yellow', hero: { emoji: '🎉', anim: 'shake' }, labels: [{ text: 'AGLI PARTY MEIN 23 GINO...', at: 0.2, until: 's2' }],
       stamp: { text: '"BIRTHDAY MATCH KARO!"', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
