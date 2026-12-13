// ===== R033 · Sirf 23 log, aur 50% chance ki do ka birthday same! — VOX CUT on the shared VOX kit (engine/art/vox.js) =====
// One continuous paper world on the Numbers Ka Jaadu desk (slate). Built on CONTENT_FRAMEWORK.md: contrast hook (just 23 people vs 365 days,
// 50% chance), proof (2014 World Cup: 32 squads of 23, 16 with a shared birthday), yardstick (your class of 40 → 89%), reveal (everyone vs
// everyone: 253 pairs → Kya baat hai!), twist on YOU (your own birthday needs 253 people), second twist (70 → 99.9%, 100% only at 367),
// one comment ask, loop back to "just 23 people, half a chance".
// Real visuals: birthday cake (CC BY-SA 3.0 IT), the Maracanã during the 2014 World Cup (CC0), an empty classroom in West Bengal (CC BY-SA 4.0).
// Every beat is cued on a spoken word (timeline words from build_voice.py).
const KB_SAFE = true;
const KB_MOTION = false;                                  // the kit has its own camera (push-ins, punches, glides): no series camera / wipes
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const { C: VC, SY, stp, pop, inn, smo, SHOT, SENT, paper, strip, head, marker, doodle, ring, tape, credit, glyph, print, shadow, noShadow } = VOX;
const vxArrow33 = VOX.arrowTo;
const CAKE33 = '#FF8FB1', PITCH33 = '#3E9B54', SLATE33 = '#5C7A8C';
const PEEP33 = ['#E3B04B', '#8EC3E6', '#D9714F', '#F1EADD', '#2E8B57', '#F08A2C', '#5E9CC8', '#B9B3A6'];

// ---------- small cut-paper pieces for this reel ----------
function disc33(c, x, y, r, col, lift = 1) { c.save(); shadow(c, lift); c.fillStyle = col; c.beginPath(); c.arc(x, y, r, 0, 6.283); c.fill(); noShadow(c);
  c.save(); c.beginPath(); c.arc(x, y, r, 0, 6.283); c.clip(); c.globalAlpha = 0.35; c.globalCompositeOperation = 'multiply'; c.drawImage(VOX.texture(), x - r, y - r, r * 2, r * 2); c.restore(); c.restore(); }
function shape33(c, pts, col, lift = 1) {
  const P = new Path2D(); pts.forEach(([x, y], i) => (i ? P.lineTo(x, y) : P.moveTo(x, y))); P.closePath();
  c.save(); shadow(c, lift); c.fillStyle = col; c.fill(P); noShadow(c);
  c.save(); c.clip(P); c.globalAlpha = 0.4; c.globalCompositeOperation = 'multiply'; c.drawImage(VOX.texture(), -600, -600, 1200, 1200); c.restore();
  c.strokeStyle = 'rgba(255,255,255,0.35)'; c.lineWidth = 3; c.stroke(P); c.restore();
}
// a little paper person (head + shoulders); `hi` lifts it and gives it a party hat
function peep33(c, x, y, r, col, s = 1, hi = 0, T = 0, seed = 0) {
  if (s <= 0) return; const b = hi ? Math.abs(Math.sin(stp(T) * 7 + seed)) * r * 0.5 : Math.sin(stp(T) * 2.4 + seed) * r * 0.06;
  c.save(); c.translate(x, y - b); c.scale(s, s);
  shape33(c, [[-r * 1.05, r * 1.9], [-r * 0.9, r * 1.05], [0, r * 0.8], [r * 0.9, r * 1.05], [r * 1.05, r * 1.9]], col, 0.6);
  disc33(c, 0, 0, r * 0.72, '#F2C89B', 0.5);
  c.fillStyle = VC.INK; c.beginPath(); c.arc(-r * 0.25, -r * 0.02, r * 0.09, 0, 6.283); c.arc(r * 0.25, -r * 0.02, r * 0.09, 0, 6.283); c.fill();
  if (hi) { shape33(c, [[-r * 0.45, -r * 0.55], [r * 0.45, -r * 0.55], [0, -r * 1.6]], CAKE33, 0.5); disc33(c, 0, -r * 1.62, r * 0.16, VC.MUSTARD, 0.2); }
  c.restore();
}
// positions of n people in a loose grid
function grid33(n, cols, x0, y0, dx, dy) { const out = []; for (let i = 0; i < n; i++) out.push([x0 + (i % cols) * dx + ((Math.floor(i / cols) % 2) ? dx / 2 : 0), y0 + Math.floor(i / cols) * dy]); return out; }
// a cut-paper tick badge
function badge33(c, x, y, ok, s = 1, r = 46) {
  if (s <= 0) return; c.save(); c.translate(x, y); c.scale(s, s); disc33(c, 0, 0, r, ok ? VC.GREEN : VC.TERRA2, 1.1);
  c.strokeStyle = VC.PAPER; c.lineWidth = r * 0.2; c.lineCap = 'round'; c.lineJoin = 'round'; c.beginPath();
  if (ok) { c.moveTo(-r * 0.42, 0); c.lineTo(-r * 0.1, r * 0.32); c.lineTo(r * 0.45, -r * 0.35); } else { c.moveTo(-r * 0.36, -r * 0.36); c.lineTo(r * 0.36, r * 0.36); c.moveTo(r * 0.36, -r * 0.36); c.lineTo(-r * 0.36, r * 0.36); }
  c.stroke(); c.restore();
}
// a paper cake icon (pink tier + candle)
function cake33(c, x, y, w, s = 1, T = 0) {
  if (s <= 0) return; c.save(); c.translate(x, y); c.scale(s, s);
  shape33(c, [[-w / 2, 0], [w / 2, 0], [w / 2, w * 0.45], [-w / 2, w * 0.45]], CAKE33, 0.8);
  shape33(c, [[-w / 2, 0], [w / 2, 0], [w / 2, w * 0.1], [-w / 2, w * 0.1]], VC.PAPER, 0.3);
  shape33(c, [[-w * 0.05, -w * 0.32], [w * 0.05, -w * 0.32], [w * 0.05, 0], [-w * 0.05, 0]], VC.SKY, 0.3);
  const f = 1 + 0.15 * Math.sin(stp(T) * 14); c.save(); c.fillStyle = VC.SAFFRON; c.beginPath(); c.ellipse(0, -w * 0.42, w * 0.06, w * 0.11 * f, 0, 0, 6.283); c.fill(); c.restore();
  c.restore();
}
// a paper calendar sheet: a grid of `n` day squares, `lit` of them coloured
function calendar33(c, x, y, cols, n, cell, s = 1, lit = 0, litCol = VC.TERRA) {
  if (s <= 0) return; const rows = Math.ceil(n / cols), G = 3, w = cols * (cell + G) + 40, h = rows * (cell + G) + 110;
  c.save(); c.translate(x, y); c.scale(s, s);
  paper(c, 0, 0, w, h, VC.PAPER, { seed: 331, rot: 0, lift: 1.3 });
  c.fillStyle = VC.TERRA2; c.fillRect(-w / 2, -h / 2, w, 70);
  for (let i = 0; i < n; i++) { const cx = -w / 2 + 20 + (i % cols) * (cell + G), cy = -h / 2 + 90 + Math.floor(i / cols) * (cell + G); c.fillStyle = i < lit ? litCol : '#DCD3C2'; c.fillRect(cx, cy, cell, cell); }
  c.restore();
}
function stampMark33(c, x, y, T, t, text, sub = '', rot = -0.2, col = VC.TERRA2, fs = 34) {
  if (T < t) return; const sa = T < t + 0.17 ? 1.5 : 1;
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(sa, sa); c.globalAlpha = 0.92; c.strokeStyle = col; c.lineWidth = 10; c.beginPath(); c.arc(0, 0, 130, 0, Math.PI * 2); c.stroke();
  c.lineWidth = 3; c.beginPath(); c.arc(0, 0, 108, 0, Math.PI * 2); c.stroke(); c.font = `900 ${fs}px Montserrat`; c.fillStyle = col; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.fillText(text, 0, sub ? -14 : 0); if (sub) { c.font = '800 22px Montserrat'; c.fillText(sub, 0, 30); } c.restore();
}
function source33(c, txt, x, y, s, alpha = 1) { strip(c, txt, x, y, { s, alpha, col: VC.PAPER, ink: VC.INK, font: '800 24px Montserrat', ls: '3px', rot: 0.02, padX: 22, padY: 12 }); }
// a paper meter bar filling to `v` (0-1) with a big % label
function meter33(c, x, y, w, h, v, p, col, s = 1) {
  if (s <= 0) return; c.save(); c.translate(x, y); c.scale(s, s);
  paper(c, 0, 0, w + 30, h + 30, VC.PAPER, { seed: 332, rot: 0, lift: 1.1 }); c.fillStyle = '#DCD3C2'; c.fillRect(-w / 2, -h / 2, w, h);
  c.fillStyle = col; c.fillRect(-w / 2, -h / 2, w * v * p, h); c.restore();
}
// Kya baat hai! — a paper sunburst + confetti (no white flash)
function kyaBurst33(c, y, T, tk, tEnd, cy = 900) {
  if (T <= tk - 0.05) return; const a = inn(T, tk, 0.25) * (1 - inn(T, tEnd - 0.3, 0.6)); if (a <= 0) return;
  c.save(); c.globalAlpha = a; c.translate(540, y + cy); c.rotate(stp(T) * 0.25);
  for (let i = 0; i < 18; i++) { c.fillStyle = i % 2 ? VC.MUSTARD : CAKE33; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1500, (i / 18) * Math.PI * 2, ((i + 1) / 18) * Math.PI * 2); c.closePath(); c.fill(); }
  c.restore();
  strip(c, 'Kya baat hai!', 540, y + cy - 60, { font: 'italic 800 110px PlayfairI, Playfair', col: VC.PAPER, ink: VC.INK, s: pop(T, tk + 0.05, 0.3), rot: -0.04, padX: 50, padY: 30, ls: '0px', alpha: a });
  const r = rng(33); for (let i = 0; i < 40; i++) { const x = r() * W, sp = 300 + r() * 500, yy = y + 200 + ((stp(T) - tk) * sp + r() * 600) % 1500, col = [VC.PAPER, VC.SKY, CAKE33, VC.CREAM][i % 4];
    paper(c, x, yy, 26 + r() * 20, 14 + r() * 10, col, { rot: r() * 6 + stp(T) * (r() - 0.5) * 4, seed: 100 + i, lift: 0.4, alpha: a }); }
}
// 23 people on a circle; lines between every pair drawn in order (k of 253 shown)
function ring33(n, cx, cy, R) { const out = []; for (let i = 0; i < n; i++) { const a = -Math.PI / 2 + i * 6.283 / n; out.push([cx + Math.cos(a) * R, cy + Math.sin(a) * R]); } return out; }
function pairs33(c, P, k, col, wdt = 2.5, alpha = 0.55) {
  let m = 0; c.save(); c.strokeStyle = col; c.lineWidth = wdt; c.globalAlpha *= alpha; c.beginPath();
  for (let i = 0; i < P.length && m < k; i++) for (let j = i + 1; j < P.length && m < k; j++, m++) { c.moveTo(P[i][0], P[i][1]); c.lineTo(P[j][0], P[j][1]); }
  c.stroke(); c.restore();
}

// ---------- stations ----------
function st0(c, T, B) {   // "Just 23 people... and a 50 percent chance two share a birthday! Even though a year has 365 days!"
  const y = SY(0), tJ = B.jabki1, out = 1 - inn(T, tJ - 0.2, 0.3);
  if (out > 0) { c.save(); c.globalAlpha *= out;
    paper(c, 540, y + 760, 880, 520, '#2A3340', { seed: 330, rot: -0.01, s: pop(T, B.sirf1, 0.4), lift: 1.2 });
    const P = grid33(23, 6, 210, y + 600, 120, 125), two = [8, 19];
    P.forEach(([px, py], i) => peep33(c, px, py, 34, PEEP33[i % PEEP33.length], pop(T, B.teis1 + i * 0.03, 0.25), T > B.birthday1 && two.includes(i), T, i));
    if (T > B.birthday1) { doodle(c, [P[two[0]], [(P[two[0]][0] + P[two[1]][0]) / 2 + 60, (P[two[0]][1] + P[two[1]][1]) / 2], P[two[1]]], inn(T, B.birthday1, 0.5), CAKE33, 9);
      two.forEach((k, j) => ring(c, P[k][0], P[k][1] + 10, 58, 66, inn(T, B.birthday1 + 0.1 * j, 0.4), VC.MUSTARD, 7)); }
    glyph(c, '23', 220, y + 470, 150, VC.MUSTARD, { font: 'Playfair', weight: 800, s: pop(T, B.teis1, 0.3) * (1 + 0.04 * Math.sin(stp(T) * 7)), rot: -0.06 });
    strip(c, 'PEOPLE', 430, y + 480, { s: pop(T, B.log1, 0.3), col: VC.PAPER, font: '900 34px Montserrat', ls: '4px', rot: 0.04 });
    glyph(c, '50%', 800, y + 455, 140, CAKE33, { font: 'Playfair', weight: 800, s: pop(T, B.pachaas1, 0.3) * (1 + 0.04 * Math.sin(stp(T) * 8 + 1)), rot: 0.05 });
    strip(c, 'SAME BIRTHDAY!', 540, y + 1075, { s: pop(T, B.birthday1, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 46px Montserrat', ls: '3px', rot: -0.03 });
    c.restore(); }
  print(c, 'cake', 905, y + 1010, 190, T, B.pachaas1, { rot: 0.07, focus: [0.5, 0.4], push: 0.1, dur: 6, s: pop(T, B.pachaas1, 0.35), cap: '' });
  credit(c, 'Cake: F. Cesa Bianchi / Wikimedia · CC BY-SA 3.0 IT', 700, y + 1150, inn(T, B.pachaas1 + 0.3));
  // a year has 365 days
  if (T > tJ - 0.15) {
    head(c, 'Yet a year has', 540, y + 430, { size: 80, italic: true, s: pop(T, tJ, 0.35), rot: -0.03 });
    calendar33(c, 470, y + 790, 25, 365, 24, pop(T, B.saal1, 0.4), Math.round(365 * inn(T, B.saal1 + 0.2, 1.6)), VC.SKY2);
    glyph(c, '365', 470, y + 790, 170, VC.MUSTARD, { font: 'Playfair', weight: 800, s: pop(T, B.paisath1, 0.3) * (1 + 0.04 * Math.sin(stp(T) * 8)), rot: -0.04 });
    strip(c, 'DAYS!', 760, y + 900, { s: pop(T, B.din1b, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 44px Montserrat', ls: '4px', rot: 0.05 });
    VOX.buddy(c, 180, y + 1090, 0.55, T, { pose: 'shock', at: B.paisath1, out: B.st[1] - 0.3, look: [540, y + 790], seed: 1 });
  }
}
function st1(c, T, B) {   // "Don't believe it? Look at the 2014 football World Cup! Every team had 23 players... and in 16 of the 32 teams, two players shared a birthday! Exactly half!"
  const y = SY(1), tH = B.har2, tB = B.battees2, out1 = 1 - inn(T, tH - 0.2, 0.3), out2 = 1 - inn(T, tB - 0.2, 0.3);
  if (out1 > 0) { c.save(); c.globalAlpha *= out1;
    head(c, "Don't believe it?", 540, y + 440, { size: 92, italic: true, s: pop(T, SHOT(2).vStart, 0.35), rot: -0.03 });
    strip(c, '2014', 300, y + 600, { s: pop(T, B.chaudah2, 0.3), col: VC.MUSTARD, font: 'italic 800 64px PlayfairI, Playfair', ls: '0px', rot: -0.05, padX: 30, padY: 12 });
    strip(c, 'FOOTBALL WORLD CUP', 600, y + 930, { s: pop(T, B.world2, 0.3), col: PITCH33, ink: VC.PAPER, font: '900 40px Montserrat', ls: '3px', rot: 0.03 });
    VOX.buddy(c, 880, y + 1090, 0.5, T, { pose: 'wave', at: B.dekho2, out: tH - 0.2, look: [540, y + 760], seed: 2 });
    c.restore(); }
  { const g = smo(T, tH - 0.1, 0.5), oS = 1 - inn(T, tB - 0.2, 0.3); if (oS > 0) { c.save(); c.globalAlpha *= oS;
    print(c, 'stadium', 540, y + 760 + g * 370, 900 - g * 260, T, B.chaudah2, { rot: -0.02 + g * 0.03, focus: [0.4, 0.6], push: 0.12, dur: 5, s: pop(T, B.chaudah2, 0.4), cap: 'Maracanã, Rio · 2014 World Cup · ianjvoos / Wikimedia · CC0' }); c.restore(); } }
  // one squad: 23 players
  if (T > tH - 0.15 && out2 > 0) { c.save(); c.globalAlpha *= out2;
    head(c, 'Every team:', 430, y + 430, { size: 86, italic: true, s: pop(T, tH, 0.35), rot: -0.03 });
    paper(c, 540, y + 740, 860, 440, PITCH33, { seed: 333, rot: 0.01, s: pop(T, tH, 0.4), lift: 1.2 });
    if (T > tH) { c.save(); c.strokeStyle = 'rgba(255,255,255,0.5)'; c.lineWidth = 5; c.strokeRect(150, y + 545, 780, 390); c.beginPath(); c.moveTo(540, y + 545); c.lineTo(540, y + 935); c.stroke(); c.beginPath(); c.arc(540, y + 740, 60, 0, 6.283); c.stroke(); c.restore(); }
    grid33(23, 6, 220, y + 580, 125, 95).forEach(([px, py], i) => peep33(c, px, py, 30, i % 2 ? VC.PAPER : VC.SKY2, pop(T, B.teis2 + i * 0.03, 0.25), 0, T, i));
    glyph(c, '23', 820, y + 420, 120, VC.MUSTARD, { font: 'Playfair', weight: 800, s: pop(T, B.teis2, 0.3) * (1 + 0.04 * Math.sin(stp(T) * 8)), rot: 0.06 });
    strip(c, 'PLAYERS', 830, y + 500, { s: pop(T, B.khiladi2, 0.3), col: VC.PAPER, font: '900 30px Montserrat', ls: '3px', rot: -0.03 });
    c.restore(); }
  // 32 squads: 16 with a shared birthday
  if (T > tB - 0.15) {
    head(c, '32 teams...', 540, y + 420, { size: 86, italic: true, s: pop(T, tB, 0.35), rot: -0.03 });
    const tS = B.solah2;
    for (let i = 0; i < 32; i++) { const k = i % 8, r = Math.floor(i / 8), px = 175 + k * 104, py = y + 560 + r * 118, hit = [0, 3, 5, 6, 9, 10, 12, 15, 17, 18, 20, 23, 24, 27, 29, 30].indexOf(i);
      paper(c, px, py, 88, 104, hit >= 0 && T > tS + hit * 0.06 ? CAKE33 : VC.PAPER, { seed: 340 + i, rot: ((i * 37) % 7 - 3) * 0.02, s: pop(T, tB + i * 0.025, 0.25), lift: 0.8 });
      if (hit >= 0) cake33(c, px, py + 2, 44, pop(T, tS + hit * 0.06, 0.25), T); else if (T > tB + i * 0.025) { c.save(); c.fillStyle = 'rgba(20,24,35,0.35)'; c.font = '800 34px Montserrat'; c.textAlign = 'center'; c.fillText(String(23), px, py + 12); c.restore(); } }
    strip(c, '16 OF 32 TEAMS', 540, y + 1025, { s: pop(T, B.solah2, 0.3), col: VC.PAPER, font: '900 40px Montserrat', ls: '3px', rot: 0.02 });
    strip(c, '= SHARED A BIRTHDAY!', 540, y + 1095, { s: pop(T, B.birthday2, 0.3), col: CAKE33, ink: VC.INK, font: '900 36px Montserrat', ls: '3px', rot: -0.03 });
    if (T > B.theek2) { strip(c, 'EXACTLY HALF!', 800, y + 470, { s: pop(T, B.theek2, 0.3) * (1 + 0.05 * Math.sin(stp(T) * 8)), col: VC.TERRA, ink: VC.PAPER, font: '900 40px Montserrat', ls: '3px', rot: 0.08 }); }
    source33(c, 'SOURCE: BBC ANALYSIS OF FIFA SQUAD LISTS · WIKIPEDIA', 540, y + 1160, pop(T, B.nikla2, 0.3));
    VOX.buddy(c, 900, y + 1010, 0.4, T, { pose: T < B.theek2 ? 'point' : 'cheer', at: tS, out: B.st[2] - 0.3, target: [540, y + 780], look: [540, y + 780], seed: 3 });
  }
}
function st2(c, T, B) {   // "And if your class has 40 kids? The chance jumps to 89 percent!"
  const y = SY(2), t0 = SHOT(3).vStart;
  head(c, 'Your class?', 540, y + 420, { size: 96, italic: true, s: pop(T, B.class3, 0.35), rot: -0.03 });
  print(c, 'class', 350, y + 700, 440, T, t0, { rot: -0.04, focus: [0.5, 0.6], push: 0.14, dur: 5, s: pop(T, t0, 0.4), cap: 'Classroom, West Bengal · Sumita Roy Dutta / Wikimedia · CC BY-SA 4.0' });
  // 40 kids fill the benches
  grid33(40, 8, 640, y + 580, 46, 66).forEach(([px, py], i) => peep33(c, px, py, 18, PEEP33[i % PEEP33.length], pop(T, B.chaalis3 + i * 0.025, 0.2), 0, T, i));
  strip(c, '40 KIDS', 800, y + 950, { s: pop(T, B.chaalis3, 0.3), col: VC.MUSTARD, font: '900 44px Montserrat', ls: '4px', rot: 0.04 });
  const tN = B.navaasi3; meter33(c, 540, y + 1150, 760, 46, 0.891, inn(T, B.chance3, Math.max(0.4, tN - B.chance3 + 0.3)), CAKE33, pop(T, B.chance3, 0.3));
  glyph(c, '89%', 400, y + 1050, 130, CAKE33, { font: 'Playfair', weight: 800, s: pop(T, tN, 0.3) * (1 + 0.05 * Math.sin(stp(T) * 8)), rot: -0.05 });
  credit(c, 'Chance two of 40 share a birthday ≈ 89.1% · Wikipedia', 540, y + 1210, inn(T, tN + 0.3));
  VOX.buddy(c, 860, y + 1060, 0.45, T, { pose: T < tN ? 'peek' : 'shock', at: t0 + 0.3, out: B.st[3] - 0.3, look: [330, y + 720], seed: 4 });
}
function st3(c, T, B) {   // "How? Because it's not just your birthday being matched... everyone is matched with everyone else! 23 people make a full 253 pairs! Kya baat hai!"
  const y = SY(3), tk = B.kya, tH = B.har4, out = 1 - inn(T, tk - 0.1, 0.25);
  const P = ring33(23, 540, y + 750, 270);
  if (out > 0) { c.save(); c.globalAlpha *= out;
    head(c, T < tH ? 'Not just YOU...' : 'Everyone vs everyone!', 540, y + 400, { size: T < tH ? 90 : 76, italic: true, s: pop(T, T < tH ? SHOT(4).vStart : tH, 0.35), rot: -0.03 });
    // phase 1: only YOU (person 0) against the others: 22 lines
    if (T < tH + 0.2) { const k = Math.round(22 * inn(T, B.tumhara4, 1.2)); c.save(); c.strokeStyle = VC.MUSTARD; c.lineWidth = 4; c.globalAlpha *= 0.85; c.beginPath(); for (let j = 1; j <= k; j++) { c.moveTo(P[0][0], P[0][1]); c.lineTo(P[j][0], P[j][1]); } c.stroke(); c.restore();
      strip(c, 'YOU', P[0][0] + 120, P[0][1] - 10, { s: pop(T, B.tumhara4, 0.3), col: VC.MUSTARD, font: '900 32px Montserrat', ls: '3px', rot: 0.05 });
      strip(c, 'ONLY 22 CHECKS', 540, y + 1090, { s: pop(T, B.milaya4, 0.3), col: VC.PAPER, font: '900 34px Montserrat', ls: '3px', rot: -0.02 }); }
    // phase 2: every pair, 253 lines drawn in, the counter climbs
    const k = Math.round(253 * inn(T, tH, Math.max(1, B.teen4b - tH)));
    if (T > tH) pairs33(c, P, k, CAKE33, 2.4, 0.6);
    P.forEach(([px, py], i) => peep33(c, px, py - 20, 24, PEEP33[i % PEEP33.length], pop(T, SHOT(4).vStart + i * 0.02, 0.2), i === 0 && T < tH, T, i));
    if (T > tH) { const cnt = Math.min(253, k); glyph(c, String(cnt), 540, y + 750, cnt === 253 ? 150 : 120, VC.MUSTARD, { font: 'Playfair', weight: 800, s: (T > B.teen4b ? pop(T, B.teen4b, 0.3) : 1) * (1 + 0.04 * Math.sin(stp(T) * 8)), rot: -0.03 }); }
    if (T > B.doosre4 && T < B.teen4b + 0.3) { const k2 = Math.min(252, k); let m = 0, ii = 0, jj = 1; outer: for (let i = 0; i < 23; i++) for (let j = i + 1; j < 23; j++, m++) if (m === k2) { ii = i; jj = j; break outer; }
      ring(c, P[ii][0], P[ii][1] - 10, 40, 46, 1, VC.MUSTARD, 6); ring(c, P[jj][0], P[jj][1] - 10, 40, 46, 1, VC.MUSTARD, 6); }
    strip(c, 'EVERY PAIR CHECKED', 540, y + 1095, { s: pop(T, B.doosre4, 0.3) * (1 - inn(T, B.jodiyaan4 - 0.2, 0.2)), col: VC.MUSTARD, font: '900 36px Montserrat', ls: '3px', rot: 0.03 });
    strip(c, 'TOTAL', 760, y + 450, { s: pop(T, B.mil4, 0.3), col: VC.PAPER, font: '900 30px Montserrat', ls: '4px', rot: 0.06 });
    strip(c, '253 PAIRS!', 540, y + 1095, { s: pop(T, B.jodiyaan4, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 50px Montserrat', ls: '4px', rot: -0.03 });
    credit(c, '23 × 22 ÷ 2 = 253', 760, y + 1040, inn(T, B.jodiyaan4 + 0.2));
    source33(c, 'WIKIPEDIA · SCIENTIFIC AMERICAN', 540, y + 1165, pop(T, B.log4, 0.3));
    c.restore(); }
  kyaBurst33(c, y, T, tk, B.st[4], 900);
  VOX.buddy(c, 800, y + 1080, 0.85, T, { pose: 'cheer', at: tk + 0.1, out: B.st[4] - 0.3, look: [540, y + 840], seed: 5 });
}
function st4(c, T, B) {   // "But what if you want someone born on YOUR birthday? Then for a 50 percent chance, you need 253 people!"
  const y = SY(4), tT = B.tab5, out = 1 - inn(T, tT - 0.2, 0.3);
  if (out > 0) { c.save(); c.globalAlpha *= out;
    head(c, 'But YOUR birthday?', 540, y + 430, { size: 84, italic: true, s: pop(T, SHOT(5).vStart, 0.35), rot: -0.03 });
    cake33(c, 540, y + 820, 260, pop(T, SHOT(5).vStart + 0.3, 0.4), T);
    strip(c, 'YOUR DAY', 540, y + 1000, { s: pop(T, B.birthday5 + 0.2, 0.3), col: VC.MUSTARD, font: '900 40px Montserrat', ls: '4px', rot: -0.03 });
    VOX.buddy(c, 840, y + 760, 0.6, T, { pose: 'hold', at: B.koi5, out: tT - 0.2, look: [540, y + 820], seed: 6 });
    strip(c, '?', 300, y + 700, { s: pop(T, B.chahiye5, 0.3) * (1 + 0.06 * Math.sin(stp(T) * 9)), col: VC.TERRA, ink: VC.PAPER, font: '900 90px Montserrat', ls: '0px', rot: -0.1 });
    c.restore(); }
  // 253 people, pouring in
  if (T > tT - 0.15) {
    head(c, 'For a 50% chance:', 540, y + 420, { size: 76, italic: true, s: pop(T, tT, 0.35), rot: -0.03 });
    paper(c, 540, y + 790, 900, 560, '#2A3340', { seed: 334, rot: 0.01, s: pop(T, tT, 0.4), lift: 1.2 });
    const P = grid33(253, 23, 125, y + 560, 36, 46), t1 = B.tab5 + 0.2, dt = Math.max(0.004, (B.tirepan5 - t1) / 253);
    P.forEach(([px, py], i) => peep33(c, px, py, 12, PEEP33[i % PEEP33.length], pop(T, t1 + i * dt, 0.2), 0, T, i));
    strip(c, '50%', 900, y + 525, { s: pop(T, B.pachaas5, 0.3) * (1 + 0.05 * Math.sin(stp(T) * 8)), col: CAKE33, ink: VC.INK, font: '900 44px Montserrat', ls: '2px', rot: 0.08 });
    strip(c, 'SOMEONE WITH YOUR DAY', 540, y + 1030, { s: pop(T, B.chance5, 0.3) * (1 - inn(T, B.tirepan5 - 0.2, 0.2)), col: VC.MUSTARD, font: '900 32px Montserrat', ls: '3px', rot: -0.02 });
    glyph(c, '253', 470, y + 1120, 130, VC.MUSTARD, { font: 'Playfair', weight: 800, s: pop(T, B.tirepan5, 0.3) * (1 + 0.04 * Math.sin(stp(T) * 8)), rot: -0.03 });
    strip(c, 'PEOPLE!', 740, y + 1130, { s: pop(T, B.log5, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 40px Montserrat', ls: '4px', rot: 0.05 });
    VOX.buddy(c, 160, y + 1110, 0.42, T, { pose: 'shock', at: B.tirepan5, out: B.st[5] - 0.3, look: [540, y + 790], seed: 7 });
  }
}
function st5(c, T, B) {   // "And with 70 people, the chance is 99.9 percent! But a full 100 percent only comes at 367 people... because counting 29 February, there are only 366 days!"
  const y = SY(5), tP = B.par6, tK = B.kyonki6, out1 = 1 - inn(T, tP - 0.2, 0.3), out2 = 1 - inn(T, tK - 0.2, 0.3);
  // the rising curve: 23 → 50.7, 40 → 89.1, 70 → 99.9; then it dims for "100% only at 367"
  if (out2 > 0) { c.save(); c.globalAlpha *= out2;
    const dim = 1 - 0.93 * inn(T, tP - 0.1, 0.3); c.save(); c.globalAlpha *= dim;
    const sC = pop(T, SHOT(6).vStart, 0.4); paper(c, 560, y + 770, 820, 540, VC.PAPER, { seed: 335, rot: -0.01, s: sC, lift: 1.2 });
    if (sC > 0) { const X = n => 250 + (n / 80) * 640, Y = p => y + 980 - p * 3.9, pts = []; for (let n = 1; n <= 80; n++) { let q = 1; for (let k = 0; k < n; k++) q *= (365 - k) / 365; pts.push([X(n), Y((1 - q) * 100)]); }
      c.save(); c.strokeStyle = 'rgba(20,24,35,0.5)'; c.lineWidth = 3; c.beginPath(); c.moveTo(250, y + 570); c.lineTo(250, y + 980); c.lineTo(910, y + 980); c.stroke();
      c.setLineDash([8, 8]); c.beginPath(); c.moveTo(250, Y(100)); c.lineTo(910, Y(100)); c.moveTo(250, Y(50)); c.lineTo(910, Y(50)); c.stroke(); c.setLineDash([]);
      c.font = '700 24px Montserrat'; c.fillStyle = VC.INK; c.textAlign = 'right'; c.fillText('100%', 240, Y(100) + 8); c.fillText('50%', 240, Y(50) + 8); c.textAlign = 'center'; c.fillText('PEOPLE →', 820, y + 1020); c.restore();
      doodle(c, pts, inn(T, SHOT(6).vStart + 0.2, Math.max(0.8, B.sattar6 - SHOT(6).vStart)), VC.TERRA2, 8);
      [[23, 50.7, SHOT(6).vStart + 0.4, 90, 50], [40, 89.1, SHOT(6).vStart + 0.9, 100, 60], [70, 99.9, B.sattar6, -90, -55]].forEach(([n, p, t, ox, oy], i) => { if (T > t) { disc33(c, X(n), Y(p), 14, i === 2 ? CAKE33 : VC.MUSTARD, 0.6);
        strip(c, `${n} → ${p}%`, X(n) + ox, Y(p) + oy, { s: pop(T, t, 0.3), col: i === 2 ? CAKE33 : VC.CREAM, font: '900 28px Montserrat', ls: '2px', rot: 0.03 }); } }); }
    if (T > B.ninyaanve6) glyph(c, '99.9%', 560, y + 430, 120, CAKE33, { font: 'Playfair', weight: 800, s: pop(T, B.ninyaanve6, 0.3) * (1 + 0.04 * Math.sin(stp(T) * 8)), rot: -0.03 });
    c.restore();
    if (T > tP) { head(c, '100% sure?', 540, y + 520, { size: 100, italic: true, col: VC.MUSTARD, s: pop(T, B.sau6, 0.35), rot: -0.03 });
      if (T > B.sadsath6) disc33(c, 540, y + 810, 150 * Math.min(1, pop(T, B.sadsath6, 0.25)), VC.PAPER, 1.2);
      stampMark33(c, 540, y + 810, T, B.sadsath6, '367', 'PEOPLE', -0.12, VC.TERRA, 70);
      strip(c, 'ONLY AT', 540, y + 640, { s: pop(T, B.teen6, 0.3), col: VC.PAPER, font: '900 34px Montserrat', ls: '4px', rot: 0.03 }); }
    VOX.buddy(c, 900, y + 1080, 0.42, T, { pose: T < tP ? 'point' : 'shock', at: B.sattar6, out: tK - 0.2, target: [800, y + 600], look: [700, y + 700], seed: 8 });
    c.restore(); }
  // why 367: 366 days counting 29 February → the 367th person must share
  if (T > tK - 0.15) {
    head(c, 'Why 367?', 540, y + 420, { size: 96, italic: true, s: pop(T, tK, 0.35), rot: -0.03 });
    paper(c, 300, y + 760, 300, 340, VC.PAPER, { seed: 336, rot: -0.05, s: pop(T, B.untees6, 0.4), lift: 1.3, crease: true });
    if (T > B.untees6) { c.save(); c.translate(300, y + 760); c.rotate(-0.05); c.fillStyle = VC.TERRA2; c.fillRect(-150, -170, 300, 80); c.fillStyle = VC.PAPER; c.font = '900 40px Montserrat'; c.textAlign = 'center'; c.fillText('FEB', 0, -115);
      c.fillStyle = VC.INK; c.font = '800 150px Playfair'; c.fillText('29', 0, 90); c.restore(); }
    calendar33(c, 720, y + 780, 19, 366, 16, pop(T, B.din6, 0.4), Math.round(366 * inn(T, B.din6 + 0.2, 1.0)), VC.SKY2);
    glyph(c, '366', 720, y + 790, 110, VC.PAPER, { font: 'Playfair', weight: 800, s: pop(T, B.chhiyaasath6, 0.3), rot: -0.04 });
    strip(c, '366 DAYS → 367 PEOPLE', 540, y + 1080, { s: pop(T, B.chhiyaasath6 + 0.3, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 36px Montserrat', ls: '2px', rot: -0.03 });
    source33(c, 'PIGEONHOLE PRINCIPLE', 540, y + 1150, pop(T, B.milakar6, 0.3));
    VOX.buddy(c, 160, y + 1120, 0.45, T, { pose: 'point', at: B.farvari6, out: B.st[6] - 0.3, target: [300, y + 760], look: [300, y + 760], seed: 9 });
  }
}
function st6(c, T, B) {   // "In your class or office, do two people share a birthday? Yes or no, comment! Because just 23 people means a half chance!"
  const y = SY(6), tL = B.kyonki7, out = 1 - inn(T, tL - 0.2, 0.3);
  if (out > 0) { c.save(); c.globalAlpha *= out;
    const sB = pop(T, SHOT(7).vStart, 0.4); paper(c, 540, y + 600, 820, 300, VC.PAPER, { seed: 361, rot: -0.03, s: sB, lift: 1.4 });
    if (sB > 0) { shape33(c, [[330, y + 730], [280, y + 830], [410, y + 735]], VC.PAPER, 1.0);
      head(c, 'Two with one birthday', 540, y + 580, { size: 60, italic: true, col: VC.INK, s: sB, rot: -0.03 }); head(c, 'in your class / office?', 540, y + 665, { size: 60, italic: true, col: VC.TERRA2, s: pop(T, B.office7, 0.3), rot: -0.03 }); }
    strip(c, '?', 880, y + 480, { s: pop(T, B.kisi7 - 0.3, 0.3) * (1 + 0.08 * Math.sin(stp(T) * 9)), col: VC.TERRA, ink: VC.PAPER, font: '900 110px Montserrat', ls: '0px', rot: 0.12, padX: 40, padY: 16 });
    [[380, 0], [500, 1], [620, 2], [740, 3]].forEach(([px, i]) => peep33(c, px, y + 790, 36, PEEP33[(i * 3) % PEEP33.length], pop(T, B.kisi7 + i * 0.12, 0.3), T > B.do7 && (i === 1 || i === 3), T, i));
    const wig = k => Math.sin(stp(T) * 6 + k) * 0.06;
    strip(c, 'YES', 380, y + 900, { s: pop(T, B.haan7, 0.3) * (1 + 0.05 * Math.sin(stp(T) * 7)), col: VC.GREEN, ink: VC.PAPER, font: '900 64px Montserrat', ls: '4px', rot: -0.05 + wig(0), padX: 50, padY: 24 });
    strip(c, 'NO', 700, y + 900, { s: pop(T, B.na7, 0.3) * (1 + 0.05 * Math.sin(stp(T) * 7 + 1)), col: VC.TERRA2, ink: VC.PAPER, font: '900 64px Montserrat', ls: '4px', rot: 0.05 + wig(2), padX: 50, padY: 24 });
    strip(c, 'COMMENT! 👇', 540, y + 1050, { s: pop(T, B.comment7, 0.3), col: VC.MUSTARD, font: '900 48px Montserrat', ls: '3px', rot: -0.02 });
    cake33(c, 860, y + 1060, 110, pop(T, B.birthday7, 0.4), T);
    VOX.buddy(c, 170, y + 1080, 0.6, T, { pose: 'wave', at: SHOT(7).vStart + 0.2, out: tL - 0.2, look: [540, y + 900], seed: 10 });
    c.restore(); }
  // loop: just 23 people → half a chance
  if (T > tL - 0.15) {
    head(c, 'Just 23 people...', 540, y + 440, { size: 96, italic: true, s: pop(T, B.teis7, 0.35), rot: -0.03 });
    const P = grid33(23, 6, 210, y + 600, 120, 105), two = [4, 15];
    P.forEach(([px, py], i) => peep33(c, px, py, 32, PEEP33[i % PEEP33.length], pop(T, B.teis7 + i * 0.025, 0.25), T > B.aadha7 && two.includes(i), T, i));
    glyph(c, '50%', 540, y + 1100, 150, CAKE33, { font: 'Playfair', weight: 800, s: pop(T, B.aadha7, 0.3) * (1 + 0.05 * Math.sin(stp(T) * 8)), rot: -0.03 });
    VOX.buddy(c, 880, y + 1110, 0.5, T, { pose: 'cheer', at: B.aadha7, out: B.st[7] - 0.3, look: [540, y + 800], seed: 11 });
  }
}
function st7(c, T, B) { VOX.endCard(c, T, SY(7), B.st[7]); }   // end card: Bean holds up FOLLOW / SUBSCRIBE

const STATIONS = [st0, st1, st2, st3, st4, st5, st6, st7];

const SHOTS = VOX.reel({
  photos: { cake: 'proof_cake.jpg', stadium: 'proof_stadium.jpg', class: 'proof_class.jpg' },
  tagText: 'KYA BAAT FACTS',
  theme: 'NUM',
  // every cue is a SPOKEN WORD (timeline words from build_voice.py)
  beats: () => { const w = VOX.word; return {
    sirf1: w(1, 'सिर्फ़'), teis1: w(1, 'तेईस'), log1: w(1, 'लोग...'), pachaas1: w(1, 'पचास'), birthday1: w(1, 'बर्थडे'), din1: w(1, 'दिन'), jabki1: w(1, 'जबकि'), saal1: w(1, 'साल'), paisath1: w(1, 'पैंसठ'), din1b: w(1, 'दिन', 2),
    chaudah2: w(2, 'चौदह'), football2: w(2, 'फ़ुटबॉल'), world2: w(2, 'वर्ल्ड'), dekho2: w(2, 'देखो!'), har2: w(2, 'हर'), teis2: w(2, 'तेईस'), khiladi2: w(2, 'खिलाड़ी'), battees2: w(2, 'बत्तीस'), solah2: w(2, 'सोलह'),
    birthday2: w(2, 'बर्थडे'), nikla2: w(2, 'निकला!'), theek2: w(2, 'ठीक'),
    class3: w(3, 'क्लास'), chaalis3: w(3, 'चालीस'), chance3: w(3, 'चांस'), navaasi3: w(3, 'नवासी'),
    tumhara4: w(4, 'तुम्हारा'), milaya4: w(4, 'मिलाया'), har4: w(4, 'हर'), teen4: w(4, 'तेईस'), log4: w(4, 'लोगों'), teen4b: w(4, 'तिरेपन'), doosre4: w(4, 'दूसरे'), mil4: w(4, 'मिल'), jodiyaan4: w(4, 'जोड़ियाँ!'), kya: w(4, 'क्या'),
    koi5: w(5, 'कोई,'), birthday5: w(5, 'बर्थडे'), chahiye5: w(5, 'चाहिए?'), tab5: w(5, 'तब'), do5: w(5, 'दो'), tirepan5: w(5, 'तिरेपन'), pachaas5: w(5, 'पचास'), chance5: w(5, 'चांस'), log5: w(5, 'लोग'),
    sattar6: w(6, 'सत्तर'), ninyaanve6: w(6, 'निन्यानवे'), par6: w(6, 'पर'), sau6: w(6, 'सौ'), sadsath6: w(6, 'सड़सठ'), teen6: w(6, 'तीन'), kyonki6: w(6, 'क्योंकि'), untees6: w(6, 'उनतीस'), farvari6: w(6, 'फ़रवरी'), milakar6: w(6, 'मिलाकर,'), din6: w(6, 'दिन'), chhiyaasath6: w(6, 'छियासठ'),
    office7: w(7, 'ऑफ़िस'), kisi7: w(7, 'किसी'), do7: w(7, 'दो'), birthday7: w(7, 'बर्थडे'), haan7: w(7, 'हाँ'), na7: w(7, 'ना,'), comment7: w(7, 'कमेंट'), kyonki7: w(7, 'क्योंकि'), teis7: w(7, 'तेईस'), aadha7: w(7, 'आधा') }; },
  stations: STATIONS,
  // camera push-ins: [time, x, station, y at frame centre (station-relative), zoom]
  focus: (B, add0) => { const s = B.st, add = (t, x, i, yy, z) => add0(t, x, i, i < 7 ? yy + 110 : yy, z);   // +110: keeps every piece above the captions
    add(s[0], 540, 0, 780, 1.0); add(B.teis1, 480, 0, 760, 1.03); add(B.pachaas1, 600, 0, 760, 1.05); add(B.birthday1, 560, 0, 820, 1.03); add(B.jabki1, 540, 0, 760, 1.0); add(B.paisath1, 540, 0, 790, 1.06);
    add(s[1], 540, 1, 760, 1.0); add(B.football2, 540, 1, 760, 1.04); add(B.har2, 540, 1, 780, 1.0); add(B.teis2, 600, 1, 740, 1.04); add(B.battees2, 540, 1, 800, 1.0); add(B.solah2, 540, 1, 840, 1.03); add(B.theek2, 600, 1, 800, 1.06);
    add(s[2], 540, 2, 780, 1.0); add(B.chaalis3, 640, 2, 800, 1.04); add(B.navaasi3, 480, 2, 860, 1.06);
    add(s[3], 540, 3, 800, 1.0); add(B.tumhara4, 540, 3, 780, 1.03); add(B.har4, 540, 3, 800, 1.0); add(B.teen4b, 540, 3, 820, 1.06); add(B.kya, 540, 3, 800, 1.04);
    add(s[4], 540, 4, 780, 1.0); add(B.birthday5, 540, 4, 800, 1.05); add(B.tab5, 540, 4, 800, 1.0); add(B.tirepan5, 540, 4, 860, 1.05);
    add(s[5], 540, 5, 760, 1.0); add(B.sattar6, 640, 5, 720, 1.04); add(B.par6, 540, 5, 700, 1.02); add(B.sadsath6, 480, 5, 720, 1.06); add(B.kyonki6, 540, 5, 800, 1.0); add(B.chhiyaasath6, 620, 5, 820, 1.04);
    add(s[6], 540, 6, 800, 1.0); add(B.haan7, 540, 6, 880, 1.04); add(B.kyonki7, 540, 6, 800, 1.0); add(B.aadha7, 540, 6, 900, 1.05);
    add(s[7], 540, 7, 960, 1.0); },
  // frame 1: the claim on a paper sheet; it tears open, and closes again on the last frame (loop)
  hook: { tear: true, kicker: '365 DAYS IN A YEAR...', claim: ['Just 23 people:', '50% same birthday!'], size: 92 },
  loop: true,
  capKeys: ['birthday!', 'birthday?', 'birthday', 'pairs!', 'half', 'YOUR', 'comment!'],
  capAnchors: {
    1: [['Just', 'सिर्फ़'], ['23', 'तेईस'], ['people...', 'लोग...'], ['50', 'पचास'], ['chance', 'चांस,'], ['two', 'दो'], ['birthday!', 'बर्थडे'], ['Even', 'जबकि'], ['year', 'साल'], ['365', 'तीन'], ['days!', 'दिन']],
    2: [["Don't", 'यक़ीन'], ['2014', 'दो'], ['football', 'फ़ुटबॉल'], ['World', 'वर्ल्ड'], ['Every', 'हर'], ['23', 'तेईस'], ['players...', 'खिलाड़ी'], ['32', 'बत्तीस'], ['16', 'सोलह'], ['two', 'दो'], ['same', 'एक'], ['Exactly', 'ठीक'], ['half', 'आधी']],
    3: [['class', 'क्लास'], ['40', 'चालीस'], ['kids?', 'बच्चे'], ['chance', 'चांस'], ['89', 'नवासी'], ['percent!', 'परसेंट!']],
    4: [['How?', 'कैसे?'], ['Because', 'क्योंकि'], ['your', 'तुम्हारा'], ['birthday', 'बर्थडे'], ['matched...', 'मिलाया'], ['everyone', 'हर'], ['everyone', 'हर'], ['23', 'तेईस'], ['full', 'पूरी'], ['253', 'दो'], ['pairs!', 'जोड़ियाँ!'], ['Kya', 'क्या'], ['baat', 'बात'], ['hai!', 'है!']],
    5: [['But', 'पर'], ['someone', 'कोई,'], ['YOUR', 'तुम्हारे'], ['birthday?', 'बर्थडे'], ['Then', 'तब'], ['50', 'पचास'], ['chance,', 'चांस'], ['253', 'दो'], ['people!', 'लोग']],
    6: [['70', 'सत्तर'], ['people,', 'लोग'], ['99.9', 'निन्यानवे'], ['But', 'पर'], ['100', 'सौ'], ['367', 'तीन'], ['people...', 'लोगों'], ['because', 'क्योंकि'], ['29', 'उनतीस'], ['February,', 'फ़रवरी'], ['366', 'तीन'], ['days!', 'हैं!']],
    7: [['class', 'क्लास'], ['office,', 'ऑफ़िस'], ['two', 'दो'], ['birthday?', 'बर्थडे'], ['Yes', 'हाँ'], ['no,', 'ना,'], ['comment!', 'कमेंट'], ['Because', 'क्योंकि'], ['23', 'तेईस'], ['half', 'आधा']],
  },
  punches: B => [[B.teis1, 0.04], [B.pachaas1, 0.05], [B.paisath1, 0.05], [B.football2, 0.03], [B.solah2, 0.04], [B.theek2, 0.05], [B.navaasi3, 0.05], [B.teen4b, 0.05], [B.kya, 0.06],
    [B.tirepan5, 0.05], [B.ninyaanve6, 0.04], [B.sadsath6, 0.05], [B.chhiyaasath6, 0.04], [B.comment7, 0.04], [B.aadha7, 0.05]],
  sounds: B => [[B.teis1, 'riffle'], [B.pachaas1, 'hit', { g: 0.6 }], [B.saal1, 'riffle'], [B.paisath1, 'hit', { g: 0.5 }], [B.football2, 'whoosh2'], [B.teis2, 'riffle'], [B.battees2, 'riffle'],
    [B.solah2, 'hit', { g: 0.5 }], [B.theek2, 'hit', { g: 0.6 }], [B.chaalis3, 'riffle'], [B.navaasi3, 'hit', { g: 0.6 }], [B.tumhara4, 'scribble'], [B.har4, 'scribble'], [B.teen4b, 'hit', { g: 0.5 }],
    [B.kya - 0.9, 'riser'], [B.kya, 'hit'], [B.kya, 'kyaburst'], [B.do5, 'riffle'], [B.tirepan5, 'hit', { g: 0.6 }], [B.sattar6, 'scribble'], [B.sadsath6, 'stamp'], [B.untees6, 'paper'],
    [B.chhiyaasath6, 'hit', { g: 0.5 }], [B.comment7, 'hit', { g: 0.5 }], [B.aadha7, 'hit', { g: 0.6 }], [B.st[7], 'sting', { g: 0.6 }]],
  // collage blocks on the desk (far, soft focus) and out-of-focus scraps passing the lens (near)
  blocks: [[820, 600, 520, 1100, 'TERRA', 0.12], [180, 1500, 460, 700, 'CREAM', -0.08], [40, 2700, 340, 1100, 'SKY', -0.06], [900, 3500, 420, 600, 'MUSTARD', 0.09],
    [860, 4600, 560, 1000, 'TERRA', 0.07], [50, 6300, 320, 1200, 'SKY', -0.05], [900, 8300, 480, 1100, 'CREAM', 0.1], [200, 9500, 420, 700, 'TERRA', -0.12], [880, 10600, 520, 1000, 'SKY', 0.08],
    [160, 12300, 500, 900, 'MUSTARD', -0.09], [880, 14300, 480, 1000, 'CREAM', 0.08]],
  near: [[-60, 900, 260, 520, 'TERRA', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [-80, 3900, 300, 480, 'CREAM', -0.25], [1150, 5200, 260, 560, 'MUSTARD', 0.18],
    [-70, 6700, 280, 600, 'CREAM', 0.12], [1140, 8000, 300, 520, 'TERRA', -0.2], [-60, 9300, 260, 560, 'MUSTARD', 0.22], [1150, 10700, 280, 480, 'CREAM', -0.12], [-80, 12000, 300, 600, 'TERRA', 0.16], [1140, 13600, 280, 520, 'SKY', -0.14]],
  // cover (art-only frame, thumbnail "plain": true); Instagram grid crop = centre 1080 x 1440, so words stay between y 300 and 1600
  cover: c => VOX.coverCard(c, { claim: ['Just 23 people,', '50% same birthday!'], sub: 'NUMBERS KA JAADU', bean: null,
    art: c => { const P = grid33(23, 6, 230, 880, 120, 110); P.forEach(([px, py], i) => peep33(c, px, py, 30, PEEP33[i % PEEP33.length], 1, i === 8 || i === 19, 0, i));
      print(c, 'cake', 300, 1330, 260, 0, -1, { rot: -0.06, push: 0, cap: '' }); glyph(c, '365?', 760, 1330, 110, VC.MUSTARD, { font: 'Playfair', weight: 800, rot: 0.05 });
      VOX.buddy(c, 900, 1500, 0.6, 1, { pose: 'shock', at: -1, look: [540, 900], seed: 5 }); } }),
});
function buildScenes() { return VOX.load(); }
