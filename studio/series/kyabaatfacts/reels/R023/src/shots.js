// ===== R023 · Pyaaz kaatne pe aansu kyun aate hain? (Aisa Kyun?) — VOX CUT on the shared VOX kit (engine/art/vox.js) =====
// One continuous paper world: the camera glides down the desk station to station and never cuts. Every beat lands on the spoken word
// (timeline words from build_voice.py). The chain reaction is one cut-paper device that runs through the reel:
// KNIFE → CELLS burst → ENZYME → GAS floats up → EYES sting → TEARS (a ribbon at the top of each station tracks it).
// Facts exactly as script.json says them. The old kbAuto version is kept as shots_kbauto_old.js.
const KB_SAFE = true;
const KB_MOTION = false;                                  // the kit has its own camera: no series camera / wipes / progress bar
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: 'AISA KYUN?', col: '#00897B' };
const { C: VC, SY, stp, pop, inn, smo, paper, strip, head, marker, doodle, ring, tape, credit, glyph, print, shadow, noShadow } = VOX;
const vxArrow = VOX.arrowTo;
const ONI = '#9C4F86', ONI2 = '#C98BB4', GAS = '#9CCB6A', GAS2 = '#6FA84A', TEARC = '#8EC3E6';

// ---------- small cut-paper pieces for this reel ----------
function cutP(c, P, col, lift = 1) {   // fill a Path2D with the paper look (shadow + grain + light cut edge)
  c.save(); shadow(c, lift); c.fillStyle = col; c.fill(P); noShadow(c);
  c.save(); c.clip(P); c.globalAlpha = 0.45; c.globalCompositeOperation = 'multiply'; c.drawImage(VOX.texture(), -600, -600, 1200, 1200); c.restore();
  c.strokeStyle = 'rgba(255,255,255,0.35)'; c.lineWidth = 3; c.stroke(P); c.restore();
}
function poly(pts) { const P = new Path2D(); pts.forEach(([x, y], i) => (i ? P.lineTo(x, y) : P.moveTo(x, y))); P.closePath(); return P; }
// the onion: a red-onion bulb with skin lines, a sprout and roots; split > 0 cuts it into two halves that fall apart
function onionPath(r) { const P = new Path2D(); P.moveTo(0, -r * 1.25); P.bezierCurveTo(r * 0.25, -r * 0.9, r * 1.05, -r * 0.55, r, r * 0.15); P.bezierCurveTo(r * 0.95, r * 0.85, r * 0.4, r, 0, r);
  P.bezierCurveTo(-r * 0.4, r, -r * 0.95, r * 0.85, -r, r * 0.15); P.bezierCurveTo(-r * 1.05, -r * 0.55, -r * 0.25, -r * 0.9, 0, -r * 1.25); P.closePath(); return P; }
function onion(c, x, y, r, T, { s = 1, split = 0, rot = 0 } = {}) {
  if (s <= 0) return; const a = VOX.air(s), P = onionPath(r);
  c.save(); c.translate(x, y - a * 46); c.rotate(rot + a * 0.06 + Math.sin(stp(T) * 1.5) * 0.02); c.scale(s, s);
  c.save(); c.strokeStyle = '#E9DFC8'; c.lineWidth = Math.max(3, r / 30); c.lineCap = 'round';   // roots
  for (let i = -2; i <= 2; i++) { c.beginPath(); c.moveTo(i * r * 0.08, r * 0.96); c.lineTo(i * r * 0.14, r * 1.18 + (i % 2) * r * 0.05); c.stroke(); } c.restore();
  const half = d => { c.save(); c.translate(d * split * r * 0.5, split * r * 0.06); c.rotate(d * split * 0.2);
    const H = new Path2D(); H.rect(d < 0 ? -r * 1.3 : 0, -r * 1.5, r * 1.3, r * 2.8); c.clip(H);
    cutP(c, P, ONI, 1.3 + a);
    c.save(); c.clip(P); c.strokeStyle = 'rgba(255,240,250,0.32)'; c.lineWidth = Math.max(2, r / 45);
    for (const k of [-0.62, -0.3, 0, 0.3, 0.62]) { c.beginPath(); c.moveTo(0, -r * 1.2); c.quadraticCurveTo(k * r * 1.9, -r * 0.1, k * r * 0.5, r); c.stroke(); } c.restore();
    if (split > 0.04) {   // the cut face: pale rings
      c.save(); c.clip(P); c.fillStyle = '#F3E4EE'; c.beginPath(); c.ellipse(0, r * 0.05, r * 0.16 * Math.min(1, split * 2), r * 0.95, 0, 0, 6.283); c.fill();
      c.strokeStyle = ONI2; c.lineWidth = 3; for (const k of [0.75, 0.5, 0.25]) { c.beginPath(); c.ellipse(0, r * 0.05, r * 0.13 * k * Math.min(1, split * 2), r * 0.92 * k, 0, 0, 6.283); c.stroke(); } c.restore(); }
    c.restore(); };
  half(-1); half(1);
  c.save(); c.translate(0, -r * 1.2); c.rotate(Math.sin(stp(T) * 2) * 0.08); cutP(c, poly([[-r * 0.07, 0], [r * 0.02, -r * 0.42], [r * 0.09, 0]]), '#5E9C4A', 0.6); c.restore();   // sprout
  c.restore();
}
// a cut-paper kitchen knife (blade to the right)
function knife(c, x, y, L, rot, s = 1, glint = 0) {
  if (s <= 0) return; const h = L * 0.13; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s);
  cutP(c, poly([[0, -h / 2], [L * 0.62, -h * 0.42], [L * 0.72, h / 2], [0, h / 2]]), '#C9CDD3', 1.2);
  c.strokeStyle = 'rgba(255,255,255,0.8)'; c.lineWidth = 4; c.beginPath(); c.moveTo(4, h / 2 - 5); c.lineTo(L * 0.7, h / 2 - 5); c.stroke();
  cutP(c, poly([[-L * 0.32, -h * 0.42], [0, -h * 0.4], [0, h * 0.4], [-L * 0.32, h * 0.45]]), '#5A3A2A', 1.2);
  c.fillStyle = '#E3B04B'; [-L * 0.22, -L * 0.09].forEach(px => { c.beginPath(); c.arc(px, 0, h * 0.12, 0, 6.283); c.fill(); });
  if (glint > 0) { const gx = L * (0.1 + 0.55 * glint), gs = h * 0.5; c.fillStyle = '#FFFFFF'; c.beginPath(); c.moveTo(gx, -gs); c.lineTo(gx + gs * 0.2, 0); c.lineTo(gx, gs); c.lineTo(gx - gs * 0.2, 0); c.closePath(); c.fill();
    c.beginPath(); c.moveTo(gx - gs, 0); c.lineTo(gx, gs * 0.2); c.lineTo(gx + gs, 0); c.lineTo(gx, -gs * 0.2); c.closePath(); c.fill(); }
  c.restore();
}
// a green paper gas puff
function puff(c, x, y, r, alpha, seed = 1) {
  if (alpha <= 0 || r <= 0) return; const P = new Path2D();
  [[0, 0, 1], [-0.62, 0.18, 0.72], [0.62, 0.22, 0.78], [0.18, -0.48, 0.7], [-0.3, -0.36, 0.55]].forEach(([dx, dy, k]) => { P.moveTo(x + dx * r + k * r, y + dy * r); P.arc(x + dx * r, y + dy * r, k * r, 0, 6.283); });
  c.save(); c.globalAlpha *= alpha; cutP(c, P, seed % 2 ? GAS : GAS2, 0.7); c.restore();
}
// a stream of puffs rising from (x0, y0) toward (x1, y1), starting at t0 (each puff lives `life` s; 12 fps steps)
function gasStream(c, x0, y0, x1, y1, T, t0, { n = 7, life = 2.4, r0 = 26, r1 = 70, alpha = 0.9, until = 1e9, seed = 3, wob = 50 } = {}) {
  if (T < t0) return; const t = stp(T);
  for (let i = 0; i < n; i++) { const born = t0 + i * life / n; if (t < born) continue;
    const ph = ((t - born) % life) / life, cyc = Math.floor((t - born) / life), bornAt = born + cyc * life; if (bornAt > until) continue;
    const e = 1 - (1 - ph) * (1 - ph), px = lerp(x0, x1, e) + Math.sin(ph * 6 + i * 1.7 + seed) * wob, py = lerp(y0, y1, e);
    puff(c, px, py, lerp(r0, r1, ph), alpha * Math.sin(Math.PI * Math.min(1, ph * 1.25)), i + seed); }
}
// an onion cell (paper tile) holding sulfur chips; burst > 0 tears it open and the chips spill
function cellTile(c, x, y, w, h, T, { burst = 0, chips = 3, broken = 0, seed = 1, s = 1 } = {}) {
  if (s <= 0) return; c.save(); c.translate(x, y); c.scale(s, s);
  const gap = burst * 16, r = rng(seed);
  [-1, 1].forEach(d => { if (!burst && d > 0) return; c.save(); if (burst) { const H = new Path2D(); H.rect(d < 0 ? -w : 0, -h, w, h * 2); c.clip(H); c.translate(d * gap, d * burst * 4); c.rotate(d * burst * 0.05); }
    paper(c, 0, 0, w, h, '#EBDCEA', { seed: 500 + seed, lift: 0.6 }); c.strokeStyle = ONI2; c.lineWidth = 5; c.strokeRect(-w / 2 + 6, -h / 2 + 6, w - 12, h - 12); c.restore(); });
  if (burst) { c.strokeStyle = VC.TERRA2; c.lineWidth = 4; c.beginPath(); for (let i = 0; i <= 6; i++) c.lineTo((i % 2 ? 1 : -1) * 6 * burst, -h / 2 + i * h / 6); c.stroke(); }
  for (let i = 0; i < chips; i++) { let px = (i - (chips - 1) / 2) * w * 0.28, py = (r() - 0.5) * h * 0.3;
    if (burst) { const sp = (i - 1) || (r() > 0.5 ? 1 : -1); px += sp * burst * w * 0.35; py += (r() - 0.6) * burst * h * 0.9 - burst * 10; }
    if (broken > 0) { [-1, 1].forEach(d => { c.save(); c.translate(px + d * broken * 12, py + d * broken * 6); c.rotate(d * broken * 0.6); c.fillStyle = VC.TERRA; shadow(c, 0.5); c.beginPath(); c.arc(0, 0, 11, d < 0 ? Math.PI / 2 : -Math.PI / 2, d < 0 ? Math.PI * 1.5 : Math.PI / 2); c.closePath(); c.fill(); noShadow(c); c.restore(); }); continue; }
    c.save(); c.translate(px, py); c.fillStyle = VC.MUSTARD; shadow(c, 0.5); c.beginPath(); c.arc(0, 0, 15, 0, 6.283); c.fill(); noShadow(c);
    c.font = '900 18px Montserrat'; c.fillStyle = VC.INK; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('S', 0, 1); c.restore(); }
  c.restore();
}
// an enzyme: a cut-paper chomper (mouth opens and shuts in 12 fps steps)
function enzyme(c, x, y, r, T, col, { s = 1, chomp = true, flip = false } = {}) {
  if (s <= 0) return; const a = VOX.air(s), m = chomp ? 0.12 + 0.42 * Math.abs(Math.sin(stp(T) * 7)) : 0.3;
  c.save(); c.translate(x, y - a * 46); c.scale(s * (flip ? -1 : 1), s); c.rotate(Math.sin(stp(T) * 3) * 0.05);
  const P = new Path2D(); P.moveTo(0, 0); P.arc(0, 0, r, m, 6.283 - m); P.closePath(); cutP(c, P, col, 1.2 + a);
  c.fillStyle = '#fff'; c.beginPath(); c.arc(r * 0.12, -r * 0.48, r * 0.2, 0, 6.283); c.fill(); c.lineWidth = 3; c.strokeStyle = VC.INK; c.stroke();
  c.fillStyle = VC.INK; c.beginPath(); c.arc(r * 0.18, -r * 0.46, r * 0.1, 0, 6.283); c.fill(); c.restore();
}
// a paper tear drop
function drop(c, x, y, r, alpha = 1) {
  if (alpha <= 0) return; const P = new Path2D(); P.moveTo(x, y - r * 1.7); P.bezierCurveTo(x + r * 0.4, y - r * 0.9, x + r, y - r * 0.3, x + r, y + r * 0.1); P.arc(x, y + r * 0.1, r, 0, Math.PI);
  P.bezierCurveTo(x - r, y - r * 0.3, x - r * 0.4, y - r * 0.9, x, y - r * 1.7); P.closePath();
  c.save(); c.globalAlpha *= alpha; cutP(c, P, TEARC, 0.6); c.fillStyle = 'rgba(255,255,255,0.75)'; c.beginPath(); c.ellipse(x - r * 0.35, y - r * 0.1, r * 0.18, r * 0.3, -0.4, 0, 6.283); c.fill(); c.restore();
}
// tears running down from a point (x, y): drops fall in 12 fps steps
function tears(c, x, y, T, t0, { fall = 260, n = 3, r = 16, until = 1e9, seed = 0, period = 0.9 } = {}) {
  if (T < t0 || T > until) return; const t = stp(T);
  for (let i = 0; i < n; i++) { const ph = ((t - t0) / period + i / n + seed * 0.13) % 1; drop(c, x + Math.sin(ph * 3 + i) * 6, y + ph * ph * fall, r * (0.7 + 0.3 * ph), Math.min(1, (1 - ph) * 3)); }
}
// a round rubber stamp (lands big, settles)
function stampMark(c, x, y, T, t, text, sub = '', rot = -0.2, col = VC.TERRA2, k = 1, fs = 32, alpha = 1) {
  if (T < t || alpha <= 0) return; const sa = (T < t + 0.17 ? 1.5 : 1) * k;
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(sa, sa); c.globalAlpha = 0.92 * alpha; c.strokeStyle = col; c.lineWidth = 10; c.beginPath(); c.arc(0, 0, 130, 0, Math.PI * 2); c.stroke();
  c.lineWidth = 3; c.beginPath(); c.arc(0, 0, 108, 0, Math.PI * 2); c.stroke(); c.font = `900 ${fs}px Montserrat`; c.letterSpacing = '1px'; c.fillStyle = col; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.fillText(text, 0, sub ? -12 : 0); if (sub) { c.font = '800 24px Montserrat'; c.fillText(sub, 0, 30); } c.restore();
}
// the chain-reaction ribbon at the top of a station: each link lights up when it is said
const LINKS = ['KNIFE', 'CELLS', 'ENZYME', 'GAS', 'EYES', 'TEARS'];
function chain(c, y, T, B, { s = 1, only = -1, alpha = 1 } = {}) {
  if (s <= 0 || alpha <= 0) return; c.save(); c.globalAlpha *= alpha; const cues = [B.chaaku, B.phat, B.enz1, B.gas3, B.aankhon, B.aansu4]; let k = -1; cues.forEach((t, i) => { if (T >= t) k = i; });
  if (only >= 0) k = only;
  LINKS.forEach((lab, i) => { const x = 140 + i * 160, done = i < k || (only < 0 && i <= k), on = i === k, sc = s * (on ? 1 + 0.06 * Math.sin(stp(T) * 6) : 1);
    if (i) { c.save(); c.globalAlpha *= (i <= k ? 1 : 0.45) * Math.min(1, s); c.fillStyle = VC.CREAM; c.beginPath(); c.moveTo(x - 86, y - 10); c.lineTo(x - 72, y); c.lineTo(x - 86, y + 10); c.closePath(); c.fill(); c.restore(); }
    strip(c, lab, x, y, { s: sc, col: on ? VC.TERRA : done ? VC.MUSTARD : VC.CREAM, ink: on ? VC.PAPER : VC.INK, font: '800 22px Montserrat', ls: '2px', padX: 16, padY: 12, rot: (i % 2 ? 0.03 : -0.03), alpha: on || done ? 1 : 0.55 }); });
  c.restore();
}
// "Kya baat hai!": a paper sunburst + falling paper tear drops
function kyaBurst(c, y, T, tk, tOut) {
  if (T <= tk - 0.05) return; const a = inn(T, tk, 0.25) * (1 - inn(T, tOut - 0.3, 0.6)); if (a <= 0) return;
  c.save(); c.globalAlpha = a; c.translate(540, y + 900); c.rotate(stp(T) * 0.25);
  for (let i = 0; i < 18; i++) { c.fillStyle = i % 2 ? VC.MUSTARD : VC.TERRA; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1500, (i / 18) * Math.PI * 2, ((i + 1) / 18) * Math.PI * 2); c.closePath(); c.fill(); } c.restore();
  c.save(); c.globalAlpha = a; const r = rng(9); for (let i = 0; i < 34; i++) { const x = r() * W, sp = 300 + r() * 500, yy = y + 200 + ((stp(T) - tk) * sp + r() * 600) % 1500;
    if (i % 3 === 0) drop(c, x, yy, 14 + r() * 8); else paper(c, x, yy, 26 + r() * 20, 14 + r() * 10, [VC.PAPER, VC.SKY, VC.TERRA2, VC.CREAM][i % 4], { rot: r() * 6 + stp(T) * (r() - 0.5) * 4, seed: 100 + i, lift: 0.4 }); } c.restore();
  strip(c, 'Kya baat hai!', 540, y + 860, { font: 'italic 800 110px PlayfairI, Playfair', col: VC.PAPER, ink: VC.INK, s: pop(T, tk + 0.05, 0.3), rot: -0.04, padX: 50, padY: 30, ls: '0px', alpha: a });
}

// ---------- stations ----------
function st0(c, T, B) {   // "Tears when you cut onions? The onion is actually releasing a chemical gas at you! Here's how it works."
  const y = SY(0), ox = 320, oy = y + 820;
  // a real cut onion (taped print) on the right; the cut-paper onion gets sliced on the left
  const tp = 0.5, pr = print(c, 'onion', 790, y + 760, 340, T, tp, { rot: 0.04, focus: [0.55, 0.4], push: 0.14, s: pop(T, tp, 0.4), cap: 'Daniel Paullll · Wikimedia · CC BY-SA 4.0' });
  if (pr) ring(c, 805, y + 700, 120, 90, inn(T, B.aansu1 + 0.1, 0.5), VC.TERRA, 7);
  gasStream(c, ox, oy - 120, ox - 120, y + 520, T, B.gas1 - 0.1, { n: 7, life: 2.2, r0: 30, r1: 90, alpha: 0.95, wob: 40 });
  onion(c, ox, oy, 165, T, { s: pop(T, 0.35, 0.4), split: inn(T, B.kaat + 0.3, 0.45), rot: -0.04 });
  const kp = smo(T, B.kaat - 0.1, 0.5); if (T > B.kaat - 0.1 && kp < 1) knife(c, lerp(760, -260, kp), oy - 30 + kp * 40, 420, 0.08 - kp * 0.12, 1);
  if (T > B.aansu1) { strip(c, 'TEARS?', 790, y + 1080, { s: pop(T, B.aansu1), col: VC.SKY, font: '900 46px Montserrat', ls: '4px', rot: 0.04, alpha: 1 - inn(T, B.suno - 0.1, 0.3) });
    tears(c, 280, oy - 30, T, B.aansu1, { fall: 220, n: 2, r: 14, until: B.suno }); }
  // the claim: "Actually... a chemical gas!"
  const hO = 1 - inn(T, B.hota - 0.15, 0.3);
  if (T > B.asal && hO > 0) head(c, 'Actually, it fires', 540, y + 470, { size: 74, s: pop(T, B.asal, 0.35), rot: -0.02, alpha: hO });
  if (T > B.chem1 && hO > 0) { head(c, 'a chemical gas!', 540, y + 570, { size: 96, italic: true, s: pop(T, B.chem1, 0.35), rot: -0.03, alpha: hO });
    c.save(); c.globalAlpha *= hO; marker(c, 330, y + 595, 420, 22, GAS2, inn(T, B.gas1, 0.4), 4); c.restore(); }
  stampMark(c, 300, y + 1110, T, B.chhod, 'GAS', 'ATTACK!', -0.18, VC.TERRA, 0.85, 44, 1 - inn(T, B.suno - 0.1, 0.3));
  // "Here's how it works": the chain-reaction ribbon is laid out link by link
  if (T > B.hota - 0.1) { LINKS.forEach((lab, i) => strip(c, lab, 140 + i * 160, y + 380, { s: pop(T, B.hota + i * 0.14, 0.3), col: VC.CREAM, font: '800 22px Montserrat', ls: '2px', padX: 16, padY: 12, rot: (i % 2 ? 0.03 : -0.03) }));
    head(c, "Here's how", 380, y + 540, { size: 92, italic: true, s: pop(T, B.hota, 0.35), rot: -0.03 });
    marker(c, 180, y + 565, 400, 22, VC.TERRA, inn(T, B.kaise, 0.4), 6); }
  // Bean: peeks up on "suno", then points at the chain
  VOX.buddy(c, 880, y + 1090, 0.6, T, { pose: T < B.hota ? 'peek' : 'point', at: B.suno, out: B.st[1] - 0.35, target: [540, y + 380], look: T < B.hota ? [320, y + 800] : [540, y + 400], seed: 3 });
}
function st1(c, T, B) {   // "Onion cells quietly store sulfur chemicals... the moment the knife cuts, the cells burst and an enzyme starts breaking them down."
  const y = SY(1), tK = B.chaaku, oA = 1 - inn(T, tK - 0.15, 0.35);
  chain(c, y + 380, T, B);
  if (oA > 0) { c.save(); c.globalAlpha *= oA;
    // a real clip: red onion cells under a microscope
    const tp = B.koshika, pr = print(c, 'cells', 540, y + 720, 600, T, tp, { rot: -0.025, focus: [0.5, 0.5], push: 0.1, s: pop(T, tp, 0.4), cap: 'Red onion cells, microscope timelapse · Gabe Classon · Wikimedia · CC0' });
    strip(c, 'ONION CELLS', 330, y + 520, { s: pop(T, tp + 0.3), col: VC.CREAM, font: '800 40px Montserrat', ls: '4px', rot: -0.04 });
    if (pr) { const P = [[400, 640], [560, 600], [700, 700], [470, 800], [640, 860], [350, 760]];
      P.forEach(([px, py], i) => { const s = pop(T, B.sulfur + i * 0.12, 0.3); if (s <= 0) return; c.save(); c.translate(px, y + py - VOX.air(s) * 30); c.scale(s, s); c.fillStyle = VC.MUSTARD; shadow(c, 0.8); c.beginPath(); c.arc(0, 0, 22, 0, 6.283); c.fill(); noShadow(c);
        c.font = '900 26px Montserrat'; c.fillStyle = VC.INK; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('S', 0, 1); c.restore(); });
      ring(c, 560, y + 600, 60, 54, inn(T, B.chup, 0.5), VC.TERRA, 6); }
    strip(c, 'SULFUR CHEMICALS', 680, y + 1060, { s: pop(T, B.sulfur), col: VC.MUSTARD, font: '800 40px Montserrat', ls: '3px', rot: 0.03 });
    if (T > B.chup) strip(c, '...stored quietly', 560, y + 1150, { font: 'italic 700 42px PlayfairI, Playfair', col: VC.PAPER, s: pop(T, B.chup), rot: -0.03, ls: '0px' });
    c.restore(); }
  if (T <= tK - 0.1) return;
  // the knife (real print, top right) and a cut-paper knife slicing a row of cells
  const tp = tK, pr = print(c, 'knife', 830, y + 640, 290, T, tp, { rot: 0.04, focus: [0.7, 0.3], push: 0.12, s: pop(T, tp, 0.4), cap: 'HungryHuy · Wikimedia · CC BY 2.0' });
  if (pr) ring(c, 905, y + 520, 70, 110, inn(T, B.chalte, 0.5), VC.TERRA, 6);
  strip(c, 'THE KNIFE CUTS', 830, y + 900, { s: pop(T, B.chalte), col: VC.TERRA, ink: VC.PAPER, font: '800 32px Montserrat', ls: '3px', rot: 0.03 });
  const gx = 340, gy = y + 820, cw = 120, ch = 100, kp = smo(T, B.chalte, B.phat - B.chalte + 0.1), cutX = lerp(60, 640, kp), gS = pop(T, tK + 0.15, 0.4);
  for (let r = 0; r < 3; r++) for (let q = 0; q < 4; q++) { const cx = gx + (q - 1.5) * (cw + 8), cy = gy + (r - 1) * (ch + 8);
    const burst = r === 1 && cutX > cx ? inn(T, Math.max(B.chalte, B.phat - 0.3 + q * 0.12), 0.3) : 0, eat = lerp(gx - 300, gx + 340, smo(T, B.enz1 + 0.1, B.tod + 0.9 - B.enz1));
    cellTile(c, cx, cy, cw, ch, T, { burst, chips: 3, broken: r === 1 && eat > cx ? inn(T, B.tod - 0.6 + q * 0.2, 0.3) : 0, seed: r * 4 + q + 1, s: gS }); }
  if (T > B.chalte && kp < 1) knife(c, cutX + 60, gy - 20, 330, 0.05, 1, kp);
  stampMark(c, 200, y + 560, T, B.phat, 'BURST!', '', -0.16, VC.TERRA2, 0.6, 50);
  // enzyme 1 chomps along the burst row
  if (T > B.enz1) { const ex = lerp(gx - 300, gx + 340, smo(T, B.enz1 + 0.1, B.tod + 0.9 - B.enz1));
    enzyme(c, ex, gy, 62, T, VC.SKY2, { s: pop(T, B.enz1, 0.3) });
    strip(c, 'ENZYME 1: ALLIINASE', 340, y + 1080, { s: pop(T, B.enz1 + 0.15), col: VC.SKY, font: '800 34px Montserrat', ls: '3px', rot: -0.03 });
    if (T > B.tod) strip(c, 'BREAKS THE SULFUR CHEMICALS', 500, y + 1160, { s: pop(T, B.tod), col: VC.CREAM, font: '800 30px Montserrat', ls: '2px', rot: 0.02 }); }
}
function st2(c, T, B) {   // "Then a second enzyme turns it into a gas that floats in the air... its name is a mouthful: propanethial S-oxide!"
  const y = SY(2), tN = B.naam, o1 = 1 - inn(T, tN - 0.15, 0.35);
  chain(c, y + 380, T, B, { alpha: 1 - inn(T, B.prop - 0.3, 0.3) });
  // gas keeps drifting up in the background once it is made
  gasStream(c, 420, y + 760, 760, y + 300, T, B.udne, { n: 8, life: 2.6, r0: 34, r1: 110, alpha: 0.85 * (o1 * 0.7 + 0.3), wob: 70 });
  if (o1 > 0) { c.save(); c.globalAlpha *= o1;
    enzyme(c, 300, y + 780, 110, T, VC.TERRA, { s: pop(T, B.doosra, 0.35) });
    strip(c, 'ENZYME 2', 300, y + 580, { s: pop(T, B.enz2), col: VC.TERRA, ink: VC.PAPER, font: '800 40px Montserrat', ls: '4px', rot: -0.04 });
    strip(c, 'LF SYNTHASE', 300, y + 650, { s: pop(T, B.enz2 + 0.25), col: VC.CREAM, font: '800 28px Montserrat', ls: '3px', rot: 0.03 });
    // the broken pieces from station 1 fly into its mouth
    for (let i = 0; i < 4; i++) { const p = smo(T, B.enz2 + 0.1 + i * 0.18, 0.5); if (p <= 0 || p >= 1) continue; c.save(); c.fillStyle = VC.TERRA2; shadow(c, 0.5);
      c.beginPath(); c.arc(lerp(60, 300, p), y + lerp(1080 - i * 60, 780, p), 13, 0, 6.283); c.fill(); noShadow(c); c.restore(); }
    if (T > B.gas3) strip(c, 'A GAS THAT FLOATS', 720, y + 560, { s: pop(T, B.gas3), col: GAS, font: '800 40px Montserrat', ls: '3px', rot: 0.04 });
    stampMark(c, 740, y + 930, T, B.badal, 'TURNED', 'INTO GAS', 0.16, GAS2, 0.72, 36);
    c.restore(); }
  if (T <= tN - 0.1) return;
  // its name: the real molecule model (sulfur in yellow)
  const tp = tN, pr = print(c, 'gas', 540, y + 830, 580, T, tp, { rot: -0.03, focus: [0.62, 0.55], push: 0.12, s: pop(T, tp, 0.4), cap: 'syn-propanethial S-oxide model · Ben Mills · Wikimedia · public domain' });
  if (pr) { ring(c, 745, y + 810, 62, 62, inn(T, tN + 0.8, 0.5), VC.TERRA, 7);
    strip(c, 'SULFUR', 880, y + 1080, { s: pop(T, tN + 0.9), col: VC.MUSTARD, font: '800 32px Montserrat', ls: '4px', rot: 0.04 }); vxArrow(c, 860, y + 1030, 770, y + 860, inn(T, tN + 1.0, 0.4), VC.MUSTARD, 6); }
  if (T > B.bhaari) strip(c, 'A MOUTHFUL!', 380, y + 1090, { s: pop(T, B.bhaari), col: VC.CREAM, font: '800 32px Montserrat', ls: '3px', rot: -0.05 });
  if (T > B.prop) head(c, 'Propanethial', 540, y + 480, { size: 86, s: pop(T, B.prop, 0.35), rot: -0.02 });
  if (T > B.sox) { head(c, 'S-oxide!', 540, y + 575, { size: 86, italic: true, col: GAS, s: pop(T, B.sox, 0.35), rot: -0.03 }); marker(c, 380, y + 595, 320, 18, VC.TERRA, inn(T, B.sox + 0.3, 0.4), 8); }
  // Bean is shocked by the name
  VOX.buddy(c, 160, y + 1150, 0.5, T, { pose: 'shock', at: B.bhaari - 0.1, out: B.st[3] - 0.35, look: [540, y + 480], seed: 7 });
}
function st3(c, T, B) {   // "The gas drifts up to your eyes... and your eyes pour out tears to wash away the sting! Kya baat hai!"
  const y = SY(3), t0 = B.st[3], tk = B.kya;
  chain(c, y + 380, T, B);
  onion(c, 270, y + 980, 80, T, { s: pop(T, t0 + 0.05, 0.35), split: 1, rot: 0.05 });
  gasStream(c, 290, y + 900, 600, y + 640, T, B.gas4 - 0.1, { n: 8, life: 2.0, r0: 28, r1: 84, alpha: 0.85 * (1 - inn(T, tk, 0.4)), wob: 40 });
  if (T > B.udke) strip(c, 'DRIFTS UP...', 300, y + 760, { s: pop(T, B.udke), col: GAS, font: '800 36px Montserrat', ls: '3px', rot: -0.05, alpha: 1 - inn(T, B.aankhen, 0.3) });
  // the eye (real print): the gas reaches it, it stings, tears roll
  const tp = B.aankhon, pr = print(c, 'tear', 640, y + 680, 470, T, tp, { rot: 0.03, focus: [0.52, 0.38], push: 0.14, s: pop(T, tp, 0.4), cap: 'A human eye · NessaLand · Wikimedia · CC BY 2.0' });
  if (pr) { const sting = T > B.jalan ? 1 + 0.05 * Math.sin(stp(T) * 14) : 1; ring(c, 650, y + 600, 150 * sting, 70 * sting, inn(T, B.pahunch, 0.5), T > B.jalan ? VC.TERRA : VC.MUSTARD, 8);
    tears(c, 640, y + 640, T, B.aansu4, { fall: 300, n: 4, r: 18, until: tk + 0.2 }); }
  const lab = (txt, t, tn, col, ink) => { if (T > t && T < tn + 0.1) strip(c, txt, 560, y + 960, { s: pop(T, t), col, ink, font: '800 40px Montserrat', ls: '3px', rot: -0.03, alpha: 1 - inn(T, tn - 0.1, 0.2) }); };
  lab('TO YOUR EYES', B.aankhon, B.jalan, VC.CREAM, VC.INK); lab('IT STINGS!', B.jalan, B.aansu4, VC.TERRA, VC.PAPER); lab('TEARS WASH IT AWAY', B.aansu4, tk, TEARC, VC.INK);
  if (T > B.bachne && T < B.aansu4 + 0.1) strip(c, 'EYES FIGHT BACK', 820, y + 440, { s: pop(T, B.bachne), col: VC.MUSTARD, font: '800 30px Montserrat', ls: '3px', rot: 0.05, alpha: 1 - inn(T, B.aansu4 - 0.1, 0.2) });
  kyaBurst(c, y, T, tk, B.st[4]);
  // Bean: the gas reaches it too — it cries paper tears, then cheers on "Kya baat hai!"
  const bx = 905, by = y + 1030, bs = 0.52;
  VOX.buddy(c, bx, by, bs, T, { pose: T < tk ? 'shock' : 'cheer', at: B.aankhen - 0.1, out: B.st[4] - 0.3, look: T < tk ? [640, y + 600] : [540, y + 860], seed: 2 });
  if (T > B.aankhen) [-1, 1].forEach(d => tears(c, bx + d * 44 * bs, by + 40 * bs, T, B.jalan + 0.2 + (d > 0 ? 0.2 : 0), { fall: 110, n: 2, r: 10, until: tk, period: 0.7, seed: d }));
}
function st4(c, T, B) {   // "And that second enzyme? Scientists in Japan discovered it! Before that, nobody even knew it existed."
  const y = SY(4), t0 = B.st[4], tP = B.pehle, o1 = 1 - inn(T, tP - 0.15, 0.35);
  chain(c, y + 380, T, B, { only: 2 });
  if (o1 > 0) { c.save(); c.globalAlpha *= o1;
    enzyme(c, 400, y + 720, 150, T, VC.TERRA, { s: pop(T, t0 + 0.1, 0.4) });
    strip(c, 'ENZYME 2 · LF SYNTHASE', 540, y + 500, { s: pop(T, B.enz5 - 0.2), col: VC.TERRA, ink: VC.PAPER, font: '800 36px Montserrat', ls: '3px', rot: -0.03 });
    if (T > B.enz5) glyph(c, '?', 720, y + 680, 260, VC.MUSTARD, { font: 'Playfair', weight: 800, s: pop(T, B.enz5, 0.3), rot: 0.1 + Math.sin(stp(T) * 3) * 0.05 });
    if (T > B.japan) { strip(c, 'DISCOVERED BY', 540, y + 960, { s: pop(T, B.japan), col: VC.CREAM, font: '800 32px Montserrat', ls: '4px', rot: 0.02 });
      strip(c, 'SCIENTISTS IN JAPAN', 540, y + 1040, { s: pop(T, B.vaig), col: VC.MUSTARD, font: '800 44px Montserrat', ls: '3px', rot: -0.03 }); }
    stampMark(c, 820, y + 860, T, B.khoja, 'FOUND!', '', -0.14, VC.TERRA, 0.65, 50);
    c.restore(); }
  if (T <= tP - 0.1) return;
  // before that, nobody knew: onion cells (torn print) with question marks over them
  strip(c, 'BEFORE THAT...', 330, y + 470, { s: pop(T, tP), col: VC.SKY, font: '800 38px Montserrat', ls: '4px', rot: -0.04 });
  const tp = tP + 0.1; print(c, 'cellsimg', 540, y + 780, 600, T, tp, { rot: 0.02, style: 'torn', focus: [0.5, 0.5], push: 0.12, s: pop(T, tp, 0.4), cap: 'Onion cells, microscope · loganrickert · Wikimedia · CC BY 2.0' });
  [[380, 700], [620, 640], [720, 880], [460, 900]].forEach(([qx, qy], i) => { if (T > B.usaka + i * 0.25) glyph(c, '?', qx, y + qy, 120, i % 2 ? VC.PAPER : VC.MUSTARD, { font: 'Playfair', weight: 800, s: pop(T, B.usaka + i * 0.25, 0.3), rot: (i % 2 ? 0.12 : -0.1) + Math.sin(stp(T) * 2 + i) * 0.05 }); });
  if (T > B.pata) strip(c, 'NOBODY KNEW IT EXISTED!', 540, y + 1100, { s: pop(T, B.pata), col: VC.CREAM, font: '800 38px Montserrat', ls: '2px', rot: -0.03 });
  stampMark(c, 820, y + 520, T, B.nahi5, 'UNKNOWN', '', 0.16, VC.TERRA2, 0.62, 42);
}
function st5(c, T, B) {   // "Want to avoid it? Use a sharp knife, fewer cells burst... or wear goggles! And next time the tears come, say: this is the onion's chemical attack!"
  const y = SY(5), t0 = B.st[5], tA = B.agli, o1 = 1 - inn(T, tA - 0.15, 0.35);
  if (o1 > 0) { c.save(); c.globalAlpha *= o1;
    head(c, 'Want to dodge it?', 540, y + 450, { size: 84, italic: true, s: pop(T, t0 + 0.05, 0.35), rot: -0.02 });
    // 1. a sharp knife: fewer cells burst
    knife(c, 180, y + 620, 380, -0.08, pop(T, B.tez, 0.35), inn(T, B.tez + 0.2, 0.8));
    strip(c, 'SHARP KNIFE', 300, y + 720, { s: pop(T, B.chaaku6), col: VC.MUSTARD, font: '800 36px Montserrat', ls: '3px', rot: -0.04 });
    for (let q = 0; q < 4; q++) cellTile(c, 120 + q * 120, y + 860, 108, 90, T, { burst: q === 1 ? inn(T, B.phatengi, 0.3) : 0, seed: 20 + q, s: pop(T, B.kam + q * 0.08, 0.3) });
    if (T > B.phatengi) strip(c, 'FEWER CELLS BURST', 300, y + 990, { s: pop(T, B.phatengi), col: VC.CREAM, font: '800 30px Montserrat', ls: '2px', rot: 0.03 });
    // 2. or goggles (real print)
    const tp = B.chashma, pr = print(c, 'goggles', 790, y + 700, 400, T, tp, { rot: 0.04, focus: [0.5, 0.5], push: 0.1, s: pop(T, tp, 0.4), cap: 'Jacek Halicki · Wikimedia · CC BY-SA 4.0' });
    if (pr) ring(c, 790, y + 715, 170, 70, inn(T, B.pehan, 0.5), VC.TERRA, 7);
    if (T > B.chashma) strip(c, 'OR WEAR GOGGLES', 790, y + 930, { s: pop(T, B.pehan), col: VC.SKY, font: '800 34px Montserrat', ls: '3px', rot: -0.03 });
    c.restore(); }
  if (T <= tA - 0.1) return;
  // next time: the sliced onion again, its gas, tears — and the hook's words come back ("chemical attack!")
  head(c, 'Next time you cry,', 540, y + 460, { size: 84, s: pop(T, tA, 0.35), rot: -0.02 });
  onion(c, 540, y + 980, 120, T, { s: pop(T, tA + 0.2, 0.35), split: inn(T, B.aansu6, 0.4) });
  gasStream(c, 540, y + 880, 600, y + 560, T, B.aansu6 + 0.2, { n: 6, life: 2.0, r0: 20, r1: 60, alpha: 0.8, wob: 60 });
  tears(c, 300, y + 760, T, B.aansu6, { fall: 260, n: 3, r: 16 }); tears(c, 790, y + 760, T, B.aansu6 + 0.3, { fall: 260, n: 3, r: 16, seed: 2 });
  if (T > B.bolna) strip(c, 'SAY:', 540, y + 560, { s: pop(T, B.bolna), col: VC.MUSTARD, font: '900 40px Montserrat', ls: '5px', rot: -0.04 });
  if (T > B.chem6) { head(c, '“Chemical attack!”', 540, y + 690, { size: 100, italic: true, s: pop(T, B.chem6, 0.35), rot: -0.03 }); marker(c, 220, y + 715, 640, 22, VC.TERRA, inn(T, B.hamla, 0.4), 14); }
  stampMark(c, 820, y + 1000, T, B.hamla, 'GAS', 'ATTACK!', 0.16, VC.TERRA2, 0.7, 44);
}
function st6(c, T, B) { VOX.endCard(c, T, SY(6), B.st[6]); }   // end card: Bean holds up FOLLOW / SUBSCRIBE
const STATIONS = [st0, st1, st2, st3, st4, st5, st6];

const SHOTS = VOX.reel({
  photos: { onion: 'proof_onion.jpg', knife: 'proof_knife.jpg', cellsimg: 'proof_cells.jpg', gas: 'proof_gas.jpg', tear: 'proof_tear.jpg', goggles: 'proof_goggles.jpg' },
  clips: { cells: { dir: 'clip_cellsclip', n: 72, fps: 12 } },
  tagText: 'KYA BAAT FACTS',
  // every cue is a SPOKEN WORD (timeline words from build_voice.py)
  beats: () => { const w = VOX.word; return {
    kaat: w(1, 'काटते'), aansu1: w(1, 'आँसू?'), asal: w(1, 'असल'), chem1: w(1, 'केमिकल'), gas1: w(1, 'गैस'), chhod: w(1, 'छोड़ता'), suno: w(1, 'सुनो,'), hota: w(1, 'होता'), kaise: w(1, 'कैसे'),
    koshika: w(2, 'कोशिकाओं'), sulfur: w(2, 'सल्फ़र'), chup: w(2, 'चुपचाप'), chaaku: w(2, 'चाकू'), chalte: w(2, 'चलते'), phat: w(2, 'फटती'), enz1: w(2, 'एंज़ाइम'), tod: w(2, 'तोड़ने'),
    doosra: w(3, 'दूसरा'), enz2: w(3, 'एंज़ाइम'), udne: w(3, 'उड़ने'), gas3: w(3, 'गैस'), badal: w(3, 'बदल'), naam: w(3, 'नाम'), bhaari: w(3, 'भारी'), prop: w(3, 'प्रोपेनथियल'), sox: w(3, 'एस-ऑक्साइड!'),
    gas4: w(4, 'गैस'), udke: w(4, 'उड़के'), aankhon: w(4, 'आँखों'), pahunch: w(4, 'पहुँचती'), aankhen: w(4, 'आँखें'), jalan: w(4, 'जलन'), bachne: w(4, 'बचने'), aansu4: w(4, 'आँसू'), kya: w(4, 'क्या'),
    enz5: w(5, 'एंज़ाइम?'), japan: w(5, 'जापान'), vaig: w(5, 'वैज्ञानिकों'), khoja: w(5, 'खोजा'), pehle: w(5, 'पहले,'), usaka: w(5, 'उसका'), pata: w(5, 'पता'), nahi5: w(5, 'नहीं'),
    tez: w(6, 'तेज़'), chaaku6: w(6, 'चाकू'), kam: w(6, 'कम'), phatengi: w(6, 'फटेंगी...'), chashma: w(6, 'चश्मा'), pehan: w(6, 'पहन'), agli: w(6, 'अगली'), aansu6: w(6, 'आँसू'), bolna: w(6, 'बोलना:'), chem6: w(6, 'केमिकल'), hamla: w(6, 'हमला') }; },
  stations: STATIONS,
  // camera push-ins: [time, x, station, y at frame centre (station-relative), zoom]
  focus: (B, add) => { const s = B.st;
    add(s[0], 540, 0, 960, 1.0); add(B.kaat, 440, 0, 940, 1.05); add(B.chem1, 540, 0, 920, 1.02); add(B.chhod, 560, 0, 980, 1.05); add(B.hota, 540, 0, 900, 1.0);
    add(s[1], 540, 1, 900, 1.02); add(B.sulfur, 540, 1, 900, 1.06); add(B.chaaku, 560, 1, 900, 1.0); add(B.phat, 480, 1, 900, 1.04); add(B.tod, 480, 1, 940, 1.02);
    add(s[2], 480, 2, 900, 1.02); add(B.udne, 560, 2, 820, 1.05); add(B.naam, 540, 2, 900, 1.0); add(B.prop, 540, 2, 860, 1.04);
    add(s[3], 460, 3, 900, 1.0); add(B.aankhon, 620, 3, 860, 1.06); add(B.jalan, 640, 3, 840, 1.07); add(B.aansu4, 640, 3, 900, 1.04); add(B.kya, 540, 3, 940, 1.04);
    add(s[4], 540, 4, 900, 1.02); add(B.khoja, 620, 4, 860, 1.06); add(B.pehle, 540, 4, 900, 1.0); add(B.pata, 540, 4, 900, 1.05);
    add(s[5], 540, 5, 900, 1.0); add(B.tez, 360, 5, 860, 1.05); add(B.chashma, 700, 5, 860, 1.05); add(B.agli, 540, 5, 900, 1.0); add(B.chem6, 540, 5, 820, 1.05);
    add(s[6], 540, 6, 960, 1.0); },
  // frame 1: the claim on a paper sheet; it tears open onto the onion, and closes again on the last frame (loop)
  hook: { tear: true, kicker: 'CUT AN ONION AND...', claim: ['it fires a', 'gas at you!'], size: 124 },
  theme: 'WHY',
  loop: true,
  capAnchors: {
    1: [['Tears', 'आँसू?'], ['actually', 'असल'], ['chemical', 'केमिकल'], ['gas', 'गैस'], ["Here's", 'सुनो,'], ['how', 'कैसे']],
    2: [['Onion', 'प्याज़'], ['cells', 'कोशिकाओं'], ['sulfur', 'सल्फ़र'], ['chemicals...', 'केमिकल'], ['knife', 'चाकू'], ['cuts,', 'चलते'], ['cells', 'कोशिकाएँ'], ['burst', 'फटती'], ['enzyme', 'एंज़ाइम'], ['breaking', 'तोड़ने']],
    3: [['Then', 'फिर'], ['second', 'दूसरा'], ['enzyme', 'एंज़ाइम'], ['gas', 'गैस'], ['name', 'नाम'], ['mouthful:', 'भारी'], ['propanethial', 'प्रोपेनथियल'], ['S-oxide!', 'एस-ऑक्साइड!']],
    4: [['gas', 'गैस'], ['drifts', 'उड़के'], ['eyes...', 'आँखों'], ['and', 'और'], ['eyes', 'आँखें'], ['tears', 'आँसू'], ['Kya', 'क्या'], ['baat', 'बात'], ['hai!', 'है!']],
    5: [['And', 'और'], ['second', 'दूसरा'], ['enzyme?', 'एंज़ाइम?'], ['Japan', 'जापान'], ['discovered', 'खोजा'], ['Before', 'पहले,'], ['nobody', 'किसी'], ['knew', 'पता']],
    6: [['Want', 'बचना'], ['sharp', 'तेज़'], ['knife,', 'चाकू'], ['fewer', 'कम'], ['cells', 'कोशिकाएँ'], ['burst...', 'फटेंगी...'], ['or', 'या'], ['goggles!', 'चश्मा'], ['And', 'और'], ['next', 'अगली'],
        ['tears', 'आँसू'], ['say:', 'बोलना:'], ["onion's", 'प्याज़'], ['chemical', 'केमिकल'], ['attack!', 'हमला']],
  },
  punches: B => [[B.kaat, 0.03], [B.chhod, 0.05], [B.phat, 0.05], [B.badal, 0.035], [B.jalan, 0.05], [B.kya, 0.06], [B.khoja, 0.04], [B.hamla, 0.05]],
  sounds: B => [[B.kaat - 0.05, 'whoosh2'], [B.chhod, 'stamp'], [B.chhod, 'hit', { g: 0.7 }], [B.sulfur, 'paper'], [B.chalte, 'whoosh2'], [B.phat, 'stamp'], [B.phat, 'hit', { g: 0.6 }], [B.badal, 'stamp', { g: 0.7 }],
    [B.prop, 'scribble'], [B.jalan, 'hit', { g: 0.7 }], [B.kya - 0.9, 'riser'], [B.kya, 'hit'], [B.kya, 'kyaburst'], [B.khoja, 'stamp'], [B.nahi5, 'stamp', { g: 0.6 }], [B.hamla, 'stamp'], [B.hamla, 'hit', { g: 0.7 }], [B.st[6], 'sting', { g: 0.6 }]],
  // collage blocks on the desk (far, soft focus) and out-of-focus scraps passing the lens (near)
  blocks: [[820, 600, 520, 1100, 'TERRA', 0.12], [180, 1500, 460, 700, 'CREAM', -0.08], [40, 2700, 340, 1100, 'SKY', -0.06], [900, 3500, 420, 600, 'MUSTARD', 0.09],
    [860, 4600, 560, 1000, 'TERRA', 0.07], [50, 6300, 320, 1200, 'SKY', -0.05], [900, 8300, 480, 1100, 'CREAM', 0.1], [200, 9500, 420, 700, 'TERRA', -0.12], [880, 10600, 520, 1000, 'SKY', 0.08], [160, 12300, 500, 900, 'MUSTARD', -0.09]],
  near: [[-60, 900, 260, 520, 'TERRA', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [-80, 3900, 300, 480, 'CREAM', -0.25], [1150, 5200, 260, 560, 'MUSTARD', 0.18],
    [-70, 6700, 280, 600, 'CREAM', 0.12], [1140, 8000, 300, 520, 'TERRA', -0.2], [-60, 9300, 260, 560, 'MUSTARD', 0.22], [1150, 10700, 280, 480, 'CREAM', -0.12], [-80, 12000, 300, 600, 'TERRA', 0.16]],
  // cover (art-only frame, thumbnail "plain": true); Instagram grid crop = centre 1080 x 1440, so words stay between y 300 and 1600
  cover: c => VOX.coverCard(c, { claim: ['Onion', 'gas attack!'], sub: 'WHY YOU CRY', bean: 'shock',
    art: c => { onion(c, 430, 1040, 200, 0, { split: 0.7, rot: -0.05 }); [[400, 820, 60], [480, 700, 80], [380, 600, 70]].forEach(([x, y, r], i) => puff(c, x, y, r, 0.9, i)); drop(c, 700, 980, 30); drop(c, 760, 1100, 22); } }),
});
function buildScenes() { return VOX.load(); }
