// ===== R014 · Akbar padh-likh nahi sakte the, phir bhi empire kaise chalaya? — VOX CUT on the shared VOX kit (engine/art/vox.js) =====
// One continuous paper world (Itihaas theme): the camera glides station to station and never cuts. Akbar is shown only as a symbol
// (a cut-paper turban): no invented face for a real person. Every beat lands on the spoken word (timeline words from build_voice.py).
// The old kbAuto version is kept in shots_kbauto_old.js.
const KB_SAFE = true;
const KB_MOTION = false;                                  // the kit has its own camera: no series camera / wipes / progress bar
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: 'ITIHAAS KE RAAZ', col: '#C47832' };
const { C: VC, SY, stp, pop, inn, smo, SHOT, SENT, paper, strip, head, marker, doodle, ring, tape, credit, glyph, print, shadow, noShadow } = VOX;
const vxArrow = VOX.arrowTo;

// ---------- cut-paper props (drawn shapes with paper grain + a soft shadow) ----------
function r14Cut(c, path, col, lift = 1) {
  c.save(); shadow(c, lift); c.fillStyle = col; c.fill(path); noShadow(c);
  c.save(); c.clip(path); c.globalAlpha = 0.45; c.globalCompositeOperation = 'multiply'; c.drawImage(VOX.texture(), -300, -300, 600, 600); c.restore();
  c.strokeStyle = 'rgba(255,255,255,0.3)'; c.lineWidth = 3; c.stroke(path); c.restore();
}
const r14Ell = (x, y, rx, ry, r = 0) => { const p = new Path2D(); p.ellipse(x, y, rx, ry, r, 0, Math.PI * 2); return p; };
const r14Rect = (x, y, w, h, r = 12) => { const p = new Path2D(); p.roundRect(x, y, w, h, r); return p; };
// the "Akbar" symbol: a white Mughal turban with a gold band, a red jewel and a plume
function r14Turban(c, x, y, sc, T, s = 1) {
  if (s <= 0) return; const a = VOX.air(s);
  c.save(); c.translate(x, y - a * 46 + Math.sin(stp(T) * 2.2) * 5); c.rotate(-0.03 + a * 0.07); c.scale(sc * s, sc * s);
  c.save(); c.translate(0, -84); c.rotate(0.22 + Math.sin(stp(T) * 3) * 0.05);
  const pl = new Path2D(); pl.moveTo(0, 0); pl.quadraticCurveTo(-64, -110, 8, -210); pl.quadraticCurveTo(54, -110, 0, 0); r14Cut(c, pl, VC.PAPER, 0.8); c.restore();
  r14Cut(c, r14Ell(0, 0, 230, 140), VC.CREAM, 1.3);
  c.save(); c.strokeStyle = 'rgba(185,85,58,0.45)'; c.lineWidth = 8; c.lineCap = 'round';
  for (let i = -2; i <= 2; i++) { c.beginPath(); c.ellipse(0, i * 22, 220 - Math.abs(i) * 18, 50, -0.12 * i, Math.PI * 0.12, Math.PI * 0.88); c.stroke(); } c.restore();
  r14Cut(c, r14Rect(-232, 66, 464, 58, 26), VC.MUSTARD, 0.8);
  r14Cut(c, r14Ell(0, -40, 34, 44), VC.TERRA, 0.7);
  c.fillStyle = 'rgba(255,255,255,0.8)'; c.beginPath(); c.arc(-10, -54, 9, 0, Math.PI * 2); c.fill();
  c.restore();
}
// an open book (two cream pages on a terra cover) with script-like lines; `read` 0..1 = how much of it has been read out (yellow highlight)
function r14Book(c, x, y, w, T, { s = 1, rot = -0.02, read = 0, stop = -1, closed = false } = {}) {
  if (s <= 0) return; const h = w * 0.62, a = VOX.air(s);
  if (closed) { paper(c, x, y, w * 0.55, h, VC.TERRA2, { rot, seed: 141, s, lift: 1.3 }); paper(c, x - w * 0.02, y - 6, w * 0.5, h * 0.94, VC.TERRA, { rot, seed: 142, s, lift: 0.4 });
    c.save(); c.translate(x, y - a * 46); c.rotate(rot); c.scale(s, s); c.strokeStyle = VC.MUSTARD; c.lineWidth = 6; c.strokeRect(-w * 0.18, -h * 0.32, w * 0.32, h * 0.6); c.restore(); return; }
  paper(c, x, y + 10, w + 30, h + 30, VC.TERRA2, { rot, seed: 143, s, lift: 1.3 });
  paper(c, x - w / 4, y, w / 2 - 6, h, VC.PAPER, { rot, seed: 144, s, lift: 0.4 }); paper(c, x + w / 4, y, w / 2 - 6, h, VC.PAPER, { rot, seed: 145, s, lift: 0.4 });
  c.save(); c.translate(x, y - a * 46); c.rotate(rot); c.scale(s, s); c.lineCap = 'round';
  const rows = 7, lh = (h - 80) / (rows - 1), total = rows * 2;
  for (const side of [0, 1]) for (let i = 0; i < rows; i++) { const k = side * rows + i, yy = -h / 2 + 40 + i * lh, x1 = side ? w / 2 - 34 : -34, x0 = side ? 34 : -w / 2 + 34;
    if (read * total > k) { const f = Math.min(1, read * total - k); c.fillStyle = 'rgba(227,176,75,0.55)'; c.fillRect(x1 - (x1 - x0) * f, yy - 14, (x1 - x0) * f, 26); }
    c.strokeStyle = 'rgba(20,24,35,0.7)'; c.lineWidth = 5; c.beginPath(); c.moveTo(x1, yy); for (let xx = x1; xx > x0 + 14; xx -= 14) c.quadraticCurveTo(xx - 7, yy - 9 * Math.sin(xx * 0.3 + i * 1.7), xx - 14, yy); c.stroke(); }
  c.strokeStyle = 'rgba(20,24,35,0.25)'; c.lineWidth = 4; c.beginPath(); c.moveTo(0, -h / 2); c.lineTo(0, h / 2); c.stroke();
  c.restore();
  if (stop >= 0) { const side = stop >= rows ? 1 : 0, i = stop % rows; return { x: x + (side ? 34 : -w / 2 + 34) * s, y: y + (-h / 2 + 40 + i * lh) * s }; }
}
// a big friendly ear with sound waves coming in from the left
function r14Ear(c, x, y, sc, T, s = 1, waves = 1) {
  if (s <= 0) return; c.save(); c.translate(x, y - VOX.air(s) * 46); c.scale(sc * s, sc * s);
  r14Cut(c, r14Ell(0, 0, 110, 160, 0.15), '#E9B48C', 1.2);
  c.strokeStyle = VC.INK; c.lineWidth = 11; c.lineCap = 'round'; c.beginPath(); c.moveTo(-30, 96); c.bezierCurveTo(-68, 20, -58, -96, 20, -96); c.bezierCurveTo(78, -96, 78, -20, 30, 10); c.bezierCurveTo(0, 30, 10, 58, 30, 68); c.stroke();
  for (let k = 0; k < 3 * waves; k++) { const ph = (stp(T) * 1.4 + k / 3) % 1; c.strokeStyle = `rgba(241,234,221,${0.9 * (1 - ph)})`; c.lineWidth = 9; c.beginPath(); c.arc(-170 - 120 * (1 - ph), 0, 50 + 70 * (1 - ph), -0.6, 0.6); c.stroke(); }
  c.restore();
}
// an eye (cut paper)
function r14Eye(c, x, y, sc, T, s = 1) {
  if (s <= 0) return; c.save(); c.translate(x, y - VOX.air(s) * 46); c.scale(sc * s, sc * s);
  const p = new Path2D(); p.moveTo(-150, 0); p.quadraticCurveTo(0, -120, 150, 0); p.quadraticCurveTo(0, 120, -150, 0); p.closePath(); r14Cut(c, p, VC.PAPER, 1.2);
  r14Cut(c, r14Ell(0, 0, 56, 56), VC.SKY2, 0.2); c.fillStyle = VC.INK; c.beginPath(); c.arc(0, 0, 26, 0, Math.PI * 2); c.fill();
  c.fillStyle = '#fff'; c.beginPath(); c.arc(-14, -16, 10, 0, Math.PI * 2); c.fill(); c.restore();
}
// a reed pen (qalam) whose tip sits at (x, y)
function r14Pen(c, x, y, sc, rot = -0.6) {
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc);
  const p = new Path2D(); p.moveTo(0, 0); p.lineTo(24, -60); p.lineTo(24, -380); p.lineTo(-24, -380); p.lineTo(-24, -60); p.closePath(); r14Cut(c, p, '#C98F4A', 1.6);
  c.fillStyle = VC.INK; c.beginPath(); c.moveTo(0, 0); c.lineTo(13, -36); c.lineTo(-13, -36); c.closePath(); c.fill(); c.restore();
}
// a hunting bow with an arrow (cut paper), centred at (x, y)
function r14Bow(c, x, y, sc, T, s = 1) {
  if (s <= 0) return; c.save(); c.translate(x, y - VOX.air(s) * 46); c.rotate(-0.5); c.scale(sc * s, sc * s); c.lineCap = 'round';
  c.save(); shadow(c, 0.8); c.strokeStyle = '#C98F4A'; c.lineWidth = 16; c.beginPath(); c.arc(-40, 0, 90, -1.25, 1.25); c.stroke(); noShadow(c); c.restore();
  c.strokeStyle = VC.CREAM; c.lineWidth = 4; c.beginPath(); c.moveTo(-40 + 90 * Math.cos(-1.25), 90 * Math.sin(-1.25)); c.lineTo(-40 + 90 * Math.cos(1.25), 90 * Math.sin(1.25)); c.stroke();
  c.strokeStyle = VC.INK; c.lineWidth = 7; c.beginPath(); c.moveTo(-30, 0); c.lineTo(90, 0); c.stroke();
  c.fillStyle = VC.TERRA; c.beginPath(); c.moveTo(108, 0); c.lineTo(84, -14); c.lineTo(84, 14); c.closePath(); c.fill(); c.restore();
}
// a sword (cut paper), centred at (x, y)
function r14Sword(c, x, y, sc, T, s = 1) {
  if (s <= 0) return; c.save(); c.translate(x, y - VOX.air(s) * 46); c.rotate(0.6); c.scale(sc * s, sc * s);
  const b = new Path2D(); b.moveTo(-14, -20); b.lineTo(14, -20); b.lineTo(10, -130); b.lineTo(0, -150); b.lineTo(-10, -130); b.closePath(); r14Cut(c, b, '#D9DDE3', 0.9);
  r14Cut(c, r14Rect(-46, -24, 92, 16, 8), VC.MUSTARD, 0.6); r14Cut(c, r14Rect(-9, -8, 18, 56, 6), VC.TERRA2, 0.5); r14Cut(c, r14Ell(0, 54, 14, 14), VC.MUSTARD, 0.4); c.restore();
}
// a gold coin
function r14Coin(c, x, y, sc, s = 1) {
  if (s <= 0) return; c.save(); c.translate(x, y - VOX.air(s) * 46); c.scale(sc * s, sc * s); r14Cut(c, r14Ell(0, 0, 66, 26), VC.MUSTARD, 0.8);
  c.strokeStyle = 'rgba(20,24,35,0.45)'; c.lineWidth = 5; c.beginPath(); c.ellipse(0, -2, 42, 14, 0, 0, Math.PI * 2); c.stroke(); c.restore();
}
// a generic cut-paper person (no face): head + shoulders
function r14Person(c, x, y, sc, col, s = 1, seed = 1) {
  if (s <= 0) return; c.save(); c.translate(x, y - VOX.air(s) * 46); c.scale(sc * s, sc * s);
  const b = new Path2D(); b.moveTo(-70, 110); b.quadraticCurveTo(-70, 10, 0, 10); b.quadraticCurveTo(70, 10, 70, 110); b.closePath(); r14Cut(c, b, col, 1); r14Cut(c, r14Ell(0, -40, 42, 46), col, 1); c.restore();
}
// a big cross / tick drawn with a marker
function r14Cross(c, x, y, r, p, col = VC.TERRA, wdt = 22) { doodle(c, [[x - r, y - r], [x + r, y + r]], Math.min(1, p * 2), col, wdt); doodle(c, [[x + r, y - r], [x - r, y + r]], Math.max(0, p * 2 - 1), col, wdt); }
function r14Tick(c, x, y, r, p, col = VC.GREEN, wdt = 20) { doodle(c, [[x - r, y], [x - r * 0.3, y + r * 0.7], [x + r, y - r * 0.8]], p, col, wdt); }

// ---------- stations ----------
function st0(c, T, B) {   // "Akbar ruled for almost 50 years... without reading a single word! So how did he run such a huge empire?"
  const y = SY(0), tq = B.phir1, outA = 1 - inn(T, tq - 0.15, 0.3);
  r14Turban(c, 540, y + 560, 0.95, T, pop(T, 0.45, 0.4));
  strip(c, 'EMPEROR AKBAR', 540, y + 760, { s: pop(T, 0.75), col: VC.MUSTARD, font: '800 40px Montserrat', ls: '5px', rot: -0.03 });
  c.save(); c.globalAlpha *= outA;
  // ~50 years on the throne: a timeline draws itself between 1556 and 1605
  const tp = B.pachaas, ly = y + 880;
  doodle(c, [[230, ly], [850, ly]], inn(T, tp, 0.9), VC.CREAM, 9);
  strip(c, '1556', 230, ly - 60, { s: pop(T, tp), font: '800 40px Montserrat', col: VC.CREAM, rot: -0.04 });
  strip(c, '1605', 850, ly - 60, { s: pop(T, tp + 0.8), font: '800 40px Montserrat', col: VC.TERRA, ink: VC.PAPER, rot: 0.04 });
  head(c, '~50 years', 540, ly + 100, { size: 104, italic: true, s: pop(T, B.raaj, 0.35), rot: -0.02 });
  marker(c, 330, ly + 118, 420, 18, VC.TERRA, inn(T, B.raaj + 0.3, 0.4), 3);
  // ...without reading a single word
  if (T > B.bina - 0.05) { const sb = pop(T, B.bina, 0.35); paper(c, 540, y + 1135, 700, 230, VC.NAVY2, { seed: 9, s: sb, lift: 1.4, rot: 0.02 });
    r14Book(c, 390, y + 1135, 260, T, { s: sb, closed: true, rot: 0.05 }); r14Cross(c, 390, y + 1135, 75, inn(T, B.shabd - 0.2, 0.4), VC.PAPER, 18);
    head(c, 'Not a', 690, y + 1110, { size: 74, s: pop(T, B.ek, 0.3), rot: 0.02 }); head(c, 'word read!', 690, y + 1195, { size: 74, italic: true, col: VC.MUSTARD, s: pop(T, B.shabd, 0.3), rot: 0.02 }); }
  c.restore();
  // "So how did he run such a huge empire?"
  if (T > tq) {
    head(c, 'So how did he run', 540, y + 1000, { size: 84, s: pop(T, tq, 0.35), rot: -0.02 });
    head(c, 'such a huge empire?', 540, y + 1110, { size: 84, italic: true, col: VC.MUSTARD, s: pop(T, B.empire, 0.35), rot: -0.02 });
    marker(c, 200, y + 1132, 680, 24, VC.TERRA, inn(T, B.empire + 0.3, 0.5), 4);
    doodle(c, [[840, y + 470], [885, y + 440], [910, y + 480], [885, y + 530], [860, y + 560], [860, y + 600]], inn(T, B.kaise - 0.4, 0.6), VC.SKY, 12);
    if (T > B.kaise + 0.3) { c.save(); c.fillStyle = VC.SKY; c.beginPath(); c.arc(860, y + 640, 10, 0, Math.PI * 2); c.fill(); c.restore(); }
    VOX.buddy(c, 190, y + 1250, 0.62, T, { pose: T < B.kaise ? 'peek' : 'shock', at: tq + 0.3, out: B.st[1] - 0.4, look: [540, y + 560], seed: 1 }); }
}
function st1(c, T, B) {   // "He became emperor at 13... childhood went into hunting and fighting, not books. So instead of his eyes... he studied with his ears!"
  const y = SY(1), tq = B.to2, outA = 1 - inn(T, tq - 0.1, 0.35);
  c.save(); c.globalAlpha *= outA;
  // the real Akbarnama folio of Akbar hunting lands on "शिकार" (hunting) — a 16th-century painting, credited on its print
  if (T > B.shikaar) { const pr = print(c, 'hunt', 620, y + 430, 235, T, B.shikaar, { rot: 0.04, focus: [0.62, 0.72], push: 0.16, s: pop(T, B.shikaar, 0.4), cap: 'Manohar Das · The Met · CC0' });
    if (pr) ring(c, 670, y + 545, 62, 54, inn(T, B.ladai, 0.4), VC.TERRA, 6); }   // ring the riding hunter on "लड़ाई"
  // the "13" and the turban fly off on "...gaya," (the childhood list takes over; clears the space for the eye and ear)
  const go = inn(T, B.shikaar - 0.15, 0.3);   // they make room for the real Akbarnama painting on "शिकार"
  if (go < 1) { c.save(); c.globalAlpha *= 1 - go; c.translate(0, -go * 120);
    glyph(c, '13', 320, y + 560, 300, VC.MUSTARD, { font: 'Playfair', weight: 800, s: pop(T, B.terah, 0.35), rot: -0.05 });
    r14Turban(c, 760, y + 600, 0.62, T, pop(T, B.badshah, 0.4)); c.restore(); }
  strip(c, 'EMPEROR AT 13', 540, y + 790, { s: pop(T, B.badshah + 0.3), col: VC.TERRA, ink: VC.PAPER, font: '800 46px Montserrat', ls: '4px', rot: -0.03 });
  // his childhood: a checklist on a sheet of paper
  const sl = pop(T, B.bachpan, 0.4);
  if (sl > 0) { paper(c, 540, y + 1060, 660, 330, VC.PAPER, { rot: 0.015, seed: 21, s: sl, lift: 1.3, crease: true });
    c.save(); c.translate(540, y + 1060); c.rotate(0.015); c.scale(sl, sl); c.font = '800 30px Montserrat'; c.letterSpacing = '4px'; c.fillStyle = VC.TERRA2; c.textAlign = 'left'; c.fillText('CHILDHOOD', -290, -110);
    c.letterSpacing = '0px'; c.font = '700 54px Playfair'; c.fillStyle = VC.INK; [['Hunting', B.shikaar], ['Fighting', B.ladai], ['Reading', B.padhai]].forEach(([w, t], i) => { if (T > t - 0.05) c.fillText(w, -290, -30 + i * 78); }); c.restore();
    r14Tick(c, 760, y + 1012, 30, inn(T, B.shikaar + 0.2, 0.35)); r14Tick(c, 760, y + 1090, 30, inn(T, B.ladai + 0.2, 0.35));
    r14Cross(c, 760, y + 1166, 28, inn(T, B.nahi, 0.35), VC.TERRA, 14);
    // a cut-paper icon lands beside each line as it is said: bow (hunting), sword (fighting), book (reading)
    r14Bow(c, 600, y + 996, 0.55, T, pop(T, B.shikaar, 0.3)); r14Sword(c, 600, y + 1090, 0.52, T, pop(T, B.ladai, 0.3));
    r14Book(c, 606, y + 1162, 120, T, { s: pop(T, B.padhai, 0.3), closed: true, rot: 0.08 });
    ring(c, 470, y + 1046, 250, 82, inn(T, B.gaya2, 0.45), VC.MUSTARD, 8);   // "...went into hunting and fighting": both circled
    // "...not books": a terra stamp slams across the sheet
    const sn = pop(T, B.nahi, 0.25); if (sn > 0) { c.save(); c.globalAlpha *= 0.92; strip(c, 'NO BOOKS!', 640, y + 925, { s: sn, col: VC.TERRA, ink: VC.PAPER, font: '900 48px Montserrat', ls: '5px', rot: -0.12, padY: 16 }); c.restore(); } }
  c.restore();
  // Bean watches the checklist fill up, then gasps at "not books"
  VOX.buddy(c, 950, y + 900, 0.42, T, { pose: T < B.nahi ? 'peek' : 'shock', at: B.ladai, out: tq - 0.15, look: [540, y + 1080], seed: 4 });
  // "So instead of his eyes... he studied with his ears!"
  if (T > tq) {
    paper(c, 300, y + 640, 360, 300, VC.NAVY2, { seed: 23, s: pop(T, B.aankhon - 0.1, 0.35), lift: 1.2, rot: -0.03 });
    r14Eye(c, 300, y + 640, 0.9, T, pop(T, B.aankhon, 0.35));
    r14Cross(c, 300, y + 640, 110, inn(T, B.aankhon + 0.4, 0.45), VC.TERRA, 18);
    strip(c, 'NOT WITH HIS EYES', 300, y + 830, { s: pop(T, B.aankhon + 0.3), col: VC.CREAM, font: '800 28px Montserrat', ls: '3px', rot: -0.04 });
    paper(c, 780, y + 640, 360, 360, VC.SKY2, { seed: 24, s: pop(T, B.kaanon - 0.1, 0.35), lift: 1.2, rot: 0.03 });
    r14Ear(c, 820, y + 640, 0.95, T, pop(T, B.kaanon, 0.35));
    strip(c, 'WITH HIS EARS!', 780, y + 860, { s: pop(T, B.kaanon + 0.3), col: VC.MUSTARD, font: '800 34px Montserrat', ls: '3px', rot: 0.04 });
    head(c, 'He studied', 540, y + 1040, { size: 96, s: pop(T, B.kaanon + 0.4, 0.35), rot: -0.02 });
    head(c, 'with his ears!', 540, y + 1150, { size: 96, italic: true, col: VC.MUSTARD, s: pop(T, B.padhai2, 0.35), rot: -0.02 });
    marker(c, 250, y + 1172, 580, 24, VC.TERRA, inn(T, B.padhai2 + 0.3, 0.45), 6);
    VOX.buddy(c, 930, y + 1000, 0.5, T, { pose: 'point', at: B.kaanon + 0.1, out: B.st[2] - 0.4, target: [820, y + 640], look: [820, y + 640], seed: 2 }); }
}
function st2(c, T, B) {   // "Every evening someone read books aloud to him... readers picked for their sweet voices! And what he heard once, he remembered."
  const y = SY(2), tj = B.jo3, outB = 1 - inn(T, tj - 0.1, 0.35);
  // evening: a paper moon + the label
  if (T > B.shaam - 0.05) { const sm_ = pop(T, B.shaam, 0.35); r14Cut0(c, 830, y + 420, 90, sm_); }
  strip(c, 'EVERY EVENING', 360, y + 420, { s: pop(T, B.har), col: VC.MUSTARD, font: '800 44px Montserrat', ls: '5px', rot: -0.03 });
  strip(c, 'SOURCE: AIN-I-AKBARI (ABUL FAZL)', 540, y + 530, { s: pop(T, B.har + 0.8), col: VC.CREAM, font: '800 24px Montserrat', ls: '3px', rot: 0.015, padY: 14 });
  // books read aloud: the lines light up as they are read, sound waves rise off the page
  const rd = map(T, B.sunata, B.jo3 + 1.5);
  r14Book(c, 540, y + 780, 560, T, { s: pop(T, B.kitaabein, 0.4), read: rd });
  if (T > B.sunata) for (let k = 0; k < 3; k++) { const ph = (stp(T) * 1.2 + k / 3) % 1; c.save(); c.strokeStyle = `rgba(241,234,221,${0.85 * (1 - ph)})`; c.lineWidth = 8; c.lineCap = 'round';
    c.beginPath(); c.arc(540, y + 600 - ph * 130, 80 + ph * 180, -2.4, -0.74); c.stroke(); c.restore(); }
  // someone reads aloud (a faceless paper reader, left) to Akbar (the turban symbol, right): the voice travels across
  const rb = Math.sin(stp(T) * 5) * 6 * clamp((T - B.sunata) / 0.3);
  r14Person(c, 140, y + 780 + rb, 0.78, VC.CREAM, pop(T, B.padhkar, 0.35), 5);
  r14Turban(c, 962, y + 800, 0.3, T, pop(T, B.sunata, 0.35));
  if (T > B.tha3) { c.save(); c.globalAlpha *= 1 - inn(T, B.chune - 0.25, 0.25); vxArrow(c, 230, y + 1010, 870, y + 990, inn(T, B.tha3, 0.4), VC.MUSTARD, 7);
    strip(c, 'READ ALOUD TO HIM', 540, y + 1000, { s: pop(T, B.tha3 + 0.15), col: VC.MUSTARD, font: '800 30px Montserrat', ls: '3px', rot: -0.02, padY: 14 }); c.restore(); }
  strip(c, 'READER', 140, y + 900, { s: pop(T, B.padhne3), col: VC.SKY, font: '800 28px Montserrat', ls: '3px', rot: -0.05, padY: 12 });
  strip(c, 'AKBAR', 962, y + 900, { s: pop(T, B.sunata + 0.3), col: VC.TERRA, ink: VC.PAPER, font: '800 28px Montserrat', ls: '3px', rot: 0.05, padY: 12 });
  // readers picked for their sweet voices
  c.save(); c.globalAlpha *= outB;
  strip(c, 'READERS CHOSEN FOR THEIR', 540, y + 1040, { s: pop(T, B.chune), col: VC.CREAM, font: '800 32px Montserrat', ls: '3px', rot: -0.02 });
  head(c, 'sweet voices!', 540, y + 1170, { size: 104, italic: true, col: VC.MUSTARD, s: pop(T, B.meethi, 0.35), rot: -0.02 });
  [[180, y + 1110], [900, y + 1080], [860, y + 1190]].forEach(([nx, ny], i) => { const s = pop(T, B.aawaaz + i * 0.2, 0.3); if (s <= 0) return; const by = ny + Math.sin(stp(T) * 4 + i) * 8;
    c.save(); c.translate(nx, by); c.scale(s, s); c.fillStyle = [VC.SKY, VC.TERRA, VC.PAPER][i]; c.beginPath(); c.ellipse(0, 0, 20, 15, -0.4, 0, Math.PI * 2); c.fill(); c.fillRect(14, -70, 7, 70); c.restore(); });
  c.restore();
  // heard once → remembered
  if (T > tj) { strip(c, 'HEARD ONCE', 300, y + 1070, { s: pop(T, B.suna3), col: VC.SKY, font: '800 42px Montserrat', ls: '4px', rot: -0.04 });
    vxArrow(c, 440, y + 1090, 600, y + 1150, inn(T, B.suna3 + 0.3, 0.4), VC.CREAM, 8);
    strip(c, 'REMEMBERED!', 770, y + 1170, { s: pop(T, B.yaad), col: VC.TERRA, ink: VC.PAPER, font: '800 46px Montserrat', ls: '4px', rot: 0.03 });
    r14Tick(c, 960, y + 1080, 34, inn(T, B.yaad + 0.3, 0.35), VC.MUSTARD, 16); }
}
function r14Cut0(c, x, y, r, s) {   // a paper crescent moon
  if (s <= 0) return; c.save(); c.translate(x, y - VOX.air(s) * 46); c.scale(s, s); const m = new Path2D(); m.arc(0, 0, r, 0, Math.PI * 2); r14Cut(c, m, VC.MUSTARD, 1); c.fillStyle = VC.NAVY; c.globalAlpha = 0.96; c.beginPath(); c.arc(r * 0.45, -r * 0.3, r * 0.85, 0, Math.PI * 2); c.fill(); c.restore();
}
function st3(c, T, B) {   // "Wherever the reading stopped, Akbar marked the page himself with a pen! The reader was paid by the number of pages read! Kya baat hai!"
  const y = SY(3), t0 = B.st[3], tp = B.padhne4, tk = B.kya, mv = inn(T, tp - 0.2, 0.5);
  strip(c, 'THE AIN-I-AKBARI SAYS', 400, y + 380, { s: pop(T, B.suno), col: VC.CREAM, font: '800 30px Montserrat', ls: '4px', rot: -0.02 });
  // a real double page of the Ain-i-Akbari (the source of these facts), as a torn print top-right
  if (T > B.suno + 0.3) { print(c, 'ain', 860, y + 300, 250, T, B.suno + 0.3, { style: 'torn', rot: 0.06, focus: [0.5, 0.4], push: 0.1, s: pop(T, B.suno + 0.3, 0.4), cap: "Ain-i-Akbari · Public domain" });
    strip(c, 'A REAL PAGE', 860, y + 175, { s: pop(T, B.suno + 0.6), col: VC.MUSTARD, font: '800 22px Montserrat', ls: '3px', rot: 0.05, padY: 12 }); }

  // the book being read; the reading stops on a line
  const stopRow = 9, rd = Math.min(map(T, t0 + 0.4, B.rukti) * (stopRow + 0.95) / 14, (stopRow + 0.95) / 14), bx = 540, by = y + 740 - mv * 110, bw = 700 - mv * 180;
  const pt = r14Book(c, bx, by, bw, T, { s: pop(T, t0 + 0.2, 0.4), read: rd, stop: stopRow });
  if (pt && T > B.rukti) { const mx = pt.x - 10, my = pt.y;
    if (T > B.rukti && T < B.pen) strip(c, 'STOP', mx - 40, my - 70, { s: pop(T, B.rukti), col: VC.TERRA, ink: VC.PAPER, font: '800 30px Montserrat', ls: '3px', rot: -0.05, padY: 12 });
    // the pen comes down and marks the line
    const pp = inn(T, B.pen, 0.35), dr = inn(T, B.nishaan - 0.15, 0.45);
    if (T > B.pen && T < tp + 0.2) r14Pen(c, mx + 20 + 60 * (1 - pp) + 30 * dr, my - 200 * (1 - pp), 0.75 * (1 - mv * 0.3), -0.55);
    doodle(c, [[mx - 10, my - 26], [mx + 8, my + 4], [mx + 30, my + 26]], dr, VC.TERRA2, 9);
    ring(c, mx + 10, my, 70, 50, inn(T, B.nishaan + 0.3, 0.5), VC.TERRA, 7); }
  c.save(); c.globalAlpha *= 1 - mv;
  strip(c, 'HE MARKED THE PAGE', 540, y + 1080, { s: pop(T, B.akbar4), col: VC.MUSTARD, font: '800 44px Montserrat', ls: '4px', rot: -0.03 });
  head(c, 'himself, with a pen!', 540, y + 1200, { size: 78, italic: true, s: pop(T, B.pen, 0.35), rot: -0.02 });
  c.restore();
  // pages read → coins: leaves fly off to a stack, coins drop onto a pile
  if (T > tp - 0.1) { const n = Math.min(6, Math.max(0, Math.floor((T - tp) / 0.32)));
    for (let i = 0; i < 6; i++) { const s = pop(T, tp + i * 0.32, 0.3); if (s <= 0) continue; paper(c, 290 + (i % 2) * 6, y + 1000 - i * 18, 220, 150, VC.PAPER, { rot: -0.08 + i * 0.03, seed: 160 + i, s, lift: 0.6 }); }
    strip(c, 'PAGES READ: ' + n, 290, y + 1150, { s: pop(T, tp + 0.3), col: VC.CREAM, font: '800 30px Montserrat', ls: '3px', rot: -0.03 });
    for (let i = 0; i < 6; i++) r14Coin(c, 770 + (i % 2) * 8 - 4, y + 1030 - i * 24, 0.95, pop(T, B.paise + i * 0.15, 0.3));
    strip(c, 'PAID PER PAGE!', 770, y + 1150, { s: pop(T, B.paise + 0.3), col: VC.MUSTARD, font: '800 38px Montserrat', ls: '3px', rot: 0.03 }); }
  // Kya baat hai! — a paper sunburst + confetti
  if (T > tk - 0.05) { const a = inn(T, tk, 0.25) * (1 - inn(T, B.st[4] - 0.3, 0.6)); c.save(); c.globalAlpha = a; c.translate(540, y + 900); c.rotate(stp(T) * 0.25);
      for (let i = 0; i < 18; i++) { c.fillStyle = i % 2 ? VC.MUSTARD : VC.TERRA; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1500, (i / 18) * Math.PI * 2, ((i + 1) / 18) * Math.PI * 2); c.closePath(); c.fill(); }
      c.restore();
    strip(c, 'Kya baat hai!', 540, y + 820, { font: 'italic 800 110px PlayfairI, Playfair', col: VC.PAPER, ink: VC.INK, s: pop(T, tk + 0.05, 0.3), rot: -0.04, padX: 50, padY: 30, ls: '0px' });
    const r = rng(9); for (let i = 0; i < 40; i++) { const x = r() * W, sp = 300 + r() * 500, yy = y + 200 + ((stp(T) - tk) * sp + r() * 600) % 1500, col = [VC.PAPER, VC.SKY, VC.TERRA2, VC.CREAM][i % 4];
      if (T > tk) paper(c, x, yy, 26 + r() * 20, 14 + r() * 10, col, { rot: r() * 6 + stp(T) * (r() - 0.5) * 4, seed: 100 + i, lift: 0.4 }); }
    VOX.buddy(c, 540, y + 1120, 0.8, T, { pose: 'cheer', at: tk + 0.1, out: B.st[4] - 0.3, look: [540, y + 820], seed: 3 }); }
}
function st4(c, T, B) {   // "A translation team for a library of thousands of books... in 1582 the Mahabharata began to be written in Persian! Look, a page of that 'Razmnama'..."
  const y = SY(4), tl = B.dekho, outA = 1 - inn(T, tl - 0.35, 0.3);
  c.save(); c.globalAlpha *= outA;
  // a library: shelves of paper book spines filling up
  if (T > B.hazaaron - 0.05) { paper(c, 540, y + 560, 820, 330, VC.TERRA2, { seed: 51, s: pop(T, B.hazaaron, 0.35), lift: 1.2, rot: -0.01 });
    const r = rng(52), pal = [VC.CREAM, VC.SKY, VC.MUSTARD, VC.PAPER, VC.TERRA, VC.SKY2], k = clamp((T - B.hazaaron) / 1.6);
    for (let row = 0; row < 3; row++) { let x = 160; const sy = y + 470 + row * 100;
      for (let i = 0; x < 900; i++) { const bw = 22 + r() * 22, bh = 70 + r() * 18, n = row * 30 + i; if (n / 80 < k) { c.save(); c.fillStyle = pal[n % 6]; c.fillRect(x, sy - bh / 2 + (88 - bh) / 2, bw, bh); c.restore(); } x += bw + 4; }
      c.save(); c.fillStyle = VC.INK; c.globalAlpha = 0.5; c.fillRect(150, sy + 46, 780, 8); c.restore(); } }
  strip(c, 'A LIBRARY OF THOUSANDS OF BOOKS', 540, y + 790, { s: pop(T, B.library), col: VC.CREAM, font: '800 32px Montserrat', ls: '3px', rot: -0.02 });
  strip(c, '+ A TRANSLATION TEAM', 540, y + 870, { s: pop(T, B.translation), col: VC.MUSTARD, font: '800 34px Montserrat', ls: '3px', rot: 0.02 });
  ['1', '5', '8', '2'].forEach((d, i) => glyph(c, d, 330 + i * 140, y + 1010, 170, i % 2 ? VC.SKY : VC.CREAM, { font: 'Playfair', weight: 800, s: pop(T, B.pandrah + i * 0.15), rot: (i % 2 ? 0.05 : -0.04) }));
  strip(c, 'MAHABHARATA', 260, y + 1170, { s: pop(T, B.mahabharat), col: VC.TERRA, ink: VC.PAPER, font: '800 36px Montserrat', ls: '3px', rot: -0.04 });
  vxArrow(c, 420, y + 1170, 640, y + 1170, inn(T, B.persian + 0.1, 0.4), VC.CREAM, 8);
  strip(c, 'PERSIAN', 800, y + 1170, { s: pop(T, B.persian), col: VC.SKY, font: '800 40px Montserrat', ls: '4px', rot: 0.04 });
  c.restore();
  // the real page: a Razmnama folio (Persian text above, Arjuna's archery test below)
  if (T > tl - 0.2) {
    const px = 540, py = y + 790, pw = 700, ph = pw * 1180 / 1280;
    print(c, 'razm', px, py, pw, T, tl, { rot: -0.02, focus: [0.5, 0.5], push: 0.04, dur: 6, s: pop(T, tl - 0.1, 0.4), cap: 'Daswant & Kesho · Razmnama · 16th c. · Wikimedia Commons (PD)' });
    const at = (u, v) => [px + (u - 0.5) * pw, py + (v - 0.5) * ph];
    strip(c, "THE 'RAZMNAMA'", 540, y + 380, { s: pop(T, B.razm), col: VC.MUSTARD, font: '800 42px Montserrat', ls: '4px', rot: -0.03 });
    const [tx, ty] = at(0.67, 0.29); ring(c, tx, ty, 250, 185, inn(T, B.upar, 0.55), VC.TERRA, 9);
    strip(c, 'PERSIAN TEXT', tx + 60, ty + 210, { s: pop(T, B.persian2), col: VC.TERRA, ink: VC.PAPER, font: '800 32px Montserrat', ls: '3px', rot: 0.03 });
    const [ax, ay] = at(0.14, 0.78); ring(c, ax, ay, 110, 150, inn(T, B.arjun, 0.5), VC.MUSTARD, 9);
    strip(c, "ARJUNA'S AIM", ax + 280, ay + 20, { s: pop(T, B.nishana), col: VC.MUSTARD, font: '800 34px Montserrat', ls: '3px', rot: -0.03 });
    vxArrow(c, ax + 140, ay - 20, ax + 70, ay - 70, inn(T, B.nishana + 0.2, 0.3), VC.MUSTARD, 7); }
}
function st5(c, T, B) {   // "He hired the best people for each job... like Raja Todar Mal! Farmland was measured, and tax was set on the average crop of the last ten years."
  const y = SY(5), tf = B.kheton, outA = 1 - inn(T, tf - 0.15, 0.35);
  c.save(); c.globalAlpha *= outA;
  strip(c, 'THE BEST PERSON', 540, y + 430, { s: pop(T, B.sabse), col: VC.MUSTARD, font: '800 46px Montserrat', ls: '4px', rot: -0.03 });
  strip(c, 'FOR EACH JOB', 540, y + 520, { s: pop(T, B.achhe), col: VC.CREAM, font: '800 40px Montserrat', ls: '4px', rot: 0.02 });
  const cols = [VC.SKY, VC.CREAM, VC.MUSTARD, VC.PAPER, VC.SKY2];
  cols.forEach((cl, i) => r14Person(c, 220 + i * 160, y + 720 + (i % 2) * 20, 0.8, cl, pop(T, B.log + i * 0.12, 0.3), i));
  ring(c, 540, y + 720, 110, 130, inn(T, B.raja, 0.45), VC.TERRA, 9);
  head(c, 'Raja Todar Mal', 540, y + 960, { size: 96, s: pop(T, B.todarmal, 0.35), rot: -0.02 });
  marker(c, 220, y + 980, 640, 22, VC.TERRA, inn(T, B.todarmal + 0.3, 0.45), 8);
  c.restore();
  // fields measured: a 3 x 3 grid of paper plots, a dashed measuring line runs round each
  if (T > tf - 0.05) { const fx = 540, fy = y + 700, cell = 170, fcol = ['#8FB85A', '#C9C46A', '#7BA94E', '#D8B862'];
    strip(c, 'FARMLAND MEASURED', 540, y + 400, { s: pop(T, B.naapi), col: VC.CREAM, font: '800 40px Montserrat', ls: '4px', rot: -0.02 });
    for (let i = 0; i < 9; i++) { const r_ = Math.floor(i / 3), c_ = i % 3, px = fx + (c_ - 1) * cell, py = fy + (r_ - 1) * cell, s = pop(T, tf + i * 0.07, 0.3);
      paper(c, px, py, cell - 12, cell - 12, fcol[(r_ + 2 * c_) % 4], { seed: 70 + i, s, lift: 0.7, rot: ((i * 7) % 5 - 2) * 0.01 });
      if (s > 0) { c.save(); c.strokeStyle = 'rgba(40,70,25,0.35)'; c.lineWidth = 4; for (let k = -2; k <= 2; k++) { c.beginPath(); c.moveTo(px - 60, py + k * 24); c.lineTo(px + 60, py + k * 24); c.stroke(); } c.restore(); }
      const m = clamp((T - B.naapi - i * 0.13) / 0.4); if (m > 0) { const q = cell / 2 - 18, P = [[px - q, py - q], [px + q, py - q], [px + q, py + q], [px - q, py + q], [px - q, py - q]];
        c.save(); c.setLineDash([16, 10]); c.lineDashOffset = -stp(T) * 30; doodle(c, P, m, VC.TERRA2, 6); c.restore(); } }
    // tax: ten years of crop → their average
    strip(c, 'TAX SET ON...', 540, y + 1000, { s: pop(T, B.tax), col: VC.TERRA, ink: VC.PAPER, font: '800 40px Montserrat', ls: '4px', rot: -0.03 });
    const merge = inn(T, B.average + 0.3, 0.6);
    for (let i = 0; i < 10; i++) { const s = pop(T, B.das + i * 0.06, 0.25); if (s <= 0) continue; const x0 = 216 + i * 72, x = lerp(x0, 540, merge);
      paper(c, x, y + 1100, 62, 62, i % 2 ? VC.MUSTARD : VC.CREAM, { seed: 80 + i, s, lift: 0.6, rot: (i % 3 - 1) * 0.06, alpha: 1 - merge * 0.9 });
      if (merge < 0.6) { c.save(); c.globalAlpha *= 1 - merge / 0.6; c.font = '800 22px Montserrat'; c.fillStyle = VC.INK; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('Y' + (i + 1), x, y + 1102); c.restore(); } }
    if (T > B.das && merge < 0.3) strip(c, '10 YEARS OF CROP', 540, y + 1190, { s: pop(T, B.das + 0.3), col: VC.CREAM, font: '800 30px Montserrat', ls: '3px', rot: 0.02, alpha: 1 - merge / 0.3 });
    strip(c, 'THE 10-YEAR AVERAGE', 540, y + 1105, { s: pop(T, B.average + 0.6), col: VC.MUSTARD, font: '800 42px Montserrat', ls: '3px', rot: -0.02 });
    credit(c, 'Todar Mal · Dahsala system (Wikipedia · GKToday)', 540, y + 1215, inn(T, B.tay)); }
}
function st6(c, T, B) {   // "So Akbar couldn't read or write... but listening, and picking the right people, that he knew best!"
  const y = SY(6);
  r14Turban(c, 540, y + 500, 0.6, T, pop(T, B.yaani, 0.4));
  const card = (x, t, rot, seed, lab, col) => { const s = pop(T, t, 0.35); paper(c, x, y + 820, 290, 330, col, { seed, s, lift: 1.3, rot }); strip(c, lab, x, y + 1020, { s: pop(T, t + 0.25), col: VC.CREAM, font: '800 28px Montserrat', ls: '3px', rot: -rot }); return s; };
  if (card(230, B.padhlikh, -0.04, 91, 'READ / WRITE', VC.NAVY2) > 0) { r14Book(c, 230, y + 800, 240, T, { s: pop(T, B.padhlikh, 0.35), closed: true }); r14Cross(c, 230, y + 800, 80, inn(T, B.padhlikh + 0.4, 0.4), VC.PAPER, 16); }
  if (card(540, B.sunna, 0.03, 92, 'LISTENING', VC.SKY2) > 0) { r14Ear(c, 570, y + 800, 0.7, T, pop(T, B.sunna, 0.35)); r14Tick(c, 640, y + 940, 30, inn(T, B.sunna + 0.4, 0.35), VC.MUSTARD, 14); }
  if (card(850, B.sahi, -0.03, 93, 'RIGHT PEOPLE', VC.TERRA2) > 0) { [[800, VC.CREAM], [900, VC.MUSTARD], [850, VC.PAPER]].forEach(([px, cl], i) => r14Person(c, px, y + 780 + (i === 2 ? 50 : 0), 0.55, cl, pop(T, B.log7 + i * 0.12, 0.3), i));
    r14Tick(c, 950, y + 940, 30, inn(T, B.log7 + 0.5, 0.35), VC.MUSTARD, 14); }
  head(c, 'That, he knew', 430, y + 1170, { size: 88, s: pop(T, B.sabse7, 0.35), rot: -0.02 });
  strip(c, 'BEST!', 860, y + 1140, { s: pop(T, B.achha), col: VC.MUSTARD, font: '900 60px Montserrat', ls: '4px', rot: -0.06 });
}
function st7(c, T, B) { VOX.endCard(c, T, SY(7), B.st[7]); }   // end card: Bean holds up FOLLOW / SUBSCRIBE
const STATIONS = [st0, st1, st2, st3, st4, st5, st6, st7];

const SHOTS = VOX.reel({
  photos: { razm: 'proof_razmnama.jpg', hunt: 'proof_hunt.jpg', ain: 'proof_ain.jpg' },
  tagText: 'KYA BAAT FACTS',
  // every cue is a SPOKEN WORD (timeline words from build_voice.py): the art lands when Bunty says it
  beats: () => { const w = VOX.word; return {
    pachaas: w(1, 'पचास'), raaj: w(1, 'राज'), bina: w(1, 'बिना'), ek: w(1, 'एक'), shabd: w(1, 'शब्द'), phir1: w(1, 'फिर'), empire: w(1, 'empire'), kaise: w(1, 'कैसे?'),
    terah: w(2, 'तेरह'), badshah: w(2, 'बादशाह'), bachpan: w(2, 'बचपन'), shikaar: w(2, 'शिकार'), ladai: w(2, 'लड़ाई'), gaya2: w(2, 'गया,'), padhai: w(2, 'पढ़ाई'), nahi: w(2, 'नहीं।'), to2: w(2, 'तो'), aankhon: w(2, 'आँखों'), kaanon: w(2, 'कानों'), padhai2: w(2, 'पढ़ाई', 2),
    har: w(3, 'हर'), shaam: w(3, 'शाम'), kitaabein: w(3, 'किताबें'), padhkar: w(3, 'पढ़कर'), sunata: w(3, 'सुनाता'), tha3: w(3, 'था...'), padhne3: w(3, 'पढ़ने'), chune: w(3, 'चुने'), meethi: w(3, 'मीठी'), aawaaz: w(3, 'आवाज़'), jo3: w(3, 'जो'), suna3: w(3, 'सुना,'), yaad: w(3, 'याद'),
    suno: w(4, 'सुनो...'), rukti: w(4, 'रुकती,'), akbar4: w(4, 'अकबर'), pen: w(4, 'pen'), nishaan: w(4, 'निशान'), padhne4: w(4, 'पढ़ने'), panno: w(4, 'पन्नों'), paise: w(4, 'पैसे'), kya: w(4, 'क्या'),
    hazaaron: w(5, 'हज़ारों'), library: w(5, 'library'), translation: w(5, 'translation'), pandrah: w(5, 'पंद्रह'), mahabharat: w(5, 'महाभारत'), persian: w(5, 'Persian'), dekho: w(5, 'देखो,'), razm: w(5, "'रज़्मनामा'"),
    upar: w(5, 'ऊपर'), persian2: w(5, 'Persian', 2), arjun: w(5, 'अर्जुन'), nishana: w(5, 'निशाना!'),
    sabse: w(6, 'सबसे'), achhe: w(6, 'अच्छे'), log: w(6, 'लोग'), raja: w(6, 'राजा'), todarmal: w(6, 'टोडरमल!'), kheton: w(6, 'खेतों'), naapi: w(6, 'नापी'), tax: w(6, 'टैक्स'), das: w(6, 'दस'), average: w(6, 'average'), tay: w(6, 'तय'),
    yaani: w(7, 'यानी'), padhlikh: w(7, 'पढ़-लिख'), sunna: w(7, 'सुनना'), sahi: w(7, 'सही'), log7: w(7, 'लोग'), sabse7: w(7, 'सबसे'), achha: w(7, 'अच्छा') }; },
  stations: STATIONS,
  // camera push-ins: [time, x, station, y at frame centre (station-relative), zoom]
  focus: (B, add) => { const s = B.st;
    add(s[0], 540, 0, 960, 1.0); add(B.bina, 540, 0, 960, 1.04); add(B.phir1, 540, 0, 940, 1.0); add(B.kaise, 540, 0, 960, 1.05);
    add(s[1], 540, 1, 960, 1.0); add(B.bachpan, 540, 1, 980, 1.04); add(B.to2, 540, 1, 960, 1.0); add(B.kaanon, 600, 1, 940, 1.05);
    add(s[2], 540, 2, 960, 1.0); add(B.kitaabein, 540, 2, 940, 1.04); add(B.jo3, 540, 2, 980, 1.02);
    add(s[3], 540, 3, 960, 1.0); add(B.pen, 560, 3, 940, 1.06); add(B.padhne4, 540, 3, 960, 1.0); add(B.kya, 540, 3, 960, 1.05);
    add(s[4], 540, 4, 960, 1.0); add(B.pandrah, 540, 4, 980, 1.03); add(B.dekho, 540, 4, 960, 1.0); add(B.upar, 600, 4, 920, 1.06); add(B.arjun, 470, 4, 980, 1.06);
    add(s[5], 540, 5, 960, 1.0); add(B.todarmal, 540, 5, 960, 1.04); add(B.kheton, 540, 5, 950, 1.0); add(B.das, 540, 5, 980, 1.03);
    add(s[6], 540, 6, 960, 1.0); add(B.sahi, 560, 6, 960, 1.03); add(B.achha, 540, 6, 980, 1.0);
    add(s[7], 540, 7, 960, 1.0); },
  // frame 1 = the surprising claim on a paper sheet (Bean pops up shocked); it tears open onto the turban, and closes again at the end
  hook: { tear: true, kicker: 'EMPEROR AKBAR', claim: ['Ruled ~50 years,', "couldn't read", 'a single word!'], size: 104 },
  theme: 'HIS',
  loop: true,
  capAnchors: {
    1: [['Akbar', 'अकबर'], ['almost', 'लगभग'], ['50', 'पचास'], ['years...', 'साल'], ['without', 'बिना'], ['single', 'एक'], ['word!', 'शब्द'], ['So', 'फिर'], ['huge', 'बड़ा'], ['empire?', 'empire']],
    2: [['He', 'तेरह'], ['emperor', 'बादशाह'], ['childhood', 'बचपन'], ['hunting', 'शिकार'], ['fighting,', 'लड़ाई'], ['not', 'पढ़ाई'], ['So', 'तो'], ['eyes...', 'आँखों'], ['ears!', 'कानों']],
    3: [['Every', 'हर'], ['evening', 'शाम'], ['books', 'किताबें'], ['aloud', 'सुनाता'], ['readers', 'पढ़ने'], ['picked', 'चुने'], ['sweet', 'मीठी'], ['voices!', 'आवाज़'], ['what', 'जो'], ['heard', 'सुना,'], ['remembered.', 'याद']],
    4: [['listen...', 'सुनो...'], ['wherever', 'जहाँ'], ['stopped,', 'रुकती,'], ['Akbar', 'अकबर'], ['himself', 'ख़ुद'], ['pen!', 'pen'], ['And', 'और'], ['reader', 'पढ़ने'], ['paid', 'पैसे'], ['Kya', 'क्या'], ['baat', 'बात'], ['hai!', 'है!']],
    5: [['Then', 'फिर'], ['translation', 'translation'], ['team', 'टीम'], ['1582', 'पंद्रह'], ['Mahabharata', 'महाभारत'], ['Persian!', 'Persian'], ['Look,', 'देखो,'], ["'Razmnama'...", "'रज़्मनामा'"], ['Persian', 'Persian,'], ["Arjuna's", 'अर्जुन'], ['aim', 'निशाना!']],
    6: [['And', 'और'], ['best', 'सबसे'], ['people', 'लोग'], ['like', 'जैसे'], ['Raja', 'राजा'], ['Todar', 'टोडरमल!'], ['Farmland', 'खेतों'], ['measured,', 'नापी'], ['tax', 'टैक्स'], ['average', 'average'], ['crop', 'फसल']],
    7: [['So', 'यानी'], ['Akbar', 'अकबर'], ['read', 'पढ़-लिख'], ['but', 'पर'], ['listening,', 'सुनना'], ['right', 'सही'], ['people,', 'लोग'], ['knew', 'जानते']],
  },
  punches: B => [[B.shabd, 0.03], [B.pen, 0.04], [B.kya, 0.06], [B.dekho, 0.03]],
  sounds: B => [[B.shabd - 0.2, 'scribble'], [B.nahi, 'stamp', { g: 0.6 }], [B.padhkar, 'paper'],[B.hazaaron, 'riffle'], [B.padhne4, 'riffle'], [B.nishaan - 0.15, 'scribble'], [B.paise, 'hit', { g: 0.5 }], [B.kya - 0.9, 'riser'], [B.kya, 'hit'], [B.kya, 'kyaburst'],
    [B.naapi, 'marker'], [B.padhlikh + 0.4, 'scribble'], [B.st[7], 'sting', { g: 0.6 }]],
  // collage blocks on the desk (far, soft focus) and out-of-focus scraps passing the lens (near)
  blocks: [[820, 600, 520, 1100, 'TERRA', 0.12], [180, 1500, 460, 700, 'CREAM', -0.08], [40, 2700, 340, 1100, 'SKY', -0.06], [900, 3500, 420, 600, 'MUSTARD', 0.09],
    [860, 4600, 560, 1000, 'TERRA', 0.07], [50, 6300, 320, 1200, 'SKY', -0.05], [900, 8300, 480, 1100, 'CREAM', 0.1], [200, 9500, 420, 700, 'TERRA', -0.12], [880, 10600, 520, 1000, 'SKY', 0.08],
    [160, 12300, 500, 900, 'MUSTARD', -0.09], [900, 13400, 460, 900, 'TERRA', 0.08], [120, 14600, 420, 800, 'CREAM', -0.07]],
  near: [[-60, 900, 260, 520, 'TERRA', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [-80, 3900, 300, 480, 'CREAM', -0.25], [1150, 5200, 260, 560, 'MUSTARD', 0.18],
    [-70, 6700, 280, 600, 'CREAM', 0.12], [1140, 8000, 300, 520, 'TERRA', -0.2], [-60, 9300, 260, 560, 'MUSTARD', 0.22], [1150, 10700, 280, 480, 'CREAM', -0.12], [-80, 12000, 300, 600, 'TERRA', 0.16],
    [1140, 13300, 260, 520, 'MUSTARD', -0.18], [-70, 14600, 280, 560, 'CREAM', 0.14]],
  // cover (art-only frame, thumbnail "plain": true); Instagram grid crop = centre 1080 x 1440, so words stay between y 300 and 1600
  cover: c => VOX.coverCard(c, { claim: ["He couldn't", 'read!'], sub: 'RULED ~50 YEARS', bean: 'point',
    art: c => { r14Turban(c, 450, 960, 1.1, 0); r14Book(c, 450, 1260, 280, 0, { closed: true, rot: 0.06 }); r14Cross(c, 450, 1260, 90, 1, VC.PAPER, 20); } }),
});
function buildScenes() { return VOX.load(); }
