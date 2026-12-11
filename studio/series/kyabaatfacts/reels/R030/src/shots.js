// ===== R030 · Dimaag sharir ki 20% energy kha jaata hai — VOX CUT on the shared VOX kit (engine/art/vox.js) =====
// One continuous paper world on the Dimaag Ka Khel desk (purple): a cut-paper brain, two 10x10 grids (2% weight vs 20% energy), a weighing
// scale, five energy tokens, a paper neuron network with sparks running along it, O2 bubbles, real prints taped in (a brain model, NASA
// neurons in a dish, a Homo erectus skull cast, an Andhra thali). Every beat is cued on a spoken word (timeline words from build_voice.py).
const KB_SAFE = true;
const KB_MOTION = false;                                  // the kit has its own camera (push-ins, punches, glides): no series camera / wipes
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const { C: VC, SY, stp, pop, inn, smo, SHOT, SENT, paper, strip, head, marker, doodle, ring, tape, credit, glyph, print, shadow, noShadow } = VOX;
const vxArrow30 = VOX.arrowTo;
const PINK30 = '#F2A7B8', PINK30D = '#D97A93';

// ---------- small cut-paper pieces for this reel ----------
function shape30(c, pts, col, lift = 1) {   // a filled polygon with a paper look
  const P = new Path2D(); pts.forEach(([x, y], i) => (i ? P.lineTo(x, y) : P.moveTo(x, y))); P.closePath();
  c.save(); shadow(c, lift); c.fillStyle = col; c.fill(P); noShadow(c);
  c.save(); c.clip(P); c.globalAlpha = 0.4; c.globalCompositeOperation = 'multiply'; c.drawImage(VOX.texture(), -600, -600, 1200, 1200); c.restore();
  c.strokeStyle = 'rgba(255,255,255,0.35)'; c.lineWidth = 3; c.stroke(P); c.restore();
}
// a cut-paper brain (side view, front to the left): lobed outline, folds drawn in, a little stem; glow = a warm halo; munch = a chomping mouth
function brain30(c, x, y, sc, s = 1, { glow = 0, munch = 0, rot = 0, T = 0 } = {}) {
  if (s <= 0) return; const a = VOX.air(s); c.save(); c.translate(x, y - a * 40); c.rotate(rot); c.scale(sc * s, sc * s);
  if (glow > 0) { const g = c.createRadialGradient(0, 0, 60, 0, 0, 260); g.addColorStop(0, `rgba(255,200,61,${0.55 * glow})`); g.addColorStop(1, 'rgba(255,200,61,0)'); c.fillStyle = g; c.beginPath(); c.arc(0, 0, 260, 0, 6.283); c.fill(); }
  shape30(c, [[30, 70], [60, 70], [70, 140], [40, 150]], PINK30D, 0.8);   // brain stem
  const P = new Path2D(), lobes = [[-110, 10, 80], [-60, -60, 85], [30, -80, 90], [105, -30, 75], [110, 45, 60], [20, 50, 90], [-70, 50, 70]];
  lobes.forEach(([lx, ly, r]) => { P.moveTo(lx + r, ly); P.arc(lx, ly, r, 0, 6.283); });
  c.save(); shadow(c, 1.3); c.fillStyle = PINK30; c.fill(P); noShadow(c); c.restore();
  c.save(); c.clip(P); c.globalAlpha = 0.35; c.globalCompositeOperation = 'multiply'; c.drawImage(VOX.texture(), -300, -300, 600, 600); c.restore();
  c.strokeStyle = PINK30D; c.lineWidth = 9; c.lineCap = 'round'; c.lineJoin = 'round';
  [[[-150, 0], [-110, -30], [-70, 0], [-30, -40]], [[-90, -100], [-40, -70], [0, -120], [50, -90]], [[60, -140], [90, -80], [140, -60]], [[-120, 60], [-70, 30], [-20, 70], [30, 30], [80, 70]], [[0, -20], [40, 0], [90, -10], [150, 20]]]
    .forEach(L => { c.beginPath(); L.forEach(([px, py], i) => (i ? c.lineTo(px, py) : c.moveTo(px, py))); c.stroke(); });
  if (munch > 0) {   // a cartoon mouth on the front lobe that chomps
    const o = Math.abs(Math.sin(stp(T) * 9)) * 26 * munch + 6; c.fillStyle = VC.INK; c.beginPath(); c.ellipse(-120, 50, 46, o, 0, 0, 6.283); c.fill();
    c.fillStyle = VC.PAPER; c.fillRect(-150, 50 - o, 18, 12); c.fillRect(-108, 50 - o, 18, 12);
    c.fillStyle = VC.INK; [[-150, -30], [-95, -40]].forEach(([ex, ey]) => { c.beginPath(); c.arc(ex, ey, 14, 0, 6.283); c.fill(); });
  }
  c.restore();
}
// a 10x10 grid of paper squares: n of them lit (filled over time by p)
function grid30(c, x, y, cell, n, p, col, s = 1, label = '') {
  if (s <= 0) return; const a = VOX.air(s), G = cell * 10 + 9 * 4; c.save(); c.translate(x, y - a * 40); c.scale(s, s);
  paper(c, 0, 0, G + 50, G + 50, VC.PAPER, { seed: 301 + n, rot: 0, lift: 1.2 });
  const lit = Math.round(n * clamp(p));
  for (let i = 0; i < 100; i++) { const r = Math.floor(i / 10), k = i % 10, cx = -G / 2 + k * (cell + 4), cy = G / 2 - (r + 1) * (cell + 4) + 4;
    c.fillStyle = i < lit ? col : 'rgba(20,24,35,0.12)'; c.fillRect(cx, cy, cell, cell); }
  if (label) { c.font = '900 34px Montserrat'; c.letterSpacing = '3px'; c.fillStyle = VC.INK; c.textAlign = 'center'; c.fillText(label, 0, G / 2 + 64); c.letterSpacing = '0px'; }
  c.restore();
}
// an energy token: a yellow paper coin with a lightning bolt
function bolt30(c, x, y, r, s = 1, col = '#FFC83D') {
  if (s <= 0) return; const a = VOX.air(s); c.save(); c.translate(x, y - a * 30); c.scale(s, s);
  c.save(); shadow(c, 1.1); c.fillStyle = col; c.beginPath(); c.arc(0, 0, r, 0, 6.283); c.fill(); noShadow(c); c.restore();
  c.strokeStyle = VC.INK; c.lineWidth = r * 0.08; c.beginPath(); c.arc(0, 0, r * 0.86, 0, 6.283); c.stroke();
  c.fillStyle = VC.INK; c.beginPath(); [[0.15, -0.65], [-0.35, 0.08], [0.0, 0.08], [-0.15, 0.65], [0.35, -0.1], [0.0, -0.1]].forEach(([u, v], i) => (i ? c.lineTo(u * r, v * r) : c.moveTo(u * r, v * r))); c.closePath(); c.fill();
  c.restore();
}
// an O2 bubble
function bubble30(c, x, y, r, col, s = 1) {
  if (s <= 0) return; c.save(); c.translate(x, y); c.scale(s, s); c.save(); shadow(c, 0.8); c.fillStyle = col; c.beginPath(); c.arc(0, 0, r, 0, 6.283); c.fill(); noShadow(c); c.restore();
  c.fillStyle = 'rgba(255,255,255,0.55)'; c.beginPath(); c.arc(-r * 0.35, -r * 0.35, r * 0.22, 0, 6.283); c.fill();
  c.font = `800 ${Math.round(r * 0.62)}px Montserrat`; c.fillStyle = VC.INK; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('O₂', 0, 3); c.restore();
}
function stampMark30(c, x, y, T, t, text, sub = '', rot = -0.2, col = VC.TERRA2, fs = 34) {
  if (T < t) return; const sa = T < t + 0.17 ? 1.5 : 1;
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(sa, sa); c.globalAlpha = 0.92; c.strokeStyle = col; c.lineWidth = 10; c.beginPath(); c.arc(0, 0, 130, 0, Math.PI * 2); c.stroke();
  c.lineWidth = 3; c.beginPath(); c.arc(0, 0, 108, 0, Math.PI * 2); c.stroke(); c.font = `900 ${fs}px Montserrat`; c.fillStyle = col; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.fillText(text, 0, sub ? -14 : 0); if (sub) { c.font = '800 22px Montserrat'; c.fillText(sub, 0, 30); } c.restore();
}
function source30(c, txt, x, y, s, alpha = 1) { strip(c, txt, x, y, { s, alpha, col: VC.PAPER, ink: VC.INK, font: '800 24px Montserrat', ls: '3px', rot: 0.02, padX: 22, padY: 12 }); }
// Kya baat hai! — a paper sunburst + confetti (no white flash)
function kyaBurst30(c, y, T, tk, tEnd, cy = 900) {
  if (T <= tk - 0.05) return; const a = inn(T, tk, 0.25) * (1 - inn(T, tEnd - 0.3, 0.6)); if (a <= 0) return;
  c.save(); c.globalAlpha = a; c.translate(540, y + cy); c.rotate(stp(T) * 0.25);
  for (let i = 0; i < 18; i++) { c.fillStyle = i % 2 ? VC.MUSTARD : VC.TERRA; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1500, (i / 18) * Math.PI * 2, ((i + 1) / 18) * Math.PI * 2); c.closePath(); c.fill(); }
  c.restore();
  strip(c, 'Kya baat hai!', 540, y + cy - 60, { font: 'italic 800 110px PlayfairI, Playfair', col: VC.PAPER, ink: VC.INK, s: pop(T, tk + 0.05, 0.3), rot: -0.04, padX: 50, padY: 30, ls: '0px', alpha: a });
  const r = rng(9); for (let i = 0; i < 40; i++) { const x = r() * W, sp = 300 + r() * 500, yy = y + 200 + ((stp(T) - tk) * sp + r() * 600) % 1500, col = [VC.PAPER, VC.SKY, VC.TERRA2, VC.CREAM][i % 4];
    paper(c, x, yy, 26 + r() * 20, 14 + r() * 10, col, { rot: r() * 6 + stp(T) * (r() - 0.5) * 4, seed: 100 + i, lift: 0.4, alpha: a }); }
}
// a paper neuron network: nodes + links; sparks travel along links (signals)
const NET30 = (() => { const r = rng(30), N = []; for (let i = 0; i < 11; i++) N.push([170 + r() * 680, 420 + r() * 520]); const L = [];
  N.forEach((p, i) => { const d = N.map((q, j) => [Math.hypot(q[0] - p[0], q[1] - p[1]), j]).sort((a, b) => a[0] - b[0]); [1, 2].forEach(k => { const j = d[k][1]; if (!L.some(([a, b]) => (a === j && b === i))) L.push([i, j]); }); }); return { N, L }; })();
function net30(c, y, T, t0, sig, s = 1) {
  if (s <= 0) return; const { N, L } = NET30;
  L.forEach(([a, b], k) => { const p = inn(T, t0 + k * 0.04, 0.4); if (p <= 0) return; const [x0, y0] = N[a], [x1, y1] = N[b];
    doodle(c, [[x0, y + y0], [x0 + (x1 - x0) * p, y + y0 + (y1 - y0) * p]], 1, VC.CREAM, 6, 0); });
  N.forEach(([x, yy], i) => { const sN = pop(T, t0 + i * 0.05, 0.3) * s; if (sN <= 0) return; c.save(); c.translate(x, y + yy); c.scale(sN, sN); c.save(); shadow(c, 1); c.fillStyle = i % 3 ? VC.SKY : PINK30; c.beginPath(); c.arc(0, 0, 30, 0, 6.283); c.fill(); noShadow(c); c.restore();
    c.fillStyle = VC.INK; c.beginPath(); c.arc(0, 0, 10, 0, 6.283); c.fill(); c.restore(); });
  if (T > sig) L.forEach(([a, b], k) => { const ph = ((stp(T) - sig) * 1.4 + k * 0.37) % 1, [x0, y0] = N[a], [x1, y1] = N[b], px = x0 + (x1 - x0) * ph, py = y + y0 + (y1 - y0) * ph;
    c.save(); c.fillStyle = '#FFE27A'; c.shadowColor = 'rgba(255,214,90,0.9)'; c.shadowBlur = 18; c.beginPath(); c.arc(px, py, 11, 0, 6.283); c.fill(); c.restore(); });
}
// a paper bathroom scale with a dial; v = needle value 0..1
function scale30(c, x, y, v, label, s = 1) {
  if (s <= 0) return; const a = VOX.air(s); c.save(); c.translate(x, y - a * 40); c.scale(s, s);
  paper(c, 0, 0, 300, 230, VC.PAPER, { seed: 341, rot: 0, lift: 1.3 });
  c.fillStyle = VC.INK; c.beginPath(); c.arc(0, -10, 80, Math.PI, 0); c.closePath(); c.fill();
  c.strokeStyle = VC.CREAM; c.lineWidth = 3; for (let i = 0; i <= 10; i++) { const an = Math.PI + i / 10 * Math.PI; c.beginPath(); c.moveTo(Math.cos(an) * 62, -10 + Math.sin(an) * 62); c.lineTo(Math.cos(an) * 76, -10 + Math.sin(an) * 76); c.stroke(); }
  const an = Math.PI + clamp(v) * Math.PI; c.strokeStyle = VC.TERRA; c.lineWidth = 6; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, -10); c.lineTo(Math.cos(an) * 66, -10 + Math.sin(an) * 66); c.stroke();
  c.font = '900 46px Montserrat'; c.fillStyle = VC.INK; c.textAlign = 'center'; c.fillText(label, 0, 72); c.restore();
}
// a paper mountain + sun + a wave: "new places"
function places30(c, x, y, T, t0) {
  const s1 = pop(T, t0, 0.35), s2 = pop(T, t0 + 0.25, 0.35), s3 = pop(T, t0 + 0.5, 0.35);
  if (s1 > 0) { c.save(); c.translate(x - 120, y); c.scale(s1, s1); shape30(c, [[-110, 60], [0, -110], [110, 60]], VC.SKY2, 1.1); shape30(c, [[-30, -64], [0, -110], [30, -64], [10, -54], [-10, -66]], VC.PAPER, 0.6); c.restore(); }
  if (s2 > 0) { c.save(); c.translate(x + 60, y - 70); c.scale(s2, s2); c.rotate(stp(T) * 0.5); c.save(); shadow(c, 1); c.fillStyle = VC.MUSTARD; c.beginPath(); c.arc(0, 0, 44, 0, 6.283); c.fill(); noShadow(c); c.restore();
    c.strokeStyle = VC.MUSTARD; c.lineWidth = 8; for (let i = 0; i < 8; i++) { const an = i / 8 * 6.283; c.beginPath(); c.moveTo(Math.cos(an) * 56, Math.sin(an) * 56); c.lineTo(Math.cos(an) * 74, Math.sin(an) * 74); c.stroke(); } c.restore(); }
  if (s3 > 0) { const pts = []; for (let i = 0; i <= 12; i++) pts.push([x - 20 + i * 18, y + 50 + Math.sin(i * 1.2 + stp(T) * 4) * 10]); c.save(); c.globalAlpha *= s3; doodle(c, pts, 1, VC.SKY, 9); c.restore(); }
}

// ---------- stations ----------
function st0(c, T, B) {   // "Your brain is just 2% of your body weight... but it eats up 20% of your body's energy! Why so hungry?"
  const y = SY(0), tk = B.itna1, out = 1 - inn(T, tk - 0.15, 0.3);
  if (out > 0) { c.save(); c.globalAlpha *= out;
    // two 10x10 grids: 2 squares of 100 (weight) vs 20 of 100 (energy)
    grid30(c, 300, y + 700, 26, 2, inn(T, B.do1, 0.4), PINK30D, pop(T, B.wazan1 - 0.2, 0.35), 'WEIGHT');
    glyph(c, '2%', 300, y + 440, 130, PINK30, { font: 'Playfair', weight: 800, s: pop(T, B.do1, 0.3), rot: -0.05 });
    grid30(c, 760, y + 700, 26, 20, inn(T, B.bees1, 1.0), '#FFC83D', pop(T, B.shareer1b - 0.1, 0.35), 'ENERGY');
    glyph(c, '20%', 760, y + 440, 130, '#FFC83D', { font: 'Playfair', weight: 800, s: pop(T, B.bees1, 0.3) * (1 + 0.04 * Math.sin(stp(T) * 8)), rot: 0.05 });
    if (T > B.do1 + 0.3) ring(c, 300 - 140, y + 700 + 140, 38, 34, inn(T, B.do1 + 0.3, 0.4), VC.TERRA, 7);
    strip(c, 'OF THE BODY', 530, y + 1010, { s: pop(T, B.shareer1), col: VC.CREAM, font: '800 32px Montserrat', ls: '4px', rot: -0.02 });
    brain30(c, 530, y + 1170, 0.55, pop(T, B.dimaag1, 0.35), { glow: inn(T, B.ener1, 0.5), munch: T > B.kha1 ? 1 : 0, T });
    c.restore(); }
  // "Why so hungry?" — the brain munching big, Bean shocked
  if (T > tk - 0.15) {
    head(c, 'Itna bhookha', 540, y + 470, { size: 110, italic: true, s: pop(T, tk, 0.35), rot: -0.03 });
    head(c, 'kyon?', 540, y + 590, { size: 110, italic: true, col: '#FFC83D', s: pop(T, B.kyon1, 0.3), rot: -0.03 });
    brain30(c, 520, y + 920, 1.15, pop(T, tk + 0.05, 0.35), { munch: 1, glow: 0.6 + 0.3 * Math.sin(stp(T) * 6), T });
    VOX.buddy(c, 840, y + 1160, 0.7, T, { pose: 'shock', at: B.bhookha1, out: B.st[1] - 0.3, look: [520, y + 920], seed: 1 });
  }
}
function st1(c, T, B) {   // "Think: a 70-kilo person's brain is only about one and a half kilos... yet one in every five units of energy goes to the brain alone!"
  const y = SY(1), out = 1 - inn(T, B.par2 - 0.2, 0.35);
  if (out > 0) { c.save(); c.globalAlpha *= out;
    head(c, 'Socho...', 540, y + 440, { size: 96, italic: true, s: pop(T, SHOT(2).vStart, 0.35), rot: -0.03 });
    scale30(c, 290, y + 700, smo(T, B.kilo2, 0.8) * 0.7, '70 KG', pop(T, B.sattar2, 0.35));
    strip(c, 'THE WHOLE BODY', 290, y + 860, { s: pop(T, B.insaan2), col: VC.SKY, font: '800 28px Montserrat', ls: '3px', rot: 0.03 });
    const pr = print(c, 'brain', 700, y + 760, 380, T, B.dimaag2, { rot: 0.04, focus: [0.5, 0.45], push: 0.12, dur: 5, s: pop(T, B.dimaag2, 0.4), cap: 'Brain model · Edeh Sophia / Wikimedia · CC0' });
    if (pr) { strip(c, '~1.4 KG', 700, y + 1010, { s: pop(T, B.dedh2, 0.3) * (1 + 0.04 * Math.sin(stp(T) * 7)), col: VC.TERRA, ink: VC.PAPER, font: '900 64px Playfair', ls: '0px', rot: -0.04, padX: 34, padY: 16 });
      strip(c, '= ONLY 2%', 700, y + 1110, { s: pop(T, B.aaspaas2), col: VC.CREAM, font: '800 30px Montserrat', ls: '3px', rot: 0.03 }); }
    VOX.buddy(c, 160, y + 1150, 0.55, T, { pose: 'point', at: B.dimaag2 + 0.2, out: B.par2 - 0.2, target: [700, y + 760], look: [700, y + 760], seed: 6 });
    c.restore(); }
  // five energy tokens; on "one" the first one lifts out and flies into the brain
  if (T > B.par2 - 0.2) {
    head(c, '1 out of every 5', 540, y + 450, { size: 84, italic: true, s: pop(T, B.har2, 0.35), rot: -0.03 });
    strip(c, 'UNITS OF ENERGY', 540, y + 560, { s: pop(T, B.ener2), col: '#FFC83D', font: '900 34px Montserrat', ls: '4px', rot: 0.02 });
    const fly = smo(T, B.ek2, 0.9);
    for (let i = 0; i < 5; i++) { const bx = 220 + i * 150, by = y + 740 + Math.sin(stp(T) * 3 + i) * 6;
      if (i === 0) { const fx = lerp(bx, 540, fly), fy = lerp(by, y + 1040, fly) - Math.sin(fly * Math.PI) * 160; bolt30(c, fx, fy, 56 * (1 - 0.4 * fly), pop(T, B.paanch2 + i * 0.07, 0.3), VC.TERRA); }
      else bolt30(c, bx, by, 56, pop(T, B.paanch2 + i * 0.07, 0.3)); }
    brain30(c, 540, y + 1060, 0.6, pop(T, B.ek2 - 0.2, 0.35), { glow: inn(T, B.ek2 + 0.8, 0.4), munch: T > B.akele2 ? 1 : 0, T });
    strip(c, 'BRAIN ALONE!', 780, y + 1180, { s: pop(T, B.akele2, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 40px Montserrat', ls: '3px', rot: -0.05 });
    source30(c, 'SOURCE: HARVARD BIONUMBERS', 320, y + 1230, pop(T, B.hisse2));
    VOX.buddy(c, 200, y + 1080, 0.5, T, { pose: 'shock', at: B.ek2 + 0.4, out: B.st[2] - 0.3, look: [540, y + 1060], seed: 3 });
  }
}
function st2(c, T, B) {   // "And where does that energy go? Billions of neurons keep signalling each other... a big share of the energy goes into that!"
  const y = SY(2), t0 = B.st[2], tA = B.arbon3;
  head(c, 'Kahaan jaati hai?', 540, y + 470, { size: 96, italic: true, s: pop(T, B.ener3, 0.35), rot: -0.03, alpha: 1 - inn(T, tA - 0.2, 0.3) });
  bolt30(c, 540, y + 700, 80, pop(T, SHOT(3).vStart + 0.1, 0.35) * (1 - inn(T, tA - 0.2, 0.3)));
  if (T < tA + 0.2) { const q = inn(T, B.kahan3, 0.4); doodle(c, [[620, y + 690], [700, y + 640], [780, y + 700]], q, VC.CREAM, 7); glyph(c, '?', 830, y + 720, 120, '#FFC83D', { s: pop(T, B.kahan3, 0.3) * (1 - inn(T, tA - 0.2, 0.3)), rot: 0.1 }); }
  // the real neurons (NASA), then a paper network with sparks running along it
  const oP = 1 - inn(T, B.signal3 - 0.15, 0.35);
  if (T > tA - 0.05 && oP > 0) { const pr = print(c, 'neurons', 540, y + 760, 700, T, tA, { rot: -0.025, focus: [0.45, 0.5], push: 0.2, dur: 4, s: pop(T, tA, 0.4) * oP, cap: 'Neurons growing in a dish, fluorescence microscope · NASA/JSC · public domain' });
    if (pr && oP > 0.5) { ring(c, 470, y + 700, 90, 70, inn(T, B.neuron3 + 0.1, 0.5), '#FFC83D', 8); vxArrow30(c, 260, y + 520, 400, y + 650, inn(T, B.neuron3 + 0.3, 0.5), VC.CREAM, 7);
      strip(c, 'A NEURON', 250, y + 480, { s: pop(T, B.neuron3 + 0.3), col: '#FFC83D', font: '900 32px Montserrat', ls: '4px', rot: -0.04 }); } }
  if (T > tA) strip(c, '~86 BILLION NEURONS', 540, y + 1080, { s: pop(T, B.lagaataar3, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 42px Montserrat', ls: '2px', rot: -0.03 });
  if (T > B.signal3 - 0.2) { net30(c, y - 20, T, B.signal3 - 0.15, B.bhejte3, 1);
    strip(c, 'SIGNALS', 540, y + 360, { s: pop(T, B.signal3, 0.3), col: '#FFC83D', font: '900 40px Montserrat', ls: '6px', rot: 0.03 }); }
  if (T > B.ener3b - 0.1) { strip(c, 'BIG SHARE OF THE ENERGY', 540, y + 1170, { s: pop(T, B.bada3, 0.3), col: '#FFC83D', font: '900 38px Montserrat', ls: '2px', rot: 0.02 });
    for (let i = 0; i < 3; i++) bolt30(c, 290 + i * 70, y + 1000 + Math.sin(stp(T) * 4 + i) * 8, 30, pop(T, B.ener3b + i * 0.1, 0.3)); }
  source30(c, 'ATTWELL & LAUGHLIN 2001 · AZEVEDO 2009', 540, y + 1250, pop(T, B.kharch3));
  VOX.buddy(c, 880, y + 1110, 0.5, T, { pose: T < tA ? 'idle' : 'point', at: SHOT(3).vStart + 0.3, out: B.st[3] - 0.3, target: [540, y + 760], look: [540, y + 760], seed: 7 });
}
function st3(c, T, B) {   // "And when you're resting? Even then, about 20% of the body's oxygen goes to the brain alone! Kya baat hai!"
  const y = SY(3), tk = B.kya, tT = B.tab4b, out1 = 1 - inn(T, tT - 0.2, 0.35);
  // resting: a paper couch, Bean lying back, zZz; the brain over it keeps glowing
  if (out1 > 0) { c.save(); c.globalAlpha *= out1;
    head(c, 'Aaraam karte hue?', 540, y + 470, { size: 92, italic: true, s: pop(T, B.aaraam4, 0.35), rot: -0.03 });
    const sC = pop(T, SHOT(4).vStart + 0.1, 0.4);
    if (sC > 0) { c.save(); c.translate(540, y + 1050); c.scale(sC, sC); shape30(c, [[-300, -60], [300, -60], [300, 80], [-300, 80]], VC.TERRA2, 1.2); shape30(c, [[-340, -140], [-260, -140], [-260, 100], [-340, 100]], VC.TERRA, 1.2); shape30(c, [[260, -100], [340, -100], [340, 100], [260, 100]], VC.TERRA, 1.2); c.restore(); }
    VOX.buddy(c, 470, y + 980, 0.7, T, { pose: 'idle', at: SHOT(4).vStart + 0.3, look: [540, y + 700], seed: 12 });
    for (let i = 0; i < 3; i++) { const p = ((stp(T) - B.aaraam4) * 0.6 + i / 3) % 1; if (T > B.aaraam4) head(c, 'z', 640 + p * 120 + i * 10, y + 880 - p * 200, { size: 50 + i * 14, italic: true, col: VC.CREAM, alpha: Math.sin(p * Math.PI) }); }
    brain30(c, 760, y + 700, 0.45, pop(T, B.tab4, 0.35), { glow: 0.5 + 0.4 * Math.sin(stp(T) * 5), T });
    strip(c, 'STILL WORKING!', 760, y + 560, { s: pop(T, B.bhi4, 0.3), col: '#FFC83D', font: '900 34px Montserrat', ls: '3px', rot: 0.04 });
    c.restore(); }
  // oxygen: 10 bubbles, 2 of them float into the brain (20%)
  if (T > tT - 0.1 && T < tk + 0.2) { const o2 = 1 - inn(T, tk - 0.1, 0.25); c.save(); c.globalAlpha *= o2;
    head(c, 'Body ki oxygen', 540, y + 440, { size: 88, italic: true, s: pop(T, B.shareer4, 0.35), rot: -0.03 });
    brain30(c, 760, y + 900, 0.7, pop(T, tT, 0.35), { glow: inn(T, B.dimaag4, 0.5), T });
    const fly = smo(T, B.akela4, 0.9);
    for (let i = 0; i < 10; i++) { const bx = 160 + (i % 5) * 95, by = y + 680 + Math.floor(i / 5) * 110 + Math.sin(stp(T) * 2.5 + i) * 8, tgt = i < 2;
      const x = tgt ? lerp(bx, 720 + i * 70, fly) : bx, yy = tgt ? lerp(by, y + 880, fly) - Math.sin(fly * Math.PI) * 120 : by;
      bubble30(c, x, yy, 40, tgt ? '#FFC83D' : VC.SKY, pop(T, B.shareer4 + i * 0.05, 0.3) * (tgt ? 1 - 0.35 * fly : 1)); }
    glyph(c, '20%', 360, y + 1050, 150, '#FFC83D', { font: 'Playfair', weight: 800, s: pop(T, B.bees4, 0.3), rot: -0.05 });
    strip(c, 'OF THE OXYGEN', 360, y + 1160, { s: pop(T, B.oxygen4, 0.3), col: VC.SKY, font: '900 34px Montserrat', ls: '3px', rot: 0.03 });
    source30(c, 'SOURCE: BASIC NEUROCHEMISTRY (NCBI) · SMITHSONIAN', 540, y + 1250, pop(T, B.oxygen4 + 0.3));
    c.restore(); }
  kyaBurst30(c, y, T, tk, B.st[4], 900);
  VOX.buddy(c, 800, y + 1180, 0.85, T, { pose: 'cheer', at: tk + 0.1, out: B.st[4] - 0.3, look: [540, y + 840], seed: 2 });
}
function st4(c, T, B) {   // "Scientists say this big brain helped our ancestors survive in new places... but running it takes a lot more food!"
  const y = SY(4), tP = B.par5, out = 1 - inn(T, tP - 0.2, 0.35);
  if (out > 0) { c.save(); c.globalAlpha *= out;
    head(c, 'Scientists kehte hain', 540, y + 440, { size: 80, italic: true, s: pop(T, SHOT(5).vStart, 0.35), rot: -0.03 });
    brain30(c, 270, y + 650, 0.5, pop(T, B.bade5, 0.35), { glow: 0.4, T });
    strip(c, 'BIG BRAIN', 270, y + 790, { s: pop(T, B.dimaag5, 0.3), col: PINK30, font: '900 32px Montserrat', ls: '3px', rot: -0.04 });
    const pr = print(c, 'skull', 650, y + 760, 380, T, B.poorvaj5, { rot: 0.03, focus: [0.5, 0.45], push: 0.15, dur: 5, s: pop(T, B.poorvaj5, 0.4), cap: 'Homo erectus skull (cast) · Rept0n1x / Wikimedia · CC BY-SA 3.0' });
    if (pr) strip(c, 'AN EARLY HUMAN', 650, y + 540, { s: pop(T, B.poorvaj5 + 0.3), col: '#FFC83D', font: '900 32px Montserrat', ls: '3px', rot: 0.03 });
    vxArrow30(c, 380, y + 650, 470, y + 700, inn(T, B.poorvaj5 + 0.4, 0.5), VC.CREAM, 7);
    places30(c, 300, y + 1030, T, B.nai5);
    strip(c, 'NEW PLACES', 300, y + 1150, { s: pop(T, B.jagah5, 0.3), col: VC.SKY, font: '900 34px Montserrat', ls: '3px', rot: -0.03 });
    source30(c, 'SOURCE: SMITHSONIAN HUMAN ORIGINS', 600, y + 1240, pop(T, B.madad5));
    VOX.buddy(c, 880, y + 1110, 0.5, T, { pose: 'point', at: B.poorvaj5 + 0.3, out: tP - 0.2, target: [650, y + 760], look: [650, y + 760], seed: 8 });
    c.restore(); }
  // "...but running it takes a lot more food!" — a real thali, the brain munching, MORE FOOD!
  if (T > tP - 0.2) {
    head(c, 'Par chalaane ke liye...', 540, y + 440, { size: 76, italic: true, s: pop(T, B.chalane5, 0.35), rot: -0.03 });
    const pr = print(c, 'meal', 540, y + 760, 620, T, B.chalane5 + 0.2, { rot: -0.03, focus: [0.5, 0.55], push: 0.15, dur: 5, s: pop(T, B.chalane5 + 0.2, 0.4), cap: 'A vegetarian Andhra meal · PriyaBooks / Wikimedia · CC BY 2.0' });
    if (pr) ring(c, 560, y + 790, 200, 150, inn(T, B.khana5, 0.5), '#FFC83D', 9);
    strip(c, 'MORE FOOD!', 540, y + 1070, { s: pop(T, B.zyada5, 0.3) * (1 + 0.04 * Math.sin(stp(T) * 8)), col: VC.TERRA, ink: VC.PAPER, font: 'italic 800 84px PlayfairI, Playfair', ls: '0px', rot: 0.04, padX: 40, padY: 18 });
    brain30(c, 230, y + 1110, 0.42, pop(T, B.khana5, 0.35), { munch: 1, T });
    VOX.buddy(c, 860, y + 1150, 0.55, T, { pose: 'hold', at: B.khana5 + 0.2, out: B.st[5] - 0.3, look: [540, y + 760], seed: 9 });
  }
}
function st5(c, T, B) {   // "So next time someone says 'don't eat my brain'... say: the brain itself is a big eater!"
  const y = SY(5), tb = B.bolna6, out = 1 - inn(T, tb - 0.2, 0.35);
  if (out > 0) { c.save(); c.globalAlpha *= out;
    const sB = pop(T, B.agli6, 0.4); paper(c, 540, y + 640, 800, 280, VC.PAPER, { seed: 351, rot: -0.03, s: sB, lift: 1.4 });
    if (sB > 0) shape30(c, [[320, y + 770], [270, y + 870], [400, y + 775]], VC.PAPER, 1.0);   // speech-bubble tail
    if (sB > 0) head(c, '"Dimaag mat', 540, y + 630, { size: 86, italic: true, col: VC.INK, s: sB, rot: -0.03 });
    head(c, 'khaao!"', 540, y + 730, { size: 86, italic: true, col: VC.TERRA2, s: pop(T, B.mat6, 0.3), rot: -0.03 });
    stampMark30(c, 760, y + 1030, T, B.khao6, "DON'T", 'EAT MY BRAIN', 0.2, VC.TERRA2, 44);
    VOX.buddy(c, 300, y + 1080, 0.85, T, { pose: 'wave', at: B.agli6 + 0.3, out: tb - 0.2, look: [540, y + 640], seed: 5 });
    c.restore(); }
  if (T > tb - 0.1) {
    head(c, 'Dimaag khud', 540, y + 470, { size: 100, italic: true, s: pop(T, B.dimaag6b, 0.35), rot: -0.03 });
    strip(c, 'BADA KHAAU HAI!', 540, y + 600, { s: pop(T, B.khaau6, 0.3) * (1 + 0.03 * Math.sin(stp(T) * 8)), col: VC.TERRA, ink: VC.PAPER, font: 'italic 800 80px PlayfairI, Playfair', ls: '0px', rot: 0.04, padX: 40, padY: 18 });
    brain30(c, 500, y + 920, 1.05, pop(T, tb, 0.35), { munch: 1, glow: 0.5, T });
    for (let i = 0; i < 4; i++) { const p = ((stp(T) - tb) * 0.8 + i / 4) % 1; bolt30(c, 900 - p * 360, y + 760 + i * 70 + Math.sin(p * 6) * 20, 34, T > tb ? 1 - p * 0.6 : 0); }
    VOX.buddy(c, 820, y + 1190, 0.7, T, { pose: 'cheer', at: B.khaau6, out: B.st[6] - 0.3, look: [500, y + 920], seed: 4 });
  }
}
function st6(c, T, B) { VOX.endCard(c, T, SY(6), B.st[6]); }   // end card: Bean holds up FOLLOW / SUBSCRIBE

const STATIONS = [st0, st1, st2, st3, st4, st5, st6];

const SHOTS = VOX.reel({
  photos: { brain: 'proof_brain.jpg', neurons: 'proof_neurons.jpg', skull: 'proof_skull.jpg', meal: 'proof_meal.jpg' },
  tagText: 'KYA BAAT FACTS',
  theme: 'MIND',
  // every cue is a SPOKEN WORD (timeline words from build_voice.py)
  beats: () => { const w = VOX.word; return {
    dimaag1: w(1, 'दिमाग़'), wazan1: w(1, 'वज़न'), do1: w(1, 'दो'), shareer1: w(1, 'शरीर'), shareer1b: w(1, 'शरीर', 2), bees1: w(1, 'बीस'), ener1: w(1, 'एनर्जी'), kha1: w(1, 'खा'), itna1: SENT(1, 2), bhookha1: w(1, 'भूखा'), kyon1: w(1, 'क्यों?'),
    sattar2: w(2, 'सत्तर'), kilo2: w(2, 'किलो'), insaan2: w(2, 'इंसान'), dimaag2: w(2, 'दिमाग़,'), dedh2: w(2, 'डेढ़'), aaspaas2: w(2, 'आसपास...'), par2: w(2, 'पर'), har2: w(2, 'हर'), paanch2: w(2, 'पाँच'), ener2: w(2, 'एनर्जी'), ek2: w(2, 'एक,'), akele2: w(2, 'अकेले'), hisse2: w(2, 'हिस्से!'),
    ener3: w(3, 'एनर्जी'), kahan3: w(3, 'कहाँ?'), arbon3: w(3, 'अरबों'), neuron3: w(3, 'न्यूरॉन'), lagaataar3: w(3, 'लगातार'), signal3: w(3, 'सिग्नल'), bhejte3: w(3, 'भेजते'), ener3b: w(3, 'एनर्जी', 2), bada3: w(3, 'बड़ा'), kharch3: w(3, 'खर्च'),
    aaraam4: w(4, 'आराम'), tab4: w(4, 'तब'), bhi4: w(4, 'भी?'), tab4b: w(4, 'तब', 2), shareer4: w(4, 'शरीर'), bees4: w(4, 'बीस'), oxygen4: w(4, 'ऑक्सीजन,'), akela4: w(4, 'अकेला'), dimaag4: w(4, 'दिमाग़'), kya: w(4, 'क्या'),
    bade5: w(5, 'बड़े'), dimaag5: w(5, 'दिमाग़'), poorvaj5: w(5, 'पूर्वजों'), nai5: w(5, 'नई-नई'), jagah5: w(5, 'जगहों'), madad5: w(5, 'मदद'), par5: w(5, 'पर'), chalane5: w(5, 'चलाने'), khana5: w(5, 'खाना'), zyada5: w(5, 'ज़्यादा'),
    agli6: w(6, 'अगली'), mat6: w(6, 'मत'), khao6: w(6, 'खाओ...'), bolna6: w(6, 'बोलना:'), dimaag6b: w(6, 'दिमाग़', 2), khaau6: w(6, 'खाऊ') }; },
  stations: STATIONS,
  // camera push-ins: [time, x, station, y at frame centre (station-relative), zoom]
  focus: (B, add) => { const s = B.st;
    add(s[0], 540, 0, 860, 1.0); add(B.bees1, 600, 0, 800, 1.04); add(B.kha1, 540, 0, 980, 1.04); add(B.itna1, 540, 0, 820, 1.0); add(B.kyon1, 520, 0, 880, 1.05);
    add(s[1], 540, 1, 820, 1.0); add(B.dimaag2, 620, 1, 840, 1.05); add(B.dedh2, 660, 1, 900, 1.07); add(B.par2, 540, 1, 860, 1.0); add(B.ek2, 540, 1, 960, 1.05);
    add(s[2], 540, 2, 760, 1.03); add(B.arbon3, 520, 2, 800, 1.05); add(B.signal3, 540, 2, 760, 1.0); add(B.bada3, 540, 2, 960, 1.04);
    add(s[3], 540, 3, 860, 1.0); add(B.bhi4, 640, 3, 760, 1.05); add(B.tab4b, 540, 3, 860, 1.0); add(B.bees4, 460, 3, 960, 1.05); add(B.kya, 540, 3, 900, 1.04);
    add(s[4], 540, 4, 800, 1.0); add(B.poorvaj5, 620, 4, 780, 1.05); add(B.nai5, 420, 4, 960, 1.04); add(B.par5, 540, 4, 820, 1.0); add(B.zyada5, 540, 4, 900, 1.05);
    add(s[5], 540, 5, 820, 1.0); add(B.khao6, 640, 5, 900, 1.04); add(B.bolna6, 540, 5, 820, 1.0); add(B.khaau6, 520, 5, 780, 1.05);
    add(s[6], 540, 6, 960, 1.0); },
  // frame 1: the claim on a paper sheet (Bean pops up shocked); it tears open, and closes again on the last frame (loop)
  hook: { tear: true, kicker: 'YOUR BRAIN: ONLY 2% OF YOUR WEIGHT', claim: ['but it eats', '20% of your energy!'], size: 104 },
  loop: true,
  capKeys: ['hungry?', 'eater!', 'alone!'],
  capAnchors: {
    1: [['brain', 'दिमाग़'], ['weight...', 'वज़न'], ['but', 'पर'], ['20%', 'बीस'], ['energy!', 'एनर्जी'], ['Why', 'इतना'], ['hungry?', 'भूखा']],
    2: [['Think', 'सोचो,'], ['70-kilo', 'सत्तर'], ['brain', 'दिमाग़,'], ['one', 'डेढ़'], ['kilos...', 'आसपास...'], ['yet', 'पर'], ['every', 'हर'], ['five', 'पाँच'], ['energy', 'एनर्जी'], ['brain', 'दिमाग़'], ['alone!', 'हिस्से!']],
    3: [['where', 'कहाँ?'], ['Billions', 'अरबों'], ['neurons', 'न्यूरॉन'], ['signals...', 'सिग्नल'], ['big', 'बड़ा'], ['share', 'हिस्सा'], ['that!', 'खर्च']],
    4: [['resting?', 'आराम'], ['Even', 'तब'], ['brain', 'अकेला'], ['about', 'करीब'], ['20%', 'बीस'], ['oxygen!', 'ऑक्सीजन,'], ['Kya', 'क्या'], ['baat', 'बात'], ['hai!', 'है!']],
    5: [['Scientists', 'वैज्ञानिक'], ['big', 'बड़े'], ['brain', 'दिमाग़'], ['ancestors', 'पूर्वजों'], ['survive', 'जीने'], ['but', 'पर'], ['running', 'चलाने'], ['more', 'ज़्यादा'], ['food!', 'चाहिए!']],
    6: [['So', 'तो'], ['next', 'अगली'], ["'don't", 'दिमाग़'], ['say:', 'बोलना:'], ['brain', 'दिमाग़'], ['itself', 'ख़ुद'], ['big', 'बड़ा'], ['eater!', 'खाऊ']],
  },
  punches: B => [[B.bees1, 0.04], [B.kyon1, 0.04], [B.dedh2, 0.04], [B.ek2 + 0.8, 0.05], [B.signal3, 0.035], [B.bees4, 0.05], [B.kya, 0.06], [B.zyada5, 0.04], [B.khao6, 0.04], [B.khaau6, 0.05]],
  sounds: B => [[B.bees1, 'hit', { g: 0.6 }], [B.kyon1, 'hit', { g: 0.5 }], [B.ek2, 'whoosh2'], [B.ek2 + 0.85, 'hit', { g: 0.5 }], [B.signal3, 'riser', { g: 0.5 }],
    [B.akela4, 'whoosh2'], [B.kya - 0.9, 'riser'], [B.kya, 'hit'], [B.kya, 'kyaburst'], [B.zyada5, 'hit', { g: 0.5 }], [B.khao6, 'stamp'], [B.khaau6, 'hit', { g: 0.6 }], [B.st[6], 'sting', { g: 0.6 }]],
  // collage blocks on the desk (far, soft focus) and out-of-focus scraps passing the lens (near)
  blocks: [[820, 600, 520, 1100, 'TERRA', 0.12], [180, 1500, 460, 700, 'CREAM', -0.08], [40, 2700, 340, 1100, 'SKY', -0.06], [900, 3500, 420, 600, 'MUSTARD', 0.09],
    [860, 4600, 560, 1000, 'TERRA', 0.07], [50, 6300, 320, 1200, 'SKY', -0.05], [900, 8300, 480, 1100, 'CREAM', 0.1], [200, 9500, 420, 700, 'TERRA', -0.12], [880, 10600, 520, 1000, 'SKY', 0.08], [160, 12300, 500, 900, 'MUSTARD', -0.09]],
  near: [[-60, 900, 260, 520, 'TERRA', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [-80, 3900, 300, 480, 'CREAM', -0.25], [1150, 5200, 260, 560, 'MUSTARD', 0.18],
    [-70, 6700, 280, 600, 'CREAM', 0.12], [1140, 8000, 300, 520, 'TERRA', -0.2], [-60, 9300, 260, 560, 'MUSTARD', 0.22], [1150, 10700, 280, 480, 'CREAM', -0.12], [-80, 12000, 300, 600, 'TERRA', 0.16]],
  // cover (art-only frame, thumbnail "plain": true); Instagram grid crop = centre 1080 x 1440, so words stay between y 300 and 1600
  cover: c => VOX.coverCard(c, { claim: ['2% vazan,', '20% energy!'], sub: 'DIMAAG KA KHEL', bean: 'shock',
    art: c => { brain30(c, 470, 1040, 1.3, 1, { munch: 1, glow: 0.8, T: 0.1 }); bolt30(c, 800, 900, 60); bolt30(c, 850, 1060, 46); bolt30(c, 760, 1180, 40); } }),
});
function buildScenes() { return VOX.load(); }
