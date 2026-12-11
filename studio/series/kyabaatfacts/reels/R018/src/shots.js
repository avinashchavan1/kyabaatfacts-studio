// ===== R018 · Bijli ek jagah do baar nahi girti? (Myth or Fact?) — VOX CUT on the shared VOX kit (engine/art/vox.js) =====
// One continuous paper world: the camera glides down a dark-red desk, station to station, and never cuts. Every beat lands on the
// spoken word (timeline words from build_voice.py). Facts exactly as script.json says them (NOAA, NASA image library, Guinness).
// Real photos/clip (all public domain): NASA storm 1983, NOAA Empire State strike, NASA Pad 39B strikes 2011 / 2014 / 2019, NASA drone
// clip of the Pad 39B lightning towers. No photo of Roy Sullivan. Lightning flashes: ONE soft fade (≤ 22 % white, 0.25 s) per key word,
// never a double flicker, always > 1 s apart (photosensitivity). The old kbAuto version is kept as shots_kbauto_old.js.
const KB_SAFE = true;
const KB_MOTION = false;                                  // the kit has its own camera: no series camera / wipes / progress bar
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: 'MYTH OR FACT?', col: '#FF4B3E' };
const { C: VC, SY, stp, pop, inn, smo, paper, strip, head, marker, doodle, ring, tape, credit, glyph, print, shadow, noShadow } = VOX;
const vxArrow = VOX.arrowTo;

// ---------- small cut-paper pieces for this reel ----------
function shape(c, pts, col, lift = 1) {
  const P = new Path2D(); pts.forEach(([x, y], i) => (i ? P.lineTo(x, y) : P.moveTo(x, y))); P.closePath();
  c.save(); shadow(c, lift); c.fillStyle = col; c.fill(P); noShadow(c);
  c.save(); c.clip(P); c.globalAlpha = 0.45; c.globalCompositeOperation = 'multiply'; const G = VOX.texture(); c.drawImage(G, -600, -600, 1200, 1200); c.restore();
  c.strokeStyle = 'rgba(255,255,255,0.35)'; c.lineWidth = 3; c.stroke(P); c.restore();
}
// a cut-paper lightning bolt, (x, y) = its tip at the bottom, L = its height
const BOLT = [[0.30, 0], [0.62, 0], [0.42, 0.40], [0.66, 0.40], [0, 1], [0.16, 0.55], [-0.06, 0.55]];
function bolt(c, x, y, L, { s = 1, rot = 0, col = VC.MUSTARD, lift = 1 } = {}) {
  if (s <= 0) return; const a = VOX.air(s);
  c.save(); c.translate(x, y - a * 40); c.rotate(rot + a * 0.08); c.scale(s, s);
  shape(c, BOLT.map(([u, v]) => [u * L * 0.62, (v - 1) * L]), col, lift); c.restore();
}
// a bolt that drops onto a point and stays for `hold` s (used for repeated hits)
function strike(c, x, y, L, T, t0, hold = 0.45, rot = 0) {
  if (T < t0 || T > t0 + hold) return; bolt(c, x, y, L, { s: pop(T, t0, 0.18), rot, col: VC.PAPER, lift: 1.4 });
}
// one soft flash per key word (≤ 22 % white, ~0.25 s fade, no flicker); drawn over the station in world space
function flash(c, y, T, ts) {
  let a = 0; ts.forEach(t => { const u = T - t; if (u >= 0 && u < 0.25) a = Math.max(a, 0.22 * Math.min(1, u / 0.04) * (1 - u / 0.25)); });
  if (a > 0) { c.save(); c.globalAlpha = a; c.fillStyle = '#FFFFFF'; c.fillRect(-1400, y - 1600, 3880, 5200); c.restore(); }
}
// a rubber stamp that slams in (big for 2 frames, then lands)
function stamp(c, x, y, T, t0, text, { rot = -0.16, col = VC.TERRA, size = 84, w = 420, alpha = 1 } = {}) {
  if (T < t0 || alpha <= 0) return; const s = T < t0 + 0.17 ? 1.5 : 1;
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.globalAlpha *= 0.94 * alpha; c.strokeStyle = col; c.lineWidth = 10;
  c.strokeRect(-w / 2, -size * 0.85, w, size * 1.6); c.lineWidth = 3; c.strokeRect(-w / 2 + 14, -size * 0.85 + 14, w - 28, size * 1.6 - 28);
  c.font = `900 ${size}px Montserrat`; c.letterSpacing = '4px'; c.fillStyle = col; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(text, 0, 2); c.letterSpacing = '0px'; c.restore();
}
function heart(c, x, y, r, s, col = VC.TERRA) {
  if (s <= 0) return; c.save(); c.translate(x, y - VOX.air(s) * 30); c.scale(s, s);
  const P = new Path2D(); P.moveTo(0, r * 0.9); P.bezierCurveTo(-r * 1.4, -r * 0.1, -r * 0.6, -r * 1.1, 0, -r * 0.35); P.bezierCurveTo(r * 0.6, -r * 1.1, r * 1.4, -r * 0.1, 0, r * 0.9);
  c.save(); shadow(c, 0.8); c.fillStyle = col; c.fill(P); c.restore(); c.restore();
}
// counting number in a strip: 0 → n over d seconds
function count(T, t0, n, d = 0.9) { return Math.round(n * easeOut(clamp((stp(T) - t0) / d))); }
// cut-paper silhouettes
function building(c, x, base, h, s, col = VC.CREAM) {   // a stepped skyscraper with a spire
  if (s <= 0) return; c.save(); c.translate(x, base); c.scale(s, s);
  shape(c, [[-70, 0], [-70, -h * 0.62], [-48, -h * 0.62], [-48, -h * 0.8], [-26, -h * 0.8], [-26, -h * 0.9], [-6, -h * 0.9], [-3, -h], [3, -h], [6, -h * 0.9], [26, -h * 0.9], [26, -h * 0.8], [48, -h * 0.8], [48, -h * 0.62], [70, -h * 0.62], [70, 0]], col, 1);
  c.fillStyle = 'rgba(20,24,35,0.25)'; for (let r = 1; r < 9; r++) for (let k = -2; k <= 2; k++) c.fillRect(k * 22 - 6, -r * h * 0.065 - 8, 12, 10); c.restore();
}
function tree(c, x, base, h, s) {
  if (s <= 0) return; c.save(); c.translate(x, base); c.scale(s, s);
  shape(c, [[-12, 0], [-10, -h * 0.5], [10, -h * 0.5], [12, 0]], '#7A5A3A', 0.8);
  [[0, -h * 0.72, h * 0.3], [-h * 0.2, -h * 0.58, h * 0.2], [h * 0.2, -h * 0.58, h * 0.2]].forEach(([cx, cy, r]) => { const N = 20, P = []; for (let i = 0; i < N; i++) { const a = i / N * 6.283; P.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]); } shape(c, P, VC.GREEN, 0.9); });
  c.restore();
}
function hill(c, x, base, w, h, s) {
  if (s <= 0) return; c.save(); c.translate(x, base); c.scale(s, s); const P = [];
  for (let i = 0; i <= 20; i++) { const u = i / 20; P.push([(u - 0.5) * w, -Math.sin(u * Math.PI) * h]); } shape(c, P, '#6E8F4E', 1); c.restore();
}
function cross(c, x, y, r, p, col = VC.TERRA) {   // a red marker X
  doodle(c, [[x - r, y - r], [x + r, y + r]], clamp(p * 2), col, 16); doodle(c, [[x + r, y - r], [x - r, y + r]], clamp(p * 2 - 1), col, 16);
}

// ---------- stations ----------
function st0(c, T, B) {   // "They say lightning never strikes the same place twice... Totally wrong! Some places get hit more than 20 times a year!"
  const y = SY(0), out = inn(T, B.some - 0.1, 0.4), keep = 1 - out;
  // the saying, on a cream sheet (already there when the hook sheet tears open)
  const sQ = pop(T, 0.28, 0.4) * keep;
  if (sQ > 0) { paper(c, 540, y + 500, 880, 250, VC.PAPER, { rot: -0.02, seed: 11, s: sQ, lift: 1.3, crease: true });
    c.save(); c.translate(540, y + 500); c.rotate(-0.02); c.scale(sQ, sQ); c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = VC.INK;
    c.font = 'italic 700 52px PlayfairI, Playfair'; c.fillText('“Lightning never strikes', 0, -42); c.fillText('the same place twice.”', 0, 22);
    c.font = '800 24px Montserrat'; c.letterSpacing = '5px'; c.fillStyle = VC.TERRA2; c.fillText('— THEY SAY', 270, 96); c.letterSpacing = '0px'; c.restore();
    c.save(); c.globalAlpha *= keep; doodle(c, [[130, y + 462], [950, y + 470]], inn(T, B.wrong, 0.3), VC.TERRA, 12); doodle(c, [[150, y + 528], [920, y + 518]], inn(T, B.wrong + 0.15, 0.3), VC.TERRA, 12); c.restore(); }
  // the storm print (NASA, 1983): lightning over the launch pad
  const pr = print(c, 'storm', 520, y + 915, 480, T, B.bijli1, { style: 'torn', rot: 0.03, focus: [0.58, 0.45], push: 0.12, s: pop(T, B.bijli1, 0.4) * keep, cap: 'Storm over Pad 39A, Kennedy Space Center, 1983 · NASA' });
  if (pr) ring(c, 575, y + 860, 120, 160, inn(T, B.nahi1, 0.5) * keep, VC.MUSTARD, 8);
  strip(c, 'TWICE?', 250, y + 720, { s: pop(T, B.do1) * (1 - inn(T, B.totally, 0.2)), col: VC.MUSTARD, font: '900 52px Montserrat', ls: '3px', rot: -0.1 });
  stamp(c, 740, y + 610, T, B.totally, 'MYTH!', { rot: -0.17, alpha: keep });
  VOX.buddy(c, 900, y + 1120, 0.78, T, { pose: T < B.wrong ? 'shock' : 'cheer', at: 1.5, out: B.some + 0.3, look: [540, y + 500], seed: 3 });
  // "some places get hit more than 20 times a year"
  if (T > B.some - 0.05) {
    strip(c, 'SOME PLACES', 540, y + 450, { s: pop(T, B.some), col: VC.CREAM, font: '800 44px Montserrat', ls: '5px', rot: -0.03 });
    strip(c, 'EVERY YEAR', 540, y + 1120, { s: pop(T, B.har1), col: VC.SKY, font: '800 40px Montserrat', ls: '5px', rot: 0.03 });
    if (T > B.bees) { const n = count(T, B.bees, 20, 0.5); head(c, n + (n >= 20 ? '+' : ''), 540, y + 880, { size: 300, col: VC.PAPER, s: pop(T, B.bees, 0.35), rot: -0.03 });
      strip(c, 'TIMES!', 540, y + 960, { s: pop(T, B.zyada), col: VC.TERRA, ink: VC.PAPER, font: '900 54px Montserrat', ls: '4px', rot: -0.05 }); }
    [[200, y + 760, -0.2], [880, y + 700, 0.25], [170, y + 1010, 0.15], [910, y + 1000, -0.2], [330, y + 620, 0.1], [760, y + 600, -0.12]]
      .forEach(([bx, by, r], i) => bolt(c, bx, by, 150, { s: pop(T, B.zyada + i * 0.1, 0.3), rot: r, col: i % 2 ? VC.PAPER : VC.MUSTARD }));
    marker(c, 380, y + 1150, 320, 14, VC.MUSTARD, inn(T, B.gire1, 0.4), 21); }
  flash(c, y, T, [B.bijli1 + 0.08]);
}
function st1(c, T, B) {   // "Just look at New York's Empire State Building... it gets hit by lightning about 23 times a year!"
  const y = SY(1), mv = inn(T, B.uspe, 0.5), sc = lerp(1, 0.82, mv), px = lerp(600, 320, mv), py = y + lerp(800, 840, mv);
  strip(c, 'NEW YORK', 300, y + 430, { s: pop(T, B.ny), col: VC.SKY, font: '800 40px Montserrat', ls: '6px', rot: -0.05, alpha: 1 - mv });
  const pr = print(c, 'esb', px, py, 430 * sc, T, B.empire, { rot: 0.03, focus: [0.44, 0.45], push: 0.1, s: pop(T, B.empire, 0.4), cap: 'Lightning hits the Empire State Building · NOAA Photo Library' });
  if (pr && T < B.uspe + 0.2) { ring(c, px - 4, py + 95, 55, 105, inn(T, B.dekh, 0.45) * (1 - mv), VC.MUSTARD, 8); }
  strip(c, 'EMPIRE STATE BUILDING', 540, y + 1150, { s: pop(T, B.building), col: VC.CREAM, font: '800 38px Montserrat', ls: '3px', rot: -0.02, alpha: 1 - mv });
  if (T > B.dekh && T < B.uspe + 0.3) vxArrow(c, 250, y + 520, px - 50, py + 40, inn(T, B.dekh, 0.4) * (1 - mv), VC.MUSTARD, 8);
  // the yearly count, on the right
  if (T > B.har2 - 0.05) {
    const sC = pop(T, B.har2, 0.4); paper(c, 790, y + 560, 300, 200, VC.PAPER, { rot: 0.04, seed: 23, s: sC, lift: 1.2 });
    if (sC > 0) { c.save(); c.translate(790, y + 560); c.rotate(0.04); c.scale(sC, sC); c.fillStyle = VC.TERRA2; c.fillRect(-150, -100, 300, 56); c.font = '800 28px Montserrat'; c.letterSpacing = '5px'; c.fillStyle = VC.PAPER; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('EVERY', 0, -72);
      c.font = '900 72px Playfair'; c.letterSpacing = '0px'; c.fillStyle = VC.INK; c.fillText('YEAR', 0, 22); c.restore(); tape(c, 790, y + 462, 0.06, 120); }
    strip(c, 'ABOUT', 790, y + 735, { s: pop(T, B.ausatan), col: VC.MUSTARD, font: '800 36px Montserrat', ls: '5px', rot: -0.04 });
    if (T > B.teis) { const n = count(T, B.teis, 23, 0.6); head(c, String(n), 790, y + 960, { size: 250, col: VC.PAPER, s: pop(T, B.teis, 0.35), rot: -0.03 }); }
    strip(c, 'TIMES A YEAR', 790, y + 1060, { s: pop(T, B.baar2), col: VC.TERRA, ink: VC.PAPER, font: '900 40px Montserrat', ls: '3px', rot: 0.03 });
    credit(c, 'Source: NOAA National Weather Service', 790, y + 1140, inn(T, B.teis + 0.4)); }
  // the strike on the spire, on "bijli"
  strike(c, px - 4 * sc, py + 80 * sc, 230, T, B.bijli2, 0.6, 0.05);
  flash(c, y, T, [B.bijli2]);
}
function st2(c, T, B) {   // "Lightning likes tall, pointy, isolated things. Tall buildings, towers, lone trees... they get hit again and again."
  const y = SY(2), out = inn(T, B.unchi - 0.1, 0.35), keepA = 1 - out;
  // part A: what lightning likes (three cards)
  if (keepA > 0) { c.save(); c.globalAlpha *= keepA;
    head(c, 'Lightning likes...', 540, y + 450, { size: 88, italic: true, col: VC.PAPER, s: pop(T, B.bijli3, 0.35), rot: -0.02 });
    bolt(c, 470, y + 640, 140, { s: pop(T, B.bijli3 + 0.2, 0.35), rot: 0.1 + Math.sin(stp(T) * 2) * 0.03 });
    heart(c, 610, y + 570, 46, pop(T, B.pasand, 0.35) * (1 + 0.06 * Math.sin(stp(T) * 6)));
    const cards = [[220, B.lambi, 'TALL', -0.04, VC.SKY], [540, B.nukili, 'POINTY', 0.03, VC.MUSTARD], [860, B.akeli, 'ISOLATED', -0.03, VC.TERRA]];
    cards.forEach(([cx, t, lab, r, col], i) => { const s = pop(T, t, 0.4); if (s <= 0) return; paper(c, cx, y + 860, 270, 300, VC.PAPER, { rot: r, seed: 30 + i, s, lift: 1.2 });
      c.save(); c.translate(cx, y + 860); c.rotate(r); c.scale(s, s);
      if (i === 0) shape(c, [[-24, 110], [-24, -110 * inn(T, t + 0.1, 0.5)], [24, -110 * inn(T, t + 0.1, 0.5)], [24, 110]], VC.INK, 0.6);
      if (i === 1) shape(c, [[-60, 110], [0, 110 - 220 * inn(T, t + 0.1, 0.5)], [60, 110]], VC.INK, 0.6);
      if (i === 2) { c.fillStyle = VC.INK; c.fillRect(-110, 96, 220, 8); shape(c, [[-8, 100], [-4, 0], [4, 0], [8, 100]], VC.INK, 0.6); ring(c, 0, 40, 90, 90, inn(T, t + 0.2, 0.5), VC.TERRA, 5); }
      c.restore(); strip(c, lab, cx, y + 1060, { s: pop(T, t + 0.15), col, ink: i === 2 ? VC.PAPER : VC.INK, font: '900 38px Montserrat', ls: '3px', rot: r }); });
    c.restore(); }
  if (T < B.unchi - 0.1) return;
  // part B: tall buildings, towers, lone trees (the real Pad 39B lightning towers in the middle, a NASA drone clip)
  strip(c, 'TALL BUILDINGS', 240, y + 1150, { s: pop(T, B.imarat), col: VC.CREAM, font: '800 30px Montserrat', ls: '2px', rot: -0.04 });
  building(c, 230, y + 1110, 250, pop(T, B.unchi, 0.4));
  const pr = print(c, 'towers', 560, y + 680, 620, T, B.tower3, { rot: -0.02, focus: [0.45, 0.3], push: 0.06, s: pop(T, B.tower3, 0.4), cap: 'Lightning towers at Pad 39B, Kennedy Space Center (drone, 2019) · NASA' });
  strip(c, 'TOWERS', 800, y + 455, { s: pop(T, B.tower3 + 0.2), col: VC.SKY, font: '900 40px Montserrat', ls: '5px', rot: 0.03 });
  tree(c, 860, y + 1110, 240, pop(T, B.akele3, 0.4));
  strip(c, 'LONE TREES', 860, y + 1150, { s: pop(T, B.ped3), col: VC.GREEN, ink: VC.PAPER, font: '800 30px Montserrat', ls: '2px', rot: 0.04 });
  // "again and again": strikes on each, then a target on the tower tip
  const tb = B.barbar;
  [[230, y + 862, 0], [492, y + 535, 0.6], [860, y + 868, 1.2], [492, y + 535, 1.8]].forEach(([sx, sy, d]) => strike(c, sx, sy, 170, T, tb + d * 0.55, 0.4, 0.06));
  if (T > tb) strip(c, 'AGAIN & AGAIN', 545, y + 975, { s: pop(T, tb + 0.1), col: VC.TERRA, ink: VC.PAPER, font: '900 38px Montserrat', ls: '3px', rot: -0.05 });
  if (pr && T > B.nishana) { const q = inn(T, B.nishana, 0.4); ring(c, 492, y + 540, 46, 46, q, VC.TERRA, 6); ring(c, 492, y + 540, 80, 80, q, VC.TERRA, 4);
    c.save(); c.globalAlpha *= q; c.strokeStyle = VC.TERRA; c.lineWidth = 4; c.beginPath(); c.moveTo(392, y + 540); c.lineTo(592, y + 540); c.moveTo(492, y + 440); c.lineTo(492, y + 640); c.stroke(); c.restore(); }
}
function st3(c, T, B) {   // "Look, a tower at a NASA launch pad... lightning hit it in 2014. And again in 2019, at the same launch pad! Kya baat hai!"
  const y = SY(3), tk = B.kya;
  strip(c, 'NASA · LAUNCH PAD 39B', 540, y + 420, { s: pop(T, B.nasa), col: VC.CREAM, font: '800 38px Montserrat', ls: '4px', rot: -0.02 });
  // 2014 (left)
  const p1 = print(c, 'l2014', 300, y + 720, 420, T, B.dekho4, { rot: -0.04, focus: [0.54, 0.54], push: 0.1, s: pop(T, B.dekho4, 0.4), cap: 'Pad 39B, 29 Mar 2014 · NASA' });
  if (p1) ring(c, 318, y + 735, 60, 90, inn(T, B.tower4, 0.45) * (1 - inn(T, tk, 0.3)), VC.MUSTARD, 7);
  strip(c, '2014', 300, y + 1010, { s: pop(T, B.y14), col: VC.MUSTARD, font: '900 54px Montserrat', ls: '2px', rot: -0.05 });
  // 2019 (right)
  const p2 = print(c, 'l2019', 780, y + 760, 420, T, B.y19, { rot: 0.04, focus: [0.54, 0.57], push: 0.1, s: pop(T, B.y19, 0.4), cap: 'Pad 39B, 9 Aug 2019 · NASA' });
  if (p2) ring(c, 798, y + 790, 60, 90, inn(T, B.phir + 0.1, 0.45) * (1 - inn(T, tk, 0.3)), VC.MUSTARD, 7);
  strip(c, '2019', 780, y + 1030, { s: pop(T, B.y19 + 0.2), col: VC.MUSTARD, font: '900 54px Montserrat', ls: '2px', rot: 0.05 });
  stamp(c, 790, y + 580, T, B.phir, 'AGAIN!', { rot: 0.14, size: 60, w: 300 });
  // "the same launch pad": a marker line joins the two towers
  if (T > B.usi) { doodle(c, [[318, y + 735], [380, y + 1130], [700, y + 1130], [798, y + 790]], inn(T, B.usi, 0.6), VC.TERRA, 9);
    strip(c, 'SAME LAUNCH PAD!', 550, y + 1160, { s: pop(T, B.pad4b), col: VC.TERRA, ink: VC.PAPER, font: '900 42px Montserrat', ls: '3px', rot: -0.03 }); }
  flash(c, y, T, [B.bijli4, B.phir]);
  // Kya baat hai! — paper sunburst + confetti
  if (T > tk - 0.05) { const a = inn(T, tk, 0.25) * (1 - inn(T, B.st[4] - 0.3, 0.6)); c.save(); c.globalAlpha = a; c.translate(540, y + 900); c.rotate(stp(T) * 0.25);
      for (let i = 0; i < 18; i++) { c.fillStyle = i % 2 ? VC.MUSTARD : VC.TERRA; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1500, (i / 18) * Math.PI * 2, ((i + 1) / 18) * Math.PI * 2); c.closePath(); c.fill(); }
      c.restore();
    strip(c, 'Kya baat hai!', 540, y + 860, { font: 'italic 800 110px PlayfairI, Playfair', col: VC.PAPER, ink: VC.INK, s: pop(T, tk + 0.05, 0.3), rot: -0.04, padX: 50, padY: 30, ls: '0px' });
    strip(c, 'STRUCK AGAIN!', 560, y + 1050, { s: pop(T, tk + 0.4), col: VC.INK, ink: VC.PAPER, font: '900 40px Montserrat', ls: '4px', rot: 0.03 });
    const r = rng(9); for (let i = 0; i < 40; i++) { const x = r() * W, sp = 300 + r() * 500, yy = y + 200 + ((stp(T) - tk) * sp + r() * 600) % 1500, col = [VC.PAPER, VC.SKY, VC.TERRA2, VC.CREAM][i % 4];
      if (T > tk) paper(c, x, yy, 26 + r() * 20, 14 + r() * 10, col, { rot: r() * 6 + stp(T) * (r() - 0.5) * 4, seed: 100 + i, lift: 0.4 }); } }
  VOX.buddy(c, 860, y + 1150, 0.75, T, { pose: 'cheer', at: tk + 0.1, out: B.st[4] - 0.3, look: [540, y + 860], seed: 2 });
}
function st4(c, T, B) {   // "And one man, Roy Sullivan, was hit by lightning seven times by Guinness's count... and survived every time! So in a storm, stay away from high ground and lone trees."
  const y = SY(4), out = inn(T, B.isliye - 0.1, 0.35), keepA = 1 - out;
  if (keepA > 0) { c.save(); c.globalAlpha *= keepA;
    strip(c, 'ONE MAN', 540, y + 420, { s: pop(T, B.aadmi), col: VC.CREAM, font: '800 42px Montserrat', ls: '6px', rot: -0.03 });
    // a name card (no photo of him: a ranger's hat stands in)
    const sN = pop(T, B.roy, 0.4);
    if (sN > 0) { paper(c, 540, y + 640, 780, 260, VC.PAPER, { rot: -0.02, seed: 51, s: sN, lift: 1.3 });
      c.save(); c.translate(540, y + 640); c.rotate(-0.02); c.scale(sN, sN);
      c.save(); c.translate(-260, 10); shape(c, [[-110, 30], [110, 30], [70, 10], [-70, 10]], '#8B6B3E', 0.6); shape(c, [[-55, 12], [-45, -60], [-15, -45], [0, -70], [15, -45], [45, -60], [55, 12]], '#A07D4A', 0.6); c.fillStyle = VC.INK; c.fillRect(-55, -4, 110, 14); c.restore();
      c.font = '800 70px Playfair'; c.fillStyle = VC.INK; c.textAlign = 'left'; c.textBaseline = 'middle'; c.fillText('Roy Sullivan', -130, -20);
      c.font = '800 26px Montserrat'; c.letterSpacing = '5px'; c.fillStyle = VC.TERRA2; c.globalAlpha *= inn(T, B.sullivan, 0.4); c.fillText('US PARK RANGER', -126, 50); c.restore(); }
    strip(c, 'GUINNESS WORLD RECORDS', 540, y + 840, { s: pop(T, B.guinness), col: VC.MUSTARD, font: '800 34px Montserrat', ls: '3px', rot: 0.02 });
    credit(c, 'by their count (some doubt the details)', 540, y + 905, inn(T, B.guinness + 0.5));
    // seven strikes: seven bolts land one by one as the count goes up
    for (let i = 0; i < 7; i++) bolt(c, 210 + i * 110, y + 1080, 120, { s: pop(T, B.saat + i * 0.1, 0.25) * (1 - 0.7 * inn(T, B.bach - 0.1, 0.25)), rot: (i % 2 ? 0.12 : -0.1), col: i % 2 ? VC.PAPER : VC.MUSTARD });
    if (T > B.saat) strip(c, count(T, B.saat, 7, 0.7) + ' TIMES', 540, y + 1150, { s: pop(T, B.saat, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 50px Montserrat', ls: '3px', rot: -0.03 });
    stamp(c, 540, y + 1000, T, B.bach, 'SURVIVED!', { rot: -0.12, size: 64, w: 440, col: VC.GREEN });
    c.restore(); }
  if (T < B.isliye - 0.1) return;
  // part B: storm safety (NOAA)
  const sCl = pop(T, B.isliye, 0.4);
  if (sCl > 0) { c.save(); c.translate(540, y + 560 + Math.sin(stp(T) * 1.4) * 6); c.scale(sCl, sCl); const P = [];
    for (let i = 0; i <= 40; i++) { const a = Math.PI + i / 40 * Math.PI, r = 1 + 0.18 * Math.abs(Math.sin(i * 0.95)); P.push([Math.cos(a) * 300 * r, Math.sin(a) * 150 * r]); } shape(c, P, '#5B6478', 1.2); c.restore(); }
  head(c, 'In a storm...', 540, y + 520, { size: 84, italic: true, col: VC.PAPER, s: pop(T, B.toofan, 0.35), rot: -0.02 });
  strike(c, 300, y + 760, 160, T, B.toofan + 0.3, 0.4, -0.1);
  const cards = [[300, B.unchi5, 'HIGH GROUND', -0.03], [780, B.akele5, 'LONE TREES', 0.03]];
  cards.forEach(([cx, t, lab, r], i) => { const s = pop(T, t, 0.4); if (s <= 0) return; paper(c, cx, y + 880, 380, 300, VC.CREAM, { rot: r, seed: 60 + i, s, lift: 1.2 });
    c.save(); c.translate(cx, y + 880); c.rotate(r); c.scale(s, s); if (i === 0) hill(c, 0, 120, 320, 170, 1); else tree(c, 0, 120, 220, 1); c.restore();
    strip(c, lab, cx, y + 1060, { s: pop(T, t + 0.2), col: VC.INK, ink: VC.PAPER, font: '800 32px Montserrat', ls: '3px', rot: r });
    cross(c, cx, y + 870, 110, inn(T, B.door + i * 0.25, 0.4)); });
  strip(c, 'STAY AWAY!', 540, y + 1160, { s: pop(T, B.door + 0.1), col: VC.TERRA, ink: VC.PAPER, font: '900 48px Montserrat', ls: '4px', rot: -0.03 });
  credit(c, 'Source: NOAA National Weather Service', 540, y + 1235, inn(T, B.door + 0.4));
}
function st5(c, T, B) {   // "So next time someone says lightning never strikes twice... say: ask the Empire State Building!"
  const y = SY(5), gone = inn(T, B.bolna - 0.1, 0.35);
  // someone's speech bubble, the words typed on
  const sB = pop(T, B.koi, 0.4) * (1 - gone);
  if (sB > 0) { c.save(); c.translate(420, y + 520 - gone * 120); c.rotate(-0.03); c.scale(sB, sB);
    shape(c, [[-330, -110], [330, -110], [330, 110], [-120, 110], [-200, 180], [-190, 110], [-330, 110]], VC.PAPER, 1.3);
    const p = inn(T, B.bole, 1.6); c.save(); c.beginPath(); c.rect(-320, -110, 640 * p, 220); c.clip(); c.font = 'italic 700 46px PlayfairI, Playfair'; c.fillStyle = VC.INK; c.textAlign = 'center'; c.textBaseline = 'middle';
    c.fillText('“Lightning never', 0, -32); c.fillText('strikes twice...”', 0, 34); c.restore(); c.restore(); }
  // Pad 39B again (2011)
  const pr = print(c, 'l2011', 690, y + 900, 500, T, B.bijli6, { style: 'torn', rot: 0.03, focus: [0.32, 0.5], push: 0.1, s: pop(T, B.bijli6, 0.4), cap: 'Pad 39B struck again, 27 May 2011 · NASA' });
  if (pr) ring(c, 600, y + 912, 55, 85, inn(T, B.do6, 0.45), VC.MUSTARD, 7);
  ['2011', '2014', '2019'].forEach((yr, i) => strip(c, yr, 520 + i * 170, y + 1150, { s: pop(T, B.nahi6 + i * 0.15), col: [VC.CREAM, VC.MUSTARD, VC.SKY][i], font: '900 38px Montserrat', ls: '2px', rot: (i - 1) * 0.05 }));
  // "say: ask the Empire State Building!"
  if (T > B.bolna - 0.05) {
    head(c, 'Ask the', 520, y + 430, { size: 80, italic: true, col: VC.PAPER, s: pop(T, B.bolna, 0.35), rot: -0.03 });
    head(c, 'Empire State Building!', 540, y + 530, { size: 68, col: VC.PAPER, s: pop(T, B.empire6, 0.35), rot: -0.03 });
    marker(c, 190, y + 550, 700, 18, VC.TERRA, inn(T, B.state6, 0.5), 41);
    print(c, 'esb', 200, y + 770, 230, T, B.empire6, { style: 'torn', torn: 12, rot: -0.06, focus: [0.44, 0.45], push: 0.08, s: pop(T, B.empire6 + 0.1, 0.4) });
    strip(c, '~23× A YEAR', 200, y + 970, { s: pop(T, B.building6), col: VC.TERRA, ink: VC.PAPER, font: '900 34px Montserrat', ls: '2px', rot: -0.05 }); }
  VOX.buddy(c, 140, y + 1120, 0.6, T, { pose: 'point', at: B.bolna, out: B.st[6] - 0.3, target: [200, y + 770], look: [540, y + 500], seed: 7 });
  flash(c, y, T, [B.bijli6]);
}
function st6(c, T, B) { VOX.endCard(c, T, SY(6), B.st[6]); }   // end card: Bean holds up FOLLOW / SUBSCRIBE
const STATIONS = [st0, st1, st2, st3, st4, st5, st6];

const SHOTS = VOX.reel({
  photos: { storm: 'proof_storm.jpg', esb: 'proof_esb.jpg', l2014: 'proof_l2014.jpg', l2019: 'proof_l2019.jpg', l2011: 'proof_l2011.jpg' },
  clips: { towers: { dir: 'clip_towers', n: 48, fps: 12 } },
  tagText: 'KYA BAAT FACTS',
  theme: 'MYT',
  // every cue is a SPOKEN WORD (timeline words from build_voice.py): the art lands when Bunty says it
  beats: () => { const w = VOX.word; return {
    bijli1: w(1, 'बिजली'), do1: w(1, 'दो'), nahi1: w(1, 'नहीं'), totally: w(1, 'बिल्कुल'), wrong: w(1, 'ग़लत!'), some: w(1, 'कुछ'), har1: w(1, 'हर'), bees: w(1, 'बीस'), zyada: w(1, 'ज़्यादा'), gire1: w(1, 'गिरती', 2),
    ny: w(2, 'न्यूयॉर्क'), empire: w(2, 'एम्पायर'), building: w(2, 'बिल्डिंग'), dekh: w(2, 'देख'), uspe: w(2, 'उसपे'), har2: w(2, 'हर'), ausatan: w(2, 'औसतन'), teis: w(2, 'तेईस'), baar2: w(2, 'बार'), bijli2: w(2, 'बिजली'),
    bijli3: w(3, 'बिजली'), lambi: w(3, 'लंबी,'), nukili: w(3, 'नुकीली'), akeli: w(3, 'अकेली'), pasand: w(3, 'पसंद'), unchi: w(3, 'ऊँची'), imarat: w(3, 'इमारतें,'), tower3: w(3, 'टावर,'), akele3: w(3, 'अकेले'), ped3: w(3, 'पेड़...'), barbar: w(3, 'बार-बार'), nishana: w(3, 'निशाना'),
    dekho4: w(4, 'देखो,'), nasa: w(4, 'नासा'), tower4: w(4, 'टावर...'), y14: w(4, 'चौदह'), bijli4: w(4, 'बिजली'), y19: w(4, 'उन्नीस'), phir: w(4, 'फिर'), usi: w(4, 'उसी'), pad4b: w(4, 'पैड', 2), kya: w(4, 'क्या'),
    aadmi: w(5, 'आदमी,'), roy: w(5, 'रॉय'), sullivan: w(5, 'सलिवन,'), guinness: w(5, 'गिनीज़'), saat: w(5, 'सात'), bach: w(5, 'बच'), isliye: w(5, 'इसलिए'), toofan: w(5, 'तूफ़ान'), unchi5: w(5, 'ऊँची'), akele5: w(5, 'अकेले'), door: w(5, 'दूर'),
    koi: w(6, 'कोई'), bole: w(6, 'बोले,'), bijli6: w(6, 'बिजली'), do6: w(6, 'दो'), nahi6: w(6, 'नहीं'), bolna: w(6, 'बोलना:'), empire6: w(6, 'एम्पायर'), state6: w(6, 'स्टेट'), building6: w(6, 'बिल्डिंग') }; },
  stations: STATIONS,
  // camera push-ins: [time, x, station, y at frame centre (station-relative), zoom]; zooms grow from just above the captions
  focus: (B, add) => { const s = B.st;
    add(s[0], 540, 0, 960, 1.0); add(B.bijli1, 540, 0, 940, 1.04); add(B.totally, 600, 0, 880, 1.06); add(B.some, 540, 0, 960, 1.0); add(B.bees, 540, 0, 920, 1.05);
    add(s[1], 560, 1, 960, 1.03); add(B.dekh, 580, 1, 900, 1.07); add(B.uspe, 540, 1, 960, 1.0); add(B.teis, 640, 1, 960, 1.05);
    add(s[2], 540, 2, 960, 1.02); add(B.unchi, 540, 2, 960, 1.0); add(B.tower3, 540, 2, 900, 1.05); add(B.nishana, 500, 2, 880, 1.08);
    add(s[3], 540, 3, 960, 1.0); add(B.tower4, 400, 3, 900, 1.06); add(B.y19, 540, 3, 960, 1.0); add(B.phir, 680, 3, 920, 1.06); add(B.usi, 540, 3, 980, 1.0); add(B.kya, 540, 3, 940, 1.05);
    add(s[4], 540, 4, 960, 1.02); add(B.saat, 540, 4, 1000, 1.05); add(B.isliye, 540, 4, 960, 1.0); add(B.door, 540, 4, 960, 1.05);
    add(s[5], 540, 5, 960, 1.0); add(B.bijli6, 600, 5, 960, 1.04); add(B.bolna, 540, 5, 960, 1.02);
    add(s[6], 540, 6, 960, 1.0); },
  // frame 1 = the myth in big type on a paper sheet (Bean pops up shocked); it tears open onto the saying, which gets stamped MYTH!
  // and the hook sheet closes again on the last frame (loop)
  hook: { tear: true, kicker: 'THEY SAY…', claim: ['Bijli ek jagah', 'do baar nahi girti?'], size: 96 },
  loop: true,
  capKeys: ['wrong', 'twice', 'again', 'same'],
  capAnchors: {
    1: [['They', 'कहते'], ['lightning', 'बिजली'], ['same', 'एक'], ['place', 'जगह'], ['twice...', 'दो'], ['Totally', 'बिल्कुल'], ['wrong!', 'ग़लत!'], ['Some', 'कुछ'], ['places', 'जगहों'], ['hit', 'हर'], ['20', 'बीस'], ['times', 'बार']],
    2: [['Empire', 'एम्पायर'], ['State', 'स्टेट'], ['Building...', 'बिल्डिंग'], ['it', 'उसपे'], ['about', 'औसतन'], ['23', 'तेईस'], ['times', 'बार']],
    3: [['Lightning', 'बिजली'], ['tall,', 'लंबी,'], ['pointy,', 'नुकीली'], ['isolated', 'अकेली'], ['things.', 'चीज़ें'], ['Tall', 'ऊँची'], ['buildings,', 'इमारतें,'], ['towers,', 'टावर,'], ['lone', 'अकेले'], ['trees...', 'पेड़...'], ['they', 'ये'], ['again', 'बार-बार']],
    4: [['Look,', 'देखो,'], ['NASA', 'नासा'], ['launch', 'लॉन्च'], ['pad...', 'पैड'], ['2014.', 'दो'], ['And', 'और'], ['2019,', 'दो'], ['same', 'उसी'], ['launch', 'लॉन्च'], ['pad!', 'पैड'], ['Kya', 'क्या'], ['baat', 'बात'], ['hai!', 'है!']],
    5: [['And', 'और'], ['one', 'एक'], ['man,', 'आदमी,'], ['Roy', 'रॉय'], ['Sullivan,', 'सलिवन,'], ['seven', 'सात'], ['times', 'बार'], ['count...', 'आए...'], ['and', 'और'], ['survived', 'बच'], ['time!', 'गए!'],
        ['So', 'इसलिए'], ['storm,', 'तूफ़ान'], ['high', 'ऊँची'], ['ground', 'जगह'], ['and', 'और'], ['lone', 'अकेले'], ['trees.', 'पेड़']],
    6: [['So', 'तो'], ['next', 'अगली'], ['time', 'बार'], ['someone', 'कोई'], ['says', 'बोले,'], ['lightning', 'बिजली'], ['never', 'नहीं'], ['strikes', 'गिरती...'], ['say:', 'बोलना:'], ['Empire', 'एम्पायर'], ['State', 'स्टेट'], ['Building!', 'बिल्डिंग']],
  },
  punches: B => [[B.totally, 0.05], [B.teis + 0.6, 0.04], [B.phir, 0.04], [B.kya, 0.06], [B.saat + 0.7, 0.035], [B.bach, 0.04]],
  sounds: B => [[B.totally, 'stamp'], [B.wrong, 'hit'], [B.wrong, 'scribble', { d: 0.6 }], [B.bees, 'riffle', { d: 0.6 }], [B.bijli2, 'thunder'], [B.teis, 'riffle', { d: 0.7 }],
    [B.bijli4, 'thunder'], [B.phir, 'stamp'], [B.phir, 'hit', { g: 0.8 }], [B.kya - 0.9, 'riser'], [B.kya, 'hit'], [B.kya, 'kyaburst'], [B.saat, 'riffle', { d: 0.8 }], [B.bach, 'stamp'],
    [B.door, 'scribble', { d: 0.7 }], [B.bole, 'scribble', { d: 1.4 }], [B.bijli6, 'hit', { g: 0.6 }], [B.st[6], 'sting', { g: 0.6 }]],
  // collage blocks on the desk (far, soft focus) and out-of-focus scraps passing the lens (near)
  blocks: [[820, 600, 520, 1100, 'TERRA', 0.12], [180, 1500, 460, 700, 'CREAM', -0.08], [40, 2700, 340, 1100, 'SKY', -0.06], [900, 3500, 420, 600, 'MUSTARD', 0.09],
    [860, 4600, 560, 1000, 'TERRA', 0.07], [50, 6300, 320, 1200, 'SKY', -0.05], [900, 8300, 480, 1100, 'CREAM', 0.1], [200, 9500, 420, 700, 'TERRA', -0.12], [880, 10600, 520, 1000, 'SKY', 0.08], [160, 12300, 500, 900, 'MUSTARD', -0.09]],
  near: [[-60, 900, 260, 520, 'TERRA', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [-80, 3900, 300, 480, 'CREAM', -0.25], [1150, 5200, 260, 560, 'MUSTARD', 0.18],
    [-70, 6700, 280, 600, 'CREAM', 0.12], [1140, 8000, 300, 520, 'TERRA', -0.2], [-60, 9300, 260, 560, 'MUSTARD', 0.22], [1150, 10700, 280, 480, 'CREAM', -0.12], [-80, 12000, 300, 600, 'TERRA', 0.16]],
  // cover (art-only frame, thumbnail "plain": true); Instagram grid crop = centre 1080 x 1440, so words stay between y 300 and 1600
  cover: c => VOX.coverCard(c, { claim: ['Bijli do baar', 'nahi girti?'], sub: 'MYTH!', bean: 'shock',
    art: c => { print(c, 'esb', 420, 1060, 400, 0, 0, { rot: -0.04, focus: [0.44, 0.45], push: 0 }); stamp(c, 640, 960, 1, 0, 'MYTH!', { rot: -0.17, size: 70, w: 340 }); } }),
});
function buildScenes() { return VOX.load(); }
