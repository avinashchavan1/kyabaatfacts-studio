// ===== R024 · ₹ symbol kisne banaya? — VOX CUT on the shared VOX kit (engine/art/vox.js) =====
// One continuous paper world: the camera glides down a long navy desk, station to station, and never cuts. Paper moves in 12 fps steps,
// type is set inside the world, real photos are pinned in as taped prints, every beat lands on the spoken words (recorded sentence starts).
const KB_SAFE = true;
const KB_MOTION = false;                                  // the kit has its own camera: no series camera / wipes / progress bar
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: 'KISNE BANAYA?', col: '#7B5E3B' };
const { C: VC, SY, stp, pop, inn, smo, SHOT, SENT, paper, strip, head, marker, doodle, ring, tape, credit, glyph, print, shadow, noShadow } = VOX;
const vxArrow = VOX.arrowTo;

// ---------- stations ----------
function st0(c, T, B) {   // "This rupee sign... didn't even exist before 2010! So who made it?"
  const y = SY(0), tb = B.y2010 - 0.2, mv = inn(T, tb, 0.5), tq = B.hook2;
  strip(c, 'THIS SIGN', 540, y + 470, { s: pop(T, 0.05), rot: -0.04, col: VC.CREAM, font: '800 40px Montserrat', ls: '6px', alpha: 1 - inn(T, tb, 0.3) });
  glyph(c, '₹', lerp(540, 300, mv) + Math.sin(T * 1.3) * 6, y + lerp(900, 880, mv), lerp(700, 380, mv), VC.PAPER, { s: T < 0.04 ? 1.06 : 1 + (1 - pop(T, 0, 0.3)) * 0.06, rot: -0.05 + Math.sin(stp(T) * 2) * 0.01, lift: 1.6 });
  // before 2010 people wrote "Rs."
  if (T > tb + 0.2) { strip(c, 'AFTER 2010', 300, y + 640, { s: pop(T, tb + 0.55), rot: -0.05, col: VC.TERRA, ink: VC.PAPER, font: '800 40px Montserrat', ls: '4px', alpha: 1 - inn(T, tq - 0.1, 0.3) });
    paper(c, 520, y + 880, 16, 460 * inn(T, tb + 0.3, 0.4), VC.CREAM, { seed: 402, rot: 0.03, alpha: 1 - inn(T, tq - 0.1, 0.3) }); }   // before | after
  strip(c, 'BEFORE 2010', 720, y + 700, { s: pop(T, tb + 0.2), rot: 0.05, col: VC.SKY, font: '800 40px Montserrat', ls: '4px' });
  if (T > tb + 0.45) { const sR = pop(T, tb + 0.45); paper(c, 720, y + 880, 330, 220, VC.PAPER, { rot: 0.05, seed: 8, s: sR, lift: 1.2 });
    head(c, 'Rs.', 720, y + 925, { size: 120, col: VC.INK, rot: 0.05, s: sR }); credit(c, 'how it was written', 720, y + 1030, inn(T, tb + 0.9)); }
  // "So who made it?"
  if (T > tq) {
    head(c, 'Kisne', 470, y + 470, { size: 140, italic: true, col: VC.PAPER, s: pop(T, tq, 0.35), rot: -0.03 });
    head(c, 'banaya?', 560, y + 600, { size: 140, italic: true, col: VC.PAPER, s: pop(T, tq + 0.18, 0.35), rot: -0.03 });
    marker(c, 330, y + 625, 480, 30, VC.TERRA, inn(T, tq + 0.35, 0.45), 4);
    doodle(c, [[850, y + 400], [895, y + 370], [920, y + 410], [895, y + 460], [870, y + 490], [870, y + 530]], inn(T, tq + 0.5, 0.6), VC.SKY, 12);
    if (T > tq + 1.1) { c.save(); c.fillStyle = VC.SKY; c.beginPath(); c.arc(870, y + 570, 9, 0, Math.PI * 2); c.fill(); c.restore(); }
    VOX.buddy(c, 900, y + 990, 0.9, T, { pose: T < tq + 1.4 ? 'peek' : 'shock', at: tq + 0.2, out: B.st[1] - 0.4, look: [470, y + 520], seed: 1 });
    strip(c, 'WHO DESIGNED IT?', 540, y + 1150, { s: pop(T, tq + 0.6), col: VC.MUSTARD, font: '800 38px Montserrat', ls: '4px', rot: -0.02 }); }
}
function st1(c, T, B) {   // "In 2009 the government held a contest: design a sign for the rupee! Over 3,000 designs came in!"
  const y = SY(1), t0 = B.st[1], tc = B.contest2, out = 1 - inn(T, tc - 0.15, 0.35);   // everything clears for the 3,000 grid
  c.save(); c.globalAlpha *= out;
  ['2', '0', '0', '9'].forEach((d, i) => glyph(c, d, 300 + i * 160, y + 470, 230, i % 2 ? VC.SKY : VC.CREAM, { font: 'Playfair', weight: 800, s: pop(T, B.y2009 + i * 0.12), rot: (i % 2 ? 0.05 : -0.04) }));
  // the government's notice
  const tn = B.govt, sN = pop(T, tn, 0.4);
  if (sN > 0) { c.save(); paper(c, 540, y + 900, 760, 600, VC.PAPER, { rot: -0.025, seed: 21, s: sN, lift: 1.3, crease: true });
    c.translate(540, y + 900); c.rotate(-0.025); c.scale(sN, sN);
    c.fillStyle = VC.TERRA2; c.fillRect(-380, -300, 760, 86); c.font = '800 40px Montserrat'; c.letterSpacing = '6px'; c.fillStyle = VC.PAPER; c.textAlign = 'center'; c.fillText('OPEN CONTEST · 2009', 0, -244);
    c.letterSpacing = '0px'; c.font = '700 38px Playfair'; c.fillStyle = VC.INK; c.fillText('Design a symbol for the', 0, -150); c.fillText('Indian Rupee', 0, -100);
    c.strokeStyle = 'rgba(20,24,35,0.18)'; c.lineWidth = 3; for (let i = 0; i < 4; i++) { c.beginPath(); c.moveTo(-300, -30 + i * 44); c.lineTo(300 - (i === 3 ? 180 : 0), -30 + i * 44); c.stroke(); }
    c.restore();
    tape(c, 230, y + 600, -0.5); tape(c, 850, y + 610, 0.45); }
  // sketches being tried on the notice
  const tsk = B.design;
  const S1 = [[300, y + 1050], [330, y + 990], [380, y + 1000], [360, y + 1060], [410, y + 1080]], S2 = [[500, y + 1080], [520, y + 1000], [560, y + 1060], [600, y + 990], [610, y + 1090]], S3 = [[700, y + 1000], [760, y + 1000], [700, y + 1040], [760, y + 1040], [720, y + 1100], [790, y + 1110]];
  doodle(c, S1, inn(T, tsk, 0.7), VC.SKY2, 9); doodle(c, S2, inn(T, tsk + 0.6, 0.7), VC.TERRA, 9); doodle(c, S3, inn(T, tsk + 1.2, 0.8), VC.INK, 9);
  c.restore();
  // 3,000 entries: a grid of 3,000 paper chips filling up (50 × 60), with the count
  if (T > tc - 0.1) {
    const cols = 50, rows = 60, cw = 11, pitch = 12.8, gx = 540 - (cols * pitch) / 2, r = rng(5), order = [];
    for (let i = 0; i < cols * rows; i++) order.push(r());
    const k = clamp((T - tc) / 2.4), shown = k * cols * rows, palette = [VC.CREAM, VC.SKY, VC.TERRA, VC.MUSTARD, VC.PAPER];
    c.save(); for (let i = 0; i < cols * rows; i++) { if (order[i] * cols * rows > shown) continue;
      c.fillStyle = palette[i % 5]; c.fillRect(gx + (i % cols) * pitch, y + 470 + Math.floor(i / cols) * 9.6, cw, 7); } c.restore();
    const n = Math.round(3000 * easeOut(k));
    strip(c, n.toLocaleString('en-IN') + (n >= 3000 ? '+ DESIGNS' : ' DESIGNS'), 540, y + 1095, { font: '800 72px Playfair', col: VC.TERRA, ink: VC.PAPER, s: pop(T, tc), rot: -0.03, ls: '1px' });
    strip(c, 'ENTRIES CAME IN', 540, y + 1190, { s: pop(T, tc + 0.4), col: VC.CREAM, font: '800 34px Montserrat', ls: '5px', rot: 0.02 });
  }
}
function st2(c, T, B) {   // "And the winner... an IIT Bombay student, D. Udaya Kumar! On 15 July 2010, the Union Cabinet chose his design."
  const y = SY(2), t0 = B.st[2];
  // the winning entry: one chip rises and becomes a card with the sign sketched on it
  const sw = pop(T, B.won, 0.45);
  if (sw > 0) { paper(c, 300, y + 640, 300, 380, VC.PAPER, { rot: -0.06, seed: 31, s: sw, lift: 1.4 });
    c.save(); c.translate(300, y + 640); c.rotate(-0.06); c.scale(sw, sw); c.font = '900 230px Montserrat'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = VC.INK; c.globalAlpha = 0.9; c.fillText('₹', 0, -10);
    c.font = '700 26px Montserrat'; c.letterSpacing = '4px'; c.fillStyle = VC.TERRA2; c.fillText('ENTRY', 0, 150); c.restore();
    strip(c, 'THE WINNER', 300, y + 420, { s: pop(T, B.won + 0.4), col: VC.MUSTARD, font: '800 38px Montserrat', ls: '5px', rot: 0.04 }); }
  // IIT Bombay (real photo) + the name
  const tp = B.iit;
  const pr = print(c, 'iitb', 650, y + 820, 450, T, tp, { rot: 0.035, focus: [0.48, 0.55], push: 0.14, s: pop(T, tp, 0.4), cap: 'IIT Bombay · Shishirdasika · Wikimedia · CC BY-SA 4.0',
    lift: { poly: [[0.17, 0.465], [0.61, 0.455], [0.61, 0.74], [0.17, 0.745]], at: 0.6, dy: -16 } });   // the main building lifts off its own photo
  if (pr) ring(c, 630, y + 828, 135, 56, inn(T, tp + 0.8, 0.6), VC.TERRA, 8);
  const tw = B.winner2, nOut = 1 - inn(T, tw - 0.1, 0.3);
  strip(c, 'IIT BOMBAY STUDENT', 520, y + 1090, { s: pop(T, B.student), col: VC.SKY, font: '800 40px Montserrat', ls: '4px', rot: -0.03, alpha: nOut });
  head(c, 'D. Udaya Kumar', 540, y + 1215, { size: 92, col: VC.PAPER, s: pop(T, B.name, 0.35), alpha: nOut });
  c.save(); c.globalAlpha *= nOut; marker(c, 260, y + 1235, 560, 18, VC.TERRA, inn(T, B.name + 0.3, 0.5), 9); c.restore();
  // 15 July 2010: a timeline draws itself; then the Cabinet's stamp
  if (T > tw - 0.05) { const p = inn(T, tw, 0.9), x0 = 220, x1 = 860, ly = y + 1200;
    doodle(c, [[x0, ly], [x1, ly]], p, VC.CREAM, 8);
    strip(c, '2009', x0 + 20, ly - 70, { s: pop(T, tw), font: '800 34px Montserrat', col: VC.CREAM, rot: -0.04 });
    if (p > 0.95) { c.save(); c.fillStyle = VC.TERRA; c.beginPath(); c.arc(x1 - 60, ly, 18, 0, Math.PI * 2); c.fill(); c.restore();
      strip(c, '15 JULY 2010', x1 - 160, ly - 80, { s: pop(T, tw + 0.85), font: '800 40px Montserrat', col: VC.TERRA, ink: VC.PAPER, rot: 0.03 }); } }
  const ta = B.chose, sa = T > ta ? (T < ta + 0.17 ? 1.5 : 1) : 0;
  if (sa) { c.save(); c.translate(300, y + 680); c.rotate(-0.22); c.scale(sa, sa); c.globalAlpha = 0.92; c.strokeStyle = VC.TERRA2; c.lineWidth = 10; c.beginPath(); c.arc(0, 0, 130, 0, Math.PI * 2); c.stroke();
    c.beginPath(); c.arc(0, 0, 108, 0, Math.PI * 2); c.lineWidth = 3; c.stroke(); c.font = '900 40px Montserrat'; c.letterSpacing = '3px'; c.fillStyle = VC.TERRA2; c.textAlign = 'center'; c.textBaseline = 'middle';
    c.fillText('APPROVED', 0, -8); c.font = '800 22px Montserrat'; c.fillText('UNION CABINET', 0, 34); c.restore(); }
}
// the ₹ "anatomy" board used by stations 3 and 4
function anatomy(c, x, y, size, T, { bars = 0, hiR = 0, hiStem = 0, lift = 0, s = 1 } = {}) {
  if (s <= 0) return;
  paper(c, x, y, size * 1.25, size * 1.35, VC.PAPER, { rot: -0.015, seed: 61, s, lift: 1.2 });
  // the glyph and its highlights are composed on their own canvas (so a tint only colours the letter, never the board under it)
  if (!anatomy.cv) anatomy.cv = mk(1000, 1000); const oc = anatomy.cv, o = oc.getContext('2d'); o.setTransform(1, 0, 0, 1, 0, 0); o.clearRect(0, 0, 1000, 1000); o.translate(500, 500);
  o.font = `900 ${size}px Montserrat`; o.textAlign = 'center'; o.textBaseline = 'middle'; o.fillStyle = VC.INK; o.fillText('₹', 0, size * 0.04);
  const top = -size * 0.38, bh = size * 0.22;
  o.globalCompositeOperation = 'source-atop';
  if (hiR > 0) { o.globalAlpha = hiR; o.fillStyle = VC.TERRA; o.fillRect(-size * 0.6, top + bh * 0.9, size * 1.2, size * 0.9); }
  if (hiStem > 0) { o.globalAlpha = hiStem; o.fillStyle = VC.SKY2; o.fillRect(-size * 0.5, top - 10, size * 0.38, size * 1.1); }
  if (bars > 0) { o.globalAlpha = 1; o.globalCompositeOperation = 'destination-out'; o.globalAlpha = bars; o.fillRect(-size * 0.6, top - 20, size * 1.2, bh + 12); }
  o.globalAlpha = 1; o.globalCompositeOperation = 'source-over';
  c.save(); c.translate(x, y); c.rotate(-0.015); c.scale(s, s); c.drawImage(oc, -500, -500);
  if (bars > 0) { c.save(); c.translate(0, -lift); c.fillStyle = VC.TERRA; c.globalAlpha = bars; shadow(c, 1 + lift / 100); c.fillRect(-size * 0.36, top + 2, size * 0.72, size * 0.075); c.fillRect(-size * 0.36, top + size * 0.13, size * 0.72, size * 0.075); c.restore(); }
  c.restore();
}
function st3(c, T, B) {   // "Now look closely... it has the Hindi 'र' and the English 'R'! One sign, two scripts! Kya baat hai!"
  const y = SY(3), t0 = B.st[3], t2 = B.look2, tk = B.kya;
  const hiR = inn(T, t0 + 2.3, 0.4) * (1 - inn(T, t0 + 4.0, 0.3)), hiS = inn(T, t0 + 4.0, 0.4);
  anatomy(c, 540, y + 900, 400, T, { hiR, hiStem: hiS * (1 - inn(T, t2 + 0.2, 0.3)), s: pop(T, t0 + 0.1, 0.4) });
  // magnifier ring sliding over the sign
  const mx = lerp(400, 690, sm(map(T, t0 + 0.4, t0 + 2.2))), my = y + 870 + Math.sin(T * 2) * 12, ms = pop(T, t0 + 0.35);
  if (ms > 0 && T < t0 + 2.4) { c.save(); c.translate(mx, my); c.scale(ms, ms); c.strokeStyle = VC.MUSTARD; c.lineWidth = 22; shadow(c, 1.5); c.beginPath(); c.arc(0, 0, 120, 0, Math.PI * 2); c.stroke();
    c.lineWidth = 26; c.beginPath(); c.moveTo(85, 85); c.lineTo(190, 190); c.stroke(); noShadow(c); c.globalAlpha = 0.18; c.fillStyle = '#fff'; c.beginPath(); c.arc(-30, -30, 60, 0, Math.PI * 2); c.fill(); c.restore(); }
  // Hindi र (left) and English R (right) as cut-paper letters with connectors
  const tr = B.ra, tR = B.R;
  if (T > tr) { paper(c, 175, y + 700, 200, 210, VC.TERRA, { rot: -0.07, seed: 71, s: pop(T, tr), lift: 1.3 }); glyph(c, 'र', 175, y + 710, 160, VC.PAPER, { font: 'Mukta', weight: 700, rot: -0.07, s: pop(T, tr), lift: 0.2 });
    strip(c, "HINDI 'RA'", 175, y + 840, { s: pop(T, tr + 0.25), font: '800 28px Montserrat', col: VC.CREAM, rot: -0.05 });
    vxArrow(c, 230, y + 760, 420, y + 960, inn(T, tr + 0.35, 0.5), VC.TERRA, 8); }
  if (T > tR) { paper(c, 905, y + 700, 200, 210, VC.SKY, { rot: 0.07, seed: 72, s: pop(T, tR), lift: 1.3 }); glyph(c, 'R', 905, y + 710, 160, VC.INK, { rot: 0.07, s: pop(T, tR), lift: 0.2 });
    strip(c, "ENGLISH 'R'", 905, y + 840, { s: pop(T, tR + 0.25), font: '800 28px Montserrat', col: VC.CREAM, rot: 0.05 });
    vxArrow(c, 850, y + 760, 470, y + 830, inn(T, tR + 0.35, 0.5), VC.SKY2, 8); }
  // "One sign, two scripts!"
  if (T > t2) { head(c, 'One sign.', 540, y + 440, { size: 92, s: pop(T, t2), rot: -0.02 }); head(c, 'Two scripts.', 540, y + 540, { size: 92, italic: true, s: pop(T, t2 + 0.35), rot: -0.02 });
    marker(c, 290, y + 558, 500, 22, VC.TERRA, inn(T, t2 + 0.7, 0.5), 12); }
  // Kya baat hai! — a paper sunburst + confetti
  if (T > tk - 0.05) { const a = inn(T, tk, 0.25) * (1 - inn(T, B.st[4] - 0.3, 0.6)); c.save(); c.globalAlpha = a; c.translate(540, y + 960); c.rotate(stp(T) * 0.25);
      for (let i = 0; i < 18; i++) { c.fillStyle = i % 2 ? VC.MUSTARD : VC.TERRA; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1500, (i / 18) * Math.PI * 2, ((i + 1) / 18) * Math.PI * 2); c.closePath(); c.fill(); }
      c.restore();
    strip(c, 'Kya baat hai!', 540, y + 900, { font: 'italic 800 110px PlayfairI, Playfair', col: VC.PAPER, ink: VC.INK, s: pop(T, tk + 0.05, 0.3), rot: -0.04, padX: 50, padY: 30, ls: '0px' });
    const r = rng(9); for (let i = 0; i < 40; i++) { const x = r() * W, sp = 300 + r() * 500, yy = y + 200 + ((stp(T) - tk) * sp + r() * 600) % 1500, col = [VC.PAPER, VC.SKY, VC.TERRA2, VC.CREAM][i % 4];
      if (T > tk) paper(c, x, yy, 26 + r() * 20, 14 + r() * 10, col, { rot: r() * 6 + stp(T) * (r() - 0.5) * 4, seed: 100 + i, lift: 0.4 }); } }
  VOX.buddy(c, 215, y + 1080, 0.85, T, { pose: T < tk ? 'point' : 'cheer', at: tr + 0.5, out: B.st[4] - 0.3, target: [175, y + 700], look: T < tR ? [175, y + 700] : [905, y + 700], seed: 2 });
}
function st4(c, T, B) {   // "And the two lines on top? According to the government, they recall the tricolour... and are also an 'equals' sign."
  const y = SY(4), t0 = B.st[4], t2 = B.flag, te = B.equals;
  const lift = 140 * inn(T, t0 + 0.6, 0.6) * (1 - inn(T, te, 0.5));
  anatomy(c, 540, y + 980, 400, T, { bars: inn(T, B.top, 0.3), lift, s: pop(T, t0 + 0.05, 0.4) * (1 - inn(T, te, 0.4) * 0.15) });
  if (T > B.lines && T < t2) { vxArrow(c, 300, y + 540, 420, y + 720, inn(T, B.lines, 0.5), VC.MUSTARD, 8); strip(c, 'THE TWO LINES?', 340, y + 480, { s: pop(T, B.lines), col: VC.MUSTARD, font: '800 40px Montserrat', ls: '4px', rot: -0.04 }); }
  // the tricolour (real photo + three paper stripes)
  if (T > t2 - 0.1 && T < te + 0.3) { print(c, 'flag', 600, y + 590, 400, T, t2, { rot: 0.04, focus: [0.58, 0.45], push: 0.16, s: pop(T, t2, 0.4) * (1 - inn(T, te, 0.3)), cap: 'Sisheer Philip · Wikimedia · CC BY-SA 4.0' });
    strip(c, 'TIRANGE KI YAAD', 330, y + 790, { s: pop(T, t2 + 0.5) * (1 - inn(T, te, 0.3)), col: VC.CREAM, font: '800 34px Montserrat', ls: '4px', rot: -0.05 }); }
  // ... and an equals sign
  if (T > te) { const s = pop(T, te, 0.4); glyph(c, '=', 540, y + 600, 400, VC.TERRA, { s, rot: -0.03 }); strip(c, 'EQUALS · BARABARI', 540, y + 1230, { s: pop(T, te + 0.35), col: VC.SKY, font: '800 40px Montserrat', ls: '4px', rot: -0.02 }); }
}
function st5(c, T, B) {   // "So next time you write the rupee sign... remember, it's a student's design that the whole country adopted!"
  const y = SY(5), t0 = B.st[5], t2 = B.next2, gone = inn(T, t2, 0.45);
  // a notebook page; the sign gets written on it (on "rupee"), then it folds away on "remember" and the map of India takes its place
  const sn = pop(T, t0 + 0.05, 0.4) * (1 - gone);
  if (sn > 0) { paper(c, 540, y + 820 - gone * 300, 780, 900, VC.PAPER, { rot: 0.02 + gone * 0.3, seed: 91, s: sn, lift: 1.3, crease: true });
    c.save(); c.translate(540, y + 820 - gone * 300); c.rotate(0.02 + gone * 0.3); c.scale(sn, sn); c.strokeStyle = 'rgba(94,156,200,0.45)'; c.lineWidth = 3; for (let i = -6; i <= 8; i++) { c.beginPath(); c.moveTo(-390, i * 56); c.lineTo(390, i * 56); c.stroke(); }
    c.strokeStyle = 'rgba(217,113,79,0.6)'; c.beginPath(); c.moveTo(-300, -450); c.lineTo(-300, 450); c.stroke();
    const p = inn(T, B.write, 1.6); c.save(); c.beginPath(); c.rect(-390, -450, 780 * p, 900); c.clip(); c.font = '900 520px Montserrat'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = '#23407A'; c.fillText('₹', 30, 20); c.restore();
    if (p > 0 && p < 1) { c.save(); c.translate(-390 + 780 * p, 20 + Math.sin(T * 30) * 40); c.rotate(0.6); c.fillStyle = VC.INK; c.fillRect(-10, -200, 20, 200); c.fillStyle = VC.MUSTARD; c.fillRect(-10, -200, 20, 60); c.restore(); }
    c.restore(); }
  if (T <= t2) return;
  // India, as India officially shows it (maps.js: Natural Earth, POV IND). One pin at IIT Bombay, then ₹ chips spread city by city.
  const M = VOX_MAPS.india, mx = 540, my = y + 840, ms = 640, at = (lon, lat) => { const [u, v] = M.pt(lon, lat); return [mx + (u - 0.5) * ms, my + (v - 0.5) * ms]; };
  const [bu, bv] = M.pt(72.88, 19.08);
  VOX.mapDraw(c, mx, my, ms, ms, M.outlines, [[bu, bv, 'IIT BOMBAY', Math.max(0, B.student6 - (t2 + 0.1 + 0.9 + 0.1))]], T, t2 + 0.1, { draw: 0.9, credit: M.credit, col: VC.CREAM, sheet: VC.SKY });
  const CITIES = [[77.21, 28.61], [88.36, 22.57], [80.27, 13.08], [77.59, 12.97], [78.47, 17.38], [72.57, 23.02], [75.79, 26.91], [80.95, 26.85], [85.14, 25.6], [77.41, 23.26], [91.74, 26.14],
    [74.8, 34.08], [76.94, 8.52], [85.82, 20.3], [76.78, 30.73], [73.83, 15.49], [79.09, 21.15], [77.58, 34.15], [93.94, 24.82], [81.63, 21.25], [85.31, 23.34], [78.03, 30.32], [76.27, 9.93], [73.02, 26.24], [83.0, 25.32]]
    .map(([lo, la]) => [lo, la, Math.hypot(lo - 72.88, la - 19.08)]).sort((p, q) => p[2] - q[2]);
  const t3 = B.whole - 0.2, span = Math.max(0.8, B.adopted + 0.3 - t3);
  CITIES.forEach(([lo, la, d], i) => { const s = pop(T, t3 + span * i / CITIES.length, 0.3); if (s <= 0) return; const [px, py] = at(lo, la);
    paper(c, px, py, 44, 44, [VC.TERRA, VC.MUSTARD, VC.PAPER][i % 3], { rot: (i % 5 - 2) * 0.12, seed: 600 + i, s, lift: 0.6 });
    c.save(); c.translate(px, py - VOX.air(s) * 46); c.rotate((i % 5 - 2) * 0.12); c.scale(s, s); c.font = '900 30px Montserrat'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = VC.INK; c.fillText('₹', 0, 2); c.restore(); });
  strip(c, "ONE STUDENT'S DESIGN", 540, y + 410, { s: pop(T, B.student6), col: VC.CREAM, font: '800 46px Montserrat', ls: '4px', rot: -0.03 });
  strip(c, 'adopted by the whole country', 560, y + 1110, { font: 'italic 700 50px PlayfairI, Playfair', col: VC.TERRA, ink: VC.PAPER, s: pop(T, B.adopted, 0.4), rot: -0.04, ls: '0px' });
}
function st6(c, T, B) {   // end card (CTA)
  const y = SY(6), t0 = B.st[6], s = pop(T, t0 + 0.05, 0.45);
  paper(c, 540, y + 780, 820, 700, VC.PAPER, { rot: -0.02, seed: 111, s, lift: 1.4, crease: true });
  if (s > 0) { c.save(); c.translate(540, y + 780); c.rotate(-0.02); c.scale(s, s); kbEyes(c, 0, -170, 70, T, 'kya', 3);
    c.font = '900 110px Playfair'; c.textAlign = 'center'; c.fillStyle = VC.INK; c.fillText('Kya Baat', 0, 40); c.font = '800 44px Montserrat'; c.letterSpacing = '12px'; c.fillStyle = VC.TERRA2; c.fillText('FACTS', 0, 120);
    c.letterSpacing = '0px'; c.font = 'italic 600 40px PlayfairI, Playfair'; c.fillStyle = VC.INK; c.fillText('Aise aur facts ke liye', 0, 230); c.restore(); }
  VOX.buddy(c, 890, y + 440, 0.78, T, { pose: 'wave', at: t0 + 0.4, look: [540, y + 1220], seed: 3 });
  const b = pop(T, t0 + 0.7, 0.4), pulse = 1 + Math.sin(T * 5) * 0.03;
  strip(c, CTA.button, 540, y + 1220, { s: b * pulse, col: VC.TERRA, ink: VC.PAPER, font: '900 64px Montserrat', ls: '6px', rot: -0.03, padX: 60, padY: 28 });
  const hl = CTA.handles_line || SERIES.handles_line; if (hl) [].concat(hl).forEach((l, i) => credit(c, l, 540, y + 1320 + i * 40, inn(T, t0 + 1.1)));
}
const STATIONS = [st0, st1, st2, st3, st4, st5, st6];

const SHOTS = VOX.reel({
  photos: { iitb: 'proof_iitb.jpg', flag: 'proof_flag.jpg' },
  tagText: 'KYA BAAT FACTS',
  // every cue is a SPOKEN WORD (timeline words from build_voice.py): the art lands when Bunty says it
  beats: () => { const w = VOX.word; return { hook2: w(1, 'तो'), y2010: w(1, 'दो'),
    y2009: w(2, 'दो'), govt: w(2, 'सरकार'), design: w(2, 'निशान'), contest2: w(2, 'तीन'),
    won: w(3, 'जीता...'), iit: w(3, 'आईआईटी'), student: w(3, 'स्टूडेंट,'), name: w(3, 'डी.'), winner2: w(3, 'पंद्रह'), chose: w(3, 'चुन'),
    ra: w(4, "'र'"), R: w(4, "'आर'"), look2: w(4, 'एक'), kya: w(4, 'क्या'),
    top: w(5, 'ऊपर'), lines: w(5, 'लाइनें?'), lines2: w(5, 'सरकार'), flag: w(5, 'तिरंगे'), equals: w(5, 'बराबरी'),
    write: w(6, 'रुपये'), next2: w(6, 'याद'), student6: w(6, 'स्टूडेंट'), whole: w(6, 'पूरे'), adopted: w(6, 'अपनाया!') }; },
  stations: STATIONS,
  // camera push-ins: [time, x, station, y at frame centre (station-relative), zoom]; zooms grow from just above the captions
  focus: (B, add) => { const s = B.st;
    add(s[0], 540, 0, 960, 1.0); add(B.hook2 - 1.4, 560, 0, 960, 1.04); add(B.hook2, 540, 0, 940, 1.06);
    add(s[1], 540, 1, 960, 1.0); add(s[1] + 1.1, 540, 1, 960, 1.05); add(B.contest2, 540, 1, 950, 1.0);
    add(s[2], 490, 2, 960, 1.04); add(B.iit, 600, 2, 960, 1.07); add(B.winner2, 540, 2, 980, 1.0); add(B.chose, 450, 2, 960, 1.07);
    add(s[3], 540, 3, 960, 1.02); add(B.ra, 450, 3, 960, 1.07); add(B.R, 630, 3, 960, 1.07); add(B.look2, 540, 3, 960, 1.0); add(B.kya, 540, 3, 960, 1.05);
    add(s[4], 540, 4, 960, 1.03); add(B.flag, 590, 4, 960, 1.06); add(B.equals, 540, 4, 960, 1.02);
    add(s[5], 540, 5, 960, 1.0); add(B.write, 540, 5, 940, 1.06); add(B.next2, 540, 5, 960, 0.99); add(B.whole, 540, 5, 900, 1.04);
    add(s[6], 540, 6, 960, 1.0); },
  // frame 1 is a cream sheet with the old way of writing it ("Rs."); it tears open onto the ₹ (before → after), and closes again on the last frame (loop)
  hook: { tear: true, print: (c, sign, k) => { c.save(); c.font = 'italic 800 300px PlayfairI, Playfair'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = VC.INK; c.fillText('Rs.', 540, 900);
    c.font = '800 40px Montserrat'; c.letterSpacing = '8px'; c.fillStyle = VC.TERRA2; c.fillText('BEFORE 2010', 540, 640); c.restore(); } },
  loop: true,
  capAnchors: {
    1: [['This', 'ये'], ['rupee', 'रुपये'], ['sign...', 'निशान...'], ["didn't", 'दो'], ['2010!', 'नहीं!'], ['So', 'तो'], ['made', 'बनाया'], ['it?', 'किसने?']],
    2: [['In', 'दो'], ['government', 'सरकार'], ['contest:', 'मुक़ाबला'], ['design', 'रुपये'], ['Over', 'तीन'], ['designs', 'डिज़ाइन'], ['came', 'आए!']],
    3: [['And', 'और'], ['winner...', 'जीता...'], ['IIT', 'आईआईटी'], ['Bombay', 'बॉम्बे'], ['student,', 'स्टूडेंट,'], ['D.', 'डी.'], ['Udaya', 'उदय'], ['Kumar!', 'कुमार!'],
        ['On', 'पंद्रह'], ['July', 'जुलाई'], ['2010,', 'दो'], ['Union', 'केंद्रीय'], ['Cabinet', 'मंत्रिमंडल'], ['chose', 'चुन']],
    4: [['Now', 'अब'], ['closely...', 'देखो...'], ['Hindi', 'हिंदी'], ["'र'", "'र'"], ['English', 'अंग्रेज़ी'], ["'R'!", "'आर'"], ['One', 'एक'], ['sign,', 'निशान,'], ['two', 'दो'], ['scripts!', 'लिपियाँ!'],
        ['Kya', 'क्या'], ['baat', 'बात'], ['hai!', 'है!']],
    5: [['And', 'और'], ['two', 'दो'], ['lines', 'लाइनें?'], ['According', 'सरकार'], ['they', 'ये'], ['tricolour...', 'तिरंगे'], ['and', 'और'], ["'equals'", 'बराबरी'], ['sign.', 'निशान']],
    6: [['So', 'तो'], ['next', 'अगली'], ['write', 'रुपये'], ['sign...', 'लिखो...'], ['remember,', 'याद'], ['student\'s', 'स्टूडेंट'], ['design', 'डिज़ाइन'], ['whole', 'पूरे'], ['country', 'देश'], ['adopted!', 'अपनाया!']],
  },
  punches: B => [[B.chose, 0.05], [B.kya, 0.06], [B.contest2, 0.025]],
  sounds: B => [[B.contest2, 'riffle'], [B.chose, 'stamp'], [B.chose, 'hit', { g: 0.8 }], [B.kya - 0.9, 'riser'], [B.kya, 'hit'], [B.st[6], 'sting', { g: 0.6 }], [B.kya, 'kyaburst'], [B.design, 'scribble'], [B.write, 'scribble', { d: 1.6 }]],
  // collage blocks on the desk (far, soft focus) and out-of-focus scraps passing the lens (near)
  blocks: [[820, 600, 520, 1100, 'TERRA', 0.12], [180, 1500, 460, 700, 'CREAM', -0.08], [40, 2700, 340, 1100, 'SKY', -0.06], [900, 3500, 420, 600, 'MUSTARD', 0.09],
    [860, 4600, 560, 1000, 'TERRA', 0.07], [50, 6300, 320, 1200, 'SKY', -0.05], [900, 8300, 480, 1100, 'CREAM', 0.1], [200, 9500, 420, 700, 'TERRA', -0.12], [880, 10600, 520, 1000, 'SKY', 0.08], [160, 12300, 500, 900, 'MUSTARD', -0.09]],
  near: [[-60, 900, 260, 520, 'TERRA', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [-80, 3900, 300, 480, 'CREAM', -0.25], [1150, 5200, 260, 560, 'MUSTARD', 0.18],
    [-70, 6700, 280, 600, 'CREAM', 0.12], [1140, 8000, 300, 520, 'TERRA', -0.2], [-60, 9300, 260, 560, 'MUSTARD', 0.22], [1150, 10700, 280, 480, 'CREAM', -0.12], [-80, 12000, 300, 600, 'TERRA', 0.16]],
  // cover (art-only frame, thumbnail "plain": true); Instagram grid crop = centre 1080 x 1440, so words stay between y 300 and 1600
  cover: (c, T) => {
    VOX.backdrop(c, 0); glyph(c, '₹', 560, 1010, 760, VC.PAPER, { rot: -0.05, lift: 1.8 });
    head(c, 'Kisne', 430, 470, { size: 150, italic: true, col: VC.PAPER, rot: -0.03 }); head(c, 'banaya?', 560, 610, { size: 150, italic: true, col: VC.PAPER, rot: -0.03 });
    marker(c, 300, 635, 520, 32, VC.TERRA, 1, 4);
    doodle(c, [[870, 400], [915, 370], [940, 410], [915, 460], [890, 490], [890, 530]], 1, VC.SKY, 12); c.fillStyle = VC.SKY; c.beginPath(); c.arc(890, 570, 9, 0, Math.PI * 2); c.fill();
    strip(c, 'EK STUDENT NE!', 540, 1440, { col: VC.MUSTARD, font: '900 64px Montserrat', ls: '4px', rot: -0.04, padX: 46, padY: 26 });
    strip(c, 'THE STORY OF THE RUPEE SIGN', 540, 1560, { col: VC.CREAM, font: '800 34px Montserrat', ls: '4px', rot: 0.02 });
    VOX.tag(c, T); },
});
function buildScenes() { return VOX.load(); }
