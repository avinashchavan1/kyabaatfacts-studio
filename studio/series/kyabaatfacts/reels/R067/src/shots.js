// ===== R067 · Jalebi ka safar: Persia se Bharat (Khaane Ka Itihaas) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "KHAANE KA ITIHAAS", col: '#E24682' };
const PHOTOS = { jalebi: 'proof_jalebi.jpg' };
function buildScenes() { return kbAutoScenes(); }
function r67Jalebi(c, u, t, at = 0.1, y = 980) {
  const q = kbPop(u, at); if (q <= 0) return;
  c.save(); c.translate(540, y + Math.sin(t * 2) * 10); c.rotate(t * 0.3); c.scale(q * 0.85, q * 0.85);
  c.lineCap = 'round'; c.lineJoin = 'round';
  const spiral = () => { c.beginPath(); for (let a = 0; a < Math.PI * 6.2; a += 0.08) { const r = 18 + a * 11; const x = Math.cos(a) * r, yy = Math.sin(a) * r; a ? c.lineTo(x, yy) : c.moveTo(x, yy); } };
  c.strokeStyle = KB.INK; c.lineWidth = 46; spiral(); c.stroke();
  c.strokeStyle = '#F28C18'; c.lineWidth = 34; spiral(); c.stroke();
  c.strokeStyle = 'rgba(255,230,150,0.75)'; c.lineWidth = 10; spiral(); c.stroke();
  c.restore();
}
const VIS = {
  1: { bg: 'yellow', draw: (c, u, t, sh) => { if (u < kbT('s2', sh)) r67Jalebi(c, u, t); }, hero2: { emoji: '🗺️', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '📖', anim: 'bob' }, list: { items: ["ARABI: 'ZULABIYA'", "FAARSI: 'ZOLBIYA'"], at: 0.6, gap: 1.6, y: 420 } },
  3: { bg: 'yellow', hero: { emoji: '📜', anim: 'bob' }, big: { text: '10VIN SADI', at: 0.4, until: 's2', y: 520, size: 104, col: KB.RED },
       stamp: { text: "'KITAB AL-TABIKH'", at: 's2+0.1', y: 560, size: 78 } },
  4: { bg: 'yellow', hero: { emoji: '🪔', anim: 'pulse' }, big: { text: '~1450 · BHARAT', at: 0.4, until: 's2', y: 520, size: 96, col: KB.RED },
       stamp: { text: 'DAAWAT MEIN JALEBI!', at: 's2+0.3', y: 560, size: 78 }, kya: 's3' },
  5: { bg: 'yellow', proof: { key: 'jalebi', at: 0.4, len: 's2+1', label: 'ASLI · GARMA-GARAM JALEBI', credit: 'Haroldandkumar at English Wikipedia · Wikimedia · Public domain', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🎉', anim: 'pulse' }, stamp: { text: 'POORI DESI!', at: 's2+1', y: 560, size: 90 } },
  6: { bg: 'yellow', draw: (c, u, t) => r67Jalebi(c, u, t), labels: [{ text: 'AGLI BAAR JALEBI KHAAO...', at: 0.2, until: 's2' }],
       stamp: { text: '1000 SAAL KA SAFAR!', at: 's2+0.3' } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
