// ===== R022 · Mawsynram: duniya ki sabse geeli jagah (Duniya Ke Record) — VOX CUT on the shared VOX kit (engine/art/vox.js) =====
// One continuous paper world: the camera glides down the desk station to station and never cuts. Every beat lands on the spoken word
// (timeline words from build_voice.py). Facts exactly as script.json says them (WMO 11,872 mm average, title disputed).
// Real visuals: all six proof photos as taped / torn prints, three NASA clips playing inside prints (look-alikes labelled MILTA-JULTA).
// The old kbAuto version is kept as shots_kbauto_old.js.
const KB_SAFE = true;
const KB_MOTION = false;                                  // the kit has its own camera: no series camera / wipes / progress bar
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: 'DUNIYA KE RECORD', col: '#B8860B' };
const { C: VC, SY, stp, pop, inn, smo, paper, strip, head, marker, doodle, ring, tape, credit, glyph, print, shadow, noShadow } = VOX;
const vxArrow = VOX.arrowTo;
const WATER = '#3B8FD0', WATER2 = '#2A6FA8';

// ---------- small cut-paper pieces for this reel ----------
function shape(c, pts, col, lift = 1) {   // a filled polygon with a paper look
  const P = new Path2D(); pts.forEach(([x, y], i) => (i ? P.lineTo(x, y) : P.moveTo(x, y))); P.closePath();
  c.save(); shadow(c, lift); c.fillStyle = col; c.fill(P); noShadow(c);
  c.save(); c.clip(P); c.globalAlpha = 0.45; c.globalCompositeOperation = 'multiply'; c.drawImage(VOX.texture(), -600, -600, 1200, 1200); c.restore();
  c.strokeStyle = 'rgba(255,255,255,0.35)'; c.lineWidth = 3; c.stroke(P); c.restore();
}
function cloud(c, x, y, sc, s = 1, col = VC.CREAM) {   // a cut-paper cloud (union of circles)
  if (s <= 0) return; const a = VOX.air(s); c.save(); c.translate(x + Math.sin(stp(now_()) * 0.9 + x) * 6, y - a * 40); c.scale(sc * s, sc * s);
  const P = new Path2D(); [[-90, 10, 60], [-30, -30, 75], [45, -15, 65], [100, 15, 48], [0, 25, 70]].forEach(([px, py, r]) => { P.moveTo(px + r, py); P.arc(px, py, r, 0, 6.283); });
  c.save(); shadow(c, 1.2); c.fillStyle = col; c.fill(P); noShadow(c); c.clip(P); c.globalAlpha = 0.4; c.globalCompositeOperation = 'multiply'; c.drawImage(VOX.texture(), -200, -200, 400, 400); c.restore(); c.restore();
}
const now_ = () => (typeof NOW_T !== 'undefined' ? NOW_T : 0);
// paper raindrops falling in a box (12 fps steps); k = density 0..1
function rain(c, x0, x1, y0, y1, T, n, seed, k = 1, col = VC.SKY) {
  if (k <= 0) return; const r = rng(seed), t = stp(T), H_ = y1 - y0;
  c.save(); c.globalAlpha *= Math.min(1, k);
  for (let i = 0; i < n; i++) { const x = x0 + r() * (x1 - x0), sp = 700 + r() * 500, ph = r() * H_, yy = y0 + ((t * sp + ph) % H_);
    if (i / n > k) continue; c.save(); c.translate(x - (yy - y0) * 0.12, yy); c.rotate(0.12); c.fillStyle = col; c.beginPath(); c.moveTo(0, -18); c.quadraticCurveTo(8, 0, 0, 8); c.quadraticCurveTo(-8, 0, 0, -18); c.fill(); c.restore(); }
  c.restore();
}
// a rain gauge: a cream paper tube with a ruler; water (metres) rises with a wavy top
function gauge(c, x, y, w, h, maxM, level, T, { s = 1, every = 1, labelEvery = 3, unit = 'm', seed = 51 } = {}) {
  if (s <= 0) return; c.save(); c.translate(x, y); c.scale(s, s);
  paper(c, 0, 0, w + 26, h + 26, VC.PAPER, { seed, lift: 1.3 });
  const top = -h / 2, bot = h / 2, lv = bot - h * clamp(level / maxM);
  c.save(); c.beginPath(); c.rect(-w / 2, top, w, h); c.clip();
  if (level > 0) { c.fillStyle = WATER; c.beginPath(); c.moveTo(-w / 2 - 5, bot + 5); for (let px = -w / 2 - 5; px <= w / 2 + 5; px += 6) c.lineTo(px, lv + Math.sin(px * 0.09 + stp(T) * 9) * 6); c.lineTo(w / 2 + 5, bot + 5); c.closePath(); c.fill();
    c.globalAlpha = 0.35; c.fillStyle = '#fff'; c.fillRect(-w / 2 + 10, lv + 8, 10, bot - lv); c.globalAlpha = 1; }
  c.restore();
  c.strokeStyle = VC.INK; c.lineWidth = 3; c.font = '800 24px Montserrat'; c.fillStyle = VC.INK; c.textAlign = 'right'; c.textBaseline = 'middle';
  for (let m = every; m <= maxM + 1e-6; m += every) { const ty = bot - h * m / maxM, big = Math.abs(m / labelEvery - Math.round(m / labelEvery)) < 1e-6;
    c.beginPath(); c.moveTo(-w / 2, ty); c.lineTo(-w / 2 + (big ? 30 : 16), ty); c.stroke(); if (big) c.fillText(`${m} ${unit}`, -w / 2 - 18, ty); }
  c.restore();
}
// a paper building with storeys; water rises in front of it (metres; 3 m a storey)
function building(c, x, gy, sh, n, level, T, { s = 1 } = {}) {
  if (s <= 0) return; const bw = 300, bh = sh * n;
  c.save(); c.translate(x, gy); c.scale(1, s); c.translate(-x, -gy);
  paper(c, x, gy - bh / 2, bw, bh, VC.TERRA, { seed: 81, lift: 1.2 });
  shape(c, [[x - bw / 2 - 20, gy - bh], [x, gy - bh - 70], [x + bw / 2 + 20, gy - bh]], VC.TERRA2, 1);
  for (let f = 0; f < n; f++) { const fy = gy - sh * (f + 0.5); [-1, 0, 1].forEach(k => { c.fillStyle = VC.CREAM; c.fillRect(x + k * 90 - 28, fy - 36, 56, 72); c.fillStyle = 'rgba(20,24,35,0.25)'; c.fillRect(x + k * 90 - 2, fy - 36, 4, 72); });
    c.strokeStyle = 'rgba(20,24,35,0.3)'; c.lineWidth = 3; c.beginPath(); c.moveTo(x - bw / 2, gy - sh * f); c.lineTo(x + bw / 2, gy - sh * f); c.stroke(); }
  c.restore();
  if (level > 0) { const lv = gy - level / 3 * sh; c.save(); c.globalAlpha = 0.78; c.fillStyle = WATER; c.beginPath(); c.moveTo(x - 330, gy + 30);
    for (let px = -330; px <= 330; px += 8) c.lineTo(x + px, lv + Math.sin(px * 0.05 + stp(T) * 7) * 8); c.lineTo(x + 330, gy + 30); c.closePath(); c.fill();
    c.globalAlpha = 0.5; c.strokeStyle = '#DDEFFA'; c.lineWidth = 5; c.beginPath(); for (let px = -330; px <= 330; px += 8) c.lineTo(x + px, lv + Math.sin(px * 0.05 + stp(T) * 7) * 8); c.stroke(); c.restore(); }
}
// a calendar page: band (month), big day, year
function calendar(c, x, y, T, tDay, tMonth, tYear, { s = 1, rot = -0.05 } = {}) {
  const sp = pop(T, tDay, 0.4) * s; if (sp <= 0) return;
  paper(c, x, y, 300, 330, VC.PAPER, { rot, seed: 91, s: sp, lift: 1.3 });
  c.save(); c.translate(x, y - VOX.air(sp) * 46); c.rotate(rot); c.scale(sp, sp); c.textAlign = 'center'; c.textBaseline = 'middle';
  c.fillStyle = VC.TERRA2; c.fillRect(-150, -165, 300, 80); [-80, 80].forEach(k => { c.fillStyle = VC.INK; c.beginPath(); c.arc(k, -165, 12, 0, 6.283); c.fill(); });
  const m = pop(T, tMonth, 0.3); if (m > 0) { c.save(); c.scale(m, m); c.font = '800 44px Montserrat'; c.letterSpacing = '8px'; c.fillStyle = VC.PAPER; c.fillText('JUNE', 0, -122 / m); c.restore(); }
  c.font = '900 150px Playfair'; c.fillStyle = VC.INK; c.fillText('17', 0, 10);
  const yv = pop(T, tYear, 0.3); if (yv > 0) { c.font = '800 46px Montserrat'; c.letterSpacing = '6px'; c.fillStyle = VC.TERRA2; c.globalAlpha = Math.min(1, yv); c.fillText('2022', 0, 120); }
  c.restore();
}
// a paper clock: the hour hand turns twice (24 hours)
function clock(c, x, y, r, T, t0, t1, s) {
  if (s <= 0) return; const p = clamp((T - t0) / (t1 - t0)); c.save(); c.translate(x, y); c.scale(s, s);
  const P = new Path2D(); P.arc(0, 0, r, 0, 6.283); c.save(); shadow(c, 1.2); c.fillStyle = VC.PAPER; c.fill(P); noShadow(c); c.restore();
  c.strokeStyle = VC.INK; c.lineWidth = 6; c.stroke(P);
  for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; c.lineWidth = i % 3 ? 3 : 6; c.beginPath(); c.moveTo(Math.sin(a) * r * 0.8, -Math.cos(a) * r * 0.8); c.lineTo(Math.sin(a) * r * 0.92, -Math.cos(a) * r * 0.92); c.stroke(); }
  const ah = Math.floor(p * 24 * 2) / 2 / 12 * 6.283, am = Math.floor(p * 24 * 4) / 4 * 6.283;   // stepped hands (stop-motion)
  c.fillStyle = 'rgba(59,143,208,0.35)'; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, r * 0.78, -Math.PI / 2, -Math.PI / 2 + Math.min(p * 2, 1) * 6.283); c.closePath(); c.fill();
  c.strokeStyle = VC.TERRA2; c.lineWidth = 10; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.sin(am) * r * 0.72, -Math.cos(am) * r * 0.72); c.stroke();
  c.strokeStyle = VC.INK; c.lineWidth = 14; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.sin(ah) * r * 0.5, -Math.cos(ah) * r * 0.5); c.stroke();
  c.fillStyle = VC.INK; c.beginPath(); c.arc(0, 0, 12, 0, 6.283); c.fill();
  c.font = '900 40px Montserrat'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = VC.INK; c.fillText(`${Math.min(24, Math.floor(p * 24))} H`, 0, r * 0.42);
  c.restore();
}
// a cut-paper umbrella
function umbrella(c, x, y, sc, s) {
  if (s <= 0) return; c.save(); c.translate(x, y - VOX.air(s) * 40); c.rotate(-0.12); c.scale(sc * s, sc * s);
  const pts = []; for (let i = 0; i <= 24; i++) { const a = Math.PI + i / 24 * Math.PI; pts.push([Math.cos(a) * 160, Math.sin(a) * 120]); }
  for (let i = 4; i >= 0; i--) { const x0 = -160 + i * 80; pts.push([x0 + 40, -10]); pts.push([x0, 0]); }
  shape(c, pts, VC.SKY2, 1.2); c.strokeStyle = VC.INK; c.lineWidth = 10; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, -120); c.lineTo(0, 150); c.quadraticCurveTo(0, 190, -36, 180); c.stroke(); c.restore();
}
// the knup: a leaf-shaped woven bamboo shield (cut paper with a weave)
function knup(c, x, y, w, h, s, rot = 0) {
  if (s <= 0) return; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s);
  const P = new Path2D(); P.moveTo(0, -h / 2); P.bezierCurveTo(w * 0.62, -h * 0.3, w * 0.62, h * 0.3, 0, h / 2); P.bezierCurveTo(-w * 0.62, h * 0.3, -w * 0.62, -h * 0.3, 0, -h / 2); P.closePath();
  c.save(); shadow(c, 1.3); c.fillStyle = '#4E8A3A'; c.fill(P); noShadow(c); c.clip(P);
  c.strokeStyle = 'rgba(214,196,120,0.55)'; c.lineWidth = 4; for (let i = -12; i <= 12; i++) { c.beginPath(); c.moveTo(i * 26 - h, -h); c.lineTo(i * 26 + h, h); c.stroke(); c.beginPath(); c.moveTo(i * 26 + h, -h); c.lineTo(i * 26 - h, h); c.stroke(); }
  c.globalAlpha = 0.4; c.globalCompositeOperation = 'multiply'; c.drawImage(VOX.texture(), -w, -h, w * 2, h * 2); c.restore();
  c.strokeStyle = '#2F5A22'; c.lineWidth = 6; c.stroke(P); c.restore();
}
// a round rubber stamp
function stampMark(c, x, y, T, t, text, sub = '', rot = -0.2, col = VC.TERRA2, k = 1, fs = 32) {
  if (T < t) return; const sa = (T < t + 0.17 ? 1.5 : 1) * k;
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(sa, sa); c.globalAlpha = 0.92; c.strokeStyle = col; c.lineWidth = 10; c.beginPath(); c.arc(0, 0, 130, 0, Math.PI * 2); c.stroke();
  c.lineWidth = 3; c.beginPath(); c.arc(0, 0, 108, 0, Math.PI * 2); c.stroke(); c.font = `900 ${fs}px Montserrat`; c.fillStyle = col; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.fillText(text, 0, sub ? -12 : 0); if (sub) { c.font = '800 22px Montserrat'; c.fillText(sub, 0, 30); } c.restore();
}
// Kya baat hai! — a paper sunburst + confetti
function kyaBurst(c, y, T, tk, tEnd, cy = 900) {
  if (T <= tk - 0.05) return; const a = inn(T, tk, 0.25) * (1 - inn(T, tEnd - 0.3, 0.6)); c.save(); c.globalAlpha = a; c.translate(540, y + cy); c.rotate(stp(T) * 0.25);
  for (let i = 0; i < 18; i++) { c.fillStyle = i % 2 ? VC.MUSTARD : VC.TERRA; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1500, (i / 18) * Math.PI * 2, ((i + 1) / 18) * Math.PI * 2); c.closePath(); c.fill(); }
  c.restore();
  strip(c, 'Kya baat hai!', 540, y + cy - 60, { font: 'italic 800 110px PlayfairI, Playfair', col: VC.PAPER, ink: VC.INK, s: pop(T, tk + 0.05, 0.3), rot: -0.04, padX: 50, padY: 30, ls: '0px', alpha: 1 - inn(T, tEnd - 0.3, 0.6) });
  const r = rng(9); for (let i = 0; i < 40; i++) { const x = r() * W, sp = 300 + r() * 500, yy = y + 200 + ((stp(T) - tk) * sp + r() * 600) % 1500, col = [VC.PAPER, VC.SKY, WATER, VC.CREAM][i % 4];
    if (T > tk) paper(c, x, yy, 26 + r() * 20, 14 + r() * 10, col, { rot: r() * 6 + stp(T) * (r() - 0.5) * 4, seed: 100 + i, lift: 0.4, alpha: 1 - inn(T, tEnd - 0.3, 0.6) }); }
}
const MAW = [91.58, 25.30];   // Mawsynram, Meghalaya (lon, lat)

// ---------- stations ----------
function st0(c, T, B) {   // "There's a village in India that gets about 12 metres of rain a year! It's called Mawsynram... in Meghalaya."
  const y = SY(0), tn = B.naam, mv = smo(T, tn, 0.6);
  cloud(c, 300, y + 330, 0.9, pop(T, 0.5, 0.4) * (1 - inn(T, tn - 0.1, 0.3))); cloud(c, 780, y + 300, 0.75, pop(T, 0.7, 0.4) * (1 - inn(T, tn - 0.1, 0.3)), VC.GREY);
  rain(c, 120, 1000, y + 380, y + 1240, T, 46, 3, inn(T, 0.6, 0.6) * (1 - 0.6 * mv));
  // the village (real photo): big torn print, then it moves down-right so the map can come in
  const tp = B.gaon, px = lerp(440, 820, mv), py = y + lerp(780, 1095, mv), pw = lerp(580, 330, mv);
  const pr = print(c, 'mawsyn', px, py, pw, T, tp, { rot: lerp(-0.03, 0.04, mv), style: 'torn', focus: [0.3, 0.57], push: 0.14, dur: 8, s: pop(T, tp, 0.4), cap: mv < 0.5 ? 'Storm clouds over Mawsynram · Donvikro · Wikimedia · CC BY-SA 4.0' : '' });
  if (pr && T < tn) { ring(c, 440 - 0.2 * 580, y + 780 + 0.07 * 420, 64, 44, inn(T, tp + 0.7, 0.5), VC.TERRA, 7); }
  strip(c, 'A VILLAGE IN INDIA', 470, y + 430, { s: pop(T, B.gaon + 0.1), col: VC.CREAM, font: '800 42px Montserrat', ls: '4px', rot: -0.03, alpha: 1 - inn(T, tn - 0.1, 0.3) });
  if (mv > 0.3) credit(c, 'Mawsynram · Donvikro · CC BY-SA 4.0', 820, y + 1245, inn(T, tn + 0.5));
  // the rain gauge fills to ~12 m on "baarah meter"
  const gx = lerp(900, 205, mv), gy = y + lerp(800, 760, mv), gs = lerp(1, 0.72, mv), lvl = 11.87 * sm(map(T, B.barah, B.barish1 + 0.35));
  gauge(c, gx, gy, 110, 640, 12, lvl, T, { s: pop(T, B.saal, 0.35) * gs });
  if (T > B.saal) strip(c, 'PER YEAR', gx - 10, gy + 375 * gs, { s: pop(T, B.saal + 0.2) * gs, col: VC.MUSTARD, font: '800 32px Montserrat', ls: '4px', rot: 0.04 });
  if (T > B.barah) { const n = Math.round(lvl), land = T > B.barish1 + 0.35 ? pop(T, B.barish1 + 0.35, 0.3) : 1;
    strip(c, `~${n} M`, gx - 20, gy - 375 * gs, { s: land * gs, col: VC.TERRA, ink: VC.PAPER, font: '900 56px Montserrat', ls: '2px', rot: -0.04 }); }
  VOX.buddy(c, 690, y + 1150, 0.5, T, { pose: 'shock', at: B.barish1 + 0.2, out: tn - 0.2, look: [900, y + 500], seed: 3 });
  // India (official boundary) with a pin on Mawsynram, Meghalaya
  if (T > tn - 0.05) { const M = VOX_MAPS.india, mx = 610, my = y + 730, ms = 560, [mu, mvv] = M.pt(...MAW), t0 = tn + 0.1, d = 0.9;
    VOX.mapDraw(c, mx, my, ms, ms, M.outlines, [[mu, mvv, 'MAWSYNRAM', Math.max(0, B.mawsyn - (t0 + d + 0.1))]], T, t0, { draw: d, col: VC.CREAM, sheet: VC.SKY });
    if (T > t0 + d) { c.save(); c.translate(mx + ms / 2 + 58, my); c.rotate(Math.PI / 2); credit(c, "Map: Natural Earth · India's official view", 0, 0, inn(T, t0 + d)); c.restore(); }
    const ppx = mx + (mu - 0.5) * ms, ppy = my + (mvv - 0.5) * ms;
    ring(c, ppx, ppy - 20, 95, 70, inn(T, B.megh, 0.5), VC.TERRA, 7);
    strip(c, 'MEGHALAYA', ppx - 60, ppy - 150, { s: pop(T, B.megh), col: VC.MUSTARD, font: '800 36px Montserrat', ls: '4px', rot: -0.04 });
    head(c, 'Mawsynram', 540, y + 400, { size: 110, italic: true, s: pop(T, B.mawsyn, 0.35), rot: -0.03 });
    marker(c, 290, y + 420, 500, 22, VC.TERRA, inn(T, B.mawsyn + 0.35, 0.45), 5); }
}
function st1(c, T, B) {   // "WMO records: average yearly rain 11,872 mm! Imagine if that water never drained... a four-storey building would go under!"
  const y = SY(1), ts = B.socho, o1 = 1 - inn(T, ts - 0.1, 0.35);
  if (o1 > 0) { c.save(); c.globalAlpha *= o1;
    strip(c, 'WMO WEATHER RECORDS', 540, y + 370, { s: pop(T, B.vishwa), col: VC.CREAM, font: '800 38px Montserrat', ls: '4px', rot: -0.02 });
    // the village from space (real NASA photo): ring on the settlement
    const tg = B.gyarah, mv = smo(T, tg - 0.2, 0.6), tp = B.vishwa + 0.15;
    const px = lerp(540, 290, mv), py = y + lerp(700, 610, mv), pw = lerp(560, 340, mv);
    const pr = print(c, 'space', px, py, pw, T, tp, { rot: lerp(0.025, -0.05, mv), focus: [0.58, 0.37], push: 0.16, s: pop(T, tp, 0.4), cap: mv < 0.5 ? 'NASA/METI/AIST/Japan Space Systems · ASTER · public domain' : '' });
    if (pr) { const rx = px + (0.58 - 0.5) * pw * pr.z, ry = py + (0.37 - 0.5) * pr.h * pr.z; ring(c, rx, ry, 70 * pw / 560, 50 * pw / 560, inn(T, B.yahan, 0.5), VC.TERRA, 7);
      strip(c, 'MAWSYNRAM FROM SPACE', px, py + pr.h / 2 + 70, { s: pop(T, B.yahan + 0.3) * (1 - mv), col: VC.SKY, font: '800 30px Montserrat', ls: '3px', rot: 0.03 }); }
    if (T > B.ausat) strip(c, 'AVERAGE RAIN A YEAR', lerp(540, 770, mv), y + lerp(1120, 560, mv), { s: pop(T, B.ausat), col: VC.MUSTARD, font: '800 34px Montserrat', ls: '3px', rot: -0.03 });
    // 11,872 mm counts up on the spoken number
    if (T > tg) { const k = sm(map(T, tg, B.mm + 0.2)), n = Math.round(11872 * k);
      head(c, n.toLocaleString('en-IN'), 540, y + 900, { size: 190, s: pop(T, tg, 0.35), rot: -0.03 });
      if (T > B.mm) { strip(c, 'MILLIMETRES', 540, y + 1000, { s: pop(T, B.mm), col: VC.TERRA, ink: VC.PAPER, font: '800 48px Montserrat', ls: '6px', rot: 0.02 });
        strip(c, 'WMO · 1941–1979 AVERAGE', 540, y + 1100, { s: pop(T, B.mm + 0.4), col: VC.CREAM, font: '800 30px Montserrat', ls: '3px', rot: -0.02 }); }
      gauge(c, 880, y + 860, 70, 360, 12, 11.87 * k, T, { s: pop(T, tg + 0.1, 0.3) * 0.9, labelEvery: 6, every: 3, seed: 52 }); }
    c.restore(); }
  if (T <= ts - 0.1) return;
  // "if it never drained": water rises up a four-storey paper building (11.87 m ≈ 4 × 3 m)
  const gyB = y + 1180, sh = 150, lvl = 11.87 * sm(map(T, B.paani, B.doob + 0.15)), bs = pop(T, ts, 0.4);
  building(c, 600, gyB, sh, 4, lvl, T, { s: Math.min(1, bs) });
  strip(c, 'IF THE WATER NEVER DRAINED...', 540, y + 370, { s: pop(T, B.agar), col: VC.CREAM, font: '800 36px Montserrat', ls: '3px', rot: -0.02, alpha: 1 - inn(T, B.doob - 0.1, 0.25) });
  // ruler: 3 m a storey
  if (bs > 0) { doodle(c, [[330, gyB], [330, gyB - sh * 4]], inn(T, ts + 0.2, 0.5), VC.CREAM, 6);
    for (let f = 1; f <= 4; f++) { const ty = gyB - sh * f, on = lvl >= f * 3 - 0.15; c.save(); c.strokeStyle = VC.CREAM; c.lineWidth = 6; c.beginPath(); c.moveTo(310, ty); c.lineTo(350, ty); c.stroke(); c.restore();
      strip(c, `${f * 3} m`, 250, ty, { s: pop(T, ts + 0.3 + f * 0.12), col: on ? WATER : VC.CREAM, ink: on ? VC.PAPER : VC.INK, font: '800 30px Montserrat', ls: '1px', rot: (f % 2 ? -0.04 : 0.04) });
      if (on) strip(c, `FLOOR ${f}`, 860, gyB - sh * (f - 0.5), { s: pop(T, B.paani + (f * 3 / 11.87) * (B.doob + 0.15 - B.paani)), col: VC.PAPER, font: '800 26px Montserrat', ls: '3px', rot: 0.04 }); } }
  if (T > B.paani) strip(c, `${lvl.toFixed(1)} m`, 600, Math.max(y + 520, gyB - lvl / 3 * sh - 40), { s: 1, col: VC.SKY, font: '900 40px Montserrat', ls: '1px', rot: -0.02, alpha: 1 - inn(T, B.doob + 0.1, 0.2) });
  if (T > B.doob) { strip(c, '4 STOREYS UNDER!', 540, y + 370, { s: pop(T, B.doob, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 52px Montserrat', ls: '3px', rot: -0.03 }); }
  VOX.buddy(c, 690, gyB - sh * 4 - 62, 0.42, T, { pose: T < B.doob ? 'peek' : 'shock', at: B.char - 0.1, out: B.st[2] - 0.35, look: [600, gyB - lvl / 3 * sh], seed: 5 });
}
function st2(c, T, B) {   // "Why? Moist winds from the Bay of Bengal... hit the Khasi Hills, rise up, and pour down right here."
  const y = SY(2), tk = B.khasi, o1 = 1 - inn(T, tk - 0.1, 0.3);
  head(c, 'Why?', 540, y + 330, { size: 90, italic: true, s: pop(T, B.vajah, 0.3), rot: -0.04, alpha: 1 - inn(T, B.bangal + 0.3, 0.3) });
  // top: the NASA monsoon visualisation (real region), then the real photo of clouds on the Meghalaya hills
  if (o1 > 0) { c.save(); c.globalAlpha *= o1; const tp = B.bangal;
    print(c, 'monsoon', 540, y + 560, 430, T, tp, { rot: -0.025, focus: [0.4, 0.5], push: 0.08, s: pop(T, tp, 0.4), cap: 'NASA GPM · monsoon clouds over India & the Bay of Bengal · public domain' });
    strip(c, 'NASA · MONSOON CLOUDS', 790, y + 380, { s: pop(T, tp + 0.4), col: VC.SKY, font: '800 28px Montserrat', ls: '3px', rot: 0.05 });
    c.restore(); }
  if (T > tk - 0.1) { const tp = tk;
    const pr = print(c, 'hills', 540, y + 560, 500, T, tp, { rot: 0.02, focus: [0.75, 0.45], push: 0.14, s: pop(T, tp, 0.4), cap: 'Clouds over the Meghalaya hills · Rajesh Dutta · Wikimedia · CC BY 2.0' });
    if (pr) ring(c, 540 + 0.22 * 500, y + 560 - 0.05 * pr.h, 110, 60, inn(T, B.takra, 0.5), VC.TERRA, 7);
    strip(c, 'KHASI HILLS · REAL PHOTO', 420, y + 360, { s: pop(T, tk + 0.3), col: VC.CREAM, font: '800 28px Montserrat', ls: '3px', rot: -0.04 }); }
  // the diagram: sea → wind → hills → cloud rises → rain
  const gY = y + 1180, ds = pop(T, B.bangal + 0.3, 0.4);
  if (ds > 0) { c.save(); c.translate(540, gY); c.scale(1, Math.min(1, ds)); c.translate(-540, -gY);
    paper(c, 250, gY - 40, 420, 80, WATER2, { seed: 61, lift: 0.8 });
    shape(c, [[480, gY], [620, gY - 160], [700, gY - 120], [800, gY - 320], [900, gY - 230], [1000, gY - 260], [1000, gY], [480, gY]], VC.GREEN, 1.1);
    c.restore();
    strip(c, 'BAY OF BENGAL', 250, gY - 40, { s: pop(T, B.khadi), col: VC.SKY, font: '800 30px Montserrat', ls: '3px', rot: 0.02 });
    if (T > tk) strip(c, 'KHASI HILLS', 860, gY - 60, { s: pop(T, tk), col: VC.MUSTARD, font: '800 30px Montserrat', ls: '3px', rot: -0.03 }); }
  // moist wind (arrows) and the cloud riding it up the slope
  if (T > B.nam) { const p = inn(T, B.nam, 0.7); vxArrow(c, 150, gY - 150, 520, gY - 200, p, VC.CREAM, 8); vxArrow(c, 200, gY - 240, 560, gY - 300, inn(T, B.nam + 0.25, 0.7), VC.CREAM, 8);
    strip(c, 'MOIST WINDS', 300, gY - 330, { s: pop(T, B.hava), col: VC.CREAM, font: '800 30px Montserrat', ls: '3px', rot: -0.04, alpha: 1 - inn(T, B.upar, 0.3) }); }
  const k1 = smo(T, B.nam, B.takra - B.nam), k2 = smo(T, B.upar, 0.9), cx = lerp(220, 620, k1) + k2 * 140, cyy = gY - 230 - k1 * 40 - k2 * 170;
  cloud(c, cx, cyy, lerp(0.55, 0.8, k2), pop(T, B.nam, 0.35), k2 > 0.5 ? VC.GREY : VC.CREAM);
  if (T > B.upar) { vxArrow(c, 600, gY - 240, 660, gY - 400, inn(T, B.upar, 0.5), VC.MUSTARD, 8); strip(c, 'RISE ↑', 470, gY - 360, { s: pop(T, B.uthti), col: VC.MUSTARD, font: '800 32px Montserrat', ls: '3px', rot: -0.04 }); }
  if (T > B.baras) { rain(c, cx - 90, cx + 90, cyy + 40, gY - 230, T, 26, 8, inn(T, B.baras, 0.3), VC.SKY);
    strip(c, 'RAIN!', cx + 170, cyy + 80, { s: pop(T, B.baras + 0.1, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 40px Montserrat', ls: '3px', rot: 0.05 }); }
}
function st3(c, T, B) {   // "And on 17 June 2022... more than a metre of rain in just 24 hours! Kya baat hai!"
  const y = SY(3), t0 = B.st[3], ts = B.sirf, out = smo(T, ts - 0.1, 0.5), tk = B.kya;
  // a real photo of the hills' waterfalls, then the date lands on it
  const fo = 1 - out; if (fo > 0) { c.save(); c.globalAlpha *= fo;
    print(c, 'falls', 580, y + 790, 600, T, t0 - 0.3, { rot: 0.03, style: 'torn', focus: [0.78, 0.5], push: 0.14, dur: 4, s: pop(T, t0 - 0.3, 0.4), cap: 'Waterfall off the Khasi Hills · Vikas Talwar · Wikimedia · CC BY-SA 4.0' });
    ring(c, 580 + 0.29 * 600, y + 790 - 0.05 * 450, 60, 140, inn(T, B.satrah + 0.5, 0.5), VC.TERRA, 7);
    c.restore(); }
  calendar(c, lerp(290, 200, out), y + lerp(560, 450, out), T, B.satrah, B.june, B.do4, { s: lerp(1, 0.62, out) });
  if (T > B.satrah + 0.3 && T < ts) strip(c, 'MAWSYNRAM', 300, y + 780, { s: pop(T, B.satrah + 0.3), col: VC.MUSTARD, font: '800 32px Montserrat', ls: '4px', rot: 0.05 });
  if (T <= ts - 0.1) return;
  // heavy rain (NASA footage, a look-alike — labelled honestly)
  const tp = ts;
  print(c, 'storm', 640, y + 540, 500, T, tp, { rot: 0.03, focus: [0.5, 0.4], push: 0.08, s: pop(T, tp, 0.4) * (1 - inn(T, tk - 0.1, 0.3)), cap: 'Heavy monsoon rain over hills (not Mawsynram) · NASA · public domain' });
  strip(c, 'NASA · MILTA-JULTA', 760, y + 370, { s: pop(T, tp + 0.3) * (1 - inn(T, tk - 0.1, 0.3)), col: VC.CREAM, font: '800 28px Montserrat', ls: '3px', rot: 0.04 });
  // 24 hours: a clock turns twice
  const cs = pop(T, B.chaubis, 0.35) * (1 - inn(T, tk - 0.1, 0.3));
  clock(c, 290, y + 1000, 140, T, B.chaubis, B.barish4, cs);
  strip(c, 'IN JUST 24 HOURS', 290, y + 1190, { s: pop(T, B.ghante) * (1 - inn(T, B.zyada - 0.1, 0.25)), col: VC.SKY, font: '800 30px Montserrat', ls: '3px', rot: -0.03 });
  // more than a metre: a 1.2 m gauge fills to 1,003.2 mm
  const gl = 1.0032 * sm(map(T, B.ek, B.barish4 + 0.2)), go = 1 - inn(T, tk - 0.1, 0.3);
  gauge(c, 830, y + 1020, 110, 320, 1.2, gl, T, { s: pop(T, B.ek - 0.1, 0.35) * go, every: 0.2, labelEvery: 1, seed: 53 });
  if (T > B.ek) { const mm = (1003.2 * sm(map(T, B.ek, B.barish4 + 0.2))).toFixed(1).replace(/^(\d)(\d{3})/, '$1,$2');
    strip(c, mm + ' mm', 820, y + 770, { s: pop(T, B.ek) * go, col: VC.TERRA, ink: VC.PAPER, font: '900 46px Montserrat', ls: '1px', rot: -0.03 }); }
  if (T > B.zyada && T < tk) strip(c, '> 1 METRE IN A DAY!', 580, y + 1228, { s: pop(T, B.zyada, 0.3), col: VC.MUSTARD, font: '900 40px Montserrat', ls: '2px', rot: 0.03 });
  if (T > B.barish4 + 0.3 && T < tk) credit(c, 'IMD figure, as reported · 17 June 2022', 800, y + 822, inn(T, B.barish4 + 0.3));
  kyaBurst(c, y, T, tk, B.st[4]);
  VOX.buddy(c, 540, y + 1130, 0.6, T, { pose: 'cheer', at: tk + 0.15, out: B.st[4] - 0.3, look: [540, y + 840], seed: 2 });
}
function st4(c, T, B) {   // "That's why people here don't carry umbrellas, they wear a knup... a bamboo shield that covers the back. Hands free, and the farm work goes on!"
  const y = SY(4), tn = B.nup, uo = 1 - inn(T, tn - 0.1, 0.3);
  rain(c, 80, 1000, y + 300, y + 1240, T, 30, 11, 0.7);
  // no umbrella
  if (uo > 0) { c.save(); c.globalAlpha *= uo; umbrella(c, 560, y + 760, 1.3, pop(T, B.chhata, 0.35));
    stampMark(c, 600, y + 760, T, B.nahi, 'NO', 'UMBRELLA', -0.18, VC.TERRA2, 1.1, 70);
    strip(c, 'NOT AN UMBRELLA...', 540, y + 420, { s: pop(T, B.log), col: VC.CREAM, font: '800 38px Montserrat', ls: '3px', rot: -0.03 }); c.restore(); }
  if (T <= tn - 0.1) return;
  // the knup (real photo): ring on the shield
  const tp = tn, pw = 540, px = 360, py = y + 720;
  const pr = print(c, 'knup', px, py, pw, T, tp, { rot: -0.03, style: 'torn', focus: [0.55, 0.47], push: 0.12, dur: 7, s: pop(T, tp, 0.4), cap: 'A Khasi knup, Sohra · Wann Majaw · Wikimedia · CC0' });
  if (pr) ring(c, px + 0.05 * pw, py - 0.03 * pr.h, 80, 130, inn(T, B.nup + 0.4, 0.5), VC.TERRA, 7);
  strip(c, 'THE KNUP', 330, y + 400, { s: pop(T, tn), col: VC.TERRA, ink: VC.PAPER, font: '900 56px Montserrat', ls: '5px', rot: -0.04 });
  strip(c, 'BAMBOO RAIN SHIELD', 360, y + 1010, { s: pop(T, B.baans), col: VC.MUSTARD, font: '800 32px Montserrat', ls: '3px', rot: 0.03 });
  const co = 1 - inn(T, B.khet - 0.1, 0.3);
  if (T > B.peeth && co > 0) { vxArrow(c, 760, y + 760, px + 0.12 * pw, py - 0.05 * pr.h, inn(T, B.peeth, 0.5) * co, VC.MUSTARD, 7);
    strip(c, 'COVERS THE BACK', 780, y + 800, { s: pop(T, B.peeth + 0.1), col: VC.CREAM, font: '800 30px Montserrat', ls: '3px', rot: 0.04, alpha: co }); }
  // Bean under its own paper knup: hands free!
  if (T > B.haath - 0.05) { const bx = 800, by = y + 1060, ks = pop(T, B.haath, 0.35);
    knup(c, bx + 8, by - 95 + Math.sin(stp(T) * 3.1 + 7) * 5, 200, 330, ks * 0.92, 0.08);
    VOX.buddy(c, bx, by, 0.55, T, { pose: T < B.khali ? 'idle' : 'wave', at: B.haath, look: [px, py], seed: 7 }); }
  if (T > B.khali) strip(c, 'HANDS FREE!', 560, y + 1200, { s: pop(T, B.khali, 0.3), col: VC.SKY, font: '900 40px Montserrat', ls: '3px', rot: -0.03 });
  // farm work goes on (NASA footage, a look-alike — labelled honestly)
  if (T > B.khet - 0.05) { const tc = B.khet;
    print(c, 'paddy', 740, y + 470, 420, T, tc, { rot: 0.035, focus: [0.5, 0.6], push: 0.08, s: pop(T, tc, 0.4), cap: 'Rice paddies in the monsoon (not Meghalaya) · NASA' });
    strip(c, 'NASA · MILTA-JULTA', 760, y + 330, { s: pop(T, tc + 0.3), col: VC.CREAM, font: '800 26px Montserrat', ls: '3px', rot: -0.03 });
    strip(c, 'FARM WORK GOES ON!', 740, y + 700, { s: pop(T, B.chalu), col: VC.GREEN, ink: VC.PAPER, font: '800 34px Montserrat', ls: '3px', rot: 0.03 }); }
}
function st5(c, T, B) {   // "Mind you, nearby Cherrapunji also claims the title. So next time the rain bothers you, remember... Mawsynram puts up with 12 metres!"
  const y = SY(5), tt = B.to6, o1 = 1 - inn(T, tt - 0.1, 0.35);
  if (o1 > 0) { c.save(); c.globalAlpha *= o1; const tp = B.paas;
    print(c, 'forest', 560, y + 770, 600, T, tp, { rot: 0.025, style: 'torn', focus: [0.5, 0.35], push: 0.12, dur: 4, s: pop(T, tp, 0.4), cap: 'Root bridge near Cherrapunji (Sohra) · Ashwin Kumar · Wikimedia · CC BY-SA 2.0' });
    ring(c, 560, y + 770 - 0.15 * 421, 220, 50, inn(T, B.cherra + 0.4, 0.5), VC.TERRA, 7);
    head(c, 'Cherrapunji', 540, y + 420, { size: 100, italic: true, s: pop(T, B.cherra, 0.35), rot: -0.03 });
    strip(c, '(SOHRA) · NEARBY', 540, y + 500, { s: pop(T, B.cherra + 0.3), col: VC.CREAM, font: '800 30px Montserrat', ls: '3px', rot: 0.02 });
    strip(c, 'ALSO CLAIMS THE TITLE', 540, y + 1090, { s: pop(T, B.daavedar), col: VC.MUSTARD, font: '900 40px Montserrat', ls: '3px', rot: -0.03 });
    credit(c, 'Title disputed (IMD data) · also in the running: Lloró, Colombia', 540, y + 1160, inn(T, B.daavedar + 0.4));
    c.restore(); }
  if (T <= tt - 0.1) return;
  // your city: a little drizzle... vs Mawsynram's 12 metres (echoes the hook)
  const ty = B.yaad, mv = smo(T, ty, 0.5), cxp = lerp(540, 300, mv), cs = lerp(1, 0.8, mv);
  const sc = pop(T, B.agli, 0.4); if (sc > 0) { paper(c, cxp, y + 840, 360 * cs, 220 * cs, VC.PAPER, { rot: -0.03, seed: 95, s: sc, lift: 1.2 });
    head(c, 'Your city', cxp, y + 870, { size: 64 * cs, col: VC.INK, italic: true, rot: -0.03, s: sc });
    cloud(c, cxp, y + 620, 0.55 * cs, sc, VC.GREY); rain(c, cxp - 70, cxp + 70, y + 660, y + 730, T, 6, 21, inn(T, B.barish6, 0.3)); }
  if (T > B.pareshan) strip(c, 'A LITTLE RAIN?', cxp, y + 1010, { s: pop(T, B.pareshan), col: VC.SKY, font: '800 32px Montserrat', ls: '3px', rot: 0.04 });
  if (T > ty) { const lvl = 11.87 * sm(map(T, B.barah6 - 0.2, B.meter6 + 0.3));
    gauge(c, 780, y + 780, 120, 600, 12, lvl, T, { s: pop(T, ty, 0.35), seed: 54 });
    rain(c, 660, 920, y + 380, y + 460, T, 14, 31, inn(T, ty + 0.2, 0.3)); cloud(c, 780, y + 340, 0.7, pop(T, ty + 0.1, 0.35), VC.GREY);
    head(c, 'Mawsynram', 360, y + 470, { size: 84, italic: true, s: pop(T, B.mawsyn6, 0.35), rot: -0.03 });
    if (T > B.barah6) strip(c, `${Math.round(lvl)} METRES!`, 780, y + 1150, { s: pop(T, B.meter6, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 44px Montserrat', ls: '2px', rot: -0.04 }); }
}
function st6(c, T, B) { VOX.endCard(c, T, SY(6), B.st[6]); }   // end card: Bean holds up FOLLOW / SUBSCRIBE
const STATIONS = [st0, st1, st2, st3, st4, st5, st6];

const SHOTS = VOX.reel({
  photos: { mawsyn: 'proof_mawsyn.jpg', space: 'proof_space.jpg', hills: 'proof_hills.jpg', falls: 'proof_falls.jpg', knup: 'proof_knup.jpg', forest: 'proof_forest.jpg' },
  clips: { monsoon: { dir: 'clip_monsoon', n: 72, fps: 12 }, storm: { dir: 'clip_storm', n: 46, fps: 12 }, paddy: { dir: 'clip_paddy', n: 53, fps: 12 } },
  tagText: 'KYA BAAT FACTS',
  // every cue is a SPOKEN WORD (timeline words from build_voice.py)
  beats: () => { const w = VOX.word; return {
    gaon: w(1, 'गाँव'), saal: w(1, 'साल'), barah: w(1, 'बारह'), barish1: w(1, 'बारिश'), naam: w(1, 'नाम'), mawsyn: w(1, 'मॉसिनराम'), megh: w(1, 'मेघालय'),
    vishwa: w(2, 'विश्व'), yahan: w(2, 'यहाँ'), ausat: w(2, 'औसत'), gyarah: w(2, 'ग्यारह'), mm: w(2, 'मिलीमीटर'), socho: w(2, 'सोचो'), agar: w(2, 'अगर'), paani: w(2, 'पानी'), char: w(2, 'चार'), doob: w(2, 'डूब'),
    vajah: w(3, 'वजह'), bangal: w(3, 'बंगाल'), khadi: w(3, 'खाड़ी'), nam: w(3, 'नम'), hava: w(3, 'हवाएँ'), khasi: w(3, 'खासी'), takra: w(3, 'टकराती'), upar: w(3, 'ऊपर'), uthti: w(3, 'उठती'), baras: w(3, 'बरस'),
    satrah: w(4, 'सत्रह'), june: w(4, 'जून'), do4: w(4, 'दो'), sirf: w(4, 'सिर्फ़'), chaubis: w(4, 'चौबीस'), ghante: w(4, 'घंटे'), ek: w(4, 'एक'), zyada: w(4, 'ज़्यादा'), barish4: w(4, 'बारिश'), kya: w(4, 'क्या'),
    log: w(5, 'लोग'), chhata: w(5, 'छाता'), nahi: w(5, 'नहीं'), nup: w(5, 'नुप'), baans: w(5, 'बाँस'), peeth: w(5, 'पीठ'), haath: w(5, 'हाथ'), khali: w(5, 'खाली'), khet: w(5, 'खेत'), chalu: w(5, 'चालू'),
    paas: w(6, 'पास'), cherra: w(6, 'चेरापूंजी'), daavedar: w(6, 'दावेदार'), to6: w(6, 'तो'), agli: w(6, 'अगली'), barish6: w(6, 'बारिश'), pareshan: w(6, 'परेशान'), yaad: w(6, 'याद'), mawsyn6: w(6, 'मॉसिनराम'), barah6: w(6, 'बारह'), meter6: w(6, 'मीटर') }; },
  stations: STATIONS,
  // camera push-ins: [time, x, station, y at frame centre (station-relative), zoom]
  focus: (B, add) => { const s = B.st;
    add(s[0], 540, 0, 960, 1.0); add(B.barah, 640, 0, 920, 1.05); add(B.naam, 540, 0, 960, 1.0); add(B.mawsyn, 560, 0, 930, 1.04);
    add(s[1], 540, 1, 940, 1.02); add(B.yahan, 560, 1, 900, 1.06); add(B.gyarah, 540, 1, 960, 1.0); add(B.socho, 540, 1, 960, 1.0); add(B.doob, 560, 1, 920, 1.05);
    add(s[2], 540, 2, 940, 1.0); add(B.nam, 420, 2, 1000, 1.04); add(B.khasi, 600, 2, 960, 1.02); add(B.baras, 580, 2, 980, 1.05);
    add(s[3], 540, 3, 960, 1.02); add(B.satrah, 420, 3, 900, 1.06); add(B.sirf, 540, 3, 960, 1.0); add(B.ek, 560, 3, 960, 1.04); add(B.kya, 540, 3, 960, 1.04);
    add(s[4], 540, 4, 960, 1.0); add(B.nup, 420, 4, 900, 1.06); add(B.haath, 600, 4, 980, 1.04); add(B.khet, 560, 4, 930, 1.03);
    add(s[5], 540, 5, 940, 1.02); add(B.cherra, 540, 5, 900, 1.05); add(B.to6, 540, 5, 960, 1.0); add(B.yaad, 560, 5, 960, 1.03); add(B.meter6, 580, 5, 960, 1.05);
    add(s[6], 540, 6, 960, 1.0); },
  // frame 1: the claim on a paper sheet; it tears open onto the rain, and closes again on the last frame (loop)
  hook: { tear: true, kicker: 'AN INDIAN VILLAGE GETS', claim: ['~12 metres', 'of rain a year!'], size: 122 },
  theme: 'REC',
  loop: true,
  capKeys: ['Mawsynram', 'Mawsynram...', 'knup'],
  capAnchors: {
    1: [['village', 'गाँव'], ['about', 'करीब'], ['12', 'बारह'], ['metres', 'मीटर'], ['rain', 'बारिश'], ["It's", 'नाम'], ['Mawsynram...', 'मॉसिनराम...'], ['Meghalaya.', 'मेघालय']],
    2: [['World', 'विश्व'], ['records,', 'रिकॉर्ड'], ['average', 'औसत'], ['yearly', 'सालाना'], ['rain', 'बारिश...'], ['11,872', 'ग्यारह'], ['millimetres!', 'मिलीमीटर!'], ['Imagine', 'सोचो,'], ['if', 'अगर'],
        ['water', 'पानी'], ['drained...', 'बहे...'], ['four-storey', 'चार'], ['building', 'बिल्डिंग'], ['under!', 'डूब']],
    3: [['Why?', 'वजह?'], ['Moist', 'बंगाल'], ['Bengal...', 'हवाएँ...'], ['hit', 'खासी'], ['Hills,', 'टकराती'], ['rise', 'ऊपर'], ['and', 'और'], ['pour', 'बरस']],
    4: [['And', 'और'], ['17', 'सत्रह'], ['June', 'जून'], ['2022...', 'दो'], ['more', 'सिर्फ़'], ['rain', 'ज़्यादा'], ['24', 'बारिश!'], ['Kya', 'क्या'], ['baat', 'बात'], ['hai!', 'है!']],
    5: [["That's", 'इसलिए'], ['people', 'लोग'], ['umbrellas,', 'छाता'], ['knup...', 'नुप'], ['bamboo', 'बाँस'], ['shield', 'कवच,'], ['covers', 'पीठ'], ['Hands', 'हाथ'], ['free,', 'खाली,'], ['and', 'और'],
        ['farm', 'खेत'], ['work', 'काम'], ['on!', 'चालू!']],
    6: [['Mind', 'वैसे'], ['nearby', 'पास'], ['Cherrapunji', 'चेरापूंजी'], ['also', 'भी'], ['title.', 'दावेदार'], ['So', 'तो'], ['next', 'अगली'], ['rain', 'बारिश'], ['bothers', 'परेशान'],
        ['remember...', 'याद'], ['Mawsynram', 'मॉसिनराम'], ['12', 'बारह'], ['metres!', 'मीटर']],
  },
  punches: B => [[B.barish1 + 0.35, 0.04], [B.mm, 0.035], [B.doob, 0.05], [B.nahi, 0.04], [B.barish4 + 0.2, 0.04], [B.kya, 0.06], [B.meter6, 0.05]],
  sounds: B => [[B.barah, 'riser', { d: 1.0 }], [B.barish1 + 0.35, 'hit', { g: 0.6 }], [B.naam + 0.1, 'scribble', { d: 0.9 }], [B.mawsyn, 'stamp', { g: 0.5 }], [B.gyarah, 'riffle'], [B.paani, 'riser', { d: 3 }], [B.doob, 'hit', { g: 0.8 }],
    [B.nam, 'whoosh2', { g: 0.5 }], [B.baras, 'riffle', { g: 0.6 }], [B.satrah, 'stamp', { g: 0.5 }], [B.chaubis, 'riffle'], [B.nahi, 'stamp'], [B.kya - 0.9, 'riser'], [B.kya, 'hit'], [B.kya, 'kyaburst'],
    [B.barah6, 'riser', { d: 0.8 }], [B.meter6, 'hit', { g: 0.7 }], [B.st[6], 'sting', { g: 0.6 }]],
  // collage blocks on the desk (far, soft focus) and out-of-focus scraps passing the lens (near)
  blocks: [[820, 600, 520, 1100, 'SKY', 0.12], [180, 1500, 460, 700, 'CREAM', -0.08], [40, 2700, 340, 1100, 'TERRA', -0.06], [900, 3500, 420, 600, 'MUSTARD', 0.09],
    [860, 4600, 560, 1000, 'SKY', 0.07], [50, 6300, 320, 1200, 'GREEN', -0.05], [900, 8300, 480, 1100, 'CREAM', 0.1], [200, 9500, 420, 700, 'SKY', -0.12], [880, 10600, 520, 1000, 'TERRA', 0.08], [160, 12300, 500, 900, 'MUSTARD', -0.09]],
  near: [[-60, 900, 260, 520, 'SKY', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [-80, 3900, 300, 480, 'CREAM', -0.25], [1150, 5200, 260, 560, 'MUSTARD', 0.18],
    [-70, 6700, 280, 600, 'SKY', 0.12], [1140, 8000, 300, 520, 'TERRA', -0.2], [-60, 9300, 260, 560, 'MUSTARD', 0.22], [1150, 10700, 280, 480, 'CREAM', -0.12], [-80, 12000, 300, 600, 'SKY', 0.16]],
  // cover (art-only frame, thumbnail "plain": true); Instagram grid crop = centre 1080 x 1440, so words stay between y 300 and 1600
  cover: c => VOX.coverCard(c, { claim: ['12 metres', 'of rain!'], sub: 'MAWSYNRAM, INDIA', bean: 'shock',
    art: c => { cloud(c, 380, 820, 1.1, 1, VC.GREY); rain(c, 260, 520, 880, 1200, 0, 18, 4, 1); gauge(c, 620, 1000, 120, 560, 12, 11.87, 0, { seed: 55 }); } }),
});
function buildScenes() { return VOX.load(); }
