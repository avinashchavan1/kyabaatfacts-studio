// ===== R012 · ATM PIN sirf 4 digit ka kyun? (Paise Ki Kahani) — VOX CUT on the shared VOX kit (engine/art/vox.js) =====
// One continuous paper world: the camera glides down the desk, station to station, and never cuts. Paper moves in 12 fps steps,
// type is set inside the world, the real keypad photo is a taped / torn print, every beat lands on a spoken word (timeline words).
// Old kbAuto version: shots_kbauto_old.js. Facts only from script.json (Guinness, Barclays, Wikipedia/BBC 2007, Al Jazeera, Londonist, Irish Times).
const KB_SAFE = true;
const KB_MOTION = false;                                  // the kit has its own camera: no series camera / wipes / progress bar
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const { C: VC, SY, stp, pop, inn, smo, SHOT, SENT, paper, strip, head, marker, doodle, ring, tape, credit, glyph, print, shadow, noShadow } = VOX;
const vxArrow = VOX.arrowTo;
const KEYCAP = 'ATM keypad (keys only) · rawpixel · CC0';

// ---------- R012 pieces (cut paper) ----------
// a row of PIN slots: n paper boxes, `fill` of them show a dot (never real numbers); `drop` (0..1) tears the boxes from index `from` off and drops them
function pinRow(c, x, y, n, T, { at = 0, fill = 0, from = 99, drop = 0, size = 100, gap = 22, col = VC.PAPER, dot = VC.INK, rot = -0.02 } = {}) {
  const pitch = size + gap, x0 = x - (n - 1) * pitch / 2;
  for (let i = 0; i < n; i++) {
    const s = pop(T, at + i * 0.12, 0.3); if (s <= 0) continue;
    const f = i >= from ? drop : 0; if (f >= 1) continue;
    const px = x0 + i * pitch + f * (i - from + 1) * 70, py = y + f * f * 700, r = rot + (i % 2 ? 0.04 : -0.03) + f * 1.6 * (i % 2 ? 1 : -1);
    c.save(); c.globalAlpha *= 1 - clamp(f * 1.3); paper(c, px, py, size, size * 1.15, col, { rot: r, seed: 200 + i, s, lift: 1 + f });
    if (i < fill) { c.save(); c.translate(px, py); c.rotate(r); c.scale(s, s); c.fillStyle = dot; c.beginPath(); c.arc(0, 0, size * 0.17, 0, 6.283); c.fill(); c.restore(); }
    c.restore();
  }
}
// a cut-paper keypad (3 x 4 paper keys); `press` = index of the key being pressed (-1 none)
function keypad(c, x, y, sc, T, { s = 1, press = -1, rot = -0.03 } = {}) {
  if (s <= 0) return;
  paper(c, x, y, 430 * sc, 560 * sc, VC.SKY2, { rot, seed: 120, s, lift: 1.3 });
  const K = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '', '0', ''];
  K.forEach((k, i) => { const kx = x + ((i % 3) - 1) * 125 * sc, ky = y + (Math.floor(i / 3) - 1.5) * 118 * sc, dn = i === press ? 0.86 : 1;
    paper(c, kx, ky, 100 * sc * dn, 92 * sc * dn, k ? VC.PAPER : VC.CREAM, { rot: rot + ((i * 7) % 5 - 2) * 0.012, seed: 130 + i, s, lift: i === press ? 0.2 : 0.8 });
    if (k) { c.save(); c.translate(kx, ky); c.rotate(rot); c.scale(s * dn, s * dn); c.font = `800 ${58 * sc}px Montserrat`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = VC.INK; c.fillText(k, 0, 3 * sc); c.restore(); } });
}
// a paper speech bubble (tail toward tx, ty)
function bubble(c, x, y, w, h, tx, ty, s, lines) {
  if (s <= 0) return;
  c.save(); c.translate(x, y); c.rotate(0.02); c.scale(s, s); shadow(c, 1.2); c.fillStyle = VC.PAPER;
  c.beginPath(); c.roundRect(-w / 2, -h / 2, w, h, 46); c.fill(); c.beginPath(); c.moveTo(-60, h / 2 - 6); c.lineTo((tx - x) / s, (ty - y) / s); c.lineTo(30, h / 2 - 6); c.closePath(); c.fill(); noShadow(c);
  c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = VC.INK;
  lines.forEach(([str, a, italic], i) => { if (a <= 0) return; c.globalAlpha = a; c.font = `${italic ? 'italic ' : ''}800 ${italic ? 58 : 66}px ${italic ? 'PlayfairI, Playfair' : 'Playfair'}`; c.fillText(str, 0, (i - (lines.length - 1) / 2) * 84); });
  c.restore();
}
// a light bulb (an idea), cut paper
function bulb(c, x, y, s, T, glow = 0) {
  if (s <= 0) return;
  if (glow > 0) { c.save(); c.globalAlpha = 0.35 * glow; c.translate(x, y - 40); c.rotate(stp(T) * 0.4); c.fillStyle = VC.MUSTARD;
    for (let i = 0; i < 10; i++) { const a = i / 10 * 6.283; c.beginPath(); c.moveTo(Math.cos(a) * 150, Math.sin(a) * 150); c.lineTo(Math.cos(a + 0.12) * 230, Math.sin(a + 0.12) * 230); c.lineTo(Math.cos(a - 0.12) * 230, Math.sin(a - 0.12) * 230); c.fill(); } c.restore(); }
  c.save(); c.translate(x, y); c.scale(s, s); shadow(c, 1.2); c.fillStyle = '#FFE27A'; c.beginPath(); c.arc(0, -40, 120, Math.PI * 0.78, Math.PI * 2.22); c.lineTo(50, 90); c.lineTo(-50, 90); c.closePath(); c.fill();
  c.fillStyle = VC.GREY; c.fillRect(-56, 92, 112, 26); c.fillRect(-50, 122, 100, 24); c.fillRect(-36, 150, 72, 20); noShadow(c);
  c.strokeStyle = VC.TERRA2; c.lineWidth = 6; c.beginPath(); c.moveTo(-26, 80); c.lineTo(-26, 10); c.lineTo(0, -20); c.lineTo(26, 10); c.lineTo(26, 80); c.stroke(); c.restore();
}
// a cut-paper brick wall with a cash slot (the 1967 machine was set into a bank's wall)
function wall(c, x, y, w, h, s, T, noteOut = 0) {
  if (s <= 0) return;
  paper(c, x, y, w, h, VC.TERRA2, { rot: 0.015, seed: 140, s, lift: 1.1 });
  c.save(); c.translate(x, y); c.rotate(0.015); c.scale(s, s); c.strokeStyle = 'rgba(30,14,10,0.35)'; c.lineWidth = 4;
  for (let r = 0; r * 52 < h - 20; r++) for (let k = -1; k * 120 < w; k++) { const bx = -w / 2 + k * 120 + (r % 2) * 60, by = -h / 2 + 10 + r * 52; if (bx < -w / 2 || bx + 120 > w / 2) continue; c.strokeRect(bx, by, 120, 52); }
  c.fillStyle = VC.NAVY2; c.fillRect(-150, -24, 300, 34);
  if (noteOut > 0) { c.fillStyle = '#9FCB8E'; shadow(c, 0.8); c.fillRect(-120, -10, 240, 110 * noteOut); noShadow(c); c.strokeStyle = 'rgba(20,24,35,0.35)'; c.lineWidth = 3; c.strokeRect(-104, 4, 208, 110 * noteOut - 28); }
  c.restore();
}
// a blank bank card (no logo, no numbers)
function card(c, x, y, s, rot) {
  if (s <= 0) return; paper(c, x, y, 420, 265, VC.SKY, { rot, seed: 150, s, lift: 1.3 });
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.fillStyle = VC.MUSTARD; c.fillRect(-160, -40, 70, 54); c.strokeStyle = 'rgba(20,24,35,0.35)'; c.lineWidth = 3; c.strokeRect(-160, -40, 70, 54);
  c.fillStyle = 'rgba(20,24,35,0.25)'; c.fillRect(-160, 50, 260, 16); c.fillRect(-160, 78, 160, 12); c.restore();
}
// the special 1967 cheque, with a radiation mark (carbon-14) that glows
function cheque(c, x, y, s, T, glow = 0) {
  if (s <= 0) return; paper(c, x, y, 640, 290, VC.CREAM, { rot: -0.04, seed: 160, s, lift: 1.4, crease: true });
  c.save(); c.translate(x, y); c.rotate(-0.04); c.scale(s, s);
  c.font = '800 30px Montserrat'; c.letterSpacing = '5px'; c.fillStyle = VC.TERRA2; c.textAlign = 'left'; c.fillText('CASH VOUCHER · 1967', -280, -92); c.letterSpacing = '0px';
  c.strokeStyle = 'rgba(20,24,35,0.3)'; c.lineWidth = 4; [-30, 20, 70].forEach(yy => { c.beginPath(); c.moveTo(-280, yy); c.lineTo(80, yy); c.stroke(); });
  if (glow > 0) { c.translate(185, 15); const g = glow * (0.7 + 0.3 * Math.sin(stp(T) * 9)); c.globalAlpha = g; c.shadowColor = '#B6F27C'; c.shadowBlur = 40;
    c.fillStyle = '#FFD23F'; c.beginPath(); c.arc(0, 0, 82, 0, 6.283); c.fill(); c.shadowBlur = 0; c.fillStyle = VC.INK;
    for (let k = 0; k < 3; k++) { const a = -Math.PI / 2 + k * Math.PI * 2 / 3; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 68, a - 0.5, a + 0.5); c.closePath(); c.fill(); }
    c.fillStyle = '#FFD23F'; c.beginPath(); c.arc(0, 0, 16, 0, 6.283); c.fill(); c.fillStyle = VC.INK; c.beginPath(); c.arc(0, 0, 10, 0, 6.283); c.fill(); }
  c.restore();
}
// a plain paper "£10" note (not a real banknote design)
function note(c, x, y, s, rot) {
  if (s <= 0) return; paper(c, x, y, 420, 210, '#9FCB8E', { rot, seed: 170, s, lift: 1.4 });
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.strokeStyle = 'rgba(20,40,24,0.45)'; c.lineWidth = 4; c.strokeRect(-180, -82, 360, 164);
  c.font = '900 110px Playfair'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = '#1F4A2C'; c.fillText('£10', 0, 6); c.restore();
}
// where a photo point (u, v) lands on a print drawn by VOX.print at (x, y) width w (its push-zoom included; rotation ignored, it is tiny)
function onPrint(pr, x, y, fx, fy, u, v) { return [x - (fx - 0.5) * pr.w * (pr.z - 1) + pr.z * (u - 0.5) * pr.w, y - (fy - 0.5) * pr.h * (pr.z - 1) + pr.z * (v - 0.5) * pr.h]; }
const KEY_UV = { 1: [0.31, 0.15], 4: [0.29, 0.34], 6: [0.77, 0.34], 7: [0.28, 0.54], 9: [0.76, 0.54], 0: [0.51, 0.76], 5: [0.53, 0.34], 2: [0.54, 0.15] };

// ---------- stations ----------
function st0(c, T, B) {   // "Your ATM PIN has 4 digits, right? The reason is... one wife's memory!"
  const y = SY(0);
  strip(c, 'YOUR ATM PIN', 540, y + 400, { alpha: 1 - inn(T, B.wife - 0.15, 0.3), s: pop(T, B.atm), col: VC.MUSTARD, font: '800 46px Montserrat', ls: '6px', rot: -0.03 });
  const up0 = 50 * inn(T, B.wife - 0.15, 0.4);   // the keypad steps up to make room for "one wife's memory!"
  const kp = B.four, press = T < kp ? -1 : [0, 8, 5, 10][Math.min(3, Math.floor((stp(T) - kp) / 0.25))] ?? -1;
  pinRow(c, 540, y + 540 - up0, 4, T, { at: B.pin, fill: T < kp ? 0 : Math.min(4, 1 + Math.floor((stp(T) - kp) / 0.25)) });
  keypad(c, 540, y + 820 - up0, 0.72, T, { s: pop(T, 0.55, 0.4), press: T < kp + 1.1 ? press : -1 });
  if (T > B.digit + 0.1) { strip(c, '4 DIGITS', 840, y + 680 - up0, { s: pop(T, B.digit + 0.1), col: VC.TERRA, ink: VC.PAPER, font: '900 44px Montserrat', ls: '4px', rot: 0.06 }); }
  // "Why?" → "one wife's memory!"
  const tw = B.why, tm = B.wife;
  if (T > tw && T < tm + 0.2) strip(c, 'WHY ONLY 4?', 540, y + 1130, { s: pop(T, tw), col: VC.CREAM, font: '800 50px Montserrat', ls: '4px', rot: -0.02, alpha: 1 - inn(T, tm - 0.05, 0.2) });
  if (T > tm) { head(c, "One wife's", 470, y + 1110, { size: 96, col: VC.PAPER, s: pop(T, tm, 0.35), rot: -0.03 });
    head(c, 'memory!', 600, y + 1205, { size: 96, italic: true, col: VC.MUSTARD, s: pop(T, B.memory, 0.35), rot: -0.03 });
    marker(c, 420, y + 1222, 360, 16, VC.TERRA, inn(T, B.memory + 0.3, 0.4), 7);
    doodle(c, [[180, y + 1080], [210, y + 1030], [260, y + 1045], [250, y + 1090], [220, y + 1110]], inn(T, tm + 0.2, 0.5), VC.SKY, 8); }
}
function st1(c, T, B) {   // "The world's first cash machine... was installed in 1967 in Enfield, near London!"
  const y = SY(1);
  strip(c, "THE WORLD'S FIRST", 540, y + 410, { s: pop(T, B.first), col: VC.CREAM, font: '800 44px Montserrat', ls: '6px', rot: -0.02 });
  head(c, 'Cash Machine', 540, y + 545, { size: 118, col: VC.PAPER, s: pop(T, B.cash, 0.35), rot: -0.02 });
  marker(c, 200, y + 565, 680, 22, VC.TERRA, inn(T, B.cash + 0.35, 0.45), 11);
  ['1', '9', '6', '7'].forEach((d, i) => glyph(c, d, 300 + i * 160, y + 760, 220, i % 2 ? VC.MUSTARD : VC.CREAM, { font: 'Playfair', weight: 800, s: pop(T, B.y1967 + i * 0.12), rot: i % 2 ? 0.05 : -0.04 }));
  strip(c, '27 JUNE 1967', 760, y + 885, { s: pop(T, B.y1967 + 0.8), col: VC.TERRA, ink: VC.PAPER, font: '800 34px Montserrat', ls: '4px', rot: 0.04 });
  // set into a bank's brick wall; a note slides out of the slot at the end
  wall(c, 520, y + 1080, 640, 250, pop(T, B.london, 0.4), T, inn(T, B.installed, 0.6));
  if (T > B.london) strip(c, 'NEAR LONDON', 290, y + 960, { s: pop(T, B.london + 0.2), col: VC.SKY, font: '800 32px Montserrat', ls: '4px', rot: -0.05 });
  if (T > B.enfield) { const s = pop(T, B.enfield); c.save(); c.translate(860, y + 990 - VOX.air(s) * 40); c.scale(s, s); shadow(c, 1); c.fillStyle = VC.TERRA; c.beginPath(); c.arc(0, -34, 20, 0, 6.283); c.fill(); c.beginPath(); c.moveTo(-14, -24); c.lineTo(0, 4); c.lineTo(14, -24); c.fill(); noShadow(c); c.restore();
    strip(c, 'ENFIELD', 860, y + 1050, { s, col: VC.PAPER, font: '900 40px Montserrat', ls: '4px', rot: 0.04 }); }
  credit(c, 'Guinness World Records · Barclays', 540, y + 1240, inn(T, B.st[1] + 0.8));
}
function st2(c, T, B) {   // "It was made by John Shepherd-Barron... and he wanted the PIN to have six digits!"
  const y = SY(2);
  strip(c, 'INVENTED BY', 540, y + 370, { s: pop(T, B.made), col: VC.MUSTARD, font: '800 42px Montserrat', ls: '6px', rot: -0.03 });
  head(c, 'John', 540, y + 545, { size: 104, col: VC.PAPER, s: pop(T, B.john, 0.35), rot: -0.02 });
  head(c, 'Shepherd-Barron', 540, y + 655, { size: 100, italic: true, col: VC.PAPER, s: pop(T, B.john + 0.35, 0.35), rot: -0.02 });
  marker(c, 170, y + 675, 740, 20, VC.TERRA, inn(T, B.john + 0.8, 0.5), 21);
  // his idea: six digits
  bulb(c, 300, y + 880, pop(T, B.ne, 0.4), T, inn(T, B.wanted, 0.4));
  if (T > B.wanted) strip(c, 'HIS PLAN:', 700, y + 790, { s: pop(T, B.wanted), col: VC.CREAM, font: '800 40px Montserrat', ls: '4px', rot: 0.04 });
  pinRow(c, 540, y + 1060, 6, T, { at: B.six - 0.1, fill: 6, size: 92, gap: 18 });
  if (T > B.digit3) strip(c, '6-DIGIT PIN', 720, y + 935, { s: pop(T, B.digit3), col: VC.TERRA, ink: VC.PAPER, font: '900 46px Montserrat', ls: '4px', rot: -0.04 });
  credit(c, 'Wikipedia (BBC 2007)', 540, y + 1220, inn(T, B.st[2] + 0.8));
}
function st3(c, T, B) {   // "But his wife Caroline said: six numbers? I can only remember four! And just like that, the PIN became 4 digits. John told this story himself. Kya baat hai!"
  const y = SY(3), tp = B.pin4, out = 1 - inn(T, tp - 0.1, 0.35), tk = B.kya;
  c.save(); c.globalAlpha *= out;
  strip(c, 'HIS WIFE', 300, y + 400, { s: pop(T, B.wife4), col: VC.MUSTARD, font: '800 40px Montserrat', ls: '6px', rot: -0.04 });
  head(c, 'Caroline', 470, y + 520, { size: 110, italic: true, col: VC.PAPER, s: pop(T, B.caroline, 0.35), rot: -0.03 });
  bubble(c, 540, y + 740, 820, 230, 360, y + 600, pop(T, B.said, 0.35), [['"Six numbers?"', 1, false], ['I can only remember four!', inn(T, B.me, 0.25), true]]);
  c.restore();
  // six slots → two fall off on "four"
  const dropK = clamp((stp(T) - B.four4) / 0.9);
  pinRow(c, 540, y + 1000 - (T > tp ? 10 * inn(T, tp, 0.4) : 0), 6, T, { at: B.six4 - 0.1, fill: 6, from: 4, drop: dropK, size: 92, gap: 18 });
  if (T > B.four4) strip(c, 'ONLY 4!', 860, y + 900, { s: pop(T, B.four4 + 0.1), col: VC.TERRA, ink: VC.PAPER, font: '900 44px Montserrat', ls: '4px', rot: 0.06, alpha: out });
  // the real keypad: a taped print, ring on the 4 key
  if (T > tp - 0.1) { const fx = 0.4, fy = 0.4, px = 540, py = y + 650, s = pop(T, tp, 0.4) * (1 - inn(T, tk - 0.1, 0.3));
    const pr = print(c, 'keypad', px, py, 520, T, tp, { rot: 0.025, focus: [fx, fy], push: 0.1, s, cap: KEYCAP });
    if (pr && s > 0) { const [kx, ky] = onPrint(pr, px, py, fx, fy, ...KEY_UV[4]); ring(c, kx, ky, 82, 64, inn(T, B.n4, 0.5), VC.TERRA, 9);
      vxArrow(c, kx - 230, ky + 250, kx - 70, ky + 60, inn(T, B.n4 + 0.2, 0.4), VC.MUSTARD, 8); } }
  if (T > B.became && T < tk) { const sa = T < B.became + 0.17 ? 1.4 : 1; c.save(); c.translate(540, y + 1115); c.rotate(-0.05); c.scale(sa, sa); strip(c, 'PIN = 4 DIGITS', 0, 0, { col: VC.MUSTARD, font: '900 56px Montserrat', ls: '4px', rot: 0 }); c.restore(); }
  if (T > B.story && T < tk) strip(c, "JOHN'S OWN STORY · BBC, 2007", 540, y + 375, { s: pop(T, B.story), col: VC.CREAM, font: '800 34px Montserrat', ls: '3px', rot: -0.02 });
  // "ये किस्सा जॉन ने खुद सुनाया था": a paper news clipping (BBC, 2007) lands on "जॉन", quote marks on "खुद", "6 → 4" is written in on "सुनाया"
  if (T > B.john4 && T < tk) { const cs = pop(T, B.john4, 0.35), ca = 1 - inn(T, tk - 0.1, 0.2);
    paper(c, 205, y + 790, 280, 190, VC.CREAM, { rot: -0.07, seed: 181, s: cs, alpha: ca, lift: 1.3, crease: true });
    c.save(); c.globalAlpha *= ca; c.translate(205, y + 790); c.rotate(-0.07); c.scale(cs, cs); c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = VC.INK;
    c.font = '800 24px Montserrat'; c.letterSpacing = '4px'; c.fillText('BBC · 2007', 0, -62); c.letterSpacing = '0px';
    c.strokeStyle = 'rgba(20,24,35,0.3)'; c.lineWidth = 4; [-36, 66].forEach(yy => { c.beginPath(); c.moveTo(-105, yy); c.lineTo(105, yy); c.stroke(); });
    const wk = inn(T, B.sunaya, 0.3); if (wk > 0) { c.globalAlpha *= wk; c.font = '900 84px Playfair'; c.fillStyle = VC.TERRA2; c.fillText('6', -72, 16); c.fillText('4', 72, 16);
      c.strokeStyle = VC.TERRA2; c.lineWidth = 8; c.lineCap = 'round'; c.beginPath(); c.moveTo(-34, 14); c.lineTo(30, 14); c.moveTo(12, -4); c.lineTo(32, 14); c.lineTo(12, 32); c.stroke(); }
    c.restore();
    if (T > B.khud) head(c, '\u201C', 165, y + 600, { size: 300, col: VC.MUSTARD, s: pop(T, B.khud, 0.3), rot: -0.08, alpha: ca }); }
  // Kya baat hai! — a paper sunburst + confetti
  if (T > tk - 0.05) { const a = inn(T, tk, 0.25) * (1 - inn(T, B.st[4] - 0.3, 0.6)); c.save(); c.globalAlpha = a; c.translate(540, y + 900); c.rotate(stp(T) * 0.25);
      for (let i = 0; i < 18; i++) { c.fillStyle = i % 2 ? VC.MUSTARD : VC.TERRA; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1500, (i / 18) * Math.PI * 2, ((i + 1) / 18) * Math.PI * 2); c.closePath(); c.fill(); }
      c.restore();
    strip(c, 'Kya baat hai!', 540, y + 840, { font: 'italic 800 110px PlayfairI, Playfair', col: VC.PAPER, ink: VC.INK, s: pop(T, tk + 0.05, 0.3), rot: -0.04, padX: 50, padY: 30, ls: '0px' });
    pinRow(c, 540, y + 1040, 4, T, { at: tk + 0.3, fill: 4, size: 80, gap: 16, col: VC.PAPER });
    const r = rng(9); for (let i = 0; i < 40; i++) { const x = r() * W, sp = 300 + r() * 500, yy = y + 200 + ((stp(T) - tk) * sp + r() * 600) % 1500, col = [VC.PAPER, VC.SKY, VC.TERRA2, VC.CREAM][i % 4];
      if (T > tk) paper(c, x, yy, 26 + r() * 20, 14 + r() * 10, col, { rot: r() * 6 + stp(T) * (r() - 0.5) * 4, seed: 100 + i, lift: 0.4 }); } }
  // Bean: points at Caroline's bubble, then cheers on "Kya baat hai!"
  VOX.buddy(c, 935, y + lerp(470, 1010, inn(T, tp, 0.4)), 0.55, T, { pose: T < tk ? 'point' : 'cheer', at: B.caroline + 0.2, out: B.st[4] - 0.3, target: [700, y + 720], look: T < tp ? [540, y + 740] : [540, y + 690], seed: 2 });
}
function st4(c, T, B) {   // "And the first machine had no card... you put in a special cheque marked with a little radioactive carbon-14! And you could take out only ten pounds at a time!"
  const y = SY(4), tq = B.cheque, tten = B.ten;
  strip(c, 'THE FIRST MACHINE', 540, y + 400, { s: pop(T, B.st[4] + 0.15), col: VC.CREAM, font: '800 42px Montserrat', ls: '6px', rot: -0.02 });
  // no card
  const cg = inn(T, tq - 0.2, 0.4);
  if (cg < 1) { c.save(); c.globalAlpha *= 1 - cg; card(c, 540, y + 700 + cg * 200, pop(T, B.card), -0.05 + cg * 0.5);
    const xp = inn(T, B.no, 0.35); doodle(c, [[340, y + 560], [740, y + 840]], xp, VC.TERRA, 18); doodle(c, [[740, y + 560], [340, y + 840]], inn(T, B.no + 0.2, 0.35), VC.TERRA, 18);
    if (T > B.no) strip(c, 'NO CARD!', 540, y + 980, { s: pop(T, B.no + 0.2), col: VC.TERRA, ink: VC.PAPER, font: '900 60px Montserrat', ls: '5px', rot: -0.04 }); c.restore(); }
  // a special cheque with carbon-14
  const up = inn(T, tten - 0.1, 0.5);
  cheque(c, 540, y + 720 - up * 110, pop(T, tq, 0.4) * (1 - up * 0.2), T, inn(T, B.radio, 0.4));
  if (T > tq && T < tten) strip(c, 'A SPECIAL CHEQUE', 380, y + 540, { s: pop(T, tq + 0.3), col: VC.MUSTARD, font: '800 36px Montserrat', ls: '4px', rot: -0.05, alpha: 1 - inn(T, tten - 0.2, 0.2) });
  const rOut = 1 - inn(T, B.aur5, 0.25);   // the radioactive labels clear away on the second "और" (makes room for "one go")
  if (T > B.radio && T < tten && rOut > 0) { strip(c, 'MILDLY RADIOACTIVE', 540, y + 960, { s: pop(T, B.radio + 0.1), col: VC.CREAM, font: '800 38px Montserrat', ls: '4px', rot: 0.03, alpha: rOut });
    c.save(); c.globalAlpha *= rOut; vxArrow(c, 870, y + 940, 760, y + 790, inn(T, B.radio + 0.3, 0.4), VC.MUSTARD, 8); c.restore(); }
  if (T > B.carbon && T < tten && rOut > 0) strip(c, 'CARBON-14', 540 - 320 * (1 - rOut), y + 1070, { s: pop(T, B.carbon), col: VC.GREEN, ink: VC.PAPER, font: '900 56px Montserrat', ls: '4px', rot: -0.03 - 0.2 * (1 - rOut), alpha: rOut });
  // "लगा होता था": rings ripple out of the mark (12 fps steps; phase guarded so it is never negative)
  if (T > B.laga && T < B.aur5 + 0.3) { const fade = 1 - inn(T, B.aur5, 0.3); c.save(); c.strokeStyle = VC.MUSTARD; c.lineWidth = 12;
    for (let k = 0; k < 3; k++) { const ph = (Math.max(0, stp(T) - B.laga) / 0.75 + k / 3) % 1; c.globalAlpha = (1 - ph) * fade; c.beginPath(); c.arc(725, y + 728, 95 + ph * 230, 0, 6.283); c.stroke(); }
    c.restore(); }
  // "एक बार में सिर्फ़...": IN ONE GO... → ONLY → (the £10 note lands on "दस")
  if (T > B.ek5 && T < tten) strip(c, 'IN ONE GO...', 540, y + 975, { s: pop(T, B.ek5), col: VC.CREAM, font: '900 58px Montserrat', ls: '4px', rot: 0.02 });
  if (T > B.sirf && T < tten) { const sa = T < B.sirf + 0.17 ? 1.35 : 1; c.save(); c.translate(330, y + 1085); c.scale(sa, sa); strip(c, 'ONLY', 0, 0, { col: VC.TERRA, ink: VC.PAPER, font: '900 52px Montserrat', ls: '4px', rot: -0.08 }); c.restore(); }
  // only £10 at a time
  if (T > tten) { note(c, 540, y + 960, pop(T, tten, 0.4), 0.05);
    strip(c, 'ONLY £10 AT A TIME', 540, y + 1150, { s: pop(T, B.out), col: VC.TERRA, ink: VC.PAPER, font: '900 46px Montserrat', ls: '3px', rot: -0.03 }); }
  // Bean is shocked by the radioactive cheque
  VOX.buddy(c, 920, y + 1120, 0.6, T, { pose: 'shock', at: B.radio + 0.2, out: tten - 0.1, look: [700, y + 730], seed: 3 });
  credit(c, 'Londonist · Irish Times · Guinness', 540, y + 1240, inn(T, B.st[4] + 0.8));
}
function st5(c, T, B) {   // "So next time you type your 4-digit PIN... say a big thank you to Caroline!"
  const y = SY(5), fx = 0.45, fy = 0.45, px = 540, py = y + 640;
  const pr = print(c, 'keypad', px, py, 620, T, B.st[5], { rot: -0.03, style: 'torn', focus: [fx, fy], push: 0.08, s: pop(T, B.st[5] + 0.05, 0.4), cap: KEYCAP });
  // 4 key presses hop across the photo's keys (dots only, never a real PIN)
  const kp = B.four6, seq = [1, 9, 6, 0], kk = Math.floor((stp(T) - kp) / 0.3);
  if (pr && T > kp && kk >= 0 && kk < 4) { const [kx, ky] = onPrint(pr, px, py, fx, fy, ...KEY_UV[seq[kk]]); ring(c, kx, ky, 78, 60, inn(T, kp + kk * 0.3, 0.15), VC.TERRA, 9); }
  const cOut = inn(T, B.caro6 - 0.1, 0.3);
  c.save(); c.globalAlpha *= 1 - cOut; pinRow(c, 540, y + 990, 4, T, { at: kp - 0.15, fill: T < kp ? 0 : Math.min(4, 1 + Math.floor((stp(T) - kp) / 0.3)) });
  if (T > B.dalo) strip(c, 'NEXT TIME YOU TYPE IT...', 540, y + 1110, { s: pop(T, B.dalo), col: VC.CREAM, font: '800 36px Montserrat', ls: '3px', rot: -0.02 }); c.restore();
  if (T > B.caro6) { head(c, 'Thank you,', 470, y + 1080, { size: 100, col: VC.PAPER, s: pop(T, B.caro6, 0.35), rot: -0.03 });
    head(c, 'Caroline!', 560, y + 1200, { size: 110, italic: true, col: VC.MUSTARD, s: pop(T, B.caro6 + 0.3, 0.35), rot: -0.03 });
    marker(c, 330, y + 1218, 460, 18, VC.TERRA, inn(T, B.thank, 0.4), 13); }
  VOX.buddy(c, 950, y + 1140, 0.55, T, { pose: 'wave', at: B.thank - 0.2, out: B.st[6] - 0.3, look: [540, y + 1100], seed: 7 });
}
function st6(c, T, B) { VOX.endCard(c, T, SY(6), B.st[6]); }   // end card: Bean holds up FOLLOW / SUBSCRIBE
const STATIONS = [st0, st1, st2, st3, st4, st5, st6];

const SHOTS = VOX.reel({
  photos: { keypad: 'proof_keypad.jpg' },
  tagText: 'KYA BAAT FACTS',
  // every cue is a SPOKEN WORD (timeline words from build_voice.py): the art lands when Bunty says it
  beats: () => { const w = VOX.word; return {
    atm: w(1, 'ATM'), pin: w(1, 'PIN'), four: w(1, '4'), digit: w(1, 'digit'), why: w(1, 'वजह'), wife: w(1, 'पत्नी'), memory: w(1, 'याददाश्त!'),
    first: w(2, 'पहली'), cash: w(2, 'cash'), y1967: w(2, 'उन्नीस'), london: w(2, 'लंदन'), enfield: w(2, 'एनफ़ील्ड'), installed: w(2, 'लगी!'),
    made: w(3, 'बनाया'), john: w(3, 'जॉन'), ne: w(3, 'ने...'), wanted: w(3, 'चाहते'), six: w(3, 'छह'), digit3: w(3, 'digit'),
    wife4: w(4, 'पत्नी'), caroline: w(4, 'कैरोलिन'), said: w(4, 'बोलीं:'), six4: w(4, 'छह'), me: w(4, 'मुझे'), four4: w(4, 'चार'), pin4: w(4, 'PIN'), became: w(4, 'बन'), n4: w(4, '4'), story: w(4, 'किस्सा'), john4: w(4, 'जॉन'), khud: w(4, 'खुद'), sunaya: w(4, 'सुनाया'), tha4: w(4, 'था।'), kya: w(4, 'क्या'),
    card: w(5, 'card'), no: w(5, 'नहीं'), cheque: w(5, 'चेक'), radio: w(5, 'रेडियोएक्टिव'), carbon: w(5, 'कार्बन-चौदह'), laga: w(5, 'लगा'), tha5: w(5, 'था!', 2), aur5: w(5, 'और', 2), ek5: w(5, 'एक', 2), sirf: w(5, 'सिर्फ़'), ten: w(5, 'दस'), out: w(5, 'निकलते'),
    four6: w(6, '4'), dalo: w(6, 'डालो...'), caro6: w(6, 'कैरोलिन'), thank: w(6, 'thank') }; },
  stations: STATIONS,
  // camera push-ins: [time, x, station, y at frame centre (station-relative), zoom]
  focus: (B, add) => { const s = B.st;
    add(s[0], 540, 0, 900, 1.0); add(B.four, 540, 0, 820, 1.05); add(B.why, 540, 0, 960, 1.0); add(B.wife, 540, 0, 950, 1.04);
    add(s[1], 540, 1, 900, 1.0); add(B.y1967, 540, 1, 860, 1.05); add(B.london, 540, 1, 960, 1.02); add(B.enfield, 600, 1, 980, 1.06);
    add(s[2], 540, 2, 900, 1.02); add(B.john, 540, 2, 860, 1.06); add(B.wanted, 540, 2, 960, 1.0); add(B.six, 540, 2, 980, 1.05);
    add(s[3], 540, 3, 900, 1.0); add(B.said, 540, 3, 880, 1.04); add(B.four4, 540, 3, 960, 1.05); add(B.pin4, 540, 3, 900, 1.0); add(B.n4, 500, 3, 860, 1.06); add(B.tha4, 480, 3, 840, 1.1); add(B.kya, 540, 3, 960, 1.04);
    add(s[4], 540, 4, 900, 1.0); add(B.cheque, 540, 4, 880, 1.04); add(B.radio, 620, 4, 880, 1.07); add(B.tha5, 680, 4, 790, 1.13); add(B.ek5, 540, 4, 930, 1.02); add(B.ten, 540, 4, 960, 1.03);
    add(s[5], 540, 5, 880, 1.03); add(B.four6, 540, 5, 860, 1.06); add(B.caro6, 540, 5, 960, 1.0);
    add(s[6], 540, 6, 960, 1.0); },
  // frame 1 = the surprising claim on a paper sheet (Bean pops up shocked); it tears open onto the keypad, and closes again at the end (loop)
  hook: { tear: true, kicker: 'YOUR ATM PIN: 4 DIGITS', claim: ['Because of', "one wife's", 'memory!'], size: 124 },
  theme: 'MON',
  loop: true,
  capKeys: ['Caroline', 'PIN', 'carbon-14!'],
  capAnchors: {
    1: [['Your', 'तुम्हारा'], ['ATM', 'ATM'], ['PIN', 'PIN'], ['4', '4'], ['digits,', 'digit'], ['right?', 'ना?'], ['reason', 'वजह'], ['one', 'एक'], ["wife's", 'पत्नी'], ['memory!', 'याददाश्त!']],
    2: [["world's", 'दुनिया'], ['first', 'पहली'], ['cash', 'cash'], ['machine...', 'machine...'], ['1967', 'उन्नीस'], ['in', 'में,'], ['London!', 'एनफ़ील्ड']],
    3: [['made', 'बनाया'], ['John', 'जॉन'], ['Shepherd-Barron...', 'शेफर्ड-बैरन'], ['and', 'और'], ['wanted', 'चाहते'], ['PIN', 'PIN'], ['six', 'छह'], ['digits!', 'digit']],
    4: [['But', 'लेकिन'], ['wife', 'पत्नी'], ['Caroline', 'कैरोलिन'], ['said:', 'बोलीं:'], ['six', 'छह'], ['numbers?', 'नंबर?'], ['I', 'मुझे'], ['four!', 'चार'], ['And', 'और'], ['PIN', 'PIN'], ['became', 'बन'], ['4', '4'], ['digits.', 'digit'],
        ['John', 'ये'], ['himself.', 'सुनाया'], ['Kya', 'क्या'], ['baat', 'बात'], ['hai!', 'है!']],
    5: [['And', 'और'], ['first', 'पहली'], ['machine', 'machine'], ['card...', 'card'], ['you', 'एक'], ['special', 'ख़ास'], ['cheque', 'चेक'], ['little', 'हल्का'], ['radioactive', 'रेडियोएक्टिव'], ['carbon-14!', 'कार्बन-चौदह'],
        ['And', 'और'], ['only', 'सिर्फ़'], ['ten', 'दस'], ['pounds', 'पाउंड'], ['time!', 'निकलते']],
    6: [['So', 'तो'], ['next', 'अगली'], ['time', 'बार'], ['4-digit', '4'], ['PIN...', 'PIN'], ['say', 'तो'], ['big', 'दिल'], ['thank', 'thank'], ['you', 'you']],
  },
  punches: B => [[B.wife, 0.04], [B.became, 0.05], [B.kya, 0.06], [B.radio, 0.04]],
  sounds: B => [[B.four, 'riffle'], [B.four4, 'rip'], [B.became, 'stamp'], [B.became, 'hit', { g: 0.8 }], [B.kya - 0.9, 'riser'], [B.kya, 'hit'], [B.kya, 'kyaburst'],
    [B.no, 'scribble'], [B.radio, 'hit', { g: 0.5 }], [B.sunaya, 'scribble'], [B.sirf, 'stamp'], [B.memory + 0.3, 'marker'], [B.st[6], 'sting', { g: 0.6 }]],
  // collage blocks on the desk (far, soft focus) and out-of-focus scraps passing the lens (near)
  blocks: [[840, 600, 520, 1100, 'TERRA', 0.12], [160, 1500, 460, 700, 'CREAM', -0.08], [40, 2700, 340, 1100, 'MUSTARD', -0.06], [900, 3500, 420, 600, 'TERRA', 0.09],
    [860, 4600, 560, 1000, 'CREAM', 0.07], [50, 6300, 320, 1200, 'TERRA', -0.05], [900, 8300, 480, 1100, 'MUSTARD', 0.1], [200, 9500, 420, 700, 'CREAM', -0.12], [880, 10600, 520, 1000, 'TERRA', 0.08], [160, 12300, 500, 900, 'MUSTARD', -0.09]],
  near: [[-60, 900, 260, 520, 'TERRA', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [-80, 3900, 300, 480, 'MUSTARD', -0.25], [1150, 5200, 260, 560, 'CREAM', 0.18],
    [-70, 6700, 280, 600, 'TERRA', 0.12], [1140, 8000, 300, 520, 'MUSTARD', -0.2], [-60, 9300, 260, 560, 'CREAM', 0.22], [1150, 10700, 280, 480, 'TERRA', -0.12], [-80, 12000, 300, 600, 'MUSTARD', 0.16]],
  // cover (art-only frame, thumbnail "plain": true); Instagram grid crop = centre 1080 x 1440, so words stay between y 300 and 1600
  cover: c => VOX.coverCard(c, { claim: ['Why only', '4 digits?'], sub: 'BECAUSE OF HIS WIFE!', bean: 'point',
    art: c => { keypad(c, 430, 1060, 0.95, 0, { rot: -0.05 }); pinRow(c, 430, 800, 4, 1, { at: -1, fill: 4, size: 90, gap: 18 }); } }),
});
function buildScenes() { return VOX.load(); }
