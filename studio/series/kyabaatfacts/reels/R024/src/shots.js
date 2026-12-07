// ===== R024 · ₹ symbol kisne banaya? — VOX CUT: a bespoke cut-paper explainer (owner, 7 Dec 2026: "take full liberty, best vox style reel") =====
// Not kbAuto. One continuous paper world: the camera glides down a long desk of navy paper, station to station, and never cuts.
// Paper pieces move in stop-motion steps (12 fps); type is set INSIDE the world (Playfair headlines, marker swipes, paper strips);
// real photos are pinned in as taped prints with a Ken Burns push and a marker circle; every beat lands on the spoken words
// (beat times come from the recorded sentence starts in timeline.json). The whole frame is drawn crisp in post.ui (no paint filter).
const KB_SAFE = true;
const KB_MOTION = false;                                  // no series camera / wipes / progress bar: this reel has its own camera
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: 'KISNE BANAYA?', col: '#7B5E3B' };
const PHOTOS = { iitb: 'proof_iitb.jpg', flag: 'proof_flag.jpg' };
FX_CAM = function () { return null; }; FX_CUT = function () {}; FX_UI = function () {};

const VC = { NAVY: '#1D2230', NAVY2: '#12151D', INK: '#141823', CREAM: '#F1EADD', PAPER: '#F6F1E6', TERRA: '#D9714F', TERRA2: '#B9553A', SKY: '#8EC3E6', SKY2: '#5E9CC8', MUSTARD: '#E3B04B', SAFFRON: '#F08A2C', GREEN: '#2E8B57', GREY: '#B9B3A6' };
function buildScenes() {
  const fonts = [['Playfair', '../fonts/Playfair.ttf', {}], ['PlayfairI', '../fonts/PlayfairItalic.ttf', { style: 'italic' }]]
    .map(([n, u, o]) => new FontFace(n, `url(${u})`, o).load().then(f => document.fonts.add(f)).catch(() => console.log('FONT MISSING', n)));
  return Promise.all([...fonts, ...Object.entries(PHOTOS).map(([k, f]) => kbLoadImg(k, f))]);
}

// ---------- time ----------
const SHOT = id => TL.shots.find(s => s.id === id);
const SENT = (id, k = 1, off = 0) => { const s = SHOT(id); return s.start + sentenceStarts(s, Math.max(k, (s.sent || []).length || 1))[k - 1] + off; };
let BT = null;   // beat times (absolute seconds), computed once from the recorded timing
function beats() {
  if (BT) return BT;
  const s1 = SHOT(1), s7 = SHOT(7);
  BT = { st: [1, 2, 3, 4, 5, 6, 7].map(i => SHOT(i).start), end: s7.start + s7.dur,
         hook2: SENT(1, 2), contest2: SENT(2, 2), winner2: SENT(3, 2), look2: SENT(4, 2), kya: SENT(4, 3), lines2: SENT(5, 2), next2: SENT(6, 2) };
  return BT;
}
const STEP = 12;                                           // stop-motion: paper pieces move on 12 fps steps
const stp = T => Math.floor(T * STEP) / STEP;
// v2 (owner, 7 Dec 2026: "keep upgrading"): sound events for the foley pass (scripts/foley.py): one per moment, only on the frame being rendered
let MAIN_PASS = true; const SFX_DONE = new Set();
function sfxOnce(key, T, type) { if (SFX_DONE.has('K' + key)) return; const before = EV.length; sfx(T, T, type); if (EV.length > before) SFX_DONE.add('K' + key); }
function sfx(T, t0, type, o) {
  if (!MAIN_PASS || typeof EV === 'undefined' || (typeof RENDER_T !== 'undefined' && NOW_T !== RENDER_T) || (typeof window !== 'undefined' && window.OVERLAY)) return;
  if (t0 > T || T - t0 >= 1 / FPS - 1e-6) return; const k = type + '@' + t0.toFixed(2); if (SFX_DONE.has(k)) return; SFX_DONE.add(k); EV.push(Object.assign({ t: +t0.toFixed(3), type }, o || {}));
}
// paper lands: a piece appears lifted (bigger, big soft shadow, slightly turned, a little above), drops onto the desk in stop-motion steps,
// squashes a hair and settles. Values above 1 mean "still in the air"; the paper primitives turn that into height, shadow and tilt.
const pop = (T, t0, d = 0.32) => { const st = stp(T); if (st < t0) return 0; sfx(T, t0, 'paper'); const k = map(st, t0, t0 + d); return 1 + 0.14 * (1 - k) * (1 - k) - 0.022 * Math.sin(Math.PI * clamp((k - 0.55) / 0.45)); };
const air = s => clamp((s - 1) / 0.14);          // 0 on the desk … 1 just placed
const breathe = (seed) => 0.004 * Math.sin(stp(typeof NOW_T !== 'undefined' ? NOW_T : 0) * 1.7 + seed);   // paper never sits dead still
const inn = (T, t0, d = 0.4) => easeOut(map(stp(T), t0, t0 + d));
const smo = (T, t0, d = 0.5) => sm(map(T, t0, t0 + d));

// ---------- paper ----------
let GRAIN = null;
function grainTile() {
  if (GRAIN) return GRAIN; GRAIN = mk(540, 540); const g = GRAIN.getContext('2d'), r = rng(7);
  for (let i = 0; i < 4200; i++) { g.fillStyle = r() < 0.55 ? 'rgba(255,255,255,0.05)' : 'rgba(0,0,0,0.10)'; g.fillRect(r() * 540, r() * 540, 1 + r() * 2, 1 + r() * 2); }
  g.strokeStyle = 'rgba(255,248,235,0.05)'; g.lineWidth = 1.1;
  for (let i = 0; i < 110; i++) { const x = r() * 540, y = r() * 540, a = r() * Math.PI, l = 16 + r() * 50; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + Math.cos(a) * l * 0.5 + 5, y + Math.sin(a) * l * 0.5, x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); }
  return GRAIN;
}
function shadow(c, lift = 1) { c.shadowColor = `rgba(4,8,18,${0.38 + 0.12 * lift})`; c.shadowBlur = 16 + 18 * lift; c.shadowOffsetY = 6 + 9 * lift; c.shadowOffsetX = 2 * lift; }
function noShadow(c) { c.shadowColor = 'transparent'; c.shadowBlur = 0; c.shadowOffsetY = 0; c.shadowOffsetX = 0; }
// torn or clean paper rectangle centred on (x, y): fill, a lighter cut edge, grain on top
function paper(c, x, y, w, h, col, { rot = 0, seed = 1, torn = 0, lift = 1, s = 1, alpha = 1 } = {}) {
  if (s <= 0 || alpha <= 0) return; const a = air(s); lift = lift * (1 + a * 2.4);
  c.save(); c.translate(x, y - a * 46); c.rotate(rot + a * 0.07 + breathe(seed)); c.scale(s, s); c.globalAlpha *= alpha;
  const path = new Path2D(), r = rng(seed);
  if (torn) {
    const st = 30, pts = [];
    for (let i = 0; i <= w; i += st) pts.push([-w / 2 + i, -h / 2 + (r() - 0.5) * torn]);
    for (let i = 0; i <= h; i += st) pts.push([w / 2 + (r() - 0.5) * torn, -h / 2 + i]);
    for (let i = w; i >= 0; i -= st) pts.push([-w / 2 + i, h / 2 + (r() - 0.5) * torn]);
    for (let i = h; i >= 0; i -= st) pts.push([-w / 2 + (r() - 0.5) * torn, -h / 2 + i]);
    pts.forEach(([px, py], i) => (i ? path.lineTo(px, py) : path.moveTo(px, py))); path.closePath();
  } else path.rect(-w / 2, -h / 2, w, h);
  shadow(c, lift); c.fillStyle = col; c.fill(path); noShadow(c);
  c.save(); c.clip(path); c.globalAlpha *= 0.55; c.globalCompositeOperation = 'multiply'; const G = grainTile();
  for (let gx = -w / 2; gx < w / 2; gx += 540) for (let gy = -h / 2; gy < h / 2; gy += 540) c.drawImage(G, gx, gy); c.restore();
  c.strokeStyle = 'rgba(255,255,255,0.28)'; c.lineWidth = 2; c.stroke(path);
  c.restore();
}
// a text set on paper: kind 'strip' (cut strip), 'tape' (masking tape), 'card'
function strip(c, str, x, y, { font = '800 46px Montserrat', col = VC.CREAM, ink = VC.INK, rot = -0.02, seed = 3, s = 1, padX = 34, padY = 22, ls = '2px', alpha = 1, lift = 1, torn = 6 } = {}) {
  if (s <= 0 || alpha <= 0) return;
  c.save(); c.font = font; c.letterSpacing = ls; const m = c.measureText(str), w = m.width + padX * 2, fs = parseInt(font.match(/(\d+)px/)[1]), h = fs * 1.05 + padY * 2; c.restore();
  paper(c, x, y, w, h, col, { rot, seed, torn, lift, s, alpha }); const a = air(s);
  c.save(); c.translate(x, y - a * 46); c.rotate(rot + a * 0.07 + breathe(seed)); c.scale(s, s); c.globalAlpha *= alpha; c.font = font; c.letterSpacing = ls; c.fillStyle = ink; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(str, 0, fs * 0.06); c.restore();
  return w;
}
// headline type straight on the desk (Playfair), optional marker swipe behind one word range
function head(c, str, x, y, { size = 120, font = 'Playfair', weight = 800, col = VC.PAPER, italic = false, rot = 0, s = 1, alpha = 1, align = 'center' } = {}) {
  if (s <= 0 || alpha <= 0) return;
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.globalAlpha *= alpha;
  c.font = `${italic ? 'italic ' : ''}${weight} ${size}px ${italic ? 'PlayfairI, Playfair' : font}`; c.textAlign = align; c.textBaseline = 'alphabetic';
  c.shadowColor = 'rgba(0,0,0,0.45)'; c.shadowBlur = 14; c.shadowOffsetY = 6; c.fillStyle = col; c.fillText(str, 0, 0); c.restore();
}
function headW(str, size, italic = false, weight = 800) { const c = sctx; c.save(); c.font = `${italic ? 'italic ' : ''}${weight} ${size}px ${italic ? 'PlayfairI, Playfair' : 'Playfair'}`; const w = c.measureText(str).width; c.restore(); return w; }
// a marker swipe (rough-edged band) drawn left → right with progress p
function marker(c, x, y, w, h, col, p, seed = 1) {
  if (p <= 0) return; if (p < 0.3 && typeof NOW_T !== 'undefined') sfxOnce('mk' + seed + ':' + Math.round(x) + ':' + Math.round(y), NOW_T, 'marker'); const r = rng(seed), ww = w * p;
  c.save(); c.globalAlpha *= 0.82; c.fillStyle = col; c.beginPath(); c.moveTo(x, y - h / 2 + r() * 6);
  for (let i = 0; i <= 10; i++) c.lineTo(x + ww * i / 10, y - h / 2 + (r() - 0.5) * 8);
  for (let i = 10; i >= 0; i--) c.lineTo(x + ww * i / 10, y + h / 2 + (r() - 0.5) * 8);
  c.closePath(); c.fill(); c.restore();
}
// hand-drawn line through points, drawn with progress p (0..1)
function doodle(c, pts, p, col = VC.TERRA, wdt = 10, wob = 0) {
  if (p <= 0 || pts.length < 2) return; const L = []; let tot = 0;
  for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); L.push(d); tot += d; }
  let left = tot * clamp(p); c.save(); c.strokeStyle = col; c.lineWidth = wdt; c.lineCap = 'round'; c.lineJoin = 'round'; c.beginPath(); c.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length && left > 0; i++) { const f = Math.min(1, left / L[i - 1]), [ax, ay] = pts[i - 1], [bx, by] = pts[i]; c.lineTo(ax + (bx - ax) * f + Math.sin(i * 3.1) * wob, ay + (by - ay) * f + Math.cos(i * 2.3) * wob); left -= L[i - 1]; }
  c.stroke(); c.restore();
}
function ring(c, x, y, rx, ry, p, col = VC.TERRA, wdt = 9) {   // marker circle, drawn on
  if (p <= 0) return; c.save(); c.strokeStyle = col; c.lineWidth = wdt; c.lineCap = 'round'; c.beginPath();
  const a0 = -2.3, a1 = a0 + Math.PI * 2.12 * clamp(p); for (let a = a0; a <= a1; a += 0.05) { const w = 1 + 0.05 * Math.sin(a * 3); c.lineTo(x + Math.cos(a) * rx * w, y + Math.sin(a) * ry * w); }
  c.stroke(); c.restore();
}
function vxArrow(c, x0, y0, x1, y1, p, col = VC.TERRA, wdt = 8) {
  if (p <= 0) return; const mx = (x0 + x1) / 2 + (y1 - y0) * 0.18, my = (y0 + y1) / 2 - (x1 - x0) * 0.18, N = 18, pts = [];
  for (let i = 0; i <= N; i++) { const t = i / N; pts.push([(1 - t) * (1 - t) * x0 + 2 * (1 - t) * t * mx + t * t * x1, (1 - t) * (1 - t) * y0 + 2 * (1 - t) * t * my + t * t * y1]); }
  doodle(c, pts, p, col, wdt);
  if (p > 0.95) { const [ax, ay] = pts[N - 1], ang = Math.atan2(y1 - ay, x1 - ax); c.save(); c.strokeStyle = col; c.lineWidth = wdt; c.lineCap = 'round'; c.beginPath();
    c.moveTo(x1 - Math.cos(ang - 0.5) * 34, y1 - Math.sin(ang - 0.5) * 34); c.lineTo(x1, y1); c.lineTo(x1 - Math.cos(ang + 0.5) * 34, y1 - Math.sin(ang + 0.5) * 34); c.stroke(); c.restore(); }
}
function tape(c, x, y, rot, w = 150, alpha = 0.8) { c.save(); c.translate(x, y); c.rotate(rot); c.globalAlpha *= alpha; c.fillStyle = '#E9DFC8'; c.fillRect(-w / 2, -22, w, 44); c.globalAlpha *= 0.4; c.fillStyle = '#fff'; c.fillRect(-w / 2, -22, w, 7); c.restore(); }
// a real photo pinned as a taped cream print, Ken Burns push toward focus
function print(c, key, x, y, w, T, t0, { rot = -0.03, focus = [0.5, 0.5], push = 0.12, dur = 6, s = 1, cap = '' } = {}) {
  const im = KB_IMG[key]; if (!im || s <= 0) return null; const h = w * im.height / im.width, pad = 22;
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s);
  shadow(c, 1.4); c.fillStyle = VC.PAPER; c.fillRect(-w / 2 - pad, -h / 2 - pad, w + pad * 2, h + pad * 2 + 46); noShadow(c);
  if (cap) { c.font = '600 17px Montserrat'; c.fillStyle = 'rgba(20,24,35,0.75)'; c.textAlign = 'center'; c.fillText(cap, 0, h / 2 + pad + 26); }
  c.save(); c.beginPath(); c.rect(-w / 2, -h / 2, w, h); c.clip();
  const z = 1 + push * sm(map(T, t0, t0 + dur)), [fx, fy] = focus; c.translate(-(fx - 0.5) * w * (z - 1), -(fy - 0.5) * h * (z - 1)); c.scale(z, z); c.drawImage(im, -w / 2, -h / 2, w, h); c.restore();
  c.restore(); tape(c, x - w * 0.38, y - h / 2 - 14, -0.45); tape(c, x + w * 0.38, y - h / 2 - 14, 0.4);
  return { w, h, z: 1 + push * sm(map(T, t0, t0 + dur)) };
}
function credit(c, str, x, y, alpha = 1) { c.save(); c.globalAlpha *= alpha; c.font = '600 22px Montserrat'; c.fillStyle = 'rgba(241,234,221,0.75)'; c.textAlign = 'center'; c.fillText(str, x, y); c.restore(); }
function glyph(c, ch, x, y, size, col, { font = 'Montserrat', weight = 900, rot = 0, s = 1, lift = 1.2, alpha = 1 } = {}) {   // a cut-paper letter
  if (s <= 0) return; const a = air(s); c.save(); c.translate(x, y - a * 46); c.rotate(rot + a * 0.07 + breathe(size)); c.scale(s, s); c.globalAlpha *= alpha; c.font = `${weight} ${size}px ${font}`; c.textAlign = 'center'; c.textBaseline = 'middle';
  shadow(c, lift * (1 + a * 2.4)); c.fillStyle = col; c.fillText(ch, 0, 0); noShadow(c); c.globalAlpha *= 0.35; c.globalCompositeOperation = 'source-atop'; c.drawImage(grainTile(), -size, -size, size * 2, size * 2); c.restore();
}

// ---------- the world: stations down a long desk; the camera glides between them ----------
const SY = i => i * 2000;                                   // station i's top (world y)
// focus moments: [time, world x, world y (station-relative), zoom]; the camera eases toward each and back out at the next
let FOCUS = null;
function focusList() {
  if (FOCUS) return FOCUS; const B = beats(), s = B.st, F = [];
  const add = (t, x, i, yy, z) => F.push([t, x, SY(i) + yy, z]);
  // [time, x, y at frame centre (station-relative), zoom] — zooms grow from just above the captions (AY), sideways shifts stay small
  add(s[0], 540, 0, 960, 1.0); add(B.hook2 - 1.4, 560, 0, 960, 1.04); add(B.hook2, 540, 0, 940, 1.06);
  add(s[1], 540, 1, 960, 1.0); add(s[1] + 1.1, 540, 1, 960, 1.05); add(B.contest2, 540, 1, 950, 1.0);
  add(s[2], 490, 2, 960, 1.04); add(s[2] + 1.7, 600, 2, 960, 1.07); add(B.winner2, 540, 2, 980, 1.0); add(B.winner2 + 2.2, 450, 2, 960, 1.07);
  add(s[3], 540, 3, 960, 1.02); add(s[3] + 2.3, 450, 3, 960, 1.07); add(s[3] + 4.0, 630, 3, 960, 1.07); add(B.look2, 540, 3, 960, 1.0); add(B.kya, 540, 3, 960, 1.05);
  add(s[4], 540, 4, 960, 1.03); add(B.lines2, 590, 4, 960, 1.06); add(B.lines2 + 2.6, 540, 4, 960, 1.02);
  add(s[5], 540, 5, 960, 1.0); add(s[5] + 0.7, 540, 5, 940, 1.06); add(B.next2, 540, 5, 960, 0.99);
  add(s[6], 540, 6, 960, 1.0);
  return (FOCUS = F);
}
function camRaw(T) {
  const F = focusList(); let fx = F[0][1], fy = F[0][2], z = F[0][3];
  for (const [t, x, y, zz] of F) { const k = sm(map(T, t - 0.25, t + 0.75)); if (k <= 0) break; fx = lerp(fx, x, k); fy = lerp(fy, y, k); z = lerp(z, zz, k); }
  return { fx, fy, z };
}
function camera(T) {
  const B = beats(), r = camRaw(T);
  let rot = 0; for (let i = 0; i < B.st.length; i++) { const k = i === 0 ? 1 : sm(map(T, B.st[i] - 0.45, B.st[i] + 0.55)); rot = lerp(rot, (i % 2 ? 0.012 : -0.01), k); }
  const punch = (t0, amt) => { const d = T - t0; return d >= 0 && d < 0.45 ? amt * Math.exp(-d * 9) * Math.cos(d * 38) : 0; };
  const pz = punch(B.winner2 + 2.2, 0.05) + punch(B.kya, 0.06) + punch(B.contest2, 0.025);
  const fx = r.fx + Math.sin(T * 0.37) * 12, fy = r.fy + Math.sin(T * 0.29) * 10;
  return { fx, fy, z: r.z * (1 + pz) * (1 + 0.012 * Math.sin(T * 0.6)), rot: rot + Math.sin(T * 0.21) * 0.004, y: fy - H / 2, x: 0 };
}
function desk(c, cam) {
  c.fillStyle = VC.NAVY; c.fillRect(-200, cam.y - 400, W + 400, H + 800);
  const g = c.createLinearGradient(0, cam.y, 0, cam.y + H); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.25)'); c.fillStyle = g; c.fillRect(-200, cam.y - 400, W + 400, H + 800);
  const G = grainTile(), y0 = Math.floor((cam.y - 400) / 540) * 540; for (let gy = y0; gy < cam.y + H + 400; gy += 540) for (let gx = -540; gx < W + 540; gx += 540) c.drawImage(G, gx, gy);
}
// fixed collage blocks on the desk (world-anchored, so the camera visibly travels over them)
const BLOCKS = [[820, 600, 520, 1100, 'TERRA', 0.12], [180, 1500, 460, 700, 'CREAM', -0.08], [140, 2700, 520, 1200, 'SKY', -0.1], [900, 3500, 420, 600, 'MUSTARD', 0.09],
  [860, 4600, 560, 1000, 'TERRA', 0.07], [160, 6300, 500, 1300, 'SKY', -0.06], [900, 8300, 480, 1100, 'CREAM', 0.1], [200, 9500, 420, 700, 'TERRA', -0.12], [880, 10600, 520, 1000, 'SKY', 0.08], [160, 12300, 500, 900, 'MUSTARD', -0.09]];
function blocks(c, cam) { BLOCKS.forEach(([x, y, w, h, col, rot], i) => { if (Math.abs(y - (cam.y + H / 2)) < H + h) paper(c, x, y, w, h, VC[col], { rot, seed: 40 + i, torn: 16, lift: 0.6, alpha: col === 'CREAM' ? 0.9 : 0.95 }); }); }

// ---------- stations ----------
function st0(c, T, B) {   // "This rupee sign... didn't even exist before 2010! So who made it?"
  const y = SY(0), tb = B.hook2 - 1.6, mv = inn(T, tb, 0.5), tq = B.hook2;
  strip(c, 'THIS SIGN', 540, y + 470, { s: pop(T, 0.05), rot: -0.04, col: VC.CREAM, font: '800 40px Montserrat', ls: '6px', alpha: 1 - inn(T, tb, 0.3) });
  glyph(c, '₹', lerp(540, 300, mv) + Math.sin(T * 1.3) * 6, y + lerp(900, 880, mv), lerp(700, 380, mv), VC.PAPER, { s: T < 0.04 ? 1.06 : 1 + (1 - pop(T, 0, 0.3)) * 0.06, rot: -0.05 + Math.sin(stp(T) * 2) * 0.01, lift: 1.6 });
  // before 2010 people wrote "Rs."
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
    strip(c, 'WHO DESIGNED IT?', 540, y + 1150, { s: pop(T, tq + 0.6), col: VC.MUSTARD, font: '800 38px Montserrat', ls: '4px', rot: -0.02 }); }
}
function st1(c, T, B) {   // "In 2009 the government held a contest: design a sign for the rupee! Over 3,000 designs came in!"
  const y = SY(1), t0 = B.st[1], tc = B.contest2, out = 1 - inn(T, tc - 0.15, 0.35);   // everything clears for the 3,000 grid
  c.save(); c.globalAlpha *= out;
  ['2', '0', '0', '9'].forEach((d, i) => glyph(c, d, 300 + i * 160, y + 470, 230, i % 2 ? VC.SKY : VC.CREAM, { font: 'Playfair', weight: 800, s: pop(T, t0 + 0.15 + i * 0.12), rot: (i % 2 ? 0.05 : -0.04) }));
  // the government's notice
  const tn = t0 + 1.1, sN = pop(T, tn, 0.4);
  if (sN > 0) { c.save(); paper(c, 540, y + 900, 760, 600, VC.PAPER, { rot: -0.025, seed: 21, s: sN, lift: 1.3 });
    c.translate(540, y + 900); c.rotate(-0.025); c.scale(sN, sN);
    c.fillStyle = VC.TERRA2; c.fillRect(-380, -300, 760, 86); c.font = '800 40px Montserrat'; c.letterSpacing = '6px'; c.fillStyle = VC.PAPER; c.textAlign = 'center'; c.fillText('OPEN CONTEST · 2009', 0, -244);
    c.letterSpacing = '0px'; c.font = '700 38px Playfair'; c.fillStyle = VC.INK; c.fillText('Design a symbol for the', 0, -150); c.fillText('Indian Rupee', 0, -100);
    c.strokeStyle = 'rgba(20,24,35,0.18)'; c.lineWidth = 3; for (let i = 0; i < 4; i++) { c.beginPath(); c.moveTo(-300, -30 + i * 44); c.lineTo(300 - (i === 3 ? 180 : 0), -30 + i * 44); c.stroke(); }
    c.restore();
    tape(c, 230, y + 600, -0.5); tape(c, 850, y + 610, 0.45); }
  // sketches being tried on the notice
  const tsk = t0 + 2.6;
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
  const sw = pop(T, t0 + 0.1, 0.45);
  if (sw > 0) { paper(c, 300, y + 640, 300, 380, VC.PAPER, { rot: -0.06, seed: 31, s: sw, lift: 1.4 });
    c.save(); c.translate(300, y + 640); c.rotate(-0.06); c.scale(sw, sw); c.font = '900 230px Montserrat'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = VC.INK; c.globalAlpha = 0.9; c.fillText('₹', 0, -10);
    c.font = '700 26px Montserrat'; c.letterSpacing = '4px'; c.fillStyle = VC.TERRA2; c.fillText('ENTRY', 0, 150); c.restore();
    strip(c, 'THE WINNER', 300, y + 420, { s: pop(T, t0 + 0.5), col: VC.MUSTARD, font: '800 38px Montserrat', ls: '5px', rot: 0.04 }); }
  // IIT Bombay (real photo) + the name
  const tp = t0 + 1.7;
  const pr = print(c, 'iitb', 650, y + 820, 450, T, tp, { rot: 0.035, focus: [0.48, 0.55], push: 0.14, s: pop(T, tp, 0.4), cap: 'IIT Bombay · Shishirdasika · Wikimedia · CC BY-SA 4.0' });
  if (pr) ring(c, 630, y + 828, 135, 56, inn(T, tp + 0.8, 0.6), VC.TERRA, 8);
  const tw = B.winner2, nOut = 1 - inn(T, tw - 0.1, 0.3);
  strip(c, 'IIT BOMBAY STUDENT', 520, y + 1090, { s: pop(T, tp + 0.5), col: VC.SKY, font: '800 40px Montserrat', ls: '4px', rot: -0.03, alpha: nOut });
  head(c, 'D. Udaya Kumar', 540, y + 1215, { size: 92, col: VC.PAPER, s: pop(T, tp + 0.9, 0.35), alpha: nOut });
  c.save(); c.globalAlpha *= nOut; marker(c, 260, y + 1235, 560, 18, VC.TERRA, inn(T, tp + 1.2, 0.5), 9); c.restore();
  // 15 July 2010: a timeline draws itself; then the Cabinet's stamp
  if (T > tw - 0.05) { const p = inn(T, tw, 0.9), x0 = 220, x1 = 860, ly = y + 1200;
    doodle(c, [[x0, ly], [x1, ly]], p, VC.CREAM, 8);
    strip(c, '2009', x0 + 20, ly - 70, { s: pop(T, tw), font: '800 34px Montserrat', col: VC.CREAM, rot: -0.04 });
    if (p > 0.95) { c.save(); c.fillStyle = VC.TERRA; c.beginPath(); c.arc(x1 - 60, ly, 18, 0, Math.PI * 2); c.fill(); c.restore();
      strip(c, '15 JULY 2010', x1 - 160, ly - 80, { s: pop(T, tw + 0.85), font: '800 40px Montserrat', col: VC.TERRA, ink: VC.PAPER, rot: 0.03 }); } }
  const ta = tw + 2.2, sa = T > ta ? (T < ta + 0.17 ? 1.5 : 1) : 0;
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
  const tr = t0 + 2.3, tR = t0 + 4.0;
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
}
function st4(c, T, B) {   // "And the two lines on top? According to the government, they recall the tricolour... and are also an 'equals' sign."
  const y = SY(4), t0 = B.st[4], t2 = B.lines2, te = t2 + 2.6;
  const lift = 140 * inn(T, t0 + 0.6, 0.6) * (1 - inn(T, te, 0.5));
  anatomy(c, 540, y + 980, 400, T, { bars: inn(T, t0 + 0.3, 0.3), lift, s: pop(T, t0 + 0.05, 0.4) * (1 - inn(T, te, 0.4) * 0.15) });
  if (T > t0 + 0.9 && T < t2) { vxArrow(c, 300, y + 540, 420, y + 720, inn(T, t0 + 0.9, 0.5), VC.MUSTARD, 8); strip(c, 'THE TWO LINES?', 340, y + 480, { s: pop(T, t0 + 0.9), col: VC.MUSTARD, font: '800 40px Montserrat', ls: '4px', rot: -0.04 }); }
  // the tricolour (real photo + three paper stripes)
  if (T > t2 - 0.1 && T < te + 0.3) { print(c, 'flag', 600, y + 590, 400, T, t2, { rot: 0.04, focus: [0.58, 0.45], push: 0.16, s: pop(T, t2, 0.4) * (1 - inn(T, te, 0.3)), cap: 'Sisheer Philip · Wikimedia · CC BY-SA 4.0' });
    strip(c, 'TIRANGE KI YAAD', 330, y + 790, { s: pop(T, t2 + 1.1) * (1 - inn(T, te, 0.3)), col: VC.CREAM, font: '800 34px Montserrat', ls: '4px', rot: -0.05 }); }
  // ... and an equals sign
  if (T > te) { const s = pop(T, te + 0.3, 0.4); glyph(c, '=', 540, y + 600, 400, VC.TERRA, { s, rot: -0.03 }); strip(c, 'EQUALS · BARABARI', 540, y + 1230, { s: pop(T, te + 0.6), col: VC.SKY, font: '800 40px Montserrat', ls: '4px', rot: -0.02 }); }
}
function st5(c, T, B) {   // "So next time you write the rupee sign... remember, it's a student's design that the whole country adopted!"
  const y = SY(5), t0 = B.st[5], t2 = B.next2;
  // a notebook page; the sign gets written on it (reveal + pen)
  const sn = pop(T, t0 + 0.05, 0.4);
  if (sn > 0) { paper(c, 540, y + 820, 780, 900, VC.PAPER, { rot: 0.02, seed: 91, s: sn, lift: 1.3 });
    c.save(); c.translate(540, y + 820); c.rotate(0.02); c.scale(sn, sn); c.strokeStyle = 'rgba(94,156,200,0.45)'; c.lineWidth = 3; for (let i = -6; i <= 8; i++) { c.beginPath(); c.moveTo(-390, i * 56); c.lineTo(390, i * 56); c.stroke(); }
    c.strokeStyle = 'rgba(217,113,79,0.6)'; c.beginPath(); c.moveTo(-300, -450); c.lineTo(-300, 450); c.stroke();
    const p = inn(T, t0 + 0.7, 1.6); c.save(); c.beginPath(); c.rect(-390, -450, 780 * p, 900); c.clip(); c.font = '900 520px Montserrat'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = '#23407A'; c.fillText('₹', 30, 20); c.restore();
    if (p > 0 && p < 1) { c.save(); c.translate(-390 + 780 * p, 20 + Math.sin(T * 30) * 40); c.rotate(0.6); c.fillStyle = VC.INK; c.fillRect(-10, -200, 20, 200); c.fillStyle = VC.MUSTARD; c.fillRect(-10, -200, 20, 60); c.restore(); }
    c.restore(); }
  // one student's design spreads to the whole country: little ₹ chips fanning out in rings
  if (T > t2) { const k = clamp((T - t2) / 3.2); for (let ringI = 0; ringI < 4; ringI++) { const n = 10 + ringI * 8, R = 260 + ringI * 140; for (let i = 0; i < n; i++) { const a = (i / n) * Math.PI * 2 + ringI * 0.3 + T * 0.05;
          const show = k * 4 - ringI - i / n; if (show <= 0) continue; const sx = 540 + Math.cos(a) * R, sy = y + 820 + Math.sin(a) * R * 1.35;
          if (sy < y + 300 || sy > y + 1250 || sx < 110 || sx > 880) continue; paper(c, sx, sy, 58, 58, [VC.TERRA, VC.SKY, VC.MUSTARD, VC.CREAM][(i + ringI) % 4], { rot: a, seed: 200 + i + ringI * 40, s: backOut(clamp(show)) * 1, lift: 0.5 });
          c.save(); c.translate(sx, sy); c.rotate(a); c.font = '900 40px Montserrat'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = VC.INK; c.globalAlpha = clamp(show); c.fillText('₹', 0, 2); c.restore(); } }
    strip(c, "ONE STUDENT'S DESIGN", 540, y + 430, { s: pop(T, t2 + 0.2), col: VC.CREAM, font: '800 46px Montserrat', ls: '4px', rot: -0.03 });
    strip(c, 'adopted by the whole country', 540, y + 1210, { font: 'italic 700 54px PlayfairI, Playfair', col: VC.TERRA, ink: VC.PAPER, s: pop(T, t2 + 1.4, 0.4), rot: -0.02, ls: '0px' }); }
}
function st6(c, T, B) {   // end card (CTA)
  const y = SY(6), t0 = B.st[6], s = pop(T, t0 + 0.05, 0.45);
  paper(c, 540, y + 780, 820, 700, VC.PAPER, { rot: -0.02, seed: 111, s, lift: 1.4 });
  if (s > 0) { c.save(); c.translate(540, y + 780); c.rotate(-0.02); c.scale(s, s); kbEyes(c, 0, -170, 70, T, 'kya', 3);
    c.font = '900 110px Playfair'; c.textAlign = 'center'; c.fillStyle = VC.INK; c.fillText('Kya Baat', 0, 40); c.font = '800 44px Montserrat'; c.letterSpacing = '12px'; c.fillStyle = VC.TERRA2; c.fillText('FACTS', 0, 120);
    c.letterSpacing = '0px'; c.font = 'italic 600 40px PlayfairI, Playfair'; c.fillStyle = VC.INK; c.fillText('Aise aur facts ke liye', 0, 230); c.restore(); }
  const b = pop(T, t0 + 0.7, 0.4), pulse = 1 + Math.sin(T * 5) * 0.03;
  strip(c, CTA.button, 540, y + 1220, { s: b * pulse, col: VC.TERRA, ink: VC.PAPER, font: '900 64px Montserrat', ls: '6px', rot: -0.03, padX: 60, padY: 28 });
  const hl = CTA.handles_line || SERIES.handles_line; if (hl) [].concat(hl).forEach((l, i) => credit(c, l, 540, y + 1320 + i * 40, inn(T, t0 + 1.1)));
}
const STATIONS = [st0, st1, st2, st3, st4, st5, st6];

// small paper brand tag (top-left, inside the safe zone)
function vxTag(c, T) { c.save(); paper(c, 350, 250, 400, 64, VC.CREAM, { rot: -0.03, seed: 5, lift: 0.8 }); c.translate(350, 250); c.rotate(-0.03); kbEyes(c, -158, 0, 15, T, 'kya', 1);
  c.font = '800 26px Montserrat'; c.letterSpacing = '4px'; c.fillStyle = VC.INK; c.textAlign = 'left'; c.textBaseline = 'middle'; c.fillText('KYA BAAT FACTS', -118, 2); c.restore(); }

// near layer: big out-of-focus paper scraps at the frame edges, moving faster than the desk (they are closer to the lens)
const NEAR = [[-60, 900, 260, 520, 'TERRA', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [-80, 3900, 300, 480, 'SKY', -0.25], [1150, 5200, 260, 560, 'MUSTARD', 0.18],
  [-70, 6700, 280, 600, 'CREAM', 0.12], [1140, 8000, 300, 520, 'TERRA', -0.2], [-60, 9300, 260, 560, 'SKY', 0.22], [1150, 10700, 280, 480, 'CREAM', -0.12], [-80, 12000, 300, 600, 'TERRA', 0.16]];
const AY = 1150;   // zoom anchor (screen y): just above the captions, so pushing in moves content UP, never into the captions
function layerT(c, cam, k) { c.translate(W / 2, AY); c.rotate(cam.rot * k); c.scale(1 + (cam.z - 1) * k, 1 + (cam.z - 1) * k); c.translate(-(W / 2 + (cam.fx - W / 2) * k), -(cam.fy * k + AY - H / 2)); }   // the focus point (fx, fy) lands at the frame centre; k = depth (parallax)
function drawWorld(c, T, cam) {
  const B = beats();
  // far: the coloured blocks sit lower than the desk surface → they move a little slower and are softly out of focus
  c.save(); layerT(c, cam, 1); desk(c, { y: cam.fy - H / 2 }); c.restore();
  c.save(); layerT(c, cam, 0.82); c.filter = 'blur(1.6px) brightness(0.92)'; blocks(c, { y: cam.fy * 0.82 - H / 2 }); c.filter = 'none'; c.restore();
  // mid: everything that is talked about
  c.save(); layerT(c, cam, 1); STATIONS.forEach((fn, i) => { if (Math.abs(SY(i) + 960 - cam.fy) < 2300) fn(c, T, B); }); c.restore();
  // near: out-of-focus scraps passing the lens
  c.save(); layerT(c, cam, 1.35); c.filter = 'blur(7px)';
  NEAR.forEach(([x, y, w, h, col, rot], i) => { if (Math.abs(y - cam.fy * 1.35) < H * 1.2) paper(c, x, y, w, h, VC[col], { rot, seed: 300 + i, torn: 22, lift: 2.2, alpha: 0.95 }); });
  c.filter = 'none'; c.restore();
}
let MB = null;   // motion-blur buffer
function world(c, T) {
  const B = beats(), cam = camera(T), prev = camera(T - 1 / FPS), v = Math.hypot(cam.fx - prev.fx, cam.fy - prev.fy) + Math.abs(cam.z - prev.z) * 900;
  if (v > 45 && !window.CLEAN) {   // only the fast glides between stations          // camera moving fast: blend three sub-frames (shutter) into a buffer
    if (!MB) MB = mk(W, H); const m = MB.getContext('2d'), n = 3;
    for (let k = 0; k < n; k++) { const tk = T - (k / n) * 0.45 / FPS; MAIN_PASS = k === 0; m.save(); m.globalAlpha = k === 0 ? 1 : 1 / (k + 1); drawWorld(m, tk, camera(tk)); m.restore(); }
    MAIN_PASS = true; c.drawImage(MB, 0, 0);
  } else drawWorld(c, T, cam);
  B.st.slice(1).forEach(t => sfx(T, t - 0.3, 'glide'));                                   // the camera's swish between stations
  sfx(T, B.contest2, 'riffle'); sfx(T, B.winner2 + 2.2, 'stamp'); sfx(T, B.kya, 'kyaburst'); sfx(T, B.st[1] + 2.6, 'scribble'); sfx(T, B.st[5] + 0.7, 'scribble', { d: 1.6 });
  // light: a soft warm pool drifting over the desk + edge falloff; hand-made grain that changes on every step
  c.save(); const lx = 540 + Math.sin(T * 0.23) * 300, ly = 760 + Math.cos(T * 0.17) * 260, g = c.createRadialGradient(lx, ly, 80, lx, ly, 1100);
  g.addColorStop(0, 'rgba(255,214,160,0.16)'); g.addColorStop(0.6, 'rgba(255,214,160,0.03)'); g.addColorStop(1, 'rgba(0,0,0,0.30)');
  c.globalCompositeOperation = 'soft-light'; c.fillStyle = g; c.fillRect(0, 0, W, H); c.globalCompositeOperation = 'source-over';
  const G = grainTile(), j = Math.floor(stp(T) * STEP) % 4; c.globalAlpha = 0.22; c.globalCompositeOperation = 'overlay';
  for (let gx = -(j * 97 % 540); gx < W; gx += 540) for (let gy = -(j * 131 % 540); gy < H; gy += 540) c.drawImage(G, gx, gy); c.restore();
  if (T < B.st[6]) vxTag(c, T);
}
// the cover: same paper world, cover type (Instagram grid crop = centre 1080 x 1440, so words stay between y 300 and 1600)
function voxCover(c, T) {
  document.querySelectorAll('#rough0 feDisplacementMap, #rough1 feDisplacementMap, #rough2 feDisplacementMap').forEach(e => e.setAttribute('scale', '0'));   // crisp type on the cover
  const cam = { y: 0, x: 0 }; c.save(); desk(c, cam); blocks(c, cam);
  glyph(c, '₹', 560, 1010, 760, VC.PAPER, { rot: -0.05, lift: 1.8 });
  head(c, 'Kisne', 430, 470, { size: 150, italic: true, col: VC.PAPER, rot: -0.03 });
  head(c, 'banaya?', 560, 610, { size: 150, italic: true, col: VC.PAPER, rot: -0.03 });
  marker(c, 300, 635, 520, 32, VC.TERRA, 1, 4);
  doodle(c, [[870, 400], [915, 370], [940, 410], [915, 460], [890, 490], [890, 530]], 1, VC.SKY, 12); c.fillStyle = VC.SKY; c.beginPath(); c.arc(890, 570, 9, 0, Math.PI * 2); c.fill();
  strip(c, 'EK STUDENT NE!', 540, 1440, { col: VC.MUSTARD, font: '900 64px Montserrat', ls: '4px', rot: -0.04, padX: 46, padY: 26 });
  strip(c, 'THE STORY OF THE RUPEE SIGN', 540, 1560, { col: VC.CREAM, font: '800 34px Montserrat', ls: '4px', rot: 0.02 });
  vxTag(c, T); c.restore();
}
const SHOTS = {};
[1, 2, 3, 4, 5, 6, 7].forEach(id => { SHOTS[id] = (ctx, u, p, sh, t, post) => {
  ctx.fillStyle = VC.NAVY; ctx.fillRect(0, 0, W, H);
  post.noLogo = true; const T = sh.start + u;
  if (window.CLEAN) voxCover(ctx, T);       // cover (art-only frame, thumbnail "plain": true): this reel draws its own paper cover
  else post.ui = c => world(c, T);
}; });

// captions: small, crisp, on the desk; the spoken word underlined in terracotta (replaces the engine's gold lower-third for this reel)
subtitle = function (ctx, sh, u) {
  if (!sh.en) return; const lead = sh.vStart - sh.start, t0 = lead - 0.1, t1 = lead + sh.speech + 0.25; if (u < t0 || u > t1) return;
  ctx.save(); ctx.font = '700 46px Montserrat'; ctx.letterSpacing = '0px';
  const words = sh.en.split(' '), lines = []; let cur = [];
  words.forEach(w => { const t = cur.concat(w).join(' '); if (cur.length && ctx.measureText(t).width > SUB_STYLE.maxW) { lines.push(cur); cur = [w]; } else cur.push(w); }); if (cur.length) lines.push(cur);
  const wts = words.map(w => w.replace(/[^\w]/g, '').length + 1.5 + (/[,.:!?]/.test(w) ? 2.2 : 0)), tot = wts.reduce((a, b) => a + b, 0);
  const f = clamp((u - lead) / sh.speech, 0, 0.9999) * tot; let acc = 0, ci = 0; for (let i = 0; i < words.length; i++) { if (f >= acc) ci = i; acc += wts[i]; }
  let idx = 0, li0 = 0; for (let l = 0; l < lines.length; l++) { if (ci >= idx && ci < idx + lines[l].length) { li0 = l; break; } idx += lines[l].length; }
  const g0 = li0 - (li0 % 2), grp = lines.slice(g0, g0 + 2); let wi = lines.slice(0, g0).reduce((a, l) => a + l.length, 0);
  const a = Math.min(map(u, t0, t0 + 0.1), 1 - map(u, t1 - 0.1, t1)); ctx.globalAlpha = a;
  const lh = 62, yb = SUB_STYLE.bottom - (grp.length - 1) * lh;
  { const bw = Math.max(...grp.map(ln => ctx.measureText(ln.join(' ')).width)) + 56, bh = grp.length * lh + 26;   // dark paper strip: captions stay readable over anything
    ctx.save(); ctx.globalAlpha = a * 0.78; ctx.fillStyle = VC.NAVY2; ctx.translate(FW / 2, yb - 44 + bh / 2 - 13); ctx.rotate(-0.008); ctx.fillRect(-bw / 2, -bh / 2, bw, bh); ctx.restore(); ctx.globalAlpha = a; }
  grp.forEach((ln, k) => { const sp = ctx.measureText(' ').width, ws = ln.map(w => ctx.measureText(w).width), full = ws.reduce((x, y) => x + y, 0) + sp * (ln.length - 1); let x = FW / 2 - full / 2; const y = yb + k * lh;
    ln.forEach((w, j) => { const on = wi === ci && u >= lead; ctx.textAlign = 'left'; ctx.shadowColor = 'rgba(0,0,0,0.85)'; ctx.shadowBlur = 14; ctx.shadowOffsetY = 3; ctx.fillStyle = VC.PAPER; ctx.fillText(w, x, y);
      ctx.shadowColor = 'transparent'; if (on) { ctx.fillStyle = VC.TERRA; ctx.fillRect(x, y + 10, ws[j], 7); } x += ws[j] + sp; wi++; }); });
  ctx.restore();
};
