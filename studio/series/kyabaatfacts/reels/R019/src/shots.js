// ===== R019 · UPI payment 2 second mein kaise pahunch jaata hai? (Tech Ka Jaadu) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "TECH KA JAADU", col: '#00838F' };
const PHOTOS = { dc: 'proof_dc.jpg' };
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
       proof: { key: 'chai', at: 0.95, len: 's2', label: 'ASLI CUTTING CHAI', credit: '', focus: [0.5, 0.45], zoom: 1.3,
                notes: [{ x: 0.5, y: 0.5, r: 0.2, at: 0.6, text: 'SIRF ₹10 KI CHAI', tx: 0.5, ty: 0.06 }, { x: 0.5, y: 0.5, r: 0.3, at: 1.85, text: 'UPI SE PAY!', tx: 0.5, ty: 0.95, shape: 'box' }] } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
