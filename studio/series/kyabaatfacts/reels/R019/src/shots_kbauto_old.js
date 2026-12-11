// ===== R019 · UPI payment 2 second mein kaise pahunch jaata hai? (Tech Ka Jaadu) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "TECH KA JAADU", col: '#00838F' };
const PHOTOS = { dc: 'proof_dc.jpg', chai: 'proof_chai.jpg' };
const CLIPS = { servers: { dir: 'clip_servers', n: 55, fps: 12 } };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '📱', anim: 'shake' }, hero2: { emoji: '✅', at: 's2-0.4', anim: 'pulse' }, card: true },
  2: { bg: 'night', hero: { emoji: '📲', anim: 'fly' }, labels: [{ text: 'APP → NPCI', at: 0.2, until: 's2', fill: KB.Y }],
       proof: { key: 'dc', at: 's2-0.2', len: 4.2, label: 'ASLI DATA CENTER (AMARAVATI)', credit: 'PiDatacenters · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.55], zoom: 1.5,
                notes: [{ x: 0.5, y: 0.5, r: 0.14, at: 1.0, text: 'AISE SERVERS PE CHALTA HAI', tx: 0.5, ty: 0.12 }] } },
  3: { bg: 'sky', hero: { emoji: ['🏛️', '🔀', '🏛️'], anim: 'bob' }, labels: [{ text: 'KAUN SA BANK?', at: 0.2, until: 's2' }],
       list: { items: ['TUMHARA BANK: PAISE KAATO ➖', 'UNKA BANK: PAISE JODO ➕'], at: 's2+0.3', gap: 1.6, y: 600 },
       proof: { key: 'servers', at: 0.3, len: 's2', label: 'ASLI SERVER ROOM · MISAAL (NASA AMES)', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.2,
                notes: [{ x: 0.5, y: 0.5, r: 0.16, at: 1.1, text: 'SERVER RACKS', tx: 0.5, ty: 0.1, shape: 'box' }] } },
  4: { bg: 'night', hero: { emoji: '⚡', anim: 'pulse' }, labels: [{ text: 'KITNI BAAR?', at: 0.2, until: 's2' }],
       counter: { to: 80, unit: 'CRORE+ / DIN', at: 's2', dur: 1.3, col: KB.Y }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '📈', anim: 'pulse' }, counter: { to: 2451, unit: 'CRORE', at: 0.6, dur: 1.5, until: 's2' },
       labels: [{ text: 'AUGUST 2026 · EK MAHINA', at: 0.2, until: 's2' }], stamp: { text: 'SIRF 10 SAAL PEHLE: 2016', at: 's2+0.2', y: 520, size: 66 } },
  6: { bg: 'yellow', hero: { emoji: '☕', anim: 'bob' }, hero2: { emoji: '🏛️', at: 's2', anim: 'fly' },
       labels: [{ text: '₹10 KI CHAI', at: 0.2, until: 's2', fill: KB.Y }], stamp: { text: '"BANK-BANK GHOOM KE AAYE!"', at: 's2+0.6' },
       proof: { key: 'chai', at: 0.95, len: 's2', label: 'ASLI CUTTING CHAI', credit: 'Dev Jadiya · Wikimedia · CC BY-SA 4.0', focus: [0.53, 0.45], zoom: 1.3,
                notes: [{ x: 0.53, y: 0.45, r: 0.2, at: 0.6, text: 'SIRF ₹10 KI CHAI', tx: 0.5, ty: 0.04 }, { x: 0.53, y: 0.47, r: 0.3, at: 1.85, text: 'UPI SE PAY!', tx: 0.5, ty: 0.95, shape: 'box' }] },
       // on the spoken words: a ₹10 coin pops on "दस रुपये", a phone on "यूपीआई" (both leave with the photo)
       ui: (c, u, t, sh) => { const W0 = 0.15, a1 = W0 + 1.54, a2 = W0 + 2.73, out = 0.95 + 3.6, k = 1 - easeOut(map(u, out - 0.25, out)); if (k <= 0) return;
         const q1 = kbPop(u, a1) * k; if (q1 > 0) { c.save(); c.translate(250, 1150); c.rotate(-0.15 + kbWiggle(t, 0.07, 3)); c.scale(q1, q1);
           c.fillStyle = KB.INK; c.beginPath(); c.arc(10, 12, 92, 0, Math.PI * 2); c.fill(); c.fillStyle = KB.Y; c.strokeStyle = KB.INK; c.lineWidth = 10; c.beginPath(); c.arc(0, 0, 92, 0, Math.PI * 2); c.fill(); c.stroke();
           text(c, '₹10', 0, 22, { size: 64, weight: 900, color: KB.INK, stroke: 0, shadow: 0 }); c.restore(); kbBurst(c, 250, 1150, u, a1, 10, 230, [KB.Y, KB.W, KB.RED], 6); }
         const q2 = kbPop(u, a2) * k; if (q2 > 0) { kbSticker(c, '📱', 830, 960, 88, q2, 0.14 + kbWiggle(t, 0.07, 3.4)); kbBurst(c, 830, 960, u, a2, 10, 230, [KB.Y, KB.W, KB.RED], 7); } } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
// end card: keep it moving (pace check) — a tapping finger on the button, a ripple + star burst on every tap (one lands on "follow")
{ const _end = SHOTS[7], TAPS = [1.3, 2.34, 3.3];
  SHOTS[7] = function (ctx, u, p, sh, t, post) {
    _end(ctx, u, p, sh, t, post); const ui = post.ui;
    post.ui = c => { if (ui) ui(c);
      const q = kbPop(u, 0.95); if (q <= 0) return;
      const last = TAPS.filter(a => u >= a - 0.25).pop(), d = last === undefined ? 1 : u - last, press = Math.max(0, 1 - Math.abs(d) / 0.25);
      for (const a of TAPS) { const k = map(u, a, a + 0.6); if (k > 0 && k < 1) { c.save(); c.globalAlpha = 1 - k; c.strokeStyle = KB.RED; c.lineWidth = 10; const w = 500 + 200 * k, h = 128 + 110 * k; c.beginPath(); c.roundRect(540 - w / 2, 1140 - h / 2, w, h, h / 2); c.stroke(); c.restore(); }
        kbBurst(c, 540, 1140, u, a, 10, 280, [KB.RED, KB.INK, KB.W], a * 10); }
      kbSticker(c, "👆", 820 - 40 * press, 1250 - 50 * press + Math.sin(t * 5) * 6, 95, q * (1 - 0.12 * press), -0.45 + kbWiggle(t, 0.05, 4), false);
    };
  };
}
