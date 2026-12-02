// ===== R049 · Har aankh mein ek andha dhabba hai, aur tumhe dikhta nahi! (Dimaag Ka Khel) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DIMAAG KA KHEL", col: '#6A1B9A' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
function r49Test(c, u, t, y = 980) {
  const q = kbPop(u, 0.2); if (q <= 0) return;
  c.save(); c.translate(540, y); c.scale(q, q);
  c.fillStyle = '#fff'; c.strokeStyle = KB.INK; c.lineWidth = 8; c.beginPath(); c.roundRect(-460, -190, 920, 380, 40); c.fill(); c.stroke();
  c.strokeStyle = KB.INK; c.lineWidth = 22; c.lineCap = 'round';
  c.beginPath(); c.moveTo(-290, -50); c.lineTo(-190, 50); c.moveTo(-190, -50); c.lineTo(-290, 50); c.stroke();
  c.fillStyle = KB.RED; c.beginPath(); c.arc(240, 0, 52, 0, Math.PI * 2); c.fill();
  c.restore();
}
const VIS = {
  1: { bg: 'night', hero: { emoji: '👁️', anim: 'pulse' }, card: true },
  2: { bg: 'night', hero: { emoji: '🧠', anim: 'bob' }, labels: [{ text: 'AANKH → NAS → DIMAAG', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'BLIND SPOT!', at: 's2+1.0', y: 560, size: 84 } },
  3: { bg: 'night', hero: { emoji: '👀', anim: 'bob' }, hero2: { emoji: '🧩', at: 's2+1.5', anim: 'pulse' }, labels: [{ text: 'PATA KYUN NAHI CHALTA?', at: 0.2, until: 's2' }],
       list: { items: ['DONO AANKHEIN MADAD KARTI', 'DIMAAG GAP BHAR DETA'], at: 's2+0.3', gap: 1.6, y: 420 } },
  4: { bg: 'yellow', draw: (c, u, t) => r49Test(c, u, t), labels: [{ text: 'BAAYIN AANKH BAND · X KO GHOORO', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PHONE DHEERE-DHEERE PAAS LAAO', at: 's2', y: 480, size: 54 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '😌', anim: 'bob' }, labels: [{ text: 'BILKUL NORMAL', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SABKI AANKHON MEIN!', at: 's2+0.2', y: 560, size: 76 } },
  6: { bg: 'night', hero: { emoji: '🧠', anim: 'pulse' }, labels: [{ text: 'JO DEKHTE HO...', at: 0.2, until: 's2' }],
       stamp: { text: 'THODA DIMAAG BANAATA HAI!', at: 's2+0.3', size: 62 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
