// ===== R026 · Japan mein train 20 second jaldi gayi - aur company ne maafi maangi! — VOX CUT on the shared VOX kit (engine/art/vox.js) =====
// One continuous paper world on the Ajeeb Duniya desk (indigo): a station clock, a cut-paper commuter train, the apology letter,
// a row of bowing paper figures, real photos taped in (Tsukuba Express, Tokyo + Tokaido cities from the ISS, the Shinkansen at Fuji).
// Every beat is cued on a spoken word (timeline words from build_voice.py).
const KB_SAFE = true;
const KB_MOTION = false;                                  // the kit has its own camera (push-ins, punches, glides): no series camera / wipes
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const { C: VC, SY, stp, pop, inn, smo, SHOT, SENT, paper, strip, head, marker, doodle, ring, tape, credit, glyph, print, shadow, noShadow } = VOX;
const vxArrow = VOX.arrowTo;
const now26 = () => (typeof NOW_T !== 'undefined' ? NOW_T : 0);

// ---------- small cut-paper pieces for this reel ----------
function shape26(c, pts, col, lift = 1) {   // a filled polygon with a paper look
  const P = new Path2D(); pts.forEach(([x, y], i) => (i ? P.lineTo(x, y) : P.moveTo(x, y))); P.closePath();
  c.save(); shadow(c, lift); c.fillStyle = col; c.fill(P); noShadow(c);
  c.save(); c.clip(P); c.globalAlpha = 0.4; c.globalCompositeOperation = 'multiply'; c.drawImage(VOX.texture(), -600, -600, 1200, 1200); c.restore();
  c.strokeStyle = 'rgba(255,255,255,0.35)'; c.lineWidth = 3; c.stroke(P); c.restore();
}
// a cut-paper commuter train (side view, no logos): silver body, a red stripe, sky windows, a sloped nose pointing right
function train26(c, x, y, len, s = 1, { cars = 2, col = '#D9DCE2', stripe = VC.TERRA, rot = 0, shake = 0 } = {}) {
  if (s <= 0) return; const a = VOX.air(s), h = 150, cw = len / cars;
  c.save(); c.translate(x, y - a * 40 + shake); c.rotate(rot); c.scale(s, s);
  for (let k = 0; k < cars; k++) {
    const x0 = -len / 2 + k * cw, last = k === cars - 1, nose = last ? 90 : 0;
    const pts = last ? [[x0, -h / 2], [x0 + cw - nose, -h / 2], [x0 + cw, h * 0.18], [x0 + cw, h / 2], [x0, h / 2]] : [[x0, -h / 2], [x0 + cw - 8, -h / 2], [x0 + cw - 8, h / 2], [x0, h / 2]];
    shape26(c, pts, col, 1.3);
    c.fillStyle = stripe; c.fillRect(x0, h * 0.08, cw - (last ? 4 : 8), 18);
    c.fillStyle = VC.SKY2; for (let i = 0; i < 4; i++) { const wx = x0 + 22 + i * ((cw - nose - 40) / 4); c.fillRect(wx, -h * 0.32, (cw - nose - 40) / 4 - 16, 46); }
    if (last) { c.fillStyle = VC.SKY2; c.beginPath(); c.moveTo(x0 + cw - nose + 6, -h * 0.36); c.lineTo(x0 + cw - nose * 0.25, -h * 0.36); c.lineTo(x0 + cw - 6, h * 0.05); c.lineTo(x0 + cw - nose + 6, h * 0.05); c.closePath(); c.fill(); }
    c.fillStyle = VC.INK; [0.2, 0.36, 0.64, 0.8].forEach(f => { c.beginPath(); c.arc(x0 + cw * f, h / 2 + 8, 15, 0, 6.283); c.fill(); });
  }
  c.restore();
}
// a paper station clock with a ticking second hand (hh:mm shown by the hands, sec drives the red hand)
function clock26(c, x, y, r, hh, mm, sec, s = 1, { label = '' } = {}) {
  if (s <= 0) return; const a = VOX.air(s); c.save(); c.translate(x, y - a * 40); c.scale(s, s);
  const P = new Path2D(); P.arc(0, 0, r, 0, 6.283); c.save(); shadow(c, 1.3); c.fillStyle = VC.PAPER; c.fill(P); noShadow(c); c.restore();
  c.strokeStyle = VC.INK; c.lineWidth = r * 0.07; c.stroke(P);
  for (let i = 0; i < 60; i++) { const an = i / 60 * 6.283, big = i % 5 === 0; c.lineWidth = big ? r * 0.04 : r * 0.015; c.beginPath(); c.moveTo(Math.sin(an) * r * (big ? 0.78 : 0.85), -Math.cos(an) * r * (big ? 0.78 : 0.85)); c.lineTo(Math.sin(an) * r * 0.92, -Math.cos(an) * r * 0.92); c.stroke(); }
  const ah = ((hh % 12) + mm / 60) / 12 * 6.283, am = (mm + sec / 60) / 60 * 6.283, as = Math.floor(sec) / 60 * 6.283;   // stepped second hand
  c.lineCap = 'round'; c.strokeStyle = VC.INK; c.lineWidth = r * 0.08; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.sin(ah) * r * 0.48, -Math.cos(ah) * r * 0.48); c.stroke();
  c.lineWidth = r * 0.05; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.sin(am) * r * 0.72, -Math.cos(am) * r * 0.72); c.stroke();
  c.strokeStyle = VC.TERRA2; c.lineWidth = r * 0.025; c.beginPath(); c.moveTo(-Math.sin(as) * r * 0.15, Math.cos(as) * r * 0.15); c.lineTo(Math.sin(as) * r * 0.82, -Math.cos(as) * r * 0.82); c.stroke();
  c.fillStyle = VC.TERRA2; c.beginPath(); c.arc(0, 0, r * 0.06, 0, 6.283); c.fill();
  if (label) { c.font = `800 ${Math.round(r * 0.16)}px Montserrat`; c.textAlign = 'center'; c.fillStyle = VC.INK; c.fillText(label, 0, r * 0.45); }
  c.restore();
}
// a little paper person (no face) who bows from the waist; k = 0 upright .. 1 deep bow
function bower26(c, x, gy, sc, k, col, s = 1) {
  if (s <= 0) return; const a = VOX.air(s); c.save(); c.translate(x, gy - a * 30); c.scale(sc * s, sc * s);
  shape26(c, [[-22, 0], [-10, -120], [10, -120], [22, 0]], VC.INK, 0.8);                // legs
  c.save(); c.translate(0, -118); c.rotate(k * 1.0);
  shape26(c, [[-34, 0], [-30, -130], [30, -130], [34, 0]], col, 1.1);                  // body
  c.fillStyle = VC.PAPER; c.fillRect(-8, -128, 16, 50); c.fillStyle = VC.TERRA2; c.fillRect(-5, -110, 10, 40);   // shirt + tie
  c.save(); shadow(c, 1); c.fillStyle = '#F2C9A0'; c.beginPath(); c.arc(0, -168, 34, 0, 6.283); c.fill(); noShadow(c); c.restore();
  c.fillStyle = VC.INK; c.beginPath(); c.arc(0, -176, 34, Math.PI * 1.05, Math.PI * 1.95); c.fill();   // hair
  c.restore(); c.restore();
}
function stampMark26(c, x, y, T, t, text, sub = '', rot = -0.2, col = VC.TERRA2, fs = 34, alpha = 1) {
  if (T < t || alpha <= 0) return; const sa = T < t + 0.17 ? 1.5 : 1;
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(sa, sa); c.globalAlpha = 0.92 * alpha; c.strokeStyle = col; c.lineWidth = 10; c.beginPath(); c.arc(0, 0, 130, 0, Math.PI * 2); c.stroke();
  c.lineWidth = 3; c.beginPath(); c.arc(0, 0, 108, 0, Math.PI * 2); c.stroke(); c.font = `900 ${fs}px Montserrat`; c.fillStyle = col; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.fillText(text, 0, sub ? -14 : 0); if (sub) { c.font = '800 22px Montserrat'; c.fillText(sub, 0, 30); } c.restore();
}
function source26(c, txt, x, y, s, alpha = 1) { strip(c, txt, x, y, { s, alpha, col: VC.PAPER, ink: VC.INK, font: '800 24px Montserrat', ls: '3px', rot: 0.02, padX: 22, padY: 12 }); }
// Kya baat hai! — a paper sunburst + confetti (no white flash)
function kyaBurst26(c, y, T, tk, tEnd, cy = 900) {
  if (T <= tk - 0.05) return; const a = inn(T, tk, 0.25) * (1 - inn(T, tEnd - 0.3, 0.6)); if (a <= 0) return;
  c.save(); c.globalAlpha = a; c.translate(540, y + cy); c.rotate(stp(T) * 0.25);
  for (let i = 0; i < 18; i++) { c.fillStyle = i % 2 ? VC.MUSTARD : VC.TERRA; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1500, (i / 18) * Math.PI * 2, ((i + 1) / 18) * Math.PI * 2); c.closePath(); c.fill(); }
  c.restore();
  strip(c, 'Kya baat hai!', 540, y + cy - 60, { font: 'italic 800 110px PlayfairI, Playfair', col: VC.PAPER, ink: VC.INK, s: pop(T, tk + 0.05, 0.3), rot: -0.04, padX: 50, padY: 30, ls: '0px', alpha: a });
  const r = rng(9); for (let i = 0; i < 40; i++) { const x = r() * W, sp = 300 + r() * 500, yy = y + 200 + ((stp(T) - tk) * sp + r() * 600) % 1500, col = [VC.PAPER, VC.SKY, VC.TERRA2, VC.CREAM][i % 4];
    paper(c, x, yy, 26 + r() * 20, 14 + r() * 10, col, { rot: r() * 6 + stp(T) * (r() - 0.5) * 4, seed: 100 + i, lift: 0.4, alpha: a }); }
}

// ---------- stations ----------
function st0(c, T, B) {   // "In Japan a train left 20 seconds early... and the company apologised! Yes, not late... early!"
  const y = SY(0), tq = B.haan, out = 1 - inn(T, tq - 0.2, 0.35);
  // a station platform strip and the clock; the train sits, then pulls out early on "जल्दी"
  c.save(); c.globalAlpha *= out;
  paper(c, 540, y + 1010, 1000, 34, VC.GREY, { seed: 201, rot: 0, lift: 0.8, s: pop(T, 0.6) });
  const sec = 20 + clamp((T - 0.7) / 1.5) * 20;   // the second hand ticks round to 9:44:20 while Bunty says "20 seconds"
  clock26(c, 300, y + 560, 150, 9, 44, T < B.jaldi1 ? sec : 20, pop(T, 0.65, 0.4), { label: '9:44' });
  const go = smo(T, B.jaldi1, 1.4), shake = T > B.jaldi1 - 0.3 && T < B.jaldi1 ? Math.sin(T * 80) * 3 : 0;
  train26(c, 540 + go * 900, y + 920, 860, pop(T, 0.75, 0.4), { cars: 2, shake });
  if (go > 0.02) for (let i = 0; i < 3; i++) doodle(c, [[120 + go * 600 - i * 40, y + 880 + i * 30], [40 + go * 600 - i * 40, y + 880 + i * 30]], inn(T, B.jaldi1 + 0.1 + i * 0.08, 0.3), VC.CREAM, 6);   // speed lines
  glyph(c, '20', 720, y + 560, 190, VC.MUSTARD, { font: 'Playfair', weight: 800, s: pop(T, B.bees1, 0.3), rot: -0.05 });
  strip(c, 'SECONDS EARLY!', 720, y + 690, { s: pop(T, B.jaldi1, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 40px Montserrat', ls: '3px', rot: 0.03 });
  if (T > B.company1) { const sN = pop(T, B.company1, 0.35); paper(c, 540, y + 1110, 560, 150, VC.PAPER, { seed: 202, rot: -0.03, s: sN, lift: 1.3 });
    head(c, 'We are sorry!', 540, y + 1135, { size: 70, italic: true, col: VC.INK, s: sN, rot: -0.03 });
    marker(c, 300, y + 1155, 480, 14, VC.TERRA, inn(T, B.maafi1, 0.4), 7); credit(c, 'the train company', 540, y + 1212, inn(T, B.company1 + 0.4)); }
  c.restore();
  // "Yes, not late... early!"
  if (T > tq - 0.2) {
    const sL = pop(T, tq, 0.3);
    strip(c, 'LATE', 330, y + 640, { s: sL, col: VC.SKY, font: '900 92px Montserrat', ls: '6px', rot: -0.06, padX: 50, padY: 26 });
    if (T > B.nahi1) { c.save(); c.strokeStyle = VC.TERRA2; c.lineWidth = 16; c.lineCap = 'round'; const p = inn(T, B.nahi1, 0.25); c.beginPath(); c.moveTo(180, y + 690); c.lineTo(180 + 300 * p, y + 690 - 110 * p); c.stroke(); c.restore(); }
    head(c, 'Nahi!', 340, y + 800, { size: 60, italic: true, col: VC.CREAM, s: pop(T, B.nahi1 + 0.05, 0.3), rot: -0.05 });
    const sE = pop(T, B.jaldi2, 0.3);
    strip(c, 'EARLY!', 690, y + 980, { s: sE * (1 + 0.03 * Math.sin(stp(T) * 9)), col: VC.TERRA, ink: VC.PAPER, font: 'italic 800 130px PlayfairI, Playfair', ls: '0px', rot: 0.04, padX: 50, padY: 24 });
    ring(c, 690, y + 975, 280, 120, inn(T, B.jaldi2 + 0.2, 0.45), VC.MUSTARD, 9);
    VOX.buddy(c, 190, y + 1000, 0.72, T, { pose: T < B.jaldi2 ? 'peek' : 'shock', at: tq + 0.1, out: B.st[1] - 0.4, look: [690, y + 980], seed: 1 });
  }
}
function st1(c, T, B) {   // "14 November 2017, a station near Tokyo... due at 9:44:40... but it left 20 seconds early!"
  const y = SY(1), t0 = B.st[1], tv = SHOT(2).vStart;
  // date chips: 14 · NOV · 2017 land with the words
  const dOut = 1 - inn(T, B.train2 - 0.2, 0.4);
  if (dOut > 0) { strip(c, '14', 300, y + 430, { s: pop(T, tv + 0.05), font: '900 80px Playfair', col: VC.PAPER, rot: -0.05, alpha: dOut });
    strip(c, 'NOV', 520, y + 430, { s: pop(T, tv + 0.55), font: '900 80px Playfair', col: VC.CREAM, rot: 0.04, alpha: dOut });
    strip(c, '2017', 780, y + 430, { s: pop(T, tv + 1.2), font: '900 80px Playfair', col: VC.MUSTARD, rot: -0.03, alpha: dOut }); }
  // Tokyo from space (real NASA photo): "a station near Tokyo"
  const tT = B.tokyo, oT = 1 - inn(T, B.train2 - 0.1, 0.35);
  if (oT > 0 && T > tT - 0.05) { const pr = print(c, 'tokyo', 540, y + 860, 660, T, tT, { rot: -0.03, focus: [0.62, 0.45], push: 0.18, dur: 4, s: pop(T, tT, 0.4) * oT, cap: 'Tokyo at night from the ISS · NASA · public domain' });
    if (pr && oT > 0.5) { ring(c, 600, y + 780, 110, 80, inn(T, tT + 0.5, 0.5), VC.MUSTARD, 8);
      strip(c, 'TOKYO', 600, y + 640, { s: pop(T, tT + 0.6), col: VC.MUSTARD, font: '900 38px Montserrat', ls: '5px', rot: -0.03 });
      vxArrow(c, 880, y + 600, 760, y + 720, inn(T, B.station2, 0.5), VC.CREAM, 7);
      strip(c, 'A STATION NEARBY', 820, y + 560, { s: pop(T, B.station2), col: VC.CREAM, font: '800 30px Montserrat', ls: '3px', rot: 0.04 }); } }
  // the real train (Tsukuba Express TX-1000) + the timetable board
  const tr = B.train2;
  if (T > tr - 0.05) {
    print(c, 'train', 540, y + 640, 600, T, tr, { rot: 0.025, focus: [0.4, 0.55], push: 0.14, dur: 5, s: pop(T, tr, 0.4), cap: 'Tsukuba Express TX-1000 · inukkoro / Flickr · CC BY-SA 2.0' });
    const sB = pop(T, B.nau2, 0.4); paper(c, 540, y + 1080, 760, 250, VC.INK, { seed: 211, rot: -0.01, s: sB, lift: 1.3 });
    if (sB > 0) { c.save(); c.translate(540, y + 1080); c.rotate(-0.01); c.scale(sB, sB); c.textBaseline = 'middle';
      c.font = '800 30px Montserrat'; c.letterSpacing = '4px'; c.fillStyle = VC.CREAM; c.textAlign = 'left'; c.fillText('DUE', -340, -60); c.fillText('LEFT', -340, 50);
      c.letterSpacing = '2px'; c.font = '800 70px Montserrat'; c.textAlign = 'right';
      const due = T < B.chaal2 ? (T < B.chav2 ? '9:--:--' : '9:44:--') : '9:44:40'; c.fillStyle = '#FFB648'; c.fillText(due, 330, -60);
      if (T > B.par2) { c.fillStyle = VC.TERRA; c.fillText('9:44:20', 330, 50); }
      c.restore();
      ring(c, 680, y + 1020, 210, 58, inn(T, B.chaal2, 0.4) * (1 - inn(T, B.par2, 0.2)), VC.SKY, 7);
      strip(c, 'ON TIME = 9:44:40', 760, y + 900, { s: pop(T, B.chaal2 + 0.1, 0.3) * (T < B.bees2 - 0.1 ? 1 : 0), col: VC.SKY, font: '900 36px Montserrat', ls: '2px', rot: 0.04 }); }
    if (T > B.bees2) { strip(c, '20 SEC EARLY!', 760, y + 900, { s: pop(T, B.bees2, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 50px Montserrat', ls: '2px', rot: -0.06 });
      ring(c, 700, y + 1130, 230, 62, inn(T, B.bees2 + 0.15, 0.4), VC.MUSTARD, 8); }
    VOX.buddy(c, 115, y + 1190, 0.55, T, { pose: T < B.chav2 ? 'idle' : T < B.par2 ? 'point' : 'shock', target: [540, y + 1020], at: B.nau2 + 0.2, out: B.st[2] - 0.4, look: [540, y + 1120], seed: 6 });
    if (T > B.pahle2) source26(c, 'SOURCE: NPR · NZ HERALD', 540, y + 1250, pop(T, B.pahle2 + 0.2));
  }
}
function st2(c, T, B) {   // the apology letter, then: nobody missed it, the next train was 4 minutes away
  const y = SY(2), t0 = B.st[2], tL = B.likha3;
  const sP = pop(T, B.company3, 0.4), up = smo(T, B.jabki3 - 0.1, 0.6);
  const ly = y + lerp(800, 620, up), sc = lerp(1, 0.82, up);
  if (sP > 0) { paper(c, 540, ly, 820 * sc, 560 * sc, VC.PAPER, { rot: -0.02, seed: 221, s: sP, lift: 1.4, crease: true });
    c.save(); c.translate(540, ly); c.rotate(-0.02); c.scale(sP * sc, sP * sc);
    c.fillStyle = VC.TERRA2; c.fillRect(-410, -280, 820, 76); c.font = '800 34px Montserrat'; c.letterSpacing = '6px'; c.fillStyle = VC.PAPER; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('OFFICIAL APOLOGY · 14 NOV 2017', 0, -242);
    c.letterSpacing = '0px'; c.font = 'italic 600 48px PlayfairI, Playfair'; c.fillStyle = VC.INK; c.textAlign = 'left';
    const L = ['"We deeply apologise', 'for the severe', 'inconvenience imposed', 'upon our customers."'], tw = [B.yatri3, B.bhari3, B.asuv3, B.ke3];
    L.forEach((ln, i) => { const p = inn(T, tw[i] - 0.15, 0.5); if (p <= 0) return; c.save(); c.beginPath(); c.rect(-380, -170 + i * 70 - 40, 780 * p, 80); c.clip(); c.fillText(ln, -360, -150 + i * 70); c.restore(); });
    c.restore();
    if (!up) { marker(c, 330, y + 670, 200, 16, VC.MUSTARD, inn(T, B.gahra3, 0.35), 21); marker(c, 260, y + 740, 190, 16, VC.MUSTARD, inn(T, B.gahra3 + 0.3, 0.35), 22); }
    tape(c, 200, ly - 280 * sc, -0.45); tape(c, 880, ly - 280 * sc, 0.4);
    source26(c, 'AS QUOTED BY AFP · NPR', 540, ly + 300 * sc, pop(T, B.khed3), 1);
    strip(c, 'REAL QUOTE', 250, ly - 330 * sc, { s: pop(T, B.yatri3, 0.3) * (1 - up), col: VC.MUSTARD, font: '900 32px Montserrat', ls: '4px', rot: -0.08 });
    strip(c, '(for 20 seconds!)', 760, ly + 210 * sc, { s: pop(T, B.asuv3 + 0.3, 0.3) * (1 - up), col: VC.TERRA, ink: VC.PAPER, font: 'italic 800 40px PlayfairI, Playfair', ls: '0px', rot: 0.06 });
    VOX.buddy(c, 960, y + 1060, 0.55, T, { pose: 'shock', at: B.bhari3, out: B.jabki3, look: [540, y + 760], seed: 11 }); }
  // "Even though nobody missed the train, and the next one was due in four minutes!"
  if (T > B.jabki3) {
    paper(c, 330, y + 1080, 300, 300, VC.PAPER, { seed: 223, rot: -0.06, s: pop(T, B.kisi3, 0.35), lift: 1.2 });
    stampMark26(c, 330, y + 1080, T, B.nahi3, 'MISSED: 0', 'NOBODY!', -0.18, VC.TERRA2, 40);
    const sC = pop(T, B.agli3, 0.35), m = clamp((T - B.chaar3) / 1.4) * 4;
    clock26(c, 760, y + 1060, 120, 9, 44 + m, 40 + (T - B.agli3) * 20, sC, { label: 'NEXT' });
    strip(c, 'NEXT TRAIN: 4 MIN', 760, y + 1225, { s: pop(T, B.chaar3, 0.3), col: VC.SKY, font: '900 34px Montserrat', ls: '2px', rot: 0.03 });
    VOX.buddy(c, 920, y + 830, 0.55, T, { pose: 'shock', at: B.jabki3 + 0.1, out: B.st[3] - 0.4, look: [330, y + 1080], seed: 7 });
  }
}
function st3(c, T, B) {   // "Whose mistake? The conductor hadn't checked the timetable properly. A 20-second slip... and an apology from the whole company! Kya baat hai!"
  const y = SY(3), t0 = B.st[3], tk = B.kya, tb = B.bees4, out1 = 1 - inn(T, tb - 0.2, 0.35);
  // "Whose mistake?" → a timetable sheet under a magnifier, struck NOT CHECKED
  if (out1 > 0) { c.save(); c.globalAlpha *= out1;
    head(c, 'Galti kiski?', 540, y + 470, { size: 104, italic: true, s: pop(T, B.galti4, 0.35), rot: -0.03 });
    const sT = pop(T, B.conductor4, 0.4); paper(c, 540, y + 900, 640, 520, VC.PAPER, { seed: 231, rot: 0.02, s: sT, lift: 1.3 });
    if (sT > 0) { c.save(); c.translate(540, y + 900); c.rotate(0.02); c.scale(sT, sT); c.font = '800 34px Montserrat'; c.letterSpacing = '5px'; c.fillStyle = VC.TERRA2; c.textAlign = 'center'; c.fillText('TIMETABLE', 0, -200); c.letterSpacing = '0px';
      c.font = '700 36px Montserrat'; c.fillStyle = VC.INK; ['9:36:40', '9:40:40', '9:44:40', '9:48:40'].forEach((tt, i) => { c.textAlign = 'left'; c.fillText(tt, -240, -120 + i * 78); c.fillStyle = 'rgba(20,24,35,0.25)'; c.fillRect(0, -132 + i * 78, 220, 14); c.fillStyle = VC.INK; });
      c.restore();
      ring(c, 440, y + 925, 150, 46, inn(T, B.timetable4, 0.4), VC.MUSTARD, 7);   // "9:44:40" row
      const mx = lerp(700, 470, smo(T, B.conductor4 + 0.3, 1.2)), my = y + 925 + Math.sin(T * 2.4) * 10;
      if (T < B.nahi4 + 0.6) { c.save(); c.translate(mx, my); c.strokeStyle = VC.INK; c.lineWidth = 18; shadow(c, 1.2); c.beginPath(); c.arc(0, 0, 90, 0, 6.283); c.stroke(); c.lineWidth = 22; c.beginPath(); c.moveTo(64, 64); c.lineTo(150, 150); c.stroke(); noShadow(c); c.restore(); } }
    stampMark26(c, 680, y + 1060, T, B.nahi4, 'NOT', 'CHECKED', 0.22, VC.TERRA2, 52);
    VOX.buddy(c, 150, y + 1120, 0.55, T, { pose: 'point', at: B.conductor4, out: tb - 0.3, target: [400, y + 925], look: [440, y + 925], seed: 3 });
    c.restore(); }
  // "A 20-second slip... and an apology from the whole company!"
  if (T > tb - 0.1 && T < tk + 0.2) { const o2 = 1 - inn(T, tk - 0.1, 0.25);
    c.save(); c.globalAlpha *= o2;
    glyph(c, '20', 320, y + 560, 240, VC.MUSTARD, { font: 'Playfair', weight: 800, s: pop(T, tb, 0.3), rot: -0.05 });
    strip(c, 'SECOND SLIP', 320, y + 720, { s: pop(T, B.chook4), col: VC.CREAM, font: '900 36px Montserrat', ls: '3px', rot: 0.03 });
    glyph(c, '=', 560, y + 600, 160, VC.CREAM, { s: pop(T, B.poori4, 0.3) });
    strip(c, 'THE WHOLE', 800, y + 540, { s: pop(T, B.poori4 + 0.1), col: VC.TERRA, ink: VC.PAPER, font: '900 40px Montserrat', ls: '3px', rot: -0.04 });
    strip(c, 'COMPANY SORRY', 800, y + 620, { s: pop(T, B.company4), col: VC.TERRA, ink: VC.PAPER, font: '900 40px Montserrat', ls: '3px', rot: 0.03 });
    // a row of paper staff bow together on "माफ़ी"
    const bow = smo(T, B.maafi4 - 0.1, 0.35) * (1 - 0.15 * Math.sin(Math.max(0, T - B.maafi4) * 3));
    for (let i = 0; i < 7; i++) bower26(c, 150 + i * 130, y + 1210, 0.95, bow, [VC.SKY2, '#2E3A66', VC.SKY2, '#2E3A66', VC.SKY2, '#2E3A66', VC.SKY2][i], pop(T, B.poori4 + 0.08 * i, 0.3));
    c.restore(); }
  kyaBurst26(c, y, T, tk, B.st[4], 900);
  VOX.buddy(c, 800, y + 1180, 0.85, T, { pose: 'cheer', at: tk + 0.1, out: B.st[4] - 0.3, look: [540, y + 840], seed: 2 });
}
function st4(c, T, B) {   // "And their bullet train? Tokaido Shinkansen: average delay ~1.5 min per train... counting storms and earthquakes!"
  const y = SY(4), t0 = B.st[4], tb = B.bullet5, tc = B.train5;
  head(c, 'Bullet train?', 540, y + 420, { size: 96, italic: true, s: pop(T, tb - 0.1, 0.35), rot: -0.03, alpha: 1 - inn(T, tc - 0.2, 0.3) });
  // the Shinkansen with Fuji (real photo), then the Tokaido cities at night from the ISS with the line drawn through them
  const oS = 1 - inn(T, tc - 0.15, 0.35);
  if (T > tb && oS > 0) { const pr = print(c, 'shinkansen', 540, y + 660, 620, T, tb, { rot: -0.025, focus: [0.72, 0.5], push: 0.2, dur: 4, s: pop(T, tb, 0.4) * oS, cap: 'N700 Shinkansen and Mt Fuji · Charlie fong / Wikimedia · CC BY-SA 4.0' });
    if (pr) { ring(c, 650, y + 662, 220, 34, inn(T, B.tokaido5 + 0.3, 0.5), VC.TERRA, 7); strip(c, 'TOKAIDO SHINKANSEN', 540, y + 490, { s: pop(T, B.tokaido5), col: VC.MUSTARD, font: '900 34px Montserrat', ls: '3px', rot: 0.03 }); } }
  const tr = B.shink5, oR = 1 - inn(T, B.toofan5 - 0.15, 0.35);
  if (T > tr && oR > 0) { const w = 700, pr = print(c, 'route', 540, y + 1010, w, T, tr, { rot: 0.02, focus: [0.5, 0.5], push: 0.1, dur: 5, s: pop(T, tr, 0.4) * oR, cap: 'Tokyo, Nagoya, Osaka at night from the ISS · NASA' });
    if (pr && oR > 0.5) { const h = pr.h, P = [[0.22, 0.48], [0.53, 0.5], [0.77, 0.42]].map(([u, v]) => [540 + (u - 0.5) * w, y + 1010 + (v - 0.5) * h]);
      c.save(); c.setLineDash([18, 12]); doodle(c, P, inn(T, tr + 0.6, 1.0), VC.MUSTARD, 7); c.restore();
      strip(c, 'THE LINE JOINS THESE 3 CITIES', 540, y + 1150, { s: pop(T, tr + 0.9), col: VC.CREAM, font: '800 26px Montserrat', ls: '2px', rot: -0.02 }); } }
  // average delay counter: 0.0 → 1.6 MIN per train (FY2023), a stopwatch spinning
  if (T > tc - 0.1) { const k = clamp((T - B.dedh5 + 0.6) / 1.0), v = (1.6 * easeOut(k)).toFixed(1);
    strip(c, 'AVERAGE DELAY PER TRAIN', 540, y + 440, { s: pop(T, tc), col: VC.CREAM, font: '800 34px Montserrat', ls: '3px', rot: -0.02 });
    clock26(c, 260, y + 660, 110, 0, 0, (T - tc) * 30, pop(T, tc + 0.1, 0.4));
    strip(c, v + ' MIN', 640, y + 660, { s: pop(T, B.sirf5, 0.3) * (T > B.dedh5 + 0.4 && T < B.dedh5 + 0.6 ? 1.1 : 1), font: '900 120px Playfair', col: VC.TERRA, ink: VC.PAPER, rot: -0.03, ls: '0px', padX: 40, padY: 20 });
    strip(c, '~ dedh minute', 640, y + 800, { s: pop(T, B.dedh5 + 0.3), font: 'italic 700 44px PlayfairI, Playfair', col: VC.MUSTARD, rot: 0.03, ls: '0px' });
    source26(c, 'SOURCE: JR CENTRAL · FY2023', 540, y + 885, pop(T, B.dedh5 + 0.6)); }
  if (T > B.toofan5 - 0.1) { const sT = pop(T, B.toofan5, 0.35);
    strip(c, 'STORMS', 250, y + 1030, { s: sT, col: VC.SKY, font: '900 46px Montserrat', ls: '3px', rot: -0.05 });
    strip(c, '+ EARTHQUAKES', 720, y + 1030, { s: pop(T, B.bhookamp5, 0.35), col: VC.SKY, font: '900 46px Montserrat', ls: '3px', rot: 0.04 });
    doodle(c, [[260, y + 1085], [230, y + 1135], [280, y + 1135], [250, y + 1200]], inn(T, B.toofan5 + 0.2, 0.4), VC.MUSTARD, 9);   // lightning
    const q = inn(T, B.bhookamp5 + 0.2, 0.6), pts = []; for (let i = 0; i <= 16; i++) pts.push([560 + i * 22, y + 1115 + ((i % 2) ? -30 : 30) * (i % 4 === 1 ? 1.4 : 1)]); doodle(c, pts, q, VC.TERRA, 7);   // quake line
    strip(c, 'ALL INCLUDED!', 540, y + 1200, { s: pop(T, B.milakar5, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 40px Montserrat', ls: '3px', rot: -0.02 });
    VOX.buddy(c, 920, y + 880, 0.6, T, { pose: 'shock', at: B.toofan5, out: B.st[5] - 0.4, look: [640, y + 660], seed: 8 }); }
}
function st5(c, T, B) {   // "So next time someone says 'coming in five minutes'... say: in Japan, even 20 seconds gets an apology!"
  const y = SY(5), t0 = B.st[5], tb = B.bolna6, out = 1 - inn(T, tb - 0.2, 0.35);
  if (out > 0) { c.save(); c.globalAlpha *= out;
    const sB = pop(T, B.agli6, 0.4); paper(c, 540, y + 600, 760, 280, VC.PAPER, { seed: 251, rot: -0.03, s: sB, lift: 1.4 });
    shape26(c, [[300, y + 730], [260, y + 830], [380, y + 735]], VC.PAPER, 1.0);   // speech-bubble tail
    if (sB > 0) { head(c, '"Bas 5 minute', 540, y + 590, { size: 76, italic: true, col: VC.INK, s: sB, rot: -0.03 }); head(c, 'mein aa raha hoon..."', 540, y + 680, { size: 62, italic: true, col: VC.INK, s: pop(T, B.aa6, 0.3), rot: -0.03 }); }
    const sp = (T - B.bas6) * 3; clock26(c, 760, y + 1020, 130, 9, 50 + Math.max(0, sp) * 4, sp * 40, pop(T, B.paanch6, 0.4), { label: '5 MIN?' });
    VOX.buddy(c, 290, y + 1080, 0.85, T, { pose: 'wave', at: B.agli6 + 0.3, out: tb - 0.2, look: [540, y + 620], seed: 5 });
    c.restore(); }
  if (T > tb - 0.1) {
    head(c, 'Japan mein...', 540, y + 470, { size: 100, italic: true, s: pop(T, B.japan6, 0.35), rot: -0.03 });
    const go = smo(T, B.japan6, 2.2); train26(c, -500 + go * 1600, y + 700, 760, 1, { cars: 2 });
    glyph(c, '20', 330, y + 950, 230, VC.MUSTARD, { font: 'Playfair', weight: 800, s: pop(T, B.bees6, 0.3), rot: -0.05 });
    strip(c, 'SECONDS', 330, y + 1100, { s: pop(T, B.bees6 + 0.25), col: VC.CREAM, font: '900 40px Montserrat', ls: '4px', rot: 0.03 });
    strip(c, '= SORRY!', 740, y + 990, { s: pop(T, B.maafi6, 0.3) * (1 + 0.03 * Math.sin(stp(T) * 8)), col: VC.TERRA, ink: VC.PAPER, font: 'italic 800 96px PlayfairI, Playfair', ls: '0px', rot: 0.04, padX: 40, padY: 20 });
    VOX.buddy(c, 820, y + 1200, 0.7, T, { pose: 'cheer', at: B.maafi6, out: B.st[6] - 0.3, look: [540, y + 900], seed: 4 });
  }
}
function st6(c, T, B) { VOX.endCard(c, T, SY(6), B.st[6]); }   // end card: Bean holds up FOLLOW / SUBSCRIBE

const STATIONS = [st0, st1, st2, st3, st4, st5, st6];

const SHOTS = VOX.reel({
  photos: { tokyo: 'proof_tokyo.jpg', train: 'proof_train.jpg', shinkansen: 'proof_shinkansen.jpg', route: 'proof_route.jpg' },
  tagText: 'KYA BAAT FACTS',
  theme: 'ODD',
  // every cue is a SPOKEN WORD (timeline words from build_voice.py)
  beats: () => { const w = VOX.word; return {
    bees1: w(1, 'बीस'), jaldi1: w(1, 'जल्दी'), company1: w(1, 'कंपनी'), maafi1: w(1, 'माफ़ी'), haan: SENT(1, 2), nahi1: w(1, 'नहीं...'), jaldi2: w(1, 'जल्दी', 2),
    tokyo: w(2, 'टोक्यो'), station2: w(2, 'स्टेशन...'), train2: w(2, 'ट्रेन'), nau2: w(2, 'नौ'), chav2: w(2, 'चवालीस'), chaal2: w(2, 'चालीस'), par2: w(2, 'पर'), bees2: w(2, 'बीस'), pahle2: w(2, 'पहले'),
    company3: w(3, 'कंपनी'), likha3: w(3, 'लिखा:'), yatri3: w(3, 'यात्रियों'), bhari3: w(3, 'भारी'), asuv3: w(3, 'असुविधा'), ke3: w(3, 'लिए'), gahra3: w(3, 'गहरा'), khed3: w(3, 'खेद'),
    jabki3: w(3, 'जबकि'), kisi3: w(3, 'किसी'), nahi3: w(3, 'नहीं'), agli3: w(3, 'अगली'), chaar3: w(3, 'चार'),
    galti4: w(4, 'ग़लती'), conductor4: w(4, 'कंडक्टर'), timetable4: w(4, 'टाइम-टेबल'), nahi4: w(4, 'नहीं'), bees4: w(4, 'बीस'), chook4: w(4, 'चूक...'), poori4: w(4, 'पूरी'), company4: w(4, 'कंपनी'), maafi4: w(4, 'माफ़ी!'), kya: w(4, 'क्या'),
    bullet5: w(5, 'बुलेट'), tokaido5: w(5, 'टोकाइडो'), shink5: w(5, 'शिंकानसेन'), train5: w(5, 'ट्रेन', 2), sirf5: w(5, 'सिर्फ़'), dedh5: w(5, 'डेढ़'), toofan5: w(5, 'तूफ़ान'), bhookamp5: w(5, 'भूकंप'), milakar5: w(5, 'मिलाकर!'),
    agli6: w(6, 'अगली'), bas6: w(6, 'बस'), paanch6: w(6, 'पाँच'), aa6: w(6, 'आ'), bolna6: w(6, 'बोलना:'), japan6: w(6, 'जापान'), bees6: w(6, 'बीस'), maafi6: w(6, 'माफ़ी') }; },
  stations: STATIONS,
  // camera push-ins: [time, x, station, y at frame centre (station-relative), zoom]
  focus: (B, add) => { const s = B.st;
    add(s[0], 540, 0, 900, 1.0); add(B.jaldi1, 600, 0, 880, 1.04); add(B.company1, 540, 0, 960, 1.02); add(B.haan, 520, 0, 860, 1.04); add(B.jaldi2, 600, 0, 920, 1.07);
    add(s[1], 540, 1, 900, 1.0); add(B.tokyo, 560, 1, 860, 1.05); add(B.train2, 540, 1, 900, 1.0); add(B.par2, 600, 1, 960, 1.05);
    add(s[2], 540, 2, 860, 1.02); add(B.gahra3, 480, 2, 800, 1.06); add(B.jabki3, 540, 2, 940, 1.0); add(B.chaar3, 640, 2, 980, 1.05);
    add(s[3], 540, 3, 880, 1.0); add(B.timetable4, 500, 3, 860, 1.06); add(B.bees4, 540, 3, 880, 1.0); add(B.maafi4, 540, 3, 980, 1.05); add(B.kya, 540, 3, 900, 1.04);
    add(s[4], 540, 4, 800, 1.03); add(B.shink5, 540, 4, 900, 1.0); add(B.train5, 540, 4, 880, 1.03); add(B.toofan5, 540, 4, 940, 1.02);
    add(s[5], 540, 5, 800, 1.0); add(B.paanch6, 640, 5, 900, 1.04); add(B.bolna6, 540, 5, 860, 1.0); add(B.maafi6, 560, 5, 960, 1.05);
    add(s[6], 540, 6, 960, 1.0); },
  // frame 1: the claim on a paper sheet (Bean pops up shocked); it tears open onto the station, and closes again on the last frame (loop)
  hook: { tear: true, kicker: 'A TRAIN IN JAPAN LEFT', claim: ['20 seconds early,', 'and said sorry!'], size: 112 },
  loop: true,
  capKeys: ['early!', 'early...', 'early', 'Japan,'],
  capAnchors: {
    1: [['In', 'जापान'], ['train', 'ट्रेन'], ['20', 'बीस'], ['early...', 'जल्दी'], ['company', 'कंपनी'], ['apologised!', 'माफ़ी'], ['Yes,', 'हाँ,'], ['not', 'नहीं...'], ['early!', 'जल्दी!']],
    2: [['Tokyo...', 'टोक्यो'], ['train', 'ट्रेन'], ['9:44', 'नौ'], ['40', 'चालीस'], ['seconds...', 'सेकंड'], ['but', 'पर'], ['20', 'बीस'], ['early!', 'पहले']],
    3: [['company', 'कंपनी'], ['wrote:', 'लिखा:'], ['deeply', 'गहरा'], ['customers!', 'है!'], ['Even', 'जबकि'], ['nobody', 'किसी'], ['missed', 'छूटी'], ['next', 'अगली'], ['four', 'चार'], ['minutes!', 'मिनट']],
    4: [['Whose', 'ग़लती'], ['conductor', 'कंडक्टर'], ['timetable', 'टाइम-टेबल'], ['A', 'बीस'], ['slip...', 'चूक...'], ['apology', 'माफ़ी!'], ['Kya', 'क्या'], ['baat', 'बात'], ['hai!', 'है!']],
    5: [['bullet', 'बुलेट'], ['Tokaido', 'टोकाइडो'], ['Shinkansen', 'शिंकानसेन'], ['average', 'औसत'], ['delay', 'देरी,'], ['only', 'सिर्फ़'], ['minute', 'मिनट'], ['storms', 'तूफ़ान'], ['earthquakes!', 'भूकंप']],
    6: [['So', 'तो'], ['next', 'अगली'], ['five', 'पाँच'], ["minutes'...", 'हूँ...'], ['say:', 'बोलना:'], ['Japan,', 'जापान'], ['20', 'बीस'], ['apology!', 'माफ़ी']],
  },
  punches: B => [[B.jaldi1, 0.035], [B.jaldi2, 0.05], [B.bees2, 0.04], [B.nahi4, 0.04], [B.maafi4, 0.035], [B.kya, 0.06], [B.dedh5 + 0.4, 0.04], [B.maafi6, 0.05]],
  sounds: B => [[B.jaldi1, 'whoosh2'], [B.nahi1, 'scribble', { d: 0.3 }], [B.jaldi2, 'hit', { g: 0.6 }], [B.par2, 'hit', { g: 0.5 }], [B.likha3, 'scribble', { d: 3.2 }],
    [B.nahi3, 'stamp'], [B.nahi4, 'stamp'], [B.kya - 0.9, 'riser'], [B.kya, 'hit'], [B.kya, 'kyaburst'], [B.dedh5, 'riffle'], [B.toofan5, 'scribble', { d: 0.5 }], [B.japan6, 'whoosh2'], [B.st[6], 'sting', { g: 0.6 }]],
  // collage blocks on the desk (far, soft focus) and out-of-focus scraps passing the lens (near)
  blocks: [[820, 600, 520, 1100, 'TERRA', 0.12], [180, 1500, 460, 700, 'CREAM', -0.08], [40, 2700, 340, 1100, 'SKY', -0.06], [900, 3500, 420, 600, 'MUSTARD', 0.09],
    [860, 4600, 560, 1000, 'TERRA', 0.07], [50, 6300, 320, 1200, 'SKY', -0.05], [900, 8300, 480, 1100, 'CREAM', 0.1], [200, 9500, 420, 700, 'TERRA', -0.12], [880, 10600, 520, 1000, 'SKY', 0.08], [160, 12300, 500, 900, 'MUSTARD', -0.09]],
  near: [[-60, 900, 260, 520, 'TERRA', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [-80, 3900, 300, 480, 'CREAM', -0.25], [1150, 5200, 260, 560, 'MUSTARD', 0.18],
    [-70, 6700, 280, 600, 'CREAM', 0.12], [1140, 8000, 300, 520, 'TERRA', -0.2], [-60, 9300, 260, 560, 'MUSTARD', 0.22], [1150, 10700, 280, 480, 'CREAM', -0.12], [-80, 12000, 300, 600, 'TERRA', 0.16]],
  // cover (art-only frame, thumbnail "plain": true); Instagram grid crop = centre 1080 x 1440, so words stay between y 300 and 1600
  cover: c => VOX.coverCard(c, { claim: ['20 sec early,', 'sorry bola!'], sub: 'JAPAN KI TRAIN', bean: 'shock',
    art: c => { clock26(c, 300, 1040, 170, 9, 44, 20, 1, { label: '9:44:20' }); train26(c, 620, 1180, 720, 1, { cars: 2, rot: -0.03 }); } }),
});
function buildScenes() { return VOX.load(); }
