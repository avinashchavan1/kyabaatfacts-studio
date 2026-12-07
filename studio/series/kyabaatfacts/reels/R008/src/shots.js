// ===== R008 · Mohenjo-daro: 4,500 saal pehle dhaki hui naaliyaan (Itihaas Ke Raaz) — VOX CUT on the shared VOX kit (engine/art/vox.js) =====
// One continuous paper world: the camera glides station to station and never cuts. A cut-paper drain cross-section (street, cover slabs,
// brick channel, water) is the running device; real photos of Mohenjo-daro (and one honestly labelled Lothal drain) are taped prints.
// Every beat lands on a spoken word (timeline words from build_voice.py). Old kbAuto version: shots_kbauto_old.js.
const KB_SAFE = true;
const KB_MOTION = false;                                  // the kit has its own camera: no series camera / wipes / progress bar
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: 'ITIHAAS KE RAAZ', col: '#C47832' };
const { C: VC, SY, stp, pop, inn, smo, paper, strip, head, marker, doodle, ring, tape, credit, glyph, print, shadow, noShadow } = VOX;
const vxArrow = VOX.arrowTo;
const EARTH = '#7A5236', MUD = '#5B3A26', DARK = '#21170F', BRICK = '#C8704A', BRICK2 = '#8E4A2E';

// ---------- the drain device ----------
// brick courses inside a box (procedural, cheap)
function bricks(c, x0, y0, w, h, bw = 34, bh = 16) {
  c.save(); c.beginPath(); c.rect(x0, y0, w, h); c.clip(); c.fillStyle = BRICK; c.fillRect(x0, y0, w, h); c.strokeStyle = BRICK2; c.lineWidth = 2.5;
  for (let r = 0; r * bh < h; r++) { const yy = y0 + r * bh; c.beginPath(); c.moveTo(x0, yy); c.lineTo(x0 + w, yy); c.stroke();
    for (let k = -1; k * bw < w; k++) { const xx = x0 + k * bw + (r % 2 ? bw / 2 : 0); c.beginPath(); c.moveTo(xx, yy); c.lineTo(xx, yy + bh); c.stroke(); } }
  c.restore();
}
// cross-section of a covered street drain centred on (x, y = channel middle), width w.
//   coversAt: time the cover slabs drop in (null = already there); lift: { i, h, rot } raises one slab; pit: { x, p, sludge } a settling pit under the channel
function drain(c, x, y, w, T, { s = 1, coversAt = null, lift = null, pit = null, flow = 1, seed = 0, alpha = 1 } = {}) {
  if (s <= 0 || alpha <= 0) return; const cw = w * 0.72, cx0 = x - cw / 2, top = y - 62, bot = y + 58;
  c.save(); c.globalAlpha *= alpha; c.translate(x, y); c.scale(s, s); c.translate(-x, -y);
  paper(c, x, y + 40, w, 290, EARTH, { seed: 500 + seed, torn: 12, lift: 1.2 });                       // the earth
  paper(c, x, y - 92, w + 10, 22, '#6F655B', { seed: 510 + seed, lift: 0.8 });                          // the street surface
  if (pit && pit.p > 0) {   // settling pit: a deeper brick box under the channel
    const pw = 150, ph = 150 * pit.p; c.save(); shadow(c, 0.5); bricks(c, pit.x - pw / 2 - 16, bot - 4, pw + 32, ph + 16); noShadow(c); c.fillStyle = DARK; c.fillRect(pit.x - pw / 2, bot - 4, pw, ph);
    c.fillStyle = VC.SKY2; c.globalAlpha *= 0.85; c.fillRect(pit.x - pw / 2, bot - 4, pw, ph); c.restore();
    const n = Math.round((pit.sludge || 0) * 22), r = rng(31 + seed);   // sludge settles: blobs sink and pile up at the bottom
    for (let i = 0; i < 22; i++) { const ux = r(), uy = r(), ws = 10 + r() * 10; if (i >= n) continue; const fall = clamp(((pit.sludge || 0) * 22 - i) / 3);
      const px = pit.x - pw / 2 + 14 + ux * (pw - 28), py = lerp(y + 20, bot - 4 + ph - 10 - uy * 26, easeOut(fall));
      c.fillStyle = i % 3 ? MUD : '#3E2818'; c.beginPath(); c.ellipse(px, py, ws, ws * 0.6, 0, 0, 6.283); c.fill(); }
  }
  c.save(); shadow(c, 0.6); bricks(c, cx0 - 26, top, cw + 52, bot - top + 24); noShadow(c); c.restore();    // brick lining
  c.fillStyle = DARK; c.fillRect(cx0, top, cw, bot - top);                                              // the channel
  if (flow) { c.fillStyle = VC.SKY2; c.fillRect(cx0, y + 8, cw, bot - y - 8); c.strokeStyle = 'rgba(246,241,230,0.75)'; c.lineWidth = 5; c.lineCap = 'round';
    const t = stp(T); for (let k = 0; k < 9; k++) { const xx = cx0 + ((t * 110 * flow + k * cw / 9) % cw); c.beginPath(); c.moveTo(xx, y + 22); c.lineTo(Math.min(xx + 34, cx0 + cw), y + 22); c.stroke(); } }
  // cover slabs
  const n = 5, sw = (cw + 40) / n;
  for (let i = 0; i < n; i++) { const sx = cx0 - 20 + sw * (i + 0.5), sp = coversAt == null ? 1 : pop(T, coversAt + i * 0.1, 0.3); if (sp <= 0) continue;
    const L = lift && lift.i === i ? lift : null; c.save(); if (L) { c.translate(sx, top - 16 - L.h); c.rotate(L.rot || 0); c.translate(-sx, -(top - 16)); }
    paper(c, sx, top - 20, sw - 10, 40, '#F2DFB2', { seed: 520 + i + seed, s: sp, lift: L ? 1.2 + L.h / 80 : 0.8 }); c.restore(); }
  c.restore();
}
// a little cut-paper walker (not a real person: a paper figure)
function walker(c, x, y, h, T, s = 1) {
  if (s <= 0) return; const t = stp(T), sw = Math.sin(t * 9) * 0.45; c.save(); c.translate(x, y); c.scale(s * h / 200, s * h / 200); shadow(c, 0.8); c.fillStyle = VC.PAPER;
  [-1, 1].forEach(d => { c.save(); c.translate(0, -70); c.rotate(d * sw); c.fillRect(-9, 0, 18, 72); c.restore(); });
  c.beginPath(); c.roundRect(-26, -150, 52, 86, 18); c.fill(); c.beginPath(); c.arc(0, -176, 24, 0, 6.283); c.fill();
  c.save(); c.translate(0, -140); c.rotate(-sw * 0.8); c.fillRect(-7, 0, 14, 60); c.restore(); noShadow(c); c.restore();
}
// corbelled arch section (bricks stepping inward to close the roof), base centre (x, y), inner width iw, wall height wh
function corbel(c, x, y, iw, wh, s = 1) {
  if (s <= 0) return; c.save(); c.translate(x, y); c.scale(s, s); c.translate(-x, -y); const bw = 60, rows = 4, step = iw / 2 / (rows + 0.5);
  paper(c, x, y - wh / 2 - 70, iw + bw * 2 + 80, wh + 200, EARTH, { seed: 540, torn: 12, lift: 1.1 });
  c.save(); shadow(c, 0.6); bricks(c, x - iw / 2 - bw, y - wh, bw, wh); bricks(c, x + iw / 2, y - wh, bw, wh);
  for (let r = 0; r < rows; r++) { const yy = y - wh - (r + 1) * 30, inset = (r + 1) * step; bricks(c, x - iw / 2 - bw + inset - 8, yy, bw + 8, 30); bricks(c, x + iw / 2 - inset, yy, bw + 8, 30); }
  bricks(c, x - step, y - wh - (rows + 1) * 30, step * 2, 30); noShadow(c); c.restore(); c.restore();
}

// ---------- stations ----------
function st0(c, T, B) {   // "4,500 years ago... this city had covered drains!"
  const y = SY(0);
  // 4,500 lands digit by digit as it is said
  [['4', 250, B.four], [',', 365, B.five - 0.05], ['5', 470, B.five], ['0', 625, B.sau], ['0', 780, B.sau + 0.12]].forEach(([d, x, t], i) =>
    glyph(c, d, x, y + 520, d === ',' ? 160 : 230, i % 2 ? VC.MUSTARD : VC.PAPER, { font: 'Playfair', weight: 800, s: pop(T, t), rot: (i % 2 ? 0.05 : -0.04) }));
  strip(c, 'YEARS AGO', 530, y + 690, { s: pop(T, B.saal), col: VC.TERRA, ink: VC.PAPER, font: '800 46px Montserrat', ls: '6px', rot: -0.03 });
  // "this city": a row of cut-paper brick houses on the street; then the covered drain under it
  const tc = B.city;
  [[230, 150, 130], [400, 120, 170], [560, 170, 120], [740, 140, 160], [880, 110, 110]].forEach(([hx, hw, hh], i) => { const s = pop(T, tc + i * 0.07); if (s <= 0) return;
    paper(c, hx, y + 905 - hh / 2, hw, hh, i % 2 ? VC.CREAM : '#E2B98F', { seed: 300 + i, s, lift: 1 });
    c.save(); c.globalAlpha *= Math.min(1, s); c.fillStyle = DARK; c.fillRect(hx - 14, y + 905 - 46, 28, 46); c.restore(); });
  drain(c, 540, y + 1080, 980, T, { s: pop(T, B.city - 0.15, 0.4), coversAt: B.dhaki, flow: 1 });
  if (T > B.dhaki) ring(c, 540, y + 1000, 400, 48, inn(T, B.dhaki + 0.5, 0.5), VC.MUSTARD, 8);
  strip(c, 'COVERED DRAINS!', 540, y + 1215, { s: pop(T, B.naali1), col: VC.MUSTARD, font: '900 50px Montserrat', ls: '4px', rot: -0.03 });
}
function st1(c, T, B) {   // "This city is Mohenjo-daro! Baked-brick drains, covered on top!"
  const y = SY(1), t0 = B.st[1], tb = B.pakki, gone = inn(T, tb - 0.2, 0.35);
  // the city: a real street of Mohenjo-daro, then the name set in the world
  if (gone < 1) { const s = pop(T, B.naam - 0.6, 0.4) * (1 - gone);
    print(c, 'street', 320, y + 720 - gone * 200, 400, T, B.naam - 0.6, { rot: -0.04, focus: [0.4, 0.6], push: 0.16, s, cap: 'Mohenjo-daro · Saqib Qayyum · Wikimedia · CC BY-SA 3.0' });
    strip(c, 'THIS CITY', 780, y + 430, { s: pop(T, t0 + 0.3) * (1 - gone), col: VC.CREAM, font: '800 40px Montserrat', ls: '5px', rot: 0.04 });
    head(c, 'Mohenjo-', 790, y + 640, { size: 104, s: pop(T, B.mohen, 0.35), alpha: 1 - gone, rot: -0.03 });
    head(c, 'daro', 800, y + 760, { size: 120, italic: true, s: pop(T, B.mohen + 0.15, 0.35), alpha: 1 - gone, rot: -0.03 });
    c.save(); c.globalAlpha *= 1 - gone; marker(c, 660, y + 785, 290, 22, VC.TERRA, inn(T, B.mohen + 0.5, 0.4), 14); c.restore();
    strip(c, '4,500 YEARS OLD', 790, y + 900, { s: pop(T, B.mohen + 0.8) * (1 - gone), col: VC.MUSTARD, font: '800 34px Montserrat', ls: '3px', rot: 0.03 }); }
  if (T < tb - 0.25) return;
  // baked-brick drains: the real drain (Lothal, same civilisation; labelled honestly)
  const pr = print(c, 'lothal', 540, y + 640, 600, T, tb, { rot: 0.03, focus: [0.62, 0.7], push: 0.14, s: pop(T, tb, 0.4), cap: 'Indus drain at Lothal, Gujarat · Emmanuel Dyan / Flickr · CC BY 2.0' });
  strip(c, 'SAME CIVILISATION: LOTHAL', 470, y + 420, { s: pop(T, tb + 0.35), col: VC.CREAM, font: '800 30px Montserrat', ls: '3px', rot: -0.04 });
  if (pr) { ring(c, 600, y + 700, 55, 130, inn(T, B.eent, 0.5), VC.TERRA, 8);
    strip(c, 'BAKED BRICK', 310, y + 800, { s: pop(T, B.eent), col: VC.TERRA, ink: VC.PAPER, font: '800 36px Montserrat', ls: '3px', rot: -0.06 });
    vxArrow(c, 400, y + 770, 535, y + 730, inn(T, B.eent + 0.25, 0.4), VC.TERRA, 7); }
  // ... covered on top: the slabs drop onto the section below
  drain(c, 540, y + 1060, 720, T, { s: pop(T, B.upar - 0.1, 0.35), coversAt: B.dhaki2, flow: 1, seed: 1 });
  strip(c, 'COVERED ON TOP', 540, y + 1225, { s: pop(T, B.dhaki2 + 0.4), col: VC.MUSTARD, font: '800 38px Montserrat', ls: '4px', rot: 0.02 });
  VOX.buddy(c, 905, y + 1080, 0.58, T, { pose: 'point', at: tb + 0.45, out: B.upar - 0.25, target: [640, y + 730], look: [620, y + 700], seed: 6 });
}
function st2(c, T, B) {   // "And for cleaning? Lift the cover, clear it out, put it back!"
  const y = SY(2), t0 = B.st[2];
  head(c, 'And cleaning?', 540, y + 420, { size: 96, italic: true, s: pop(T, B.safai, 0.35), rot: -0.02 });
  marker(c, 300, y + 440, 480, 18, VC.TERRA, inn(T, B.safai + 0.4, 0.4), 21);
  // checklist card: each step ticks as it is said
  const sC = pop(T, B.dhakkan - 0.2, 0.4);
  if (sC > 0) { paper(c, 330, y + 640, 440, 270, VC.PAPER, { rot: -0.03, seed: 61, s: sC, lift: 1.2 }); tape(c, 330, y + 510, 0.06, 130);
    c.save(); c.translate(330, y + 640); c.rotate(-0.03); c.scale(sC, sC); c.font = '800 34px Montserrat'; c.textAlign = 'left'; c.textBaseline = 'middle';
    [['1  LIFT THE COVER', B.dhakkan], ['2  CLEAR IT OUT', B.kachra], ['3  PUT IT BACK', B.wapas]].forEach(([l, t], i) => { const on = T > t; c.fillStyle = on ? VC.INK : 'rgba(20,24,35,0.3)'; c.fillText(l, -190, -80 + i * 80);
      if (on) { const p = inn(T, t, 0.3); c.strokeStyle = VC.TERRA; c.lineWidth = 9; c.lineCap = 'round'; c.beginPath(); c.moveTo(150, -80 + i * 80); c.lineTo(150 + 14 * Math.min(1, p * 2), -64 + i * 80); if (p > 0.5) c.lineTo(150 + 14 + 26 * (p - 0.5) * 2, -104 + i * 80); c.stroke(); } });
    c.restore(); }
  // the drain: cover 3 lifts (उठाओ), sludge comes out (निकालो), cover goes back (रखो)
  const up = inn(T, B.uthao - 0.15, 0.4) * (1 - inn(T, B.rakho - 0.25, 0.25));
  drain(c, 540, y + 1010, 900, T, { s: pop(T, t0 + 0.2, 0.4), lift: { i: 3, h: 170 * up, rot: 0.35 * up }, flow: 1, seed: 2 });
  if (T > B.kachra && T < B.rakho) { const r = rng(12);   // clumps fly out of the open drain and land on the street beside it
    for (let i = 0; i < 6; i++) { const t = B.kachra + i * 0.18, k = clamp((stp(T) - t) / 0.5); if (k <= 0) continue; const tx = 820 + r() * 120, ty = y + 905 - r() * 20;
      const px = lerp(706, tx, k), py = lerp(y + 990, ty, k) - Math.sin(k * Math.PI) * 160; paper(c, px, py, 34 + r() * 16, 22 + r() * 8, MUD, { seed: 700 + i, rot: r() * 2, lift: 0.6 }); } }
  if (T >= B.rakho) { const r = rng(12); for (let i = 0; i < 6; i++) { r(); r(); paper(c, 820 + (i * 23 % 120), y + 900 - (i % 3) * 8, 38, 24, MUD, { seed: 700 + i, rot: i, lift: 0.6, alpha: 1 - inn(T, B.st[3] - 0.6, 0.4) }); } }
  strip(c, 'CLEAN!', 700, y + 1215, { s: pop(T, B.rakho + 0.2), col: VC.MUSTARD, font: '900 46px Montserrat', ls: '5px', rot: -0.04 });
}
function st3(c, T, B) {   // "Water from the houses' bathing floors went straight into the street drain. And pits along the way let the sludge settle!"
  const y = SY(3), t0 = B.st[3];
  // a house with a bathing floor
  const sH = pop(T, B.ghar, 0.4);
  if (sH > 0) { paper(c, 300, y + 640, 360, 300, '#E2B98F', { seed: 81, s: sH, lift: 1.2 });
    c.save(); c.translate(300, y + 640); c.scale(sH, sH); shadow(c, 1); c.fillStyle = VC.TERRA2; c.beginPath(); c.moveTo(-200, -150); c.lineTo(0, -270); c.lineTo(200, -150); c.closePath(); c.fill(); noShadow(c);
    c.fillStyle = DARK; c.fillRect(70, 10, 70, 140); c.restore(); }
  const sF = pop(T, B.nahane, 0.35);
  if (sF > 0) { paper(c, 250, y + 760, 180, 34, VC.SKY, { seed: 82, s: sF, lift: 0.9 }); strip(c, 'BATHING FLOOR', 250, y + 440, { s: pop(T, B.nahane + 0.1), col: VC.CREAM, font: '800 32px Montserrat', ls: '3px', rot: -0.04 });
    vxArrow(c, 250, y + 470, 250, y + 730, inn(T, B.nahane + 0.3, 0.4), VC.CREAM, 6); }
  // water drops from the floor, then the pipe draws itself down to the street drain
  if (T > B.paani && T < B.st[4]) { for (let i = 0; i < 4; i++) { const k = ((stp(T) - B.paani) * 1.4 + i / 4) % 1; c.save(); c.fillStyle = VC.SKY2; c.globalAlpha *= 0.9; c.beginPath(); c.arc(330, y + 790 + k * 120, 9, 0, 6.283); c.fill(); c.restore(); } }
  const pipe = [[330, y + 780], [330, y + 880], [420, y + 935], [420, y + 990]];
  doodle(c, pipe, inn(T, B.seedha, 0.7), VC.SKY2, 20);
  drain(c, 560, y + 1060, 900, T, { s: pop(T, B.seedha - 0.2, 0.4), flow: 1 + inn(T, B.naali4, 0.4), seed: 3, pit: { x: 790, p: inn(T, B.bane, 0.6), sludge: clamp((stp(T) - B.kachra4) / 1.6) } });
  strip(c, 'STREET DRAIN', 720, y + 830, { s: pop(T, B.sadak), col: VC.MUSTARD, font: '800 40px Montserrat', ls: '4px', rot: 0.03 });
  // नाली: the house water lands in the channel (ring + splash), the flow speeds up
  ring(c, 560, y + 1080, 340, 50, inn(T, B.naali4, 0.5), VC.MUSTARD, 8);
  if (T > B.naali4 && T < B.naali4 + 0.6) { const k = (stp(T) - B.naali4) / 0.6; c.save(); c.globalAlpha *= 1 - k; c.fillStyle = VC.PAPER;
    for (let i = 0; i < 5; i++) { const a = -2.6 + i * 0.35; c.beginPath(); c.arc(420 + Math.cos(a) * 70 * k, y + 1070 + Math.sin(a) * 60 * k, 7, 0, 6.283); c.fill(); } c.restore(); }
  // बीच: a dashed outline marks the spot under the channel, then the pit is built (बने) and labelled (गड्ढे)
  if (T > B.beech) { const p = inn(T, B.beech, 0.4) * (1 - inn(T, B.gaddhe, 0.3)), yt = y + 1114, yb = y + 1250;
    c.save(); c.setLineDash([14, 12]); doodle(c, [[715, yt], [715, yb], [865, yb], [865, yt]], p, VC.MUSTARD, 7); c.restore(); }
  VOX.buddy(c, 175, y + 895, 0.45, T, { pose: 'point', at: B.aur4, out: B.baith - 0.2, target: [790, y + 1180], look: [790, y + 1150], seed: 8 });
  if (T > B.gaddhe) { strip(c, 'SETTLING PIT', 780, y + 700, { s: pop(T, B.gaddhe), col: VC.TERRA, ink: VC.PAPER, font: '800 38px Montserrat', ls: '4px', rot: -0.04 });
    vxArrow(c, 880, y + 730, 870, y + 1120, inn(T, B.gaddhe + 0.25, 0.5), VC.TERRA, 7); }
  strip(c, 'SLUDGE SINKS', 560, y + 1240, { s: pop(T, B.baith), col: VC.CREAM, font: '800 36px Montserrat', ls: '4px', rot: 0.02 });
}
function st4(c, T, B) {   // "So 4,500 years ago... a full smart-city plan! Kya baat hai!"
  const y = SY(4), t0 = B.st[4], tk = B.kya;
  // '4,500 years ago' set word by word as it is said (चार · साल · पहले)
  { c.save(); c.font = '800 84px Playfair'; const parts = [['4,500 ', B.chaar5], ['years ', B.saal5], ['ago', B.pehle5]], ws = parts.map(([t]) => c.measureText(t).width); c.restore();
    let x0 = 540 - ws.reduce((a, b) => a + b, 0) / 2; parts.forEach(([t, tt], i) => { head(c, t.trim(), x0, y + 430, { size: 84, s: pop(T, tt, 0.35), rot: -0.02, align: 'left' }); x0 += ws[i]; }); }
  // a city plan on blue paper: blocks, streets, and the drain network drawn along every street
  const sP = pop(T, B.st[4] + 0.5, 0.4), px = 540, py = y + 860, pw = 760, ph = 560;
  if (sP > 0) { paper(c, px, py, pw, ph, VC.SKY, { rot: 0.02, seed: 91, s: sP, lift: 1.3, crease: true });
    c.save(); c.translate(px, py); c.rotate(0.02); c.scale(sP, sP);
    // the street grid draws in the moment the sheet lands
    const gl = 'rgba(246,241,230,0.6)', g0 = B.st[4] + 0.6;
    [[[-370, -85], [370, -85]], [[-370, 75], [370, 75]]].forEach((pts, k) => doodle(c, pts, inn(T, g0 + k * 0.12, 0.4), gl, 22));
    [-155, 25, 205].forEach((gx, k) => doodle(c, [[gx, -270], [gx, 270]], inn(T, g0 + 0.25 + k * 0.1, 0.35), gl, 22));
    const cols = [-300, -120, 60, 240], rows = [-200, -40, 120], rowAt = [B.hazar5, B.paanch5, B.sau5];   // one row of houses per number word
    rows.forEach((ry, j) => cols.forEach((cx, i) => { const s = pop(T, rowAt[j] + i * 0.06, 0.3); if (s <= 0) return; c.save(); c.translate(cx + 60, ry + 50); c.scale(s, s); c.fillStyle = (i + j) % 3 ? VC.CREAM : '#E2B98F'; shadow(c, 0.5); c.fillRect(-60, -50, 130, 110); noShadow(c); c.restore(); }));
    c.restore();
    const L = (pts, t, d) => doodle(c, pts.map(([u, v]) => [px + u, py + v]), inn(T, t, d), VC.TERRA, 9);
    // पूरा: a mustard frame runs round the whole plan
    doodle(c, [[px - 375, py - 275], [px + 375, py - 265], [px + 370, py + 285], [px - 380, py + 275], [px - 375, py - 275]], inn(T, B.poora, 0.5), VC.MUSTARD, 10);
    L([[-340, -85], [340, -85]], B.smart, 0.5); L([[-340, 75], [340, 75]], B.smart + 0.25, 0.5); L([[-155, -250], [-155, 250]], B.city5, 0.4); L([[25, -250], [25, 250]], B.city5 + 0.2, 0.4); L([[205, -250], [205, 250]], B.city5 + 0.4, 0.4); }
  strip(c, 'COVERED DRAINS', 330, y + 1120, { s: pop(T, B.smart + 0.4), col: VC.TERRA, ink: VC.PAPER, font: '800 32px Montserrat', ls: '3px', rot: -0.04 });
  strip(c, 'SMART CITY PLAN!', 540, y + 620 - 40, { s: pop(T, B.plan) * (T < tk ? 1 : 0), col: VC.MUSTARD, font: '900 54px Montserrat', ls: '3px', rot: -0.03 });
  // Kya baat hai! — paper sunburst + confetti, Bean cheers
  if (T > tk - 0.05) { const a = inn(T, tk, 0.25) * (1 - inn(T, B.st[5] - 0.3, 0.6)); c.save(); c.globalAlpha = a; c.translate(540, y + 900); c.rotate(stp(T) * 0.25);
    for (let i = 0; i < 18; i++) { c.fillStyle = i % 2 ? VC.MUSTARD : VC.TERRA; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1500, (i / 18) * Math.PI * 2, ((i + 1) / 18) * Math.PI * 2); c.closePath(); c.fill(); }
    c.restore();
    strip(c, 'Kya baat hai!', 540, y + 820, { font: 'italic 800 110px PlayfairI, Playfair', col: VC.PAPER, ink: VC.INK, s: pop(T, tk + 0.05, 0.3), rot: -0.04, padX: 50, padY: 30, ls: '0px' });
    const r = rng(9); for (let i = 0; i < 40; i++) { const x = r() * W, sp = 300 + r() * 500, yy = y + 200 + ((stp(T) - tk) * sp + r() * 600) % 1500, col = [VC.PAPER, VC.SKY, VC.TERRA2, VC.CREAM][i % 4];
      if (T > tk) paper(c, x, yy, 26 + r() * 20, 14 + r() * 10, col, { rot: r() * 6 + stp(T) * (r() - 0.5) * 4, seed: 100 + i, lift: 0.4 }); } }
  VOX.buddy(c, 540, y + 1110, 0.8, T, { pose: 'cheer', at: tk + 0.1, out: B.st[5] - 0.3, look: [540, y + 820], seed: 2 });
}
function st5(c, T, B) {   // "And one drain was so big a person could walk inside it! By the way, Mohenjo-daro is in Sindh, Pakistan today."
  const y = SY(5), t0 = B.st[5], tb = B.by, out = 1 - inn(T, tb - 0.15, 0.35);
  if (out > 0) { c.save(); c.globalAlpha *= out;
    // the Great Bath, then its brick channel (a real photo) with the arched opening ringed
    const g1 = inn(T, B.badi - 0.1, 0.35);
    print(c, 'bath', 540 - g1 * 120, y + 560 - g1 * 40, 600 - g1 * 140, T, t0 + 0.2, { rot: -0.03, focus: [0.4, 0.6], push: 0.12, s: pop(T, t0 + 0.2, 0.4), cap: g1 > 0.05 ? '' : 'Great Bath, Mohenjo-daro · Soban · Wikimedia · CC BY-SA 3.0' });
    strip(c, 'ONE DRAIN AT THE GREAT BATH', 560, y + 375, { s: pop(T, B.naali6), col: VC.CREAM, font: '800 30px Montserrat', ls: '3px', rot: -0.02 });
    if (T > B.badi - 0.1) { print(c, 'canal', 650, y + 760, 470, T, B.badi, { style: 'torn', rot: 0.04, focus: [0.3, 0.25], push: 0.18, s: pop(T, B.badi, 0.4), cap: 'Quratulain · Wikimedia · CC BY-SA 3.0' });
      ring(c, 540, y + 600, 85, 90, inn(T, B.badi + 0.6, 0.5), VC.MUSTARD, 8);
      credit(c, 'Great Bath: Soban', 235, y + 768, inn(T, B.badi)); credit(c, 'Wikimedia · CC BY-SA 3.0', 235, y + 794, inn(T, B.badi)); }
    // how big? a cut-paper corbelled drain with a paper walker inside it
    const sA = pop(T, B.aadmi - 0.3, 0.4);
    if (sA > 0) { corbel(c, 230, y + 1150, 170, 170, sA); walker(c, 200 + 40 * smo(T, B.chal, 1.2), y + 1150, 190, T, pop(T, B.aadmi, 0.35)); }
    strip(c, 'BIG ENOUGH TO WALK IN!', 610, y + 1190, { s: pop(T, B.chal), col: VC.MUSTARD, font: '900 38px Montserrat', ls: '2px', rot: -0.03 });
    VOX.buddy(c, 935, y + 1175, 0.55, T, { pose: 'shock', at: B.badi + 0.2, out: B.chal - 0.3, look: [560, y + 600], seed: 3 });
    c.restore(); }
  if (T < tb - 0.1) return;
  // today: Sindh, Pakistan (no map: a strip and the real street)
  print(c, 'street', 540, y + 650, 430, T, B.mohen6, { rot: 0.035, focus: [0.45, 0.55], push: 0.14, s: pop(T, B.mohen6 - 0.1, 0.4), cap: 'Mohenjo-daro today · Saqib Qayyum · Wikimedia · CC BY-SA 3.0' });
  strip(c, 'TODAY', 300, y + 420, { s: pop(T, B.aaj), col: VC.CREAM, font: '800 40px Montserrat', ls: '6px', rot: -0.06 });
  head(c, 'Sindh, Pakistan', 540, y + 1130, { size: 96, s: pop(T, B.pak, 0.35), rot: -0.02 });
  marker(c, 220, y + 1150, 640, 20, VC.TERRA, inn(T, B.sindh, 0.5), 33);
}
function st6(c, T, B) { VOX.endCard(c, T, SY(6), B.st[6]); }   // end card: Bean holds up FOLLOW / SUBSCRIBE
const STATIONS = [st0, st1, st2, st3, st4, st5, st6];

const SHOTS = VOX.reel({
  photos: { lothal: 'proof_lothal.jpg', street: 'proof_street.jpg', bath: 'proof_bath.jpg', canal: 'proof_canal.jpg' },
  tagText: 'KYA BAAT FACTS',
  // every cue is a SPOKEN WORD (timeline words from build_voice.py): the art lands when Bunty says it
  beats: () => { const w = VOX.word; return {
    four: w(1, 'चार'), five: w(1, 'पाँच'), sau: w(1, 'सौ'), saal: w(1, 'साल'), city: w(1, 'शहर'), dhaki: w(1, 'ढकी'), naali1: w(1, 'नालियाँ'),
    naam: w(2, 'नाम'), mohen: w(2, 'मोहनजोदड़ो'), pakki: w(2, 'पक्की'), eent: w(2, 'ईंटों'), upar: w(2, 'ऊपर'), dhaki2: w(2, 'ढकी'),
    safai: w(3, 'सफ़ाई'), dhakkan: w(3, 'ढक्कन'), uthao: w(3, 'उठाओ'), kachra: w(3, 'कचरा'), wapas: w(3, 'वापस'), rakho: w(3, 'रखो'),
    ghar: w(4, 'घरों'), nahane: w(4, 'नहाने'), paani: w(4, 'पानी'), seedha: w(4, 'सीधा'), sadak: w(4, 'सड़क'), gaddhe: w(4, 'गड्ढे'), kachra4: w(4, 'कचरा'), baith: w(4, 'बैठ'),
    naali4: w(4, 'नाली'), aur4: w(4, 'और'), beech: w(4, 'बीच'), bane: w(4, 'बने'),
    chaar5: w(5, 'चार'), hazar5: w(5, 'हज़ार'), paanch5: w(5, 'पाँच'), sau5: w(5, 'सौ'), saal5: w(5, 'साल'), pehle5: w(5, 'पहले'), poora: w(5, 'पूरा'), smart: w(5, 'smart'), city5: w(5, 'city'), plan: w(5, 'plan'), kya: w(5, 'क्या'),
    naali6: w(6, 'नाली'), badi: w(6, 'बड़ी'), aadmi: w(6, 'आदमी'), chal: w(6, 'चल'), by: w(6, 'वैसे'), mohen6: w(6, 'मोहनजोदड़ो'), aaj: w(6, 'आज'), pak: w(6, 'पाकिस्तान'), sindh: w(6, 'सिंध') }; },
  stations: STATIONS,
  // camera push-ins: [time, x, station, y at frame centre (station-relative), zoom]; zooms grow from just above the captions
  focus: (B, add) => { const s = B.st;
    add(s[0], 540, 0, 960, 1.0); add(B.city, 540, 0, 960, 1.03); add(B.dhaki, 540, 0, 990, 1.06);
    add(s[1], 560, 1, 960, 1.02); add(B.mohen, 600, 1, 940, 1.05); add(B.pakki, 540, 1, 960, 1.0); add(B.eent, 560, 1, 900, 1.06); add(B.upar, 540, 1, 980, 1.02);
    add(s[2], 540, 2, 960, 1.0); add(B.uthao, 570, 2, 960, 1.04); add(B.rakho, 560, 2, 960, 1.02);
    add(s[3], 460, 3, 960, 1.03); add(B.seedha, 540, 3, 960, 1.0); add(B.gaddhe, 580, 3, 960, 1.03); add(B.baith, 560, 3, 980, 1.05);
    add(s[4], 540, 4, 960, 1.0); add(B.smart, 540, 4, 900, 1.05); add(B.kya, 540, 4, 960, 1.04);
    add(s[5], 540, 5, 960, 1.0); add(B.badi, 600, 5, 900, 1.05); add(B.aadmi, 500, 5, 980, 1.03); add(B.by, 540, 5, 960, 1.0); add(B.pak, 540, 5, 980, 1.04);
    add(s[6], 540, 6, 960, 1.0); },
  // frame 1 = the surprising claim on a paper sheet (Bean pops up shocked); it tears open onto the city, and closes again at the end (loop)
  hook: { tear: true, kicker: '4,500 YEARS AGO', claim: ['This city had', 'covered drains!'], size: 120 },
  theme: 'HIS',
  loop: true,
  capKeys: ['mohenjodaro'],
  capAnchors: {
    1: [['Four', 'चार'], ['thousand', 'हज़ार'], ['years', 'साल'], ['ago...', 'पहले...'], ['this', 'इस'], ['city', 'शहर'], ['covered', 'ढकी'], ['drains!', 'नालियाँ']],
    2: [['This', 'इस'], ['city', 'शहर'], ['Mohenjo-daro!', 'मोहनजोदड़ो!'], ['Baked-brick', 'पक्की'], ['drains,', 'नालियाँ,'], ['covered', 'ऊपर']],
    3: [['And', 'और'], ['cleaning?', 'सफ़ाई'], ['Lift', 'ढक्कन'], ['clear', 'कचरा'], ['put', 'वापस'], ['back!', 'रखो!']],
    4: [['Water', 'घरों'], ['bathing', 'नहाने'], ['straight', 'सीधा'], ['street', 'सड़क'], ['drain.', 'नाली'], ['And', 'और'], ['pits', 'गड्ढे,'], ['sludge', 'कचरा'], ['settle!', 'बैठ']],
    5: [['So', 'यानी'], ['four', 'चार'], ['years', 'साल'], ['ago...', 'पहले...'], ['full', 'पूरा'], ['smart-city', 'smart'], ['plan!', 'plan!'], ['Kya', 'क्या'], ['baat', 'बात'], ['hai!', 'है!']],
    6: [['And', 'और'], ['drain', 'नाली'], ['big', 'बड़ी'], ['person', 'आदमी'], ['walk', 'चल'], ['By', 'वैसे'], ['Mohenjo-daro', 'मोहनजोदड़ो'], ['Sindh,', 'पाकिस्तान']],
  },
  punches: B => [[B.dhaki + 0.3, 0.04], [B.rakho, 0.05], [B.kya, 0.06], [B.chal, 0.03]],
  sounds: B => [[B.dhaki, 'stamp', { g: 0.6 }], [B.uthao - 0.1, 'paper'], [B.rakho, 'stamp'], [B.rakho, 'hit', { g: 0.7 }], [B.seedha, 'scribble', { d: 0.7 }],
    [B.naali4, 'paper', { g: 0.5 }], [B.bane, 'paper', { g: 0.5 }], [B.st[4] + 0.6, 'scribble', { d: 0.6, g: 0.5 }], [B.hazar5, 'paper', { g: 0.5 }], [B.poora, 'marker', { g: 0.5 }], [B.smart, 'scribble', { d: 1.4 }], [B.kya - 0.9, 'riser'], [B.kya, 'hit'], [B.kya, 'kyaburst'], [B.badi, 'riffle'], [B.st[6], 'sting', { g: 0.6 }]],
  // collage blocks on the desk (far, soft focus) and out-of-focus scraps passing the lens (near; no SKY)
  blocks: [[820, 600, 520, 1100, 'TERRA', 0.12], [180, 1500, 460, 700, 'CREAM', -0.08], [40, 2700, 340, 1100, 'SKY', -0.06], [900, 3500, 420, 600, 'MUSTARD', 0.09],
    [860, 4600, 560, 1000, 'TERRA', 0.07], [50, 6300, 320, 1200, 'SKY', -0.05], [900, 8300, 480, 1100, 'CREAM', 0.1], [200, 9500, 420, 700, 'TERRA', -0.12], [880, 10600, 520, 1000, 'SKY', 0.08], [160, 12300, 500, 900, 'MUSTARD', -0.09]],
  near: [[-60, 900, 260, 520, 'TERRA', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [-80, 3900, 300, 480, 'CREAM', -0.25], [1150, 5200, 260, 560, 'MUSTARD', 0.18],
    [-70, 6700, 280, 600, 'CREAM', 0.12], [1140, 8000, 300, 520, 'TERRA', -0.2], [-60, 9300, 260, 560, 'MUSTARD', 0.22], [1150, 10700, 280, 480, 'CREAM', -0.12], [-80, 12000, 300, 600, 'TERRA', 0.16]],
  // cover (art-only frame, thumbnail "plain": true); Instagram grid crop = centre 1080 x 1440, so words stay between y 300 and 1600
  cover: c => VOX.coverCard(c, { claim: ['4,500 years', 'old drains!'], sub: 'MOHENJO-DARO', bean: 'point',
    art: c => print(c, 'canal', 450, 1040, 520, 1, 0, { rot: -0.04, focus: [0.3, 0.3], push: 0, cap: 'Great Bath channel · Quratulain · Wikimedia · CC BY-SA 3.0' }) }),
});
function buildScenes() { return VOX.load(); }
