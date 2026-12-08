// ===== R002 · Taj Mahal: 22 saal, 20,000 mazdoor — VOX CUT on the shared VOX kit (engine/art/vox.js) =====
// One continuous paper world: the camera glides down the desk station to station and never cuts; every beat lands on a SPOKEN word
// (timeline words from build_voice.py). Facts exactly as script.json and its sources (tajmahal.gov.in, Makrana marble, National Geographic).
// The old kbAuto version is kept in shots_kbauto_old.js.
const KB_SAFE = true;
const KB_MOTION = false;                                  // the kit has its own camera: no series camera / wipes / progress bar
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: 'ITIHAAS KE RAAZ', col: '#C47832' };
const { C: VC, SY, stp, pop, inn, smo, SHOT, SENT, paper, strip, head, marker, doodle, ring, tape, credit, glyph, print, shadow, noShadow } = VOX;
const vxArrow = VOX.arrowTo;
const CR_TAJ = 'Taj Mahal · Paul and Jill / Flickr · CC BY 2.0';
const CR_INLAY = 'Taj Mahal marble inlay · gregor_y / Flickr · CC BY-SA 2.0';
const CR_GARDEN = 'Gardens & main gate · Biswarup Ganguly · Commons · CC BY 3.0';
const DOME = [[0.49, 0.0], [0.51, 0.0], [0.56, 0.11], [0.62, 0.19], [0.645, 0.3], [0.64, 0.44], [0.36, 0.44], [0.355, 0.3], [0.38, 0.19], [0.44, 0.11]];   // the dome, in photo units
const fade = (T, t1, d = 0.3) => 1 - inn(T, t1, d);

// a four-point paper sparkle
function spark(c, x, y, r, col = VC.PAPER) { if (r <= 0) return; c.save(); c.translate(x, y); c.fillStyle = col; c.beginPath();
  for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4, rr = i % 2 ? r * 0.28 : r; c.lineTo(Math.cos(a) * rr, Math.sin(a) * rr); } c.closePath(); c.fill(); c.restore(); }

// ---------- stations ----------
function st0(c, T, B) {   // "The Taj Mahal took twenty-two whole years... and about twenty thousand people!"
  const y = SY(0);
  print(c, 'taj', 540, y + 640, 760, T, 0.3, { style: 'torn', rot: -0.025, focus: [0.5, 0.3], push: 0.1, dur: 6.5, s: pop(T, 0.35, 0.4), cap: CR_TAJ,
    lift: { poly: DOME, at: 1.0, dy: -14 } });
  ring(c, 540, y + 490, 175, 150, inn(T, B.mahal, 0.5), VC.TERRA, 8);
  strip(c, 'THE TAJ MAHAL', 540, y + 960, { s: pop(T, B.taj + 0.3), col: VC.CREAM, font: '800 38px Montserrat', ls: '5px', rot: -0.02 });
  // 22 whole years
  glyph(c, '22', 240, y + 1090, 200, VC.MUSTARD, { font: 'Playfair', weight: 800, s: pop(T, B.y22, 0.35), rot: -0.05 });
  strip(c, 'WHOLE YEARS', 240, y + 1205, { s: pop(T, B.saal), col: VC.TERRA, ink: VC.PAPER, font: '800 32px Montserrat', ls: '4px', rot: 0.03 });
  glyph(c, '+', 455, y + 1095, 120, VC.CREAM, { s: pop(T, B.aur1), rot: 0.1 });
  // about 20,000 people
  if (T > B.bees1 - 0.05) { const n = Math.round(20000 * easeOut(map(T, B.bees1, B.bees1 + 0.9)));
    head(c, '~' + n.toLocaleString('en-IN'), 745, y + 1125, { size: 112, col: VC.PAPER, s: pop(T, B.bees1, 0.35), rot: -0.03 }); }
  strip(c, 'ABOUT', 890, y + 1010, { s: pop(T, B.lagbhag), col: VC.CREAM, font: '800 26px Montserrat', ls: '4px', rot: -0.06 });
  strip(c, 'PEOPLE!', 760, y + 1210, { s: pop(T, B.log1), col: VC.MUSTARD, font: '800 34px Montserrat', ls: '5px', rot: -0.03 });
}
function st1(c, T, B) {   // "Work began in 1631... and finished in 1653!"
  const y = SY(1), x0 = 280, x1 = 800, ly = y + 1010;
  head(c, 'Work began…', 540, y + 455, { size: 96, s: pop(T, B.kaam, 0.35), rot: -0.02 });
  head(c, '…and finished!', 560, y + 555, { size: 84, italic: true, col: VC.MUSTARD, s: pop(T, B.poora, 0.35), rot: -0.02 });
  marker(c, 330, y + 572, 470, 18, VC.TERRA, inn(T, B.poora + 0.35, 0.45), 21);
  // the year cards
  const card = (x, yr, lab, t0, col, ink, seed) => { const s = pop(T, t0, 0.4); if (s <= 0) return; paper(c, x, y + 760, 330, 200, VC.PAPER, { rot: seed % 2 ? 0.04 : -0.04, seed, s, lift: 1.3 });
    glyph(c, yr, x, y + 765, 120, VC.INK, { font: 'Playfair', weight: 800, s, rot: seed % 2 ? 0.04 : -0.04, lift: 0.2 });
    tape(c, x, y + 662, seed % 2 ? 0.06 : -0.08, 130);
    strip(c, lab, x, y + 900, { s: pop(T, t0 + 0.3), col, ink, font: '800 32px Montserrat', ls: '4px', rot: seed % 2 ? 0.03 : -0.03 }); };
  card(x0, '1631', 'WORK BEGINS', B.solah1, VC.CREAM, VC.INK, 12);
  // "1631" said: a START stamp slaps onto the card
  const sst = T > B.ikattis ? (T < B.ikattis + 0.17 ? 1.4 : 1) : 0;
  if (sst) strip(c, 'START', x0 + 120, y + 670, { font: '900 40px Montserrat', col: VC.MUSTARD, ls: '4px', rot: 0.12, s: sst, padX: 26 });
  // "poora hua…": the end year is still a mystery card; "solah sau…" half-fills it (16??); "tirpan" lands the real 1653 card on top
  if (T < B.tirpan + 0.1) { const sq = pop(T, B.poora, 0.4), half = T > B.solah2, sh = half ? Math.sin(stp(T) * 30) * 0.03 * (1 - inn(T, B.solah2, 0.5)) : 0;
    if (sq > 0) { paper(c, x1, y + 760, 330, 200, half ? VC.MUSTARD : VC.CREAM, { rot: 0.05 + sh, seed: 14, s: sq, lift: 1.3 });
      glyph(c, half ? '16??' : '?', x1, y + 765, half ? 110 : 140, VC.INK, { font: 'Playfair', weight: 800, s: half ? pop(T, B.solah2, 0.3) : sq, rot: 0.05 + sh, lift: 0.2 }); } }
  card(x1, '1653', 'FINISHED!', B.tirpan, VC.TERRA, VC.PAPER, 13);
  // Bean peeks up on "aur" to watch the years tick by, then points at the end card on "solah sau…"
  const pt = T > B.solah2;
  VOX.buddy(c, 150, y + 1120, 0.6, T, { pose: pt ? 'point' : 'peek', at: B.aur2, out: B.tirpan + 0.35, target: [x1 - 160, y + 760], look: pt ? [x1, y + 760] : [x0 + (x1 - x0) * 0.6, ly], seed: 4 });
  // the timeline draws itself from 1631 to 1653 with the year ticking at its tip
  const p = smo(T, B.aur2, Math.max(0.6, B.tirpan - B.aur2));
  if (p > 0) { doodle(c, [[x0, ly], [x1, ly]], p, VC.CREAM, 8);
    for (let k = 0; k <= 22; k++) { const xx = x0 + (x1 - x0) * k / 22; if ((xx - x0) / (x1 - x0) > p + 1e-6) break; doodle(c, [[xx, ly - (k % 5 ? 10 : 20)], [xx, ly + (k % 5 ? 10 : 20)]], 1, VC.CREAM, 4); }
    const yr = 1631 + Math.round(22 * p), tx = x0 + (x1 - x0) * p;
    if (p < 1) strip(c, String(yr), tx, ly + 60, { font: '800 30px Montserrat', col: VC.MUSTARD, rot: 0.02, s: 1, lift: 0.8 }); }
  // the span: 22 years (stamp)
  const ts = B.tirpan + 0.55, ss = T > ts ? (T < ts + 0.17 ? 1.4 : 1) : 0;
  if (ss) strip(c, '= 22 YEARS', 540, ly + 105, { font: '900 58px Montserrat', col: VC.MUSTARD, ls: '3px', rot: -0.04, s: ss, padX: 40 });
  credit(c, 'Source: tajmahal.gov.in (Govt. of India)', 540, y + 1215, inn(T, B.ikattis, 0.4));
}
function st2(c, T, B) {   // "And about twenty thousand workers and craftsmen worked on it... from all over northern India."
  const y = SY(2), tm = B.poore3, out = fade(T, tm - 0.15, 0.35);
  if (out > 0) { c.save(); c.globalAlpha *= out;
    strip(c, 'WHO BUILT IT?', 540, y + 400, { s: pop(T, B.st[2] + 0.2), col: VC.CREAM, font: '800 40px Montserrat', ls: '5px', rot: -0.02 });
    // 2,000 paper chips filling up (1 chip = 10 people)
    const cols = 50, rows = 40, pitch = 13, gx = 540 - cols * pitch / 2, r = rng(3), order = [];
    for (let i = 0; i < cols * rows; i++) order.push(r());
    const k = clamp((stp(T) - B.bees3) / 1.8), shown = k * cols * rows, pal = [VC.CREAM, VC.PAPER, VC.TERRA, VC.MUSTARD, VC.GREY];
    if (k > 0) { paper(c, 540, y + 670, cols * pitch + 50, rows * 10 + 50, VC.NAVY2, { seed: 77, rot: -0.01, lift: 0.6 });
      for (let i = 0; i < cols * rows; i++) { if (order[i] * cols * rows > shown) continue; c.fillStyle = pal[i % 5]; c.fillRect(gx + (i % cols) * pitch, y + 475 + Math.floor(i / cols) * 10, 10, 7); } }
    const n = Math.round(20000 * easeOut(k));
    if (k > 0) strip(c, '~' + n.toLocaleString('en-IN'), 540, y + 950, { font: '800 74px Playfair', col: VC.TERRA, ink: VC.PAPER, s: pop(T, B.bees3), rot: -0.03, ls: '1px' });
    credit(c, '1 chip = 10 people', 540, y + 1010 + 30, inn(T, B.bees3 + 0.8, 0.4));
    strip(c, 'WORKERS', 330, y + 1130, { s: pop(T, B.mazdoor), col: VC.CREAM, font: '800 40px Montserrat', ls: '4px', rot: -0.04 });
    strip(c, '& CRAFTSMEN', 740, y + 1130, { s: pop(T, B.karigar), col: VC.MUSTARD, font: '800 40px Montserrat', ls: '4px', rot: 0.03 });
    c.restore(); }
  if (T <= tm - 0.1) return;
  // India (official boundary view); a pin on the Taj Mahal at Agra, arrows coming in from across the north
  const M = VOX_MAPS.india, mx = 540, my = y + 760, ms = 600, at = (lon, lat) => { const [u, v] = M.pt(lon, lat); return [mx + (u - 0.5) * ms, my + (v - 0.5) * ms]; };
  const [au, av] = M.pt(78.01, 27.18);
  VOX.mapDraw(c, mx, my, ms, ms, M.outlines, [[au, av, 'TAJ MAHAL', 0]], T, tm, { draw: 0.8, credit: M.credit, col: VC.CREAM, sheet: VC.SKY });
  const [ax, ay] = at(78.01, 27.18);
  [[73.0, 26.5], [75.6, 31.0], [77.2, 30.0], [81.5, 26.0], [85.0, 25.6], [79.5, 29.3], [76.5, 24.0], [83.5, 27.4]].forEach(([lo, la], i) => {
    const [px, py] = at(lo, la), q = inn(T, B.uttar + i * 0.08, 0.45); if (q <= 0) return;
    const f = 0.75, ex = px + (ax - px) * f, ey = py + (ay - 34 - py) * f;
    doodle(c, [[px, py], [px + (ex - px) * q, py + (ey - py) * q]], 1, VC.TERRA2, 6);
    c.save(); c.fillStyle = VC.TERRA2; c.beginPath(); c.arc(px, py, 9, 0, 6.283); c.fill(); c.restore(); });
  strip(c, 'FROM ALL OVER NORTHERN INDIA', 540, y + 1215, { s: pop(T, B.uttar), col: VC.MUSTARD, font: '800 32px Montserrat', ls: '3px', rot: -0.02 });
}
function st3(c, T, B) {   // "Twenty-two years... twenty thousand people... for one building! Kya baat hai!"
  const y = SY(3), tk = B.kya;
  strip(c, '22 YEARS', 540, y + 400, { s: pop(T, B.y22b), col: VC.CREAM, font: '900 54px Montserrat', ls: '4px', rot: -0.03 });
  strip(c, '+ ~20,000 PEOPLE', 540, y + 500, { s: pop(T, B.bees4), col: VC.MUSTARD, font: '900 54px Montserrat', ls: '3px', rot: 0.02 });
  marker(c, 300, y + 548, 480, 14, VC.TERRA, inn(T, B.log4, 0.4), 33);
  print(c, 'taj', 540, y + 840, 600, T, B.y22b + 0.5, { rot: 0.025, focus: [0.5, 0.35], push: 0.14, dur: 5, s: pop(T, B.y22b + 0.5, 0.4), cap: CR_TAJ,
    lift: { poly: DOME, at: B.ek - B.y22b - 0.5, dy: -18 } });
  ring(c, 540, y + 735, 120, 100, inn(T, B.ek + 0.1, 0.45), VC.TERRA, 7);
  const tb = B.imarat, sb = T > tb ? (T < tb + 0.17 ? 1.4 : 1) : 0;
  if (sb) strip(c, '= ONE BUILDING!', 540, y + 1175, { font: '900 60px Montserrat', col: VC.TERRA, ink: VC.PAPER, ls: '3px', rot: -0.04, s: sb, padX: 44 });
  // Kya baat hai! — paper sunburst + confetti
  if (T > tk - 0.05) { const a = inn(T, tk, 0.25) * (1 - inn(T, B.st[4] - 0.3, 0.6)); c.save(); c.globalAlpha = a; c.translate(540, y + 900); c.rotate(stp(T) * 0.25);
      for (let i = 0; i < 18; i++) { c.fillStyle = i % 2 ? VC.MUSTARD : VC.TERRA; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1500, (i / 18) * Math.PI * 2, ((i + 1) / 18) * Math.PI * 2); c.closePath(); c.fill(); }
      c.restore();
    strip(c, 'Kya baat hai!', 540, y + 760, { font: 'italic 800 110px PlayfairI, Playfair', col: VC.PAPER, ink: VC.INK, s: pop(T, tk + 0.05, 0.3), rot: -0.04, padX: 50, padY: 30, ls: '0px' });
    const r = rng(9); for (let i = 0; i < 40; i++) { const x = r() * W, sp = 300 + r() * 500, yy = y + 200 + ((stp(T) - tk) * sp + r() * 600) % 1500, col = [VC.PAPER, VC.SKY, VC.TERRA2, VC.CREAM][i % 4];
      if (T > tk) paper(c, x, yy, 26 + r() * 20, 14 + r() * 10, col, { rot: r() * 6 + stp(T) * (r() - 0.5) * 4, seed: 100 + i, lift: 0.4 }); } }
  VOX.buddy(c, 540, y + 1080, 0.8, T, { pose: 'cheer', at: tk, out: B.st[4] - 0.3, look: [540, y + 760], seed: 2 });   // Bean moment 1: cheers the reveal
}
function st4(c, T, B) {   // "Its white marble came from Makrana in Rajasthan. The same marble that still shines today!"
  const y = SY(4), tv = B.vahi, mv = smo(T, tv, 0.6);
  // the real marble (inlay detail): small top-left first, then it slides to the centre and grows on "vahi"
  const px = lerp(330, 540, mv), py = y + lerp(570, 720, mv), pw = lerp(480, 700, mv), ph = pw * 768 / 1024;
  const pr = print(c, 'inlay', px, py, pw, T, B.st[4] + 0.1, { rot: lerp(-0.04, 0.015, mv), focus: [0.55, 0.4], push: 0.08, dur: 8, s: pop(T, B.st[4] + 0.1, 0.4), cap: CR_INLAY });
  if (pr) { const rx = px + (0.38 - 0.5) * pw, ry = py + (0.36 - 0.5) * ph, mo = fade(T, tv - 0.2, 0.25);   // ring on the white marble around a flower
    c.save(); c.globalAlpha *= mo; ring(c, rx, ry, 70, 60, inn(T, B.sangmarmar, 0.45), VC.TERRA, 7); c.restore(); }
  c.save(); c.globalAlpha *= fade(T, tv - 0.2, 0.25);
  strip(c, 'WHITE MARBLE', 290, y + 860, { s: pop(T, B.safed), col: VC.PAPER, font: '800 38px Montserrat', ls: '4px', rot: -0.03 });
  if (T > B.sangmarmar) vxArrow(c, 450, y + 830, 290, y + 560, inn(T, B.sangmarmar + 0.1, 0.4), VC.TERRA, 7);
  strip(c, 'RAJASTHAN', 290, y + 1020, { s: pop(T, B.rajasthan), col: VC.MUSTARD, font: '800 38px Montserrat', ls: '4px', rot: 0.03 });
  c.restore();
  // India map with a pin on Makrana (Rajasthan)
  const mo = fade(T, tv - 0.2, 0.3);
  if (mo > 0 && T > B.rajasthan - 0.1) { c.save(); c.globalAlpha *= mo; const M = VOX_MAPS.india, [mu, mvv] = M.pt(74.72, 27.04);
    VOX.mapDraw(c, 770, y + 990, 400, 400, M.outlines, [[mu, mvv, 'MAKRANA', Math.max(0, B.makrana - (B.rajasthan + 0.8 + 0.1))]], T, B.rajasthan, { draw: 0.8, col: VC.CREAM, sheet: VC.SKY });
    credit(c, 'Map: Natural Earth · official boundary view', 770, y + 1240, inn(T, B.rajasthan + 0.8)); c.restore(); }
  // "still shines today": sparkles on the marble
  if (T > tv + 0.4) { const r = rng(21); for (let i = 0; i < 7; i++) { const sx = px + (r() - 0.5) * pw * 0.85, sy = py + (r() - 0.5) * ph * 0.8, ph_ = r() * 6.28, k = Math.max(0, Math.sin(stp(T) * 4 + ph_));
      spark(c, sx, sy, 30 * k * inn(T, tv + 0.4 + i * 0.15, 0.3)); } }
  strip(c, 'STILL SHINES TODAY!', 470, y + 1160, { s: pop(T, B.chamakta), col: VC.TERRA, ink: VC.PAPER, font: '900 44px Montserrat', ls: '3px', rot: -0.03 });
  // Bean moment 2: points at the real marble
  VOX.buddy(c, 920, y + 1075, 0.55, T, { pose: 'point', at: tv + 0.3, out: B.st[5] - 0.3, target: [px + pw * 0.3, py], look: [px, py], seed: 3 });
}
function st5(c, T, B) {   // "But here's a twist. The main tomb was ready in 1648... the gardens and other buildings took five more years!"
  const y = SY(5), ly = y + 1010, xa = 170, xb = 900, X = yr => xa + (xb - xa) * (yr - 1631) / 22;
  const top = fade(T, B.asli - 0.1, 0.3);
  c.save(); c.globalAlpha *= top * fade(T, B.twist - 0.05, 0.15);
  head(c, 'But…', 540, y + 500, { size: 120, italic: true, s: pop(T, B.st[5] + 0.15, 0.35) }); c.restore();
  if (T > B.twist - 0.05) { c.save(); c.globalAlpha *= top; strip(c, 'PLOT TWIST!', 480, y + 480, { font: '900 88px Montserrat', col: VC.MUSTARD, ls: '4px', rot: -0.05, s: pop(T, B.twist, 0.35), padX: 44, padY: 26 }); c.restore(); }
  VOX.buddy(c, 820, y + 780, 0.7, T, { pose: 'shock', at: B.twist + 0.1, out: B.asli - 0.2, look: [480, y + 480], seed: 5 });   // Bean moment 3: the twist
  // the timeline 1631 → 1653
  const p = inn(T, B.asli, 0.7);
  if (p > 0) { doodle(c, [[xa, ly], [xb, ly]], p, VC.CREAM, 8);
    strip(c, '1631', xa + 10, ly + 60, { s: pop(T, B.asli + 0.1), font: '800 30px Montserrat', col: VC.CREAM, rot: -0.03 }); }
  // the main tomb (real photo) → 1648
  print(c, 'taj', 380, y + 690, 440, T, B.makbara, { style: 'torn', rot: -0.035, focus: [0.5, 0.45], push: 0.1, dur: 5, s: pop(T, B.makbara, 0.4), cap: CR_TAJ, torn: 14 });
  strip(c, 'MAIN TOMB', 380, y + 470, { s: pop(T, B.makbara + 0.25), col: VC.CREAM, font: '800 36px Montserrat', ls: '4px', rot: 0.03 });
  const t48 = B.y1648;
  if (T > t48) { const s = pop(T, t48, 0.3), x = X(1648); c.save(); c.fillStyle = VC.TERRA; c.beginPath(); c.arc(x, ly, 18 * Math.min(s, 1.2), 0, 6.283); c.fill(); c.restore();
    strip(c, '1648 · READY', x - 100, ly + 66, { s, font: '800 32px Montserrat', col: VC.TERRA, ink: VC.PAPER, rot: 0.03 });
    vxArrow(c, 470, y + 870, x - 10, ly - 30, inn(T, t48 + 0.15, 0.4), VC.TERRA, 6); }
  // gardens + other buildings (real photo: the charbagh garden and the main gateway) → 1653
  const tg = B.bagh, gx = 830, gy = y + 690, gw = 390;
  const gp = print(c, 'garden', gx, gy, gw, T, B.baaki, { style: 'torn', rot: 0.04, focus: [0.5, 0.35], push: 0.08, dur: 4, s: pop(T, B.baaki, 0.4), torn: 12 });
  strip(c, CR_GARDEN, 600, y + 396, { s: pop(T, B.baaki + 0.3), col: VC.INK, ink: VC.PAPER, font: '600 18px Montserrat', ls: '0px', rot: 0, padX: 14, padY: 6 });
  if (gp) { const gh = gp.h;   // ring on the water channel (gardens), then on the gateway (other buildings)
    ring(c, gx + (0.52 - 0.5) * gw, gy + (0.7 - 0.5) * gh, 46, 60, inn(T, tg, 0.4) * fade(T, B.imaratein, 0.25), VC.GREEN, 6);
    ring(c, gx + (0.515 - 0.5) * gw, gy + (0.29 - 0.5) * gh, 52, 34, inn(T, B.imaratein + 0.05, 0.4), VC.TERRA, 6); }
  strip(c, 'GARDENS', 835, y + 505, { s: pop(T, tg), col: VC.GREEN, ink: VC.PAPER, font: '800 34px Montserrat', ls: '4px', rot: -0.03 });
  strip(c, '+ OTHER BUILDINGS', 800, y + 905, { s: pop(T, B.imaratein), col: VC.CREAM, font: '800 28px Montserrat', ls: '3px', rot: 0.03 });
  // +5 years
  const t5 = B.paanch;
  if (T > t5 - 0.05) { const x48 = X(1648), x53 = X(1653), q = inn(T, t5, 0.4);
    doodle(c, [[x48, ly + 120], [x48, ly + 140], [x48 + (x53 - x48) * q, ly + 140], ...(q >= 1 ? [[x53, ly + 120]] : [])], 1, VC.MUSTARD, 6);
    c.save(); c.fillStyle = VC.MUSTARD; c.beginPath(); c.arc(x53, ly, 18, 0, 6.283); c.fill(); c.restore();
    strip(c, '1653', x53 - 10, ly + 66, { s: pop(T, t5), font: '800 30px Montserrat', col: VC.MUSTARD, rot: -0.03 });
    const s5 = T > B.saal6 ? (T < B.saal6 + 0.17 ? 1.4 : 1) : 0;
    if (s5) strip(c, '+5 MORE YEARS', 660, ly + 205, { s: s5, font: '900 48px Montserrat', col: VC.MUSTARD, ls: '3px', rot: -0.04 }); }
}
function st6(c, T, B) {   // "And Shah Jahan built all this... in memory of his wife Mumtaz Mahal."
  const y = SY(6);
  print(c, 'taj', 540, y + 770, 680, T, B.st[6] + 0.1, { news: true, rot: 0.02, focus: [0.5, 0.3], push: 0.1, dur: 5.5, s: pop(T, B.st[6] + 0.1, 0.4), cap: CR_TAJ });
  head(c, 'Shah Jahan', 540, y + 455, { size: 104, s: pop(T, B.shahjahan, 0.35), rot: -0.02 });
  strip(c, 'BUILT ALL THIS', 790, y + 545, { s: pop(T, B.banvaya), col: VC.CREAM, font: '800 32px Montserrat', ls: '4px', rot: -0.05 });
  strip(c, 'in memory of his wife', 540, y + 1085, { font: 'italic 700 44px PlayfairI, Playfair', col: VC.PAPER, ink: VC.INK, s: pop(T, B.patni, 0.35), rot: 0.02, ls: '0px' });
  head(c, 'Mumtaz Mahal', 540, y + 1215, { size: 92, italic: true, col: VC.MUSTARD, s: pop(T, B.mumtaz, 0.35), rot: -0.02 });
  marker(c, 250, y + 1235, 580, 16, VC.TERRA, inn(T, B.mumtaz + 0.35, 0.45), 61);
  // a paper heart on "yaad" (memory)
  const sh = pop(T, B.yaad, 0.35); if (sh > 0) { const hx = 900, hy = y + 960 - VOX.air(sh) * 40 + Math.sin(stp(T) * 4) * 4; c.save(); c.translate(hx, hy); c.rotate(0.12); c.scale(sh * 1.4, sh * 1.4); shadow(c, 1);
    c.fillStyle = VC.TERRA; c.beginPath(); c.moveTo(0, 30); c.bezierCurveTo(-60, -10, -40, -60, 0, -32); c.bezierCurveTo(40, -60, 60, -10, 0, 30); c.fill(); noShadow(c); c.restore(); }
}
function st7(c, T, B) { VOX.endCard(c, T, SY(7), B.st[7]); }   // end card: Bean holds up FOLLOW / SUBSCRIBE
const STATIONS = [st0, st1, st2, st3, st4, st5, st6, st7];

const SHOTS = VOX.reel({
  photos: { taj: 'proof_taj.jpg', inlay: 'proof_inlay.jpg', garden: 'proof_garden.jpg' },
  tagText: 'KYA BAAT FACTS',
  // every cue is a SPOKEN WORD (timeline words from build_voice.py)
  beats: () => { const w = VOX.word; return {
    taj: w(1, 'ताज'), mahal: w(1, 'महल'), y22: w(1, 'बाईस'), saal: w(1, 'साल!'), aur1: w(1, 'और'), lagbhag: w(1, 'लगभग'), bees1: w(1, 'बीस'), log1: w(1, 'लोग!'),
    kaam: w(2, 'काम'), solah1: w(2, 'सोलह'), ikattis: w(2, 'इकतीस'), aur2: w(2, 'और'), poora: w(2, 'पूरा'), solah2: w(2, 'सोलह', 2), tirpan: w(2, 'तिरपन'),
    bees3: w(3, 'बीस'), mazdoor: w(3, 'मज़दूरों'), karigar: w(3, 'कारीगरों'), poore3: w(3, 'पूरे'), uttar: w(3, 'उत्तर'),
    y22b: w(4, 'बाईस'), bees4: w(4, 'बीस'), log4: w(4, 'लोग...'), ek: w(4, 'एक'), imarat: w(4, 'इमारत'), kya: SENT(4, 2),   // the signature clip: its recorded unit start
    safed: w(5, 'सफ़ेद'), sangmarmar: w(5, 'संगमरमर'), rajasthan: w(5, 'राजस्थान'), makrana: w(5, 'मकराना'), vahi: w(5, 'वही'), chamakta: w(5, 'चमकता'),
    twist: w(6, 'twist'), asli: w(6, 'असली'), makbara: w(6, 'मकबरा'), y1648: w(6, 'अड़तालीस'), baaki: w(6, 'बाक़ी'), bagh: w(6, 'बाग़'), imaratein: w(6, 'इमारतें,'), paanch: w(6, 'पाँच'), saal6: w(6, 'साल'),
    shahjahan: w(7, 'शाहजहाँ'), banvaya: w(7, 'बनवाया...'), patni: w(7, 'पत्नी'), mumtaz: w(7, 'मुमताज़'), yaad: w(7, 'याद') }; },
  stations: STATIONS,
  // camera push-ins: [time, x, station, y at frame centre (station-relative), zoom]
  focus: (B, add) => { const s = B.st;
    add(s[0], 540, 0, 960, 1.0); add(B.mahal, 540, 0, 900, 1.05); add(B.y22, 540, 0, 960, 1.0); add(B.bees1, 600, 0, 980, 1.04);
    add(s[1], 540, 1, 960, 1.0); add(B.solah1, 450, 1, 940, 1.04); add(B.tirpan, 640, 1, 940, 1.04); add(B.tirpan + 0.6, 540, 1, 960, 1.0);
    add(s[2], 540, 2, 940, 1.03); add(B.mazdoor, 540, 2, 960, 1.0); add(B.poore3, 540, 2, 920, 1.04);
    add(s[3], 540, 3, 960, 1.0); add(B.ek, 540, 3, 900, 1.05); add(B.kya, 540, 3, 960, 1.02);
    add(s[4], 450, 4, 900, 1.05); add(B.rajasthan, 560, 4, 960, 1.0); add(B.vahi, 540, 4, 920, 1.04);
    add(s[5], 540, 5, 900, 1.03); add(B.asli, 540, 5, 960, 1.0); add(B.y1648, 520, 5, 960, 1.04); add(B.bagh, 650, 5, 920, 1.04); add(B.paanch, 560, 5, 1000, 1.02);
    add(s[6], 540, 6, 960, 1.0); add(B.shahjahan, 540, 6, 900, 1.04); add(B.mumtaz, 540, 6, 980, 1.03);
    add(s[7], 540, 7, 960, 1.0); },
  // frame 1 = the surprising claim on a paper sheet (Bean pops up shocked); it tears open onto the Taj, closes again at the end (loop)
  hook: { tear: true, kicker: 'THE TAJ MAHAL TOOK', claim: ['22 years &', '~20,000 people!'], size: 112 },
  theme: 'HIS',
  loop: true,
  capAnchors: {
    1: [['Taj', 'ताज'], ['Mahal', 'महल'], ['took', 'लगे...'], ['twenty-two', 'बाईस'], ['years...', 'साल!'], ['and', 'और'], ['about', 'लगभग'], ['twenty', 'बीस'], ['thousand', 'हज़ार'], ['people!', 'लोग!']],
    2: [['Work', 'काम'], ['began', 'शुरू'], ['1631...', 'सोलह'], ['and', 'और'], ['finished', 'पूरा'], ['1653!', 'सोलह']],
    3: [['And', 'और'], ['about', 'लगभग'], ['twenty', 'बीस'], ['thousand', 'हज़ार'], ['workers', 'मज़दूरों'], ['and', 'और'], ['craftsmen', 'कारीगरों'], ['all', 'पूरे'], ['northern', 'उत्तर'], ['India.', 'भारत']],
    4: [['Twenty-two', 'बाईस'], ['years...', 'साल...'], ['twenty', 'बीस'], ['thousand', 'हज़ार'], ['people...', 'लोग...'], ['one', 'एक'], ['building!', 'इमारत'], ['baat', 'बात'], ['hai!', 'है!']],
    5: [['Its', 'इसका'], ['white', 'सफ़ेद'], ['marble', 'संगमरमर'], ['came', 'आया'], ['Makrana', 'मकराना'], ['same', 'वही'], ['marble', 'मार्बल,'], ['that', 'जो'], ['still', 'आज'], ['shines', 'चमकता']],
    6: [['But', 'लेकिन'], ['twist.', 'twist'], ['main', 'असली'], ['tomb', 'मकबरा'], ['1648...', 'सोलह'], ['gardens', 'बाग़'], ['and', 'और'], ['buildings', 'इमारतें,'], ['five', 'पाँच'], ['years!', 'साल']],
    7: [['And', 'और'], ['Shah', 'शाहजहाँ'], ['built', 'बनवाया...'], ['his', 'अपनी'], ['wife', 'पत्नी'], ['Mumtaz', 'मुमताज़'], ['Mahal.', 'महल']],
  },
  punches: B => [[B.ikattis, 0.03], [B.solah2, 0.025], [B.tirpan + 0.55, 0.04], [B.imarat, 0.05], [B.kya, 0.06], [B.twist, 0.04], [B.saal6, 0.03]],
  sounds: B => [[B.ikattis, 'stamp'], [B.tirpan + 0.55, 'stamp'], [B.aur2, 'scribble', { d: 1.8 }], [B.bees3, 'riffle'], [B.imarat, 'stamp'], [B.imarat, 'hit', { g: 0.8 }], [B.kya - 0.9, 'riser'], [B.kya, 'hit'], [B.kya, 'kyaburst'],
    [B.twist, 'hit', { g: 0.6 }], [B.asli, 'scribble', { d: 0.7 }], [B.saal6, 'stamp'], [B.uttar, 'scribble', { d: 0.8 }], [B.st[7], 'sting', { g: 0.6 }]],
  // collage blocks on the desk (far, soft focus) and out-of-focus scraps passing the lens (near; no SKY)
  blocks: [[820, 600, 520, 1100, 'TERRA', 0.12], [180, 1500, 460, 700, 'CREAM', -0.08], [40, 2700, 340, 1100, 'SKY', -0.06], [900, 3500, 420, 600, 'MUSTARD', 0.09],
    [860, 4600, 560, 1000, 'TERRA', 0.07], [50, 6300, 320, 1200, 'SKY', -0.05], [900, 8300, 480, 1100, 'CREAM', 0.1], [200, 9500, 420, 700, 'TERRA', -0.12], [880, 10600, 520, 1000, 'SKY', 0.08],
    [160, 12300, 500, 900, 'MUSTARD', -0.09], [900, 13600, 460, 900, 'TERRA', 0.07], [120, 14800, 420, 800, 'CREAM', -0.06]],
  near: [[-60, 900, 260, 520, 'TERRA', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [-80, 3900, 300, 480, 'CREAM', -0.25], [1150, 5200, 260, 560, 'MUSTARD', 0.18],
    [-70, 6700, 280, 600, 'CREAM', 0.12], [1140, 8000, 300, 520, 'TERRA', -0.2], [-60, 9300, 260, 560, 'MUSTARD', 0.22], [1150, 10700, 280, 480, 'CREAM', -0.12], [-80, 12000, 300, 600, 'TERRA', 0.16],
    [1140, 13400, 260, 520, 'MUSTARD', -0.18]],
  // cover (art-only frame, thumbnail "plain": true); Instagram grid crop keeps y 300–1600
  cover: c => VOX.coverCard(c, { claim: ['22 years.', '1 building.'], sub: '~20,000 WORKERS', bean: 'point',
    art: c => print(c, 'taj', 520, 960, 760, 0, 0, { style: 'torn', rot: -0.03, push: 0, s: 1, cap: CR_TAJ }) }),
});
function buildScenes() { return VOX.load(); }
