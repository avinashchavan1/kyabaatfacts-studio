// ===== R053 · Bharat ki pehli film: Raja Harishchandra (1913) (Bharat Ka Pehla) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "BHARAT KA PEHLA", col: '#C2185B' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
function r53Reel(c, u, t, y = 1030) {
  const q = kbPop(u, 0.1); if (q <= 0) return;
  c.save(); c.translate(540, y); c.scale(q * 0.86, q * 0.86); c.rotate(Math.sin(t * 1.3) * 0.04);
  c.fillStyle = KB.INK; c.beginPath(); c.roundRect(-430, -130, 860, 260, 20); c.fill();
  const off = (t * 120) % 90;
  c.fillStyle = '#fff'; for (let x = -460 + off; x < 440; x += 90) { c.fillRect(x, -115, 40, 26); c.fillRect(x, 89, 40, 26); }
  c.fillStyle = '#E9E3D3'; for (let i = -1; i <= 1; i++) { c.beginPath(); c.roundRect(i * 280 - 120, -78, 240, 156, 10); c.fill(); }
  text(c, 'RAJA', -280, 18, { size: 54, weight: 900, color: KB.INK, shadow: 0 });
  text(c, 'HARISH', 0, 18, { size: 54, weight: 900, color: KB.INK, shadow: 0 });
  text(c, 'CHANDRA', 280, 18, { size: 40, weight: 900, color: KB.INK, shadow: 0 });
  c.restore();
}
const VIS = {
  1: { bg: 'night', hero: { emoji: '🎬', anim: 'pulse' }, hero2: { emoji: '🎭', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'night', draw: (c, u, t) => r53Reel(c, u, t), labels: [{ text: '1913 · DADASAHEB PHALKE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SILENT FILM!', at: 's2+0.2', y: 600, size: 84 } },
  3: { bg: 'night', hero: { emoji: '🎞️', anim: 'bob' }, labels: [{ text: "'THE LIFE OF CHRIST' DEKHI", at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🏹', at: 's2', anim: 'pulse' }, stamp: { text: 'RAM AUR KRISHNA PARDE PE!', at: 's2+0.6', y: 560, size: 64 } },
  4: { bg: 'night', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: 'HEROINE KAHAN SE?', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🧔', at: 's2', anim: 'shake' }, stamp: { text: 'RANI TARAMATI = EK AADMI!', at: 's2+0.3', y: 560, size: 62 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🎟️', anim: 'pulse' }, big: { text: '3 MAY 1913', at: 0.4, until: 's2', y: 520, size: 100, col: KB.Y },
       hero2: { emoji: '🏆', at: 's2', anim: 'pulse' }, stamp: { text: 'PHALKE AWARD · 1969 SE', at: 's2+0.3', y: 560, size: 66 } },
  6: { bg: 'night', draw: (c, u, t) => r53Reel(c, u, t), labels: [{ text: 'AGLI BAAR FILM DEKHO...', at: 0.2, until: 's2' }],
       stamp: { text: 'HEROINE BHI AADMI THA!', at: 's2+0.3', y: 600, size: 68 } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
