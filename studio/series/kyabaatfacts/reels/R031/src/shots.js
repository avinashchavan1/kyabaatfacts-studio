// ===== R031 · Samundar ki zameen ka 70% hissa ab tak naapa hi nahi gaya — VOX CUT on the shared VOX kit (engine/art/vox.js) =====
// One continuous paper world on the Samundar Ke Raaz desk (deep blue). Built on CONTENT_FRAMEWORK.md: contrast hook (Mars mapped vs our own
// sea floor, 71% unmapped), proof (NOAA quote + a real NASA sonar map), yardstick (80 paper Indias), reveal (water stops lasers, ships use
// echoes → Kya baat hai!), human detail (Marie Tharp, 1957), India link (Matsya-6000), one comment ask, loop back to Mars.
// Real visuals: NASA Viking Mars mosaic, NASA/JPL OMG multibeam map, NASA Goddard waves clip, the research vessel Alucia (CC BY-SA).
// Every beat is cued on a spoken word (timeline words from build_voice.py).
const KB_SAFE = true;
const KB_MOTION = false;                                  // the kit has its own camera (push-ins, punches, glides): no series camera / wipes
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const { C: VC, SY, stp, pop, inn, smo, SHOT, SENT, paper, strip, head, marker, doodle, ring, tape, credit, glyph, print, shadow, noShadow } = VOX;
const vxArrow31 = VOX.arrowTo;
const SEA31 = '#2F7FB8', SEA31D = '#1B5A8A', MARS31 = '#C8643C', MARS31D = '#9C4526';

// ---------- small cut-paper pieces for this reel ----------
function shape31(c, pts, col, lift = 1) {   // a filled polygon with a paper look
  const P = new Path2D(); pts.forEach(([x, y], i) => (i ? P.lineTo(x, y) : P.moveTo(x, y))); P.closePath();
  c.save(); shadow(c, lift); c.fillStyle = col; c.fill(P); noShadow(c);
  c.save(); c.clip(P); c.globalAlpha = 0.4; c.globalCompositeOperation = 'multiply'; c.drawImage(VOX.texture(), -600, -600, 1200, 1200); c.restore();
  c.strokeStyle = 'rgba(255,255,255,0.35)'; c.lineWidth = 3; c.stroke(P); c.restore();
}
function disc31(c, x, y, r, col, lift = 1) { c.save(); shadow(c, lift); c.fillStyle = col; c.beginPath(); c.arc(x, y, r, 0, 6.283); c.fill(); noShadow(c);
  c.save(); c.beginPath(); c.arc(x, y, r, 0, 6.283); c.clip(); c.globalAlpha = 0.35; c.globalCompositeOperation = 'multiply'; c.drawImage(VOX.texture(), x - r, y - r, r * 2, r * 2); c.restore(); c.restore(); }
// a cut-paper tick or cross badge
function badge31(c, x, y, ok, s = 1, r = 46) {
  if (s <= 0) return; c.save(); c.translate(x, y); c.scale(s, s); disc31(c, 0, 0, r, ok ? VC.GREEN : VC.TERRA2, 1.1);
  c.strokeStyle = VC.PAPER; c.lineWidth = r * 0.2; c.lineCap = 'round'; c.lineJoin = 'round'; c.beginPath();
  if (ok) { c.moveTo(-r * 0.42, 0); c.lineTo(-r * 0.1, r * 0.32); c.lineTo(r * 0.45, -r * 0.35); } else { c.moveTo(-r * 0.36, -r * 0.36); c.lineTo(r * 0.36, r * 0.36); c.moveTo(r * 0.36, -r * 0.36); c.lineTo(-r * 0.36, r * 0.36); }
  c.stroke(); c.restore();
}
// a 10x10 grid of sea-floor squares: `lit` of them mapped (blue), the rest dark with a '?'
function seaGrid31(c, x, y, cell, lit, p, s = 1) {
  if (s <= 0) return; const a = VOX.air(s), G = cell * 10 + 9 * 4; c.save(); c.translate(x, y - a * 40); c.scale(s, s);
  paper(c, 0, 0, G + 50, G + 50, VC.PAPER, { seed: 311, rot: 0, lift: 1.2 });
  const n = Math.round(lit * clamp(p));
  for (let i = 0; i < 100; i++) { const r = Math.floor(i / 10), k = i % 10, cx = -G / 2 + k * (cell + 4), cy = -G / 2 + r * (cell + 4);
    const on = i < n; c.fillStyle = on ? SEA31 : '#1A2230'; c.fillRect(cx, cy, cell, cell);
    if (!on && p >= 1 && ((i * 7) % 5 === 0)) { c.font = `800 ${Math.round(cell * 0.7)}px Montserrat`; c.fillStyle = 'rgba(241,234,221,0.45)'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('?', cx + cell / 2, cy + cell / 2 + 2); } }
  c.restore();
}
// a small tricolour tile = one India (no map outline drawn)
function india31(c, x, y, w, s = 1, rot = 0) {
  if (s <= 0) return; const h = w * 0.66; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s);
  c.save(); shadow(c, 0.6); c.fillStyle = VC.PAPER; c.fillRect(-w / 2 - 3, -h / 2 - 3, w + 6, h + 6); noShadow(c); c.restore();
  c.fillStyle = '#FF9933'; c.fillRect(-w / 2, -h / 2, w, h / 3); c.fillStyle = '#FFFFFF'; c.fillRect(-w / 2, -h / 6, w, h / 3); c.fillStyle = '#138808'; c.fillRect(-w / 2, h / 6, w, h / 3);
  c.strokeStyle = '#000080'; c.lineWidth = Math.max(1.2, w * 0.03); c.beginPath(); c.arc(0, 0, h * 0.13, 0, 6.283); c.stroke(); c.restore();
}
// a paper satellite (body + two panels); a dashed laser beam from it to a target
function sat31(c, x, y, s = 1, rot = 0) {
  if (s <= 0) return; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s);
  shape31(c, [[-150, -26], [-60, -26], [-60, 26], [-150, 26]], VC.SKY2, 0.8); shape31(c, [[60, -26], [150, -26], [150, 26], [60, 26]], VC.SKY2, 0.8);
  c.strokeStyle = 'rgba(20,24,35,0.5)'; c.lineWidth = 3; [-120, -90, 90, 120].forEach(px => { c.beginPath(); c.moveTo(px, -26); c.lineTo(px, 26); c.stroke(); });
  shape31(c, [[-50, -44], [50, -44], [50, 44], [-50, 44]], VC.MUSTARD, 1.1); disc31(c, 0, 52, 18, VC.CREAM, 0.6); c.restore();
}
function beam31(c, x0, y0, x1, y1, p, col = '#FF4B3E', T = 0) {
  if (p <= 0) return; const x = x0 + (x1 - x0) * p, y = y0 + (y1 - y0) * p;
  c.save(); c.strokeStyle = col; c.lineWidth = 9; c.setLineDash([26, 16]); c.lineDashOffset = -stp(T) * 120; c.shadowColor = col; c.shadowBlur = 16;
  c.beginPath(); c.moveTo(x0, y0); c.lineTo(x, y); c.stroke(); c.restore();
}
// sound rings going down from a point (k = progress), echo rings coming back up
function sonar31(c, x, y0, y1, T, t0, col, up = false) {
  if (T < t0) return; for (let i = 0; i < 4; i++) { const ph = ((stp(T) - t0) * 0.7 + i / 4) % 1, yy = up ? y1 - (y1 - y0) * ph : y0 + (y1 - y0) * ph, r = 60 + ph * 160;
    c.save(); c.globalAlpha *= Math.sin(ph * Math.PI) * 0.95; c.strokeStyle = col; c.lineWidth = 8; c.lineCap = 'round'; c.beginPath();
    if (up) c.arc(x, yy + r * 0.3, r, Math.PI * 1.2, Math.PI * 1.8); else c.arc(x, yy - r * 0.3, r, Math.PI * 0.2, Math.PI * 0.8); c.stroke(); c.restore(); }
}
// a paper sea floor profile (hills + a trench) across the station
function floor31(c, y, s = 1) {
  if (s <= 0) return; c.save(); c.translate(0, (1 - Math.min(s, 1)) * 200);
  const pts = [[-20, y + 130]]; for (let i = 0; i <= 14; i++) { const x = i * 80, h = Math.sin(i * 1.3) * 34 + Math.sin(i * 0.6) * 40 + (i === 7 ? 70 : 0); pts.push([x, y + h]); } pts.push([1120, y + 130]);
  shape31(c, pts, '#C9A66B', 1.2); c.restore();
}
// a stopwatch that ticks
function watch31(c, x, y, r, T, t0, s = 1) {
  if (s <= 0) return; c.save(); c.translate(x, y); c.scale(s, s); disc31(c, 0, 0, r, VC.PAPER, 1.2); disc31(c, 0, -r - 14, 14, VC.TERRA, 0.6);
  c.strokeStyle = VC.INK; c.lineWidth = 4; c.beginPath(); c.arc(0, 0, r * 0.82, 0, 6.283); c.stroke();
  const an = -Math.PI / 2 + Math.max(0, stp(T) - t0) * 2.4; c.strokeStyle = VC.TERRA; c.lineWidth = 7; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(an) * r * 0.7, Math.sin(an) * r * 0.7); c.stroke();
  disc31(c, 0, 0, 8, VC.INK, 0.2); c.restore();
}
// a cut-paper research ship (side view) for the drawn scenes
function ship31(c, x, y, sc, s = 1, T = 0) {
  if (s <= 0) return; const rock = Math.sin(stp(T) * 2.2) * 0.03; c.save(); c.translate(x, y + Math.sin(stp(T) * 2.2) * 6); c.rotate(rock); c.scale(sc * s, sc * s);
  shape31(c, [[-200, 0], [200, 0], [160, 70], [-170, 70]], VC.TERRA2, 1.2); shape31(c, [[-110, -70], [60, -70], [60, 0], [-110, 0]], VC.PAPER, 1.0); shape31(c, [[-70, -120], [10, -120], [10, -70], [-70, -70]], VC.CREAM, 0.9);
  c.fillStyle = VC.INK; [-90, -50, -10, 30].forEach(px => c.fillRect(px, -50, 22, 18)); c.restore();
}
// Matsya-6000: a white paper sphere with three portholes (three little crew faces) and an orange frame
function matsya31(c, x, y, sc, s = 1, T = 0) {
  if (s <= 0) return; c.save(); c.translate(x, y); c.rotate(Math.sin(stp(T) * 1.6) * 0.04); c.scale(sc * s, sc * s);
  shape31(c, [[-150, -40], [150, -40], [170, 90], [-170, 90]], VC.SAFFRON, 1.1);
  disc31(c, 0, 0, 120, VC.PAPER, 1.3);
  [[-62, -10], [0, -30], [62, -10]].forEach(([px, py], i) => { disc31(c, px, py, 30, VC.SKY2, 0.4); disc31(c, px, py + 6, 16, '#F2C89B', 0.2);
    c.fillStyle = VC.INK; c.beginPath(); c.arc(px - 5, py + 3, 2.6, 0, 6.283); c.arc(px + 5, py + 3, 2.6, 0, 6.283); c.fill(); });
  c.fillStyle = VC.INK; c.font = '900 22px Montserrat'; c.textAlign = 'center'; c.fillText('MATSYA', 0, 70);
  c.strokeStyle = VC.CREAM; c.lineWidth = 6; [-1, 1].forEach(k => { c.beginPath(); c.moveTo(k * 120, 40); c.lineTo(k * 180, 120); c.stroke(); disc31(c, k * 185, 125, 14, VC.MUSTARD, 0.4); });
  c.restore();
}
function stampMark31(c, x, y, T, t, text, sub = '', rot = -0.2, col = VC.TERRA2, fs = 34) {
  if (T < t) return; const sa = T < t + 0.17 ? 1.5 : 1;
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(sa, sa); c.globalAlpha = 0.92; c.strokeStyle = col; c.lineWidth = 10; c.beginPath(); c.arc(0, 0, 130, 0, Math.PI * 2); c.stroke();
  c.lineWidth = 3; c.beginPath(); c.arc(0, 0, 108, 0, Math.PI * 2); c.stroke(); c.font = `900 ${fs}px Montserrat`; c.fillStyle = col; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.fillText(text, 0, sub ? -14 : 0); if (sub) { c.font = '800 22px Montserrat'; c.fillText(sub, 0, 30); } c.restore();
}
function source31(c, txt, x, y, s, alpha = 1) { strip(c, txt, x, y, { s, alpha, col: VC.PAPER, ink: VC.INK, font: '800 24px Montserrat', ls: '3px', rot: 0.02, padX: 22, padY: 12 }); }
// Kya baat hai! — a paper sunburst + confetti (no white flash)
function kyaBurst31(c, y, T, tk, tEnd, cy = 900) {
  if (T <= tk - 0.05) return; const a = inn(T, tk, 0.25) * (1 - inn(T, tEnd - 0.3, 0.6)); if (a <= 0) return;
  c.save(); c.globalAlpha = a; c.translate(540, y + cy); c.rotate(stp(T) * 0.25);
  for (let i = 0; i < 18; i++) { c.fillStyle = i % 2 ? VC.MUSTARD : SEA31; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1500, (i / 18) * Math.PI * 2, ((i + 1) / 18) * Math.PI * 2); c.closePath(); c.fill(); }
  c.restore();
  strip(c, 'Kya baat hai!', 540, y + cy - 60, { font: 'italic 800 110px PlayfairI, Playfair', col: VC.PAPER, ink: VC.INK, s: pop(T, tk + 0.05, 0.3), rot: -0.04, padX: 50, padY: 30, ls: '0px', alpha: a });
  const r = rng(9); for (let i = 0; i < 40; i++) { const x = r() * W, sp = 300 + r() * 500, yy = y + 200 + ((stp(T) - tk) * sp + r() * 600) % 1500, col = [VC.PAPER, VC.SKY, VC.TERRA2, VC.CREAM][i % 4];
    paper(c, x, yy, 26 + r() * 20, 14 + r() * 10, col, { rot: r() * 6 + stp(T) * (r() - 0.5) * 4, seed: 100 + i, lift: 0.4, alpha: a }); }
}

// ---------- stations ----------
function st0(c, T, B) {   // "We have a better map of Mars than of our own sea floor! More than 70% of the sea floor still hasn't been properly mapped!"
  const y = SY(0), tS = B.samundar1b, out = 1 - inn(T, tS - 0.2, 0.3);
  if (out > 0) { c.save(); c.globalAlpha *= out;
    const pr = print(c, 'mars', 310, y + 720, 380, T, B.mangal1, { rot: -0.04, focus: [0.5, 0.5], push: 0.1, dur: 4, s: pop(T, B.mangal1, 0.4), cap: 'Mars, Viking Orbiter mosaic · NASA · public domain' });
    if (pr) { strip(c, 'MARS', 310, y + 470, { s: pop(T, B.mangal1 + 0.2), col: MARS31, ink: VC.PAPER, font: '900 44px Montserrat', ls: '6px', rot: -0.04 }); badge31(c, 460, y + 560, true, pop(T, B.naqsha1, 0.3)); }
    // our own sea floor: a blue paper sheet, mostly blank
    const sB = pop(T, B.samundar1, 0.4); paper(c, 720, y + 720, 320, 380, SEA31D, { seed: 312, rot: 0.04, s: sB, lift: 1.3 });
    if (sB > 0) { glyph(c, '?', 720, y + 740, 190, VC.PAPER, { s: sB * (1 + 0.05 * Math.sin(stp(T) * 6)), rot: 0.06 }); strip(c, 'OUR SEA FLOOR', 710, y + 470, { s: sB, col: VC.SKY, font: '900 34px Montserrat', ls: '3px', rot: 0.03 }); }
    badge31(c, 850, y + 560, false, pop(T, B.behtar1, 0.3));
    head(c, 'Better map of Mars!', 540, y + 1030, { size: 76, italic: true, s: pop(T, B.behtar1, 0.35), rot: -0.03 });
    VOX.buddy(c, 160, y + 1090, 0.55, T, { pose: 'shock', at: B.behtar1 + 0.1, out: tS - 0.2, look: [540, y + 720], seed: 1 });
    c.restore(); }
  // 71% of the sea floor: not properly mapped (100 squares, 29 lit)
  if (T > tS - 0.15) {
    seaGrid31(c, 360, y + 760, 34, 29, inn(T, B.sattar1, 1.0), pop(T, tS, 0.35));
    glyph(c, '71%', 780, y + 680, 150, VC.MUSTARD, { font: 'Playfair', weight: 800, s: pop(T, B.sattar1, 0.3) * (1 + 0.04 * Math.sin(stp(T) * 8)), rot: 0.05 });
    strip(c, 'NOT MAPPED', 780, y + 800, { s: pop(T, B.naapi1, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 40px Montserrat', ls: '3px', rot: -0.04 });
    strip(c, 'BLUE = MAPPED', 360, y + 1050, { s: pop(T, B.zyada1, 0.3), col: VC.SKY, font: '800 28px Montserrat', ls: '3px', rot: 0.02 });
    VOX.buddy(c, 800, y + 1060, 0.6, T, { pose: 'point', at: B.zyada1, out: B.st[1] - 0.3, target: [360, y + 760], look: [360, y + 760], seed: 2 });
  }
}
function st1(c, T, B) {   // "Don't believe it? NOAA itself says so! In this year's count, less than 29%... so the unknown part could hold all of India about 80 times!"
  const y = SY(1), tC = B.saal2, tY = B.yaani2, out1 = 1 - inn(T, tC - 0.2, 0.3), out2 = 1 - inn(T, tY - 0.2, 0.3);
  if (out1 > 0) { c.save(); c.globalAlpha *= out1;
    head(c, "Don't believe it?", 540, y + 450, { size: 92, italic: true, s: pop(T, SHOT(2).vStart, 0.35), rot: -0.03 });
    const sQ = pop(T, B.noaa2, 0.4); paper(c, 540, y + 790, 780, 380, VC.PAPER, { seed: 321, rot: -0.02, s: sQ, lift: 1.3 });
    if (sQ > 0) { c.save(); c.translate(540, y + 790); c.rotate(-0.02); c.scale(sQ, sQ); c.textAlign = 'center'; c.fillStyle = VC.INK; c.font = 'italic 600 46px PlayfairI, Playfair';
      ['"We know less about the ocean', 'floor than we do about the', 'surface of the Moon and Mars."'].forEach((l, i) => c.fillText(l, 0, -70 + i * 62)); c.restore();
      marker(c, 300, y + 850, 480, 18, VC.TERRA, inn(T, B.yahi2, 0.5), 7); }
    source31(c, 'NOAA OCEAN SERVICE (2022)', 540, y + 1030, pop(T, B.kehta2, 0.3));
    VOX.buddy(c, 860, y + 1080, 0.5, T, { pose: 'hold', at: B.noaa2 + 0.2, out: tC - 0.2, look: [540, y + 790], seed: 3 });
    c.restore(); }
  // the real sonar map: only the strips are mapped
  if (T > tC - 0.2 && out2 > 0) { c.save(); c.globalAlpha *= out2;
    const pr = print(c, 'seafloor', 360, y + 770, 400, T, tC, { rot: -0.03, focus: [0.45, 0.55], push: 0.15, dur: 5, s: pop(T, tC, 0.4), cap: 'Sonar map off Greenland · NASA/JPL-Caltech OMG · PD' });
    if (pr) { ring(c, 380, y + 740, 70, 110, inn(T, B.aaj2, 0.5), VC.MUSTARD, 8); vxArrow31(c, 640, y + 980, 470, y + 830, inn(T, B.tareeqon2 + 0.2, 0.5), VC.CREAM, 7);
      strip(c, 'MAPPED STRIPS', 700, y + 1020, { s: pop(T, B.tareeqon2 + 0.3), col: VC.MUSTARD, font: '900 30px Montserrat', ls: '3px', rot: -0.03 }); }
    glyph(c, '28.7%', 720, y + 600, 118, VC.SKY, { font: 'Playfair', weight: 800, s: pop(T, B.untees2, 0.3) * (1 + 0.04 * Math.sin(stp(T) * 7)), rot: 0.04 });
    strip(c, 'MAPPED BY 2026', 720, y + 720, { s: pop(T, B.kam2, 0.3), col: VC.PAPER, font: '900 32px Montserrat', ls: '3px', rot: 0.03 });
    source31(c, 'SEABED 2030 · GEBCO 2026', 720, y + 810, pop(T, B.naapi2, 0.3));
    VOX.buddy(c, 880, y + 1060, 0.45, T, { pose: 'point', at: tC + 0.3, out: tY - 0.2, target: [380, y + 760], look: [380, y + 760], seed: 4 });
    c.restore(); }
  // the yardstick: ~80 Indias fit in the unmapped part
  if (T > tY - 0.15) {
    head(c, 'Unmapped sea floor =', 540, y + 440, { size: 76, italic: true, s: pop(T, tY, 0.35), rot: -0.03 });
    paper(c, 540, y + 770, 800, 460, SEA31D, { seed: 322, rot: 0.01, s: pop(T, tY, 0.4), lift: 1.2 });
    const t0 = Math.min(B.bharat2, tY + 0.4);
    for (let i = 0; i < 80; i++) { const r = Math.floor(i / 10), k = i % 10, x = 205 + k * 74, yy = y + 590 + r * 52 + Math.sin(stp(T) * 2 + i) * 2;
      india31(c, x, yy, 56, pop(T, t0 + i * 0.022, 0.25), ((i * 37) % 7 - 3) * 0.02); }
    strip(c, '≈ 80 × INDIA', 540, y + 1080, { s: pop(T, B.assi2, 0.3) * (1 + 0.04 * Math.sin(stp(T) * 8)), col: VC.TERRA, ink: VC.PAPER, font: 'italic 800 76px PlayfairI, Playfair', ls: '0px', rot: -0.03, padX: 40, padY: 18 });
    credit(c, 'Unmapped ≈ 258 million km² · India ≈ 3.29 million km²', 540, y + 1135, inn(T, B.assi2 + 0.3));
    VOX.buddy(c, 140, y + 1100, 0.5, T, { pose: 'shock', at: B.assi2, out: B.st[2] - 0.3, look: [540, y + 770], seed: 5 });
  }
}
function st2(c, T, B) {   // "Why so hard? Mars gets measured from above, with lasers and cameras... but seawater won't let lasers or radar reach the bottom!"
  const y = SY(2), tP = B.par3, out = 1 - inn(T, tP - 0.2, 0.3);
  head(c, 'Why so hard?', 540, y + 440, { size: 100, italic: true, s: pop(T, SHOT(3).vStart, 0.35), rot: -0.03, alpha: out });
  if (out > 0) { c.save(); c.globalAlpha *= out;
    sat31(c, 300, y + 620, pop(T, B.upar3, 0.35), -0.08);
    disc31(c, 640, y + 900, 180 * Math.min(1, pop(T, B.mangal3, 0.4)), MARS31, 1.4);
    if (T > B.mangal3) { c.save(); c.globalAlpha *= 0.5; c.fillStyle = MARS31D; [[580, 930, 40], [700, 1030, 30], [610, 1060, 22], [720, 920, 18]].forEach(([px, py, r]) => { c.beginPath(); c.arc(px, y + py - 80, r, 0, 6.283); c.fill(); }); c.restore(); }
    strip(c, 'MARS', 640, y + 1115, { s: pop(T, B.mangal3 + 0.2), col: MARS31, ink: VC.PAPER, font: '900 36px Montserrat', ls: '6px', rot: 0.03 });
    beam31(c, 320, y + 680, 580, y + 760, inn(T, B.laser3, 0.5), '#FF4B3E', T);
    strip(c, 'LASERS + CAMERAS', 760, y + 640, { s: pop(T, B.camera3, 0.3), col: VC.MUSTARD, font: '900 32px Montserrat', ls: '3px', rot: 0.04 });
    badge31(c, 860, y + 780, true, pop(T, B.naap3, 0.3));
    VOX.buddy(c, 190, y + 1070, 0.5, T, { pose: 'idle', at: SHOT(3).vStart + 0.3, out: tP - 0.2, look: [640, y + 980], seed: 6 });
    c.restore(); }
  // seawater: the real waves clip; the laser stops at the surface
  if (T > tP - 0.2) {
    head(c, 'But seawater...', 540, y + 440, { size: 92, italic: true, s: pop(T, B.paani3, 0.35), rot: -0.03 });
    const pr = print(c, 'waves', 540, y + 800, 700, T, tP, { rot: 0.02, focus: [0.5, 0.5], push: 0.1, dur: 5, s: pop(T, tP, 0.4), cap: 'Ocean waves · NASA Goddard (EXPORTS video) · public domain' });
    sat31(c, 230, y + 560, pop(T, tP + 0.1, 0.3) * 0.7, -0.1);
    if (pr) { const yS = y + 700, p = inn(T, B.laser3b, 0.4); beam31(c, 260, y + 590, 260 + (480 - 260) * 1, yS, p, '#FF4B3E', T);
      if (T > B.laser3b + 0.4) { badge31(c, 500, yS, false, pop(T, B.laser3b + 0.4, 0.3), 40); }
      strip(c, 'WATER STOPS LASER & RADAR', 540, y + 1040, { s: pop(T, B.radar3, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 32px Montserrat', ls: '2px', rot: -0.03 }); }
    source31(c, 'NASA · NAUTILUS · ESA', 540, y + 1120, pop(T, B.pahunchne3, 0.3));
    VOX.buddy(c, 880, y + 1070, 0.5, T, { pose: 'shock', at: B.radar3, out: B.st[3] - 0.3, look: [540, y + 800], seed: 7 });
  }
}
function st3(c, T, B) {   // "So ships send sound down... and the time the echo takes to come back tells you how deep it is! Kya baat hai!"
  const y = SY(3), tk = B.kya, tA = B.aur4, out = 1 - inn(T, tk - 0.1, 0.25);
  if (out > 0) { c.save(); c.globalAlpha *= out;
    const pr = print(c, 'ship', 540, y + 520, 460, T, B.jahaaz4, { rot: -0.025, focus: [0.62, 0.66], push: 0.18, dur: 6, s: pop(T, B.jahaaz4, 0.4), cap: "Research vessel Alucia · Alex O'Neal / Wikimedia · CC BY-SA 2.0" });
    if (pr) strip(c, 'A RESEARCH SHIP', 300, y + 340, { s: pop(T, B.jahaaz4 + 0.3), col: VC.MUSTARD, font: '900 30px Montserrat', ls: '3px', rot: -0.04 });
    floor31(c, y + 1020, pop(T, B.neeche4, 0.4));
    sonar31(c, 560, y + 760, y + 980, T, B.aawaaz4, VC.MUSTARD, false);
    if (T > B.aawaaz4) strip(c, 'PING!', 770, y + 800, { s: pop(T, B.aawaaz4, 0.3), col: VC.MUSTARD, font: '900 40px Montserrat', ls: '4px', rot: 0.05 });
    if (T > tA) { sonar31(c, 560, y + 760, y + 980, T, B.goonj4, VC.SKY, true); strip(c, 'ECHO', 330, y + 860, { s: pop(T, B.goonj4, 0.3), col: VC.SKY, font: '900 40px Montserrat', ls: '4px', rot: -0.05 });
      watch31(c, 800, y + 900, 64, T, B.waqt4, pop(T, B.waqt4, 0.35));
      strip(c, 'ECHO TIME = DEPTH', 540, y + 1080, { s: pop(T, B.gehraai4, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 40px Montserrat', ls: '3px', rot: -0.03 }); }
    source31(c, 'SOURCE: NOAA OCEAN EXPLORATION', 560, y + 1165, pop(T, B.kitni4, 0.3));
    VOX.buddy(c, 150, y + 1000, 0.45, T, { pose: 'point', at: B.aawaaz4, out: tk - 0.1, target: [560, y + 900], look: [560, y + 900], seed: 8 });
    c.restore(); }
  kyaBurst31(c, y, T, tk, B.st[4], 900);
  VOX.buddy(c, 800, y + 1080, 0.85, T, { pose: 'cheer', at: tk + 0.1, out: B.st[4] - 0.3, look: [540, y + 840], seed: 9 });
}
function st4(c, T, B) {   // "And in 1957, the first map of the North Atlantic floor was made by Marie Tharp with her partner... even though, as a woman, she wasn't allowed on that ship!"
  const y = SY(4), tJ = B.jabki5, out = 1 - inn(T, tJ - 0.2, 0.3);
  if (out > 0) { c.save(); c.globalAlpha *= out;
    strip(c, '1957', 540, y + 420, { s: pop(T, B.sattavan5, 0.3), col: VC.MUSTARD, font: 'italic 800 80px PlayfairI, Playfair', ls: '0px', rot: -0.04, padX: 34, padY: 14 });
    // a drafting sheet: the Atlantic floor's ridge drawn in, then a rift line down its middle
    const sP = pop(T, B.sattavan5 + 0.25, 0.4); paper(c, 540, y + 790, 760, 520, '#E9DFC9', { seed: 341, rot: 0.02, s: sP, lift: 1.3, crease: true });
    if (sP > 0) { const p = inn(T, B.sattavan5 + 0.5, 2.6), pts = []; for (let i = 0; i <= 20; i++) pts.push([420 + Math.sin(i * 0.9) * 60 + i * 10, y + 580 + i * 21]);
      doodle(c, pts, p, SEA31D, 12, 0); const pts2 = pts.map(([px, py]) => [px + 70, py]); doodle(c, pts2, p, SEA31D, 12, 0);
      doodle(c, pts.map(([px, py]) => [px + 35, py]), inn(T, B.thaarp5, 1.2), VC.TERRA, 7, 0);
      for (let i = 0; i < 8; i++) { const px = 260 + (i % 2) * 520 + (i * 23) % 40, py = y + 620 + i * 40; doodle(c, [[px, py], [px + 40, py - 20], [px + 80, py]], p, 'rgba(20,24,35,0.5)', 5); }
      strip(c, 'NORTH ATLANTIC FLOOR', 540, y + 1080, { s: pop(T, B.atlantic5, 0.3), col: VC.SKY, font: '900 30px Montserrat', ls: '3px', rot: 0.02 });
      // the pencil drawing it
      const ix = Math.min(20, Math.floor(p * 20)), [qx, qy] = pts[ix]; c.save(); c.translate(qx + 20, qy - 40); c.rotate(0.6); shape31(c, [[-10, -90], [10, -90], [10, 30], [0, 50], [-10, 30]], VC.MUSTARD, 0.8); c.restore(); }
    strip(c, 'FIRST MAP', 300, y + 560, { s: pop(T, B.pehla5, 0.3), col: VC.MUSTARD, font: '900 34px Montserrat', ls: '4px', rot: -0.05 });
    strip(c, 'MARIE THARP', 780, y + 520, { s: pop(T, B.thaarp5, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 42px Montserrat', ls: '4px', rot: 0.04 });
    strip(c, '+ BRUCE HEEZEN', 790, y + 600, { s: pop(T, B.saathi5, 0.3), col: VC.CREAM, font: '800 26px Montserrat', ls: '3px', rot: 0.03 });
    VOX.buddy(c, 200, y + 1090, 0.5, T, { pose: 'point', at: B.thaarp5, out: tJ - 0.2, target: [540, y + 790], look: [540, y + 790], seed: 10 });
    c.restore(); }
  // ...not allowed on the ship
  if (T > tJ - 0.15) {
    head(c, 'Not allowed', 540, y + 450, { size: 100, italic: true, s: pop(T, B.aurat5, 0.35), rot: -0.03 });
    head(c, 'on the ship!', 540, y + 570, { size: 100, italic: true, col: VC.MUSTARD, s: pop(T, B.jahaaz5, 0.35), rot: -0.03 });
    const w = 0.5 + 0.5 * Math.sin(stp(T) * 2); for (let i = 0; i < 10; i++) { const px = 120 + i * 90; doodle(c, [[px, y + 1060 + Math.sin(i + stp(T) * 3) * 10], [px + 45, y + 1040 + Math.sin(i + 1 + stp(T) * 3) * 10], [px + 90, y + 1060 + Math.sin(i + 2 + stp(T) * 3) * 10]], 1, VC.SKY, 8); }
    ship31(c, 520 + w * 20, y + 950, 1.0, pop(T, tJ, 0.4), T);
    stampMark31(c, 740, y + 860, T, B.nahi5, 'NOT', 'ALLOWED ON BOARD', 0.2, VC.TERRA2, 52);
    source31(c, 'SOURCE: LIBRARY OF CONGRESS · WHOI', 560, y + 1130, pop(T, B.jaane5, 0.3));
    VOX.buddy(c, 200, y + 1090, 0.55, T, { pose: 'shock', at: B.nahi5, out: B.st[5] - 0.3, look: [520, y + 950], seed: 11 });
  }
}
function st5(c, T, B) {   // "And now India is going down itself! Samudrayaan's Matsya-6000 is being readied to take three people 6 km deep!"
  const y = SY(5), t0 = SHOT(6).vStart, tM = B.matsya6;
  head(c, 'Now India', 540, y + 430, { size: 96, italic: true, s: pop(T, B.bharat6, 0.35), rot: -0.03 });
  head(c, 'goes down!', 540, y + 540, { size: 96, italic: true, col: VC.MUSTARD, s: pop(T, B.neeche6, 0.35), rot: -0.03 });
  india31(c, 830, y + 400, 110, pop(T, B.bharat6 + 0.1, 0.3), 0.08 + Math.sin(stp(T) * 3) * 0.04);
  vxArrow31(c, 330, y + 610, 330, y + 900, inn(T, B.jaayega6, 0.5), VC.MUSTARD, 10);
  // depth gauge 0 → 6 km on the left; the sphere sinks down it
  const sG = pop(T, B.jaayega6 + 0.5, 0.4);
  if (sG > 0) { c.save(); c.globalAlpha *= Math.min(1, sG); shape31(c, [[150, y + 600], [190, y + 600], [190, y + 1080], [150, y + 1080]], VC.CREAM, 0.8);
    c.font = '800 26px Montserrat'; c.fillStyle = VC.CREAM; c.textAlign = 'left'; for (let k = 0; k <= 6; k++) { const py = y + 600 + k * 80; c.fillRect(190, py - 2, 22, 4); c.fillText(k + ' km', 222, py + 9); } c.restore(); }
  const dive = smo(T, B.chhe6, 3.0), my = y + 760 + dive * 200;
  matsya31(c, 500, my, 0.85, pop(T, tM, 0.4), T);
  if (T > tM) { for (let i = 0; i < 6; i++) { const ph = ((stp(T) - tM) * 0.5 + i / 6) % 1; disc31(c, 420 + (i * 37) % 160, my - 120 - ph * 200, 6 + (i % 3) * 4, 'rgba(241,234,221,0.6)', 0.1); } }
  strip(c, 'MATSYA-6000', 850, y + 670, { s: pop(T, tM, 0.3), col: VC.SAFFRON, ink: VC.INK, font: '900 36px Montserrat', ls: '3px', rot: -0.03 });
  strip(c, '3 PEOPLE', 850, y + 760, { s: pop(T, B.teen6, 0.3), col: VC.PAPER, font: '900 34px Montserrat', ls: '3px', rot: 0.04 });
  strip(c, '6 KM DEEP', 850, y + 850, { s: pop(T, B.chhe6, 0.3) * (1 + 0.04 * Math.sin(stp(T) * 8)), col: VC.TERRA, ink: VC.PAPER, font: '900 40px Montserrat', ls: '3px', rot: -0.04 });
  strip(c, 'TRIALS UNDER WAY', 850, y + 940, { s: pop(T, B.taiyaar6, 0.3), col: VC.SKY, font: '800 26px Montserrat', ls: '3px', rot: 0.03 });
  source31(c, 'SOURCE: MINISTRY OF EARTH SCIENCES (PIB)', 560, y + 1135, pop(T, B.samudrayaan6 + 0.3, 0.3));
  VOX.buddy(c, 850, y + 1070, 0.5, T, { pose: T < B.chhe6 ? 'wave' : 'cheer', at: t0 + 0.2, out: B.st[6] - 0.3, look: [500, my], seed: 12 });
}
function st6(c, T, B) {   // "Would you ride Matsya down there? Yes or no, comment! Because the map down there is behind even Mars!"
  const y = SY(6), tL = B.kyonki7, out = 1 - inn(T, tL - 0.2, 0.3);
  if (out > 0) { c.save(); c.globalAlpha *= out;
    const sB = pop(T, SHOT(7).vStart, 0.4); paper(c, 540, y + 600, 800, 300, VC.PAPER, { seed: 361, rot: -0.03, s: sB, lift: 1.4 });
    if (sB > 0) { shape31(c, [[330, y + 730], [280, y + 830], [410, y + 735]], VC.PAPER, 1.0);
      head(c, 'Would you ride', 540, y + 580, { size: 72, italic: true, col: VC.INK, s: sB, rot: -0.03 }); head(c, 'Matsya down?', 540, y + 670, { size: 72, italic: true, col: VC.TERRA2, s: pop(T, B.matsya7, 0.3), rot: -0.03 }); }
    const wig = k => Math.sin(stp(T) * 6 + k) * 0.06;
    strip(c, 'YES', 380, y + 900, { s: pop(T, B.haan7, 0.3) * (1 + 0.05 * Math.sin(stp(T) * 7)), col: VC.GREEN, ink: VC.PAPER, font: '900 64px Montserrat', ls: '4px', rot: -0.05 + wig(0), padX: 50, padY: 24 });
    strip(c, 'NO', 700, y + 900, { s: pop(T, B.na7, 0.3) * (1 + 0.05 * Math.sin(stp(T) * 7 + 1)), col: VC.TERRA2, ink: VC.PAPER, font: '900 64px Montserrat', ls: '4px', rot: 0.05 + wig(2), padX: 50, padY: 24 });
    strip(c, 'COMMENT! 👇', 540, y + 1050, { s: pop(T, B.comment7, 0.3), col: VC.MUSTARD, font: '900 48px Montserrat', ls: '3px', rot: -0.02 });
    matsya31(c, 860, y + 1060 + 30 * smo(T, B.neeche7, 1.2), 0.4, pop(T, B.baith7, 0.4), T);
    vxArrow31(c, 760, y + 780, 840, y + 960, inn(T, B.neeche7, 0.5), VC.CREAM, 7);
    VOX.buddy(c, 170, y + 1080, 0.6, T, { pose: 'wave', at: SHOT(7).vStart + 0.2, out: tL - 0.2, look: [540, y + 900], seed: 13 });
    c.restore(); }
  // loop: the map down there is behind even Mars
  if (T > tL - 0.15) {
    head(c, 'Behind', 540, y + 450, { size: 110, italic: true, s: pop(T, B.naqsha7, 0.35), rot: -0.03 });
    head(c, 'even Mars!', 540, y + 570, { size: 110, italic: true, col: VC.MUSTARD, s: pop(T, B.mangal7, 0.35), rot: -0.03 });
    print(c, 'mars', 330, y + 860, 300, T, B.mangal7, { rot: -0.05, s: pop(T, B.mangal7, 0.35), cap: 'Mars · NASA · PD' });
    badge31(c, 450, y + 720, true, pop(T, B.mangal7 + 0.2, 0.3));
    paper(c, 760, y + 860, 280, 300, SEA31D, { seed: 362, rot: 0.05, s: pop(T, tL, 0.35), lift: 1.2 });
    glyph(c, '71%', 760, y + 850, 90, VC.MUSTARD, { font: 'Playfair', weight: 800, s: pop(T, tL + 0.1, 0.3), rot: 0.05 });
    strip(c, 'UNMAPPED', 760, y + 940, { s: pop(T, tL + 0.2, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 26px Montserrat', ls: '3px', rot: -0.03 });
    VOX.buddy(c, 540, y + 1090, 0.55, T, { pose: 'cheer', at: B.peeche7, out: B.st[7] - 0.3, look: [540, y + 860], seed: 14 });
  }
}
function st7(c, T, B) { VOX.endCard(c, T, SY(7), B.st[7]); }   // end card: Bean holds up FOLLOW / SUBSCRIBE

const STATIONS = [st0, st1, st2, st3, st4, st5, st6, st7];

const SHOTS = VOX.reel({
  photos: { mars: 'proof_mars.jpg', seafloor: 'proof_seafloor.jpg', ship: 'proof_ship.jpg' },
  clips: { waves: { dir: 'clip_waves', n: 48, fps: 12 } },
  tagText: 'KYA BAAT FACTS',
  theme: 'SEA',
  // every cue is a SPOKEN WORD (timeline words from build_voice.py)
  beats: () => { const w = VOX.word; return {
    mangal1: w(1, 'मंगल'), naqsha1: w(1, 'नक़्शा,'), samundar1: w(1, 'समुंदर'), behtar1: w(1, 'बेहतर'), samundar1b: w(1, 'समुंदर', 2), sattar1: w(1, 'सत्तर'), zyada1: w(1, 'ज़्यादा'), naapi1: w(1, 'नापी'),
    noaa2: w(2, 'नोआ'), yahi2: w(2, 'यही'), kehta2: w(2, 'कहता'), saal2: w(2, 'साल'), untees2: w(2, 'उनतीस'), parsent2: w(2, 'परसेंट'), tareeqon2: w(2, 'तरीक़ों'), aaj2: w(2, 'आज'), kam2: w(2, 'कम'), naapi2: w(2, 'नापी'),
    yaani2: w(2, 'यानी'), anjaana2: w(2, 'अनजाना'), bharat2: w(2, 'भारत,'), assi2: w(2, 'अस्सी'),
    upar3: w(3, 'ऊपर'), mangal3: w(3, 'मंगल'), laser3: w(3, 'लेज़र'), camera3: w(3, 'कैमरों'), naap3: w(3, 'नाप'), par3: w(3, 'पर'), paani3: w(3, 'पानी,'), laser3b: w(3, 'लेज़र', 2), radar3: w(3, 'रडार'), pahunchne3: w(3, 'पहुँचने'),
    jahaaz4: w(4, 'जहाज़'), neeche4: w(4, 'नीचे'), aawaaz4: w(4, 'आवाज़'), aur4: w(4, 'और'), goonj4: w(4, 'गूँज'), waqt4: w(4, 'वक़्त'), kitni4: w(4, 'कितनी'), gehraai4: w(4, 'गहराई'), kya: w(4, 'क्या'),
    sattavan5: w(5, 'सत्तावन'), atlantic5: w(5, 'अटलांटिक'), pehla5: w(5, 'पहला'), naqsha5: w(5, 'नक़्शा,'), thaarp5: w(5, 'थार्प'), saathi5: w(5, 'साथी'), jabki5: w(5, 'जबकि'), aurat5: w(5, 'औरत'), jahaaz5: w(5, 'जहाज़'), jaane5: w(5, 'जाने'), nahi5: w(5, 'नहीं'),
    bharat6: w(6, 'भारत'), neeche6: w(6, 'नीचे'), jaayega6: w(6, 'जाएगा!'), samudrayaan6: w(6, 'समुद्रयान'), matsya6: w(6, 'मत्स्य'), teen6: w(6, 'तीन'), chhe6: w(6, 'छह', 2), taiyaar6: w(6, 'तैयार'),
    matsya7: w(7, 'मत्स्य'), baith7: w(7, 'बैठ'), neeche7: w(7, 'नीचे'), haan7: w(7, 'हाँ'), na7: w(7, 'ना,'), comment7: w(7, 'कमेंट'), kyonki7: w(7, 'क्योंकि'), naqsha7: w(7, 'नक़्शा'), mangal7: w(7, 'मंगल'), peeche7: w(7, 'पीछे') }; },
  stations: STATIONS,
  // camera push-ins: [time, x, station, y at frame centre (station-relative), zoom]
  focus: (B, add0) => { const s = B.st, add = (t, x, i, yy, z) => add0(t, x, i, i < 7 ? yy + 110 : yy, z);   // +110: keeps every piece above the captions
    add(s[0], 540, 0, 820, 1.0); add(B.mangal1, 400, 0, 760, 1.04); add(B.behtar1, 540, 0, 820, 1.02); add(B.samundar1b, 540, 0, 820, 1.0); add(B.sattar1, 600, 0, 760, 1.05);
    add(s[1], 540, 1, 760, 1.0); add(B.noaa2, 540, 1, 800, 1.04); add(B.saal2, 500, 1, 780, 1.02); add(B.untees2, 620, 1, 700, 1.05); add(B.yaani2, 540, 1, 780, 1.0); add(B.assi2, 540, 1, 860, 1.04);
    add(s[2], 540, 2, 820, 1.0); add(B.laser3, 500, 2, 820, 1.04); add(B.par3, 540, 2, 800, 1.0); add(B.radar3, 540, 2, 860, 1.04);
    add(s[3], 540, 3, 780, 1.02); add(B.aawaaz4, 560, 3, 790, 1.03); add(B.goonj4, 580, 3, 800, 1.04); add(B.kya, 540, 3, 800, 1.04);
    add(s[4], 540, 4, 760, 1.0); add(B.thaarp5, 600, 4, 760, 1.04); add(B.jabki5, 540, 4, 780, 1.0); add(B.nahi5, 640, 4, 820, 1.05);
    add(s[5], 540, 5, 740, 1.0); add(B.matsya6, 560, 5, 760, 1.03); add(B.chhe6, 580, 5, 790, 1.04);
    add(s[6], 540, 6, 820, 1.0); add(B.haan7, 540, 6, 880, 1.04); add(B.kyonki7, 540, 6, 760, 1.0); add(B.mangal7, 540, 6, 800, 1.05);
    add(s[7], 540, 7, 960, 1.0); },
  // frame 1: the claim on a paper sheet; it tears open, and closes again on the last frame (loop)
  hook: { tear: true, kicker: '71% STILL UNMAPPED', claim: ['A better map of Mars', 'than our sea floor!'], size: 92 },
  loop: true,
  capKeys: ['Mars', 'floor!', 'India', 'deep!', 'comment!'],
  capAnchors: {
    1: [['Mars', 'मंगल'], ['map', 'नक़्शा,'], ['sea', 'समुंदर'], ['More', 'समुंदर'], ['70', 'सत्तर'], ['percent', 'परसेंट'], ['properly', 'ठीक'], ['mapped!', 'नापी']],
    2: [["Don't", 'यक़ीन'], ['NOAA', 'नोआ'], ['says', 'कहता'], ["year's", 'साल'], ['29', 'उनतीस'], ['percent', 'परसेंट'], ['modern', 'आज'], ['methods...', 'तरीक़ों'], ['unknown', 'अनजाना'], ['India', 'भारत,'], ['80', 'अस्सी'], ['times!', 'बार']],
    3: [['Why', 'इतना'], ['hard?', 'मुश्किल'], ['Mars', 'मंगल'], ['above,', 'ऊपर'], ['lasers', 'लेज़र'], ['cameras...', 'कैमरों'], ['but', 'पर'], ['seawater', 'पानी,'], ['radar', 'रडार'], ['bottom!', 'पहुँचने']],
    4: [['ships', 'जहाज़'], ['sound', 'आवाज़'], ['down...', 'भेजते'], ['echo', 'गूँज'], ['tells', 'बता'], ['how', 'कितनी'], ['deep', 'गहराई'], ['Kya', 'क्या'], ['baat', 'बात'], ['hai!', 'है!']],
    5: [['1957,', 'उन्नीस'], ['North', 'अटलांटिक'], ['Marie', 'मैरी'], ['Tharp', 'थार्प'], ['partner...', 'साथी'], ['even', 'जबकि'], ['woman,', 'औरत'], ['allowed', 'जाने']],
    6: [['India', 'भारत'], ['down', 'नीचे'], ["Samudrayaan's", 'समुद्रयान'], ['Matsya-6000', 'मत्स्य'], ['three', 'तीन'], ['6', 'छह'], ['deep!', 'गहराई']],
    7: [['Matsya', 'मत्स्य'], ['down', 'नीचे'], ['Yes', 'हाँ'], ['no,', 'ना,'], ['comment!', 'कमेंट'], ['Because', 'क्योंकि'], ['map', 'नक़्शा'], ['Mars!', 'मंगल']],
  },
  punches: B => [[B.behtar1, 0.04], [B.sattar1, 0.05], [B.untees2, 0.04], [B.assi2, 0.05], [B.radar3, 0.04], [B.goonj4, 0.035], [B.kya, 0.06], [B.nahi5, 0.05], [B.chhe6, 0.04], [B.comment7, 0.04], [B.mangal7, 0.05]],
  sounds: B => [[B.behtar1, 'hit', { g: 0.5 }], [B.sattar1, 'hit', { g: 0.6 }], [B.untees2, 'hit', { g: 0.5 }], [B.bharat2, 'riffle'], [B.assi2, 'hit', { g: 0.6 }], [B.laser3, 'whoosh2'], [B.radar3, 'hit', { g: 0.5 }],
    [B.aawaaz4, 'riser', { g: 0.5 }], [B.kya - 0.9, 'riser'], [B.kya, 'hit'], [B.kya, 'kyaburst'], [B.naqsha5, 'scribble'], [B.nahi5, 'stamp'], [B.matsya6, 'whoosh2'], [B.chhe6, 'hit', { g: 0.5 }],
    [B.comment7, 'hit', { g: 0.5 }], [B.mangal7, 'hit', { g: 0.6 }], [B.st[7], 'sting', { g: 0.6 }]],
  // collage blocks on the desk (far, soft focus) and out-of-focus scraps passing the lens (near)
  blocks: [[820, 600, 520, 1100, 'TERRA', 0.12], [180, 1500, 460, 700, 'CREAM', -0.08], [40, 2700, 340, 1100, 'SKY', -0.06], [900, 3500, 420, 600, 'MUSTARD', 0.09],
    [860, 4600, 560, 1000, 'TERRA', 0.07], [50, 6300, 320, 1200, 'SKY', -0.05], [900, 8300, 480, 1100, 'CREAM', 0.1], [200, 9500, 420, 700, 'TERRA', -0.12], [880, 10600, 520, 1000, 'SKY', 0.08],
    [160, 12300, 500, 900, 'MUSTARD', -0.09], [880, 14300, 480, 1000, 'CREAM', 0.08]],
  near: [[-60, 900, 260, 520, 'TERRA', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [-80, 3900, 300, 480, 'CREAM', -0.25], [1150, 5200, 260, 560, 'MUSTARD', 0.18],
    [-70, 6700, 280, 600, 'CREAM', 0.12], [1140, 8000, 300, 520, 'TERRA', -0.2], [-60, 9300, 260, 560, 'MUSTARD', 0.22], [1150, 10700, 280, 480, 'CREAM', -0.12], [-80, 12000, 300, 600, 'TERRA', 0.16], [1140, 13600, 280, 520, 'SKY', -0.14]],
  // cover (art-only frame, thumbnail "plain": true); Instagram grid crop = centre 1080 x 1440, so words stay between y 300 and 1600
  cover: c => VOX.coverCard(c, { claim: ['Mars mapped,', 'our sea? No!'], sub: 'SAMUNDAR KE RAAZ', bean: null,
    art: c => { VOX.buddy(c, 880, 1290, 0.9, 1, { pose: 'shock', at: -1, look: [540, 600], seed: 5 }); print(c, 'mars', 330, 1000, 380, 0, -1, { rot: -0.05, push: 0, cap: 'Mars · NASA' }); paper(c, 720, 1010, 320, 380, SEA31D, { seed: 312, rot: 0.05, lift: 1.3 }); glyph(c, '71%', 720, 990, 110, VC.MUSTARD, { font: 'Playfair', weight: 800, rot: 0.05 }); strip(c, 'UNMAPPED', 720, 1110, { col: VC.TERRA, ink: VC.PAPER, font: '900 30px Montserrat', ls: '3px', rot: -0.03 }); } }),
});
function buildScenes() { return VOX.load(); }
