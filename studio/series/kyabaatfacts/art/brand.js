// ===== Kya Baat Facts look (loaded after templates.js): Montserrat, yellow/ink/punch, googly-eyes mascot, fact cards, end card =====
const KB = { Y: '#FFC83D', DOT: '#F5BA28', INK: '#14123A', INK2: '#262260', RED: '#FF4B3E', W: '#FFFFFF' };

// text defaults to Montserrat (the shared library defaults to Cinzel)
const _kbText = text, _kbTextFit = textFit;
text = function (ctx, str, x, y, o = {}) { return _kbText(ctx, str, x, y, Object.assign({ font: 'Montserrat', strokeCol: KB.INK }, o)); };
textFit = function (ctx, str, x, y, o = {}, maxW = 960) { return _kbTextFit(ctx, str, x, y, Object.assign({ font: 'Montserrat', strokeCol: KB.INK }, o), maxW); };

// one googly eye: look = [-1..1, -1..1], lid 0..1 (closes from the top), brow raise in eye radii
function kbEye(c, x, y, r, look = [0.6, -0.6], o = {}) {
  const { lid = 0, brow = 0, pupil = 0.44, ink = KB.INK, brows = true } = o;
  c.save(); c.lineWidth = Math.max(2, r * 0.2); c.strokeStyle = ink;
  c.fillStyle = KB.W; c.beginPath(); c.arc(x, y, r, 0, Math.PI * 2); c.fill();
  const pr = r * pupil, px = x + look[0] * r * 0.3, py = y + look[1] * r * 0.3;
  c.fillStyle = ink; c.beginPath(); c.arc(px, py, pr, 0, Math.PI * 2); c.fill();
  c.fillStyle = KB.W; c.beginPath(); c.arc(px + pr * 0.32, py - pr * 0.45, pr * 0.24, 0, Math.PI * 2); c.fill();
  if (lid > 0) { c.save(); c.beginPath(); c.arc(x, y, r, 0, Math.PI * 2); c.clip(); c.fillStyle = o.lidCol || KB.Y; c.fillRect(x - r, y - r, 2 * r, 2 * r * lid); c.restore(); c.beginPath(); c.moveTo(x - r, y - r + 2 * r * lid); c.lineTo(x + r, y - r + 2 * r * lid); c.stroke(); }
  c.beginPath(); c.arc(x, y, r, 0, Math.PI * 2); c.stroke();
  if (brows) { c.lineCap = 'round'; c.lineWidth = r * 0.24; c.beginPath(); c.arc(x, y - r * 1.55 - brow * r, r * 0.9, Math.PI * 1.15, Math.PI * 1.85); c.stroke(); }
  c.restore();
}
// the mascot: two eyes, with a blink and a mood ('kya' | 'hmm' | 'sach' | 'wow')
function kbEyes(c, x, y, r, t, mood = 'kya', seed = 0) {
  const bl = ((t + seed * 1.7) % 3.1) < 0.12 ? 0.9 : 0;
  const M = { kya: [[0.6, -0.6], 0, 0], hmm: [[-0.7, 0.3], 0.45, -0.2], sach: [[0, 0], 0, 0.45], wow: [[0, 0], 0, 0.6] }[mood] || [[0.6, -0.6], 0, 0];
  const pupil = mood === 'wow' ? 0.24 : 0.44, g = r * 0.12;
  kbEye(c, x - r - g, y, r, M[0], { lid: Math.max(M[1], bl), brow: M[2] * (mood === 'sach' ? 0 : 1), pupil });
  kbEye(c, x + r + g, y, r, M[0], { lid: Math.max(M[1], bl), brow: M[2], pupil });
}

// backgrounds
function kbYellow(ctx, t, drift = 1) {
  ctx.fillStyle = KB.Y; ctx.fillRect(0, 0, W, H);
  const step = 54, off = (t * 8 * drift) % step; ctx.fillStyle = KB.DOT;
  for (let y = -step; y < H + step; y += step) for (let x = -step; x < W + step; x += step) {
    const sx = x + ((Math.round(y / step) % 2) ? step / 2 : 0) + off, sy = y + off; ctx.beginPath(); ctx.arc(sx, sy, 6, 0, Math.PI * 2); ctx.fill();
  }
}
function kbNight(ctx, t, top = '#0C0A26', bot = '#262260') {
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, top); g.addColorStop(1, bot); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  const r = rng(7); for (let i = 0; i < 70; i++) { const x = r() * W, y = r() * H * 0.7, s = 1.5 + r() * 3, tw = 0.5 + 0.5 * Math.sin(t * 2 + i); ctx.fillStyle = rgba('#FFE9A8', 0.25 + 0.5 * tw); ctx.beginPath(); ctx.arc(x, y, s, 0, Math.PI * 2); ctx.fill(); }
}
// sticker panel: navy hard shadow + outline
function kbPanel(c, x, y, w, h, fill = KB.W, r = 40, sh = 14) {
  c.save(); c.fillStyle = KB.INK; c.beginPath(); c.roundRect(x + sh, y + sh, w, h, r); c.fill();
  c.fillStyle = fill; c.strokeStyle = KB.INK; c.lineWidth = 10; c.beginPath(); c.roundRect(x, y, w, h, r); c.fill(); c.stroke(); c.restore();
}
// fact card: big number, label, source line; pops in at time `at` (seconds into the shot)
function kbFact(c, u, F, y = 330, at = 0.2, col = KB.RED) {
  const b = backOut(map(u, at, at + 0.45)); if (b <= 0) return;
  c.save(); c.translate(540, y + 130); c.scale(b, b); c.translate(-540, -(y + 130));
  kbPanel(c, 90, y, 900, 290, KB.W);
  c.fillStyle = col; c.beginPath(); c.roundRect(90, y, 900, 64, [40, 40, 0, 0]); c.fill();
  text(c, F.label, 540, y + 46, { size: 34, weight: 900, color: KB.W, ls: 4, shadow: 0 });
  textFit(c, F.big, 540, y + 200, { size: 128, weight: 900, color: KB.INK, shadow: 0 }, 820);
  c.restore();
  if (F.src) text(c, 'SOURCE: ' + F.src, 540, y + 360, { size: 28, weight: 800, color: KB.W, ls: 2, alpha: ease(u, at + 0.3, at + 0.7), stroke: 7, shadow: 0 });
}
// category badge pill (top)
function kbBadge(c, label, col, a = 1, y = 220) {
  c.save(); c.globalAlpha = a; c.font = '900 34px Montserrat'; c.letterSpacing = '3px';
  const w = c.measureText(label).width + 80, x = 540 - w / 2;
  c.fillStyle = KB.INK; c.beginPath(); c.roundRect(x + 7, y + 7, w, 66, 33); c.fill();
  c.fillStyle = col; c.strokeStyle = KB.INK; c.lineWidth = 6; c.beginPath(); c.roundRect(x, y, w, 66, 33); c.fill(); c.stroke(); c.restore();
  text(c, label, 540, y + 45, { size: 34, weight: 900, color: KB.W, ls: 3, alpha: a, shadow: 0 });
}
// stacked logo: KYA / BAAT! (eyes over the AA) / FACTS pill, centred at x,y with scale s
function kbLogo(c, x, y, s, t = 0, a = 1) {
  c.save(); c.globalAlpha = a; c.translate(x, y); c.scale(s, s);
  text(c, 'KYA', 0, -40, { size: 190, weight: 900, color: KB.INK, shadow: 0 });
  c.font = '900 240px Montserrat'; c.letterSpacing = '0px'; const word = 'BAAT!', tw = c.measureText(word).width, x0 = -tw / 2;
  text(c, word, 0, 190, { size: 240, weight: 900, color: KB.INK, shadow: 0 });
  for (const i of [1, 2]) { c.font = '900 240px Montserrat'; const ax = x0 + c.measureText(word.slice(0, i)).width + c.measureText('A').width / 2; kbEye(c, ax, 22, 62, [0.6, -0.6], { lid: ((t % 3.1) < 0.12) ? 0.9 : 0 }); }
  c.font = '900 84px Montserrat'; c.letterSpacing = '2px'; const fw = c.measureText('FACTS').width + 90;
  c.fillStyle = KB.INK; c.beginPath(); c.roundRect(-fw / 2, 240, fw, 120, 60); c.fill();
  text(c, 'FACTS', 0, 330, { size: 84, weight: 900, color: KB.Y, ls: 2, shadow: 0 });
  c.restore();
}
// small corner logo on every shot: eyes + wordmark
logo = function (ctx, a = 1) {
  ctx.save(); ctx.font = '900 30px Montserrat'; ctx.letterSpacing = '2px'; const tw = ctx.measureText('KYA BAAT FACTS').width; ctx.restore();
  ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = rgba(KB.INK, 0.6); ctx.beginPath(); ctx.roundRect(36, 108, 152 + tw + 30 - 36, 70, 35); ctx.fill(); ctx.restore();   // pill sized to the text
  ctx.save(); ctx.globalAlpha = a; kbEye(ctx, 82, 143, 17, [0.6, -0.6], { brows: false }); kbEye(ctx, 122, 143, 17, [0.6, -0.6], { brows: false }); ctx.restore();
  text(ctx, 'KYA BAAT FACTS', 152, 155, { size: 30, weight: 900, color: KB.Y, align: 'left', ls: 2, alpha: a, shadow: 0 });
};
// end card: yellow, logo, line, FOLLOW / SUBSCRIBE button, handles
endCard = function (ctx, u, p, sh, t, post) {
  kbYellow(ctx, t);
  post.noLogo = true;
  post.ui = c => {
    const a = ease(u, 0.05, 0.45), s = lerp(0.9, 1, backOut(map(u, 0.05, 0.6)));
    kbLogo(c, 540, 640, 1.0 * s, t, a);
    text(c, 'Aise aur facts ke liye', 540, 1180, { size: 60, weight: 900, color: KB.INK, alpha: ease(u, 0.5, 0.9), shadow: 0 });
    const b = backOut(map(u, 0.8, 1.25));
    if (b > 0) { const pu = 1 + Math.sin(u * 5) * 0.025; c.save(); c.translate(540, 1340); c.scale(b * pu, b * pu); const label = CTA.button; c.font = '900 72px Montserrat'; c.letterSpacing = '4px'; const tw = c.measureText(label).width, bw = tw + 180;
      c.fillStyle = KB.INK; c.beginPath(); c.roundRect(-bw / 2 + 12, -72 + 12, bw, 144, 72); c.fill();
      c.fillStyle = KB.RED; c.strokeStyle = KB.INK; c.lineWidth = 10; c.beginPath(); c.roundRect(-bw / 2, -72, bw, 144, 72); c.fill(); c.stroke();
      text(c, label, 0, 26, { size: 72, weight: 900, color: KB.W, ls: 4, shadow: 0 }); c.restore(); }
    const handles = CTA.handles_line || SERIES.handles_line;
    if (handles) [].concat(handles).forEach((l, i) => text(c, l, 540, 1530 + i * 56, { size: 38, weight: 800, color: KB.INK, ls: 2, alpha: ease(u, 1.1, 1.5), shadow: 0 }));
  };
};

// ---- shared reel helpers (R002+) ----
function kbStamp(c, str, x, y, u, at, col = KB.RED, size = 120, rot = -0.1) {
  const b = backOut(map(u, at, at + 0.35)); if (b <= 0) return;
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(b, b); c.font = `900 ${size}px Montserrat`; c.letterSpacing = '2px';
  const w = Math.min(c.measureText(str).width + 80, 980), h = size * 1.25;
  c.fillStyle = KB.INK; c.beginPath(); c.roundRect(-w / 2 + 12, -h / 2 + 12, w, h, 30); c.fill();
  c.fillStyle = col; c.strokeStyle = KB.INK; c.lineWidth = 10; c.beginPath(); c.roundRect(-w / 2, -h / 2, w, h, 30); c.fill(); c.stroke(); c.restore();
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(b, b); textFit(c, str, 0, size * 0.36, { size, weight: 900, color: KB.W, shadow: 0 }, 900); c.restore();
}
function kbShake(ctx, u, at, amt = 18, len = 0.35) { const k = 1 - map(u, at, at + len); if (u < at || k <= 0) return; ctx.translate(Math.sin(u * 90) * amt * k, Math.cos(u * 77) * amt * k); }
// speech/label panel with text (fades in at `at`)
function kbLabel(c, str, y, u, at = 0.2, o = {}) {
  const q = ease(u, at, at + 0.35); if (q <= 0) return; const { size = 56, fill = KB.W, col = KB.INK, w = 880 } = o;
  c.save(); c.globalAlpha = q; kbPanel(c, 540 - w / 2, y + (1 - q) * 24, w, size * 2.6, fill, size * 1.3); c.restore();
  textFit(c, str, 540, y + size * 1.6 + (1 - q) * 24, { size, weight: 900, color: col, alpha: q, shadow: 0 }, w - 60);
}
function kbPin(c, x, y, label, u, at = 0.3, col = KB.RED) {
  const b = backOut(map(u, at, at + 0.4)); if (b <= 0) return;
  c.save(); c.translate(x, y); c.scale(b, b); c.fillStyle = col; c.strokeStyle = KB.INK; c.lineWidth = 8;
  c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(-60, -70, -60, -140, 0, -140); c.bezierCurveTo(60, -140, 60, -70, 0, 0); c.fill(); c.stroke();
  c.fillStyle = KB.W; c.beginPath(); c.arc(0, -95, 20, 0, Math.PI * 2); c.fill(); c.stroke(); c.restore();
  if (label) { c.save(); c.globalAlpha = ease(u, at + 0.2, at + 0.5); c.font = '900 40px Montserrat'; const w = c.measureText(label).width + 50; kbPanel(c, x - w / 2, y + 20, w, 70, KB.W, 35, 8); c.restore(); text(c, label, x, y + 68, { size: 40, weight: 900, color: KB.INK, alpha: ease(u, at + 0.2, at + 0.5), shadow: 0 }); }
}
function kbHeart(c, x, y, s, col = KB.RED, beat = 1) {
  c.save(); c.translate(x, y); c.scale(s * beat, s * beat); c.fillStyle = col; c.strokeStyle = KB.INK; c.lineWidth = 8 / Math.max(s, 0.3);
  c.beginPath(); c.moveTo(0, 30); c.bezierCurveTo(-60, -10, -40, -60, 0, -30); c.bezierCurveTo(40, -60, 60, -10, 0, 30); c.fill(); c.stroke(); c.restore();
}
function kbArrow(c, x0, y0, x1, y1, col = KB.INK, w = 12) {
  c.save(); c.strokeStyle = col; c.fillStyle = col; c.lineWidth = w; c.lineCap = 'round'; c.beginPath(); c.moveTo(x0, y0); c.lineTo(x1, y1); c.stroke();
  const a = Math.atan2(y1 - y0, x1 - x0), L = w * 3; c.beginPath(); c.moveTo(x1 + Math.cos(a) * w, y1 + Math.sin(a) * w); c.lineTo(x1 - Math.cos(a - 0.5) * L, y1 - Math.sin(a - 0.5) * L); c.lineTo(x1 - Math.cos(a + 0.5) * L, y1 - Math.sin(a + 0.5) * L); c.closePath(); c.fill(); c.restore();
}
function kbBubbles(c, t, n = 18, seed = 3, col = 'rgba(255,255,255,0.35)') {
  const r = rng(seed); c.save(); c.strokeStyle = col; c.lineWidth = 4;
  for (let i = 0; i < n; i++) { const x = r() * W, sp = 60 + r() * 90, rad = 6 + r() * 16, y = H - ((t * sp + r() * H) % (H + 100)); c.beginPath(); c.arc(x + Math.sin(t * 2 + i) * 10, y, rad, 0, Math.PI * 2); c.stroke(); }
  c.restore();
}
// counting number (0 → n) formatted Indian style
function kbCount(n, u, a, b) { const v = Math.round(n * easeOut(map(u, a, b))); return v.toLocaleString('en-IN'); }
// the catchphrase overlay: yellow wash + giant WOW eyes + "KYA BAAT HAI!" from time `at`
function kbKyaBaat(c, u, t, at) {
  if (u < at - 0.1) return; const q = backOut(map(u, at - 0.1, at + 0.3));
  c.save(); c.fillStyle = rgba(KB.Y, 0.93 * Math.min(1, q)); c.fillRect(0, 0, W, H); c.restore();
  c.save(); c.translate(540, 900); c.scale(q, q); kbEyes(c, 0, 0, 170, t, 'wow', 1); c.restore();
  text(c, 'KYA BAAT HAI!', 540, 1310, { size: 118 * Math.min(1, q), weight: 900, color: KB.INK, shadow: 0 });
}

// ---- Proof shot: a real photo for 2-3 s, in a tilted sticker frame with "ASLI PHOTO" + credit (load with kbLoadImg in buildScenes) ----
const KB_IMG = {};
function kbLoadImg(key, src) { return new Promise(res => { const im = new Image(); im.onload = () => { KB_IMG[key] = im; res(); }; im.onerror = () => { console.log('PROOF IMAGE MISSING', src); res(); }; im.src = src; }); }
// o (optional, owner's rule for new reels: let the photo breathe, ~4 s, and point at what matters):
//   focus: [fx, fy] point in the photo (0..1) the camera slowly zooms toward; zoomTo: how far (default 1.35 with a focus)
//   notes: [{ x, y, r, text, at, tx, ty, shape }] hand-drawn marks that stay pinned to the photo while it zooms:
//          x, y, r = circle centre/radius in photo units (0..1 of the photo width/height; r of the width);
//          text at tx, ty (photo units, may be outside 0..1) with an arrow to the mark; at = seconds after the photo appears; shape 'circle' | 'box'
function kbProof(c, key, u, at, len, label = 'ASLI PHOTO', credit = '', rot = -0.035, o = {}) {
  const im = KB_IMG[key]; if (!im || u < at || u > at + len) return false;
  const inQ = backOut(map(u, at, at + 0.3)), outQ = 1 - easeOut(map(u, at + len - 0.25, at + len)), q = Math.min(inQ, 1) * outQ;
  if (!c._kbNoDim) { c.save(); c.fillStyle = rgba(KB.INK, Math.min(1, q * 1.4)); c.fillRect(0, 0, W, H); c.restore(); }   // the safe-zone wrapper dims the full frame itself
  const maxW = 900, maxH = 720, sc = Math.min(maxW / im.width, maxH / im.height), w = im.width * sc, h = im.height * sc, pad = 26;
  const zoom = 1 + 0.04 * map(u, at, at + len);   // slow push-in
  c.save(); c.translate(540, 860); c.rotate(rot); c.scale(q * zoom, q * zoom);
  c.fillStyle = KB.INK; c.beginPath(); c.roundRect(-w / 2 - pad + 16, -h / 2 - pad + 16, w + 2 * pad, h + 2 * pad + 70, 18); c.fill();
  c.fillStyle = KB.W; c.strokeStyle = KB.INK; c.lineWidth = 8; c.beginPath(); c.roundRect(-w / 2 - pad, -h / 2 - pad, w + 2 * pad, h + 2 * pad + 70, 18); c.fill(); c.stroke();
  // the photo itself: clipped to its frame; with a focus it slowly zooms toward that point (marks zoom with it)
  c.save(); c.beginPath(); c.rect(-w / 2, -h / 2, w, h); c.clip();
  const zm = map(u, at + 0.4, at + len - 0.3), zk = o.focus ? zm * zm * (3 - 2 * zm) : 0, z = 1 + ((o.zoomTo ?? 1.35) - 1) * zk;
  const [fx, fy] = o.focus ?? [0.5, 0.5];
  c.translate(-(fx - 0.5) * w * (z - 1), -(fy - 0.5) * h * (z - 1)); c.scale(z, z);
  c.drawImage(im, -w / 2, -h / 2, w, h);
  for (const n of o.notes ?? []) {
    const p0 = map(u, at + (n.at ?? 0.8), at + (n.at ?? 0.8) + 0.6); if (p0 <= 0) continue;
    const cx = (n.x - 0.5) * w, cy = (n.y - 0.5) * h, rr = (n.r ?? 0.12) * w, lw = 9 / z;
    c.save(); c.lineCap = 'round'; c.lineJoin = 'round';
    c.strokeStyle = KB.INK; c.lineWidth = lw + 6 / z;
    const mark = (col, wdt) => { c.strokeStyle = col; c.lineWidth = wdt; c.beginPath();
      if (n.shape === 'box') { const k = Math.min(1, p0 * 1.2), x0 = cx - rr, y0 = cy - rr * 0.7, bw = rr * 2, bh = rr * 1.4, per = 2 * (bw + bh), L = per * k;
        const pts = [[x0, y0], [x0 + bw, y0], [x0 + bw, y0 + bh], [x0, y0 + bh], [x0, y0]]; let left = L; c.moveTo(x0, y0);
        for (let i = 1; i < pts.length && left > 0; i++) { const [ax, ay] = pts[i - 1], [bx, by] = pts[i], seg = Math.hypot(bx - ax, by - ay), f = Math.min(1, left / seg); c.lineTo(ax + (bx - ax) * f, ay + (by - ay) * f); left -= seg; } }
      else { const a0 = -2.2, a1 = a0 + Math.PI * 2.15 * Math.min(1, p0 * 1.15); for (let a = a0; a <= a1; a += 0.08) { const wob = 1 + 0.06 * Math.sin(a * 3); c.lineTo(cx + Math.cos(a) * rr * 1.15 * wob, cy + Math.sin(a) * rr * 0.9 * wob); } }
      c.stroke(); };
    mark(KB.INK, lw + 6 / z); mark(KB.Y, lw);
    c.restore();
  }
  c.restore();
  c.strokeStyle = KB.INK; c.lineWidth = 8; c.strokeRect(-w / 2, -h / 2, w, h);
  // labels + arrows for the marks: drawn on top, outside the clip, following the zoom
  for (const n of o.notes ?? []) {
    if (!n.text) continue;
    const p1 = map(u, at + (n.at ?? 0.8) + 0.4, at + (n.at ?? 0.8) + 0.8); if (p1 <= 0) continue;
    const P = (px, py) => [((px - 0.5) * w - (fx - 0.5) * w * (z - 1)) + (px - 0.5) * w * (z - 1), ((py - 0.5) * h - (fy - 0.5) * h * (z - 1)) + (py - 0.5) * h * (z - 1)];
    const [mx, my] = P(n.x, n.y), [lx, ly] = [((n.tx ?? n.x) - 0.5) * w, ((n.ty ?? -0.12) - 0.5) * h];
    const rr = (n.r ?? 0.12) * w * z, ang = Math.atan2(my - ly, mx - lx), ex = mx - Math.cos(ang) * rr * 1.2, ey = my - Math.sin(ang) * rr * 1.0;
    const k = easeOut(p1), sx = lx + (ex - lx) * 0.18, sy = ly + (ey - ly) * 0.18, tx2 = sx + (ex - sx) * k, ty2 = sy + (ey - sy) * k;
    c.save(); c.lineCap = 'round'; c.strokeStyle = KB.INK; c.lineWidth = 16; c.beginPath(); c.moveTo(sx, sy); c.lineTo(tx2, ty2); c.stroke();
    c.strokeStyle = KB.Y; c.lineWidth = 9; c.beginPath(); c.moveTo(sx, sy); c.lineTo(tx2, ty2); c.stroke();
    if (k > 0.95) { c.fillStyle = KB.Y; c.strokeStyle = KB.INK; c.lineWidth = 6; c.beginPath(); c.moveTo(tx2, ty2); c.lineTo(tx2 - Math.cos(ang - 0.5) * 34, ty2 - Math.sin(ang - 0.5) * 34); c.lineTo(tx2 - Math.cos(ang + 0.5) * 34, ty2 - Math.sin(ang + 0.5) * 34); c.closePath(); c.fill(); c.stroke(); }
    c.font = '900 40px Montserrat'; const tw = c.measureText(n.text).width + 40, s2 = backOut(p1);
    c.translate(lx, ly); c.scale(s2, s2); c.fillStyle = KB.INK; c.beginPath(); c.roundRect(-tw / 2 + 6, -30 + 6, tw, 60, 30); c.fill();
    c.fillStyle = KB.Y; c.strokeStyle = KB.INK; c.lineWidth = 6; c.beginPath(); c.roundRect(-tw / 2, -30, tw, 60, 30); c.fill(); c.stroke();
    c.fillStyle = KB.INK; c.textAlign = 'center'; c.fillText(n.text, 0, 14);
    c.restore();
  }
  if (credit) { c.font = '700 26px Montserrat'; c.fillStyle = KB.INK; c.textAlign = 'center'; c.fillText(credit, 0, h / 2 + pad + 30); }
  c.restore();
  kbStamp(c, label + ' 📸', 540, 860 - h / 2 - 110, u, at + 0.15, KB.RED, 64, 0.05);
  return true;
}

// ---- Safe-zone layout (opt-in per reel: `const KB_SAFE = true;` at the top of its shots.js) ----
// Instagram/YouTube cover y < 230 (header), y > 1440 (caption, buttons) and the right ~230 px (action rail).
// With KB_SAFE: logo + category badge share one row at y 236, text blocks stay within x 220-860, subtitles end at y 1400.
const KB_S = () => typeof KB_SAFE !== 'undefined' && KB_SAFE;
const KB_SAFE_W = 640;
const KB_RAIL_Y = 900;   // the like/comment/share rail covers the right side only below about y 900; above it full width is safe
const _kbLogo0 = logo, _kbBadge0 = kbBadge, _kbLabel0 = kbLabel, _kbStamp0 = kbStamp, _kbTextFit1 = textFit, _kbFact0 = kbFact, _kbProof0 = kbProof, _kbKyaBaat0 = kbKyaBaat, _kbEnd0 = endCard;
let KB_LOGO_R = 0;   // right edge of the logo pill (the badge sits after it)
logo = function (ctx, a = 1) {
  if (!KB_S()) return _kbLogo0(ctx, a);
  ctx.save(); ctx.font = '900 26px Montserrat'; ctx.letterSpacing = '2px'; const tw = ctx.measureText('KYA BAAT FACTS').width; ctx.restore();
  const x = 40, y = 236, h = 58; KB_LOGO_R = x + 104 + tw + 24;
  ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = rgba(KB.INK, 0.6); ctx.beginPath(); ctx.roundRect(x, y, KB_LOGO_R - x, h, h / 2); ctx.fill(); ctx.restore();
  ctx.save(); ctx.globalAlpha = a; kbEye(ctx, x + 32, y + h / 2, 14, [0.6, -0.6], { brows: false }); kbEye(ctx, x + 66, y + h / 2, 14, [0.6, -0.6], { brows: false }); ctx.restore();
  text(ctx, 'KYA BAAT FACTS', x + 92, y + h / 2 + 9, { size: 26, weight: 900, color: KB.Y, align: 'left', ls: 2, alpha: a, shadow: 0 });
};
kbBadge = function (c, label, col, a = 1, y = 220) {
  if (!KB_S()) return _kbBadge0(c, label, col, a, y);
  // never overlap the logo pill: sit right after it; if the label is too long for the space before the safe edge (850),
  // shrink its text (down to 20 px), and if it still doesn't fit, put it on a second row under the logo
  const left = Math.max(KB_LOGO_R || 420, 300) + 14, avail = 850 - left;
  const widthAt = (sz) => { c.save(); c.font = `900 ${sz}px Montserrat`; c.letterSpacing = '2px'; const m = c.measureText(label).width + sz * 1.9; c.restore(); return m; };
  let size = 26, w = widthAt(size);
  if (w > avail) { size = Math.max(20, Math.floor(26 * avail / w)); w = widthAt(size); }
  const row2 = w > avail, x0 = row2 ? 40 : left, yy = row2 ? 236 + 70 : 236, h = 58;
  c.save(); c.globalAlpha = a; c.fillStyle = KB.INK; c.beginPath(); c.roundRect(x0 + 5, yy + 5, w, h, h / 2); c.fill();
  c.fillStyle = col; c.strokeStyle = KB.INK; c.lineWidth = 5; c.beginPath(); c.roundRect(x0, yy, w, h, h / 2); c.fill(); c.stroke(); c.restore();
  text(c, label, x0 + w / 2, yy + h / 2 + size * 0.35, { size, weight: 900, color: KB.W, ls: 2, alpha: a, shadow: 0 });
};
kbLabel = function (c, str, y, u, at = 0.2, o = {}) { return _kbLabel0(c, str, Math.max(y, 320), u, at, KB_S() && y > KB_RAIL_Y ? Object.assign({}, o, { w: Math.min(o.w || 880, KB_SAFE_W + 40), size: Math.min(o.size || 56, 50) }) : o); };
textFit = function (ctx, str, x, y, o = {}, maxW = 960) { return _kbTextFit1(ctx, str, x, y, o, KB_S() ? Math.min(maxW, y > KB_RAIL_Y ? KB_SAFE_W : 940) : maxW); };
kbStamp = function (c, str, x, y, u, at, col = KB.RED, size = 120, rot = -0.1) {
  if (!KB_S()) return _kbStamp0(c, str, x, y, u, at, col, size, rot);
  const lim = y > KB_RAIL_Y ? KB_SAFE_W : 940; c.save(); c.font = `900 ${size}px Montserrat`; c.letterSpacing = '2px'; let s = size; while (s > 40 && c.measureText(str).width + 80 > lim) { s -= 4; c.font = `900 ${s}px Montserrat`; } c.restore();
  return _kbStamp0(c, str, x, Math.min(Math.max(y, 340), 1300), u, at, col, s, rot);
};
kbFact = function (c, u, F, y = 330, at = 0.2, col = KB.RED) {
  if (!KB_S()) return _kbFact0(c, u, F, y, at, col);
  c.save(); c.translate(540, Math.max(y, 330) + 130); c.scale(0.72, 0.72); c.translate(-540, -(Math.max(y, 330) + 130)); _kbFact0(c, u, F, Math.max(y, 330), at, col); c.restore();
};
kbProof = function (c, key, u, at, len, label, credit, rot, o) {
  if (!KB_S()) return _kbProof0(c, key, u, at, len, label, credit, rot, o);
  // dim the WHOLE frame here, outside the 0.72 scale (inside it the dimming shrank into a grey box around the photo)
  if (!KB_WIDE && KB_IMG[key] && u >= at && u <= at + len) {   // wide: the 16:9 wrapper dims the full frame
    const q = Math.min(backOut(map(u, at, at + 0.3)), 1) * (1 - easeOut(map(u, at + len - 0.25, at + len)));
    c.save(); c.fillStyle = rgba(KB.INK, Math.min(1, q * 1.4)); c.fillRect(0, 0, W, H); c.restore();
  }
  const ps = KB_WIDE ? 0.8 : 0.72; c.save(); c.translate(540, 860); c.scale(ps, ps); c.translate(-540, -860); c._kbNoDim = true;
  let r; try { r = _kbProof0(c, key, u, at, len, label, credit, rot, o); } finally { c._kbNoDim = false; c.restore(); }
  return r;
};
kbKyaBaat = function (c, u, t, at) {
  if (!KB_S()) return _kbKyaBaat0(c, u, t, at);
  if (u < at - 0.1) return; const q = backOut(map(u, at - 0.1, at + 0.3));
  c.save(); c.fillStyle = rgba(KB.Y, 0.93 * Math.min(1, q)); c.fillRect(0, 0, W, H); c.restore();
  c.save(); c.translate(540, 820); c.scale(q * 0.8, q * 0.8); kbEyes(c, 0, 0, 170, t, 'wow', 1); c.restore();
  textFit(c, 'KYA BAAT HAI!', 540, 1180, { size: 104 * Math.min(1, q), weight: 900, color: KB.INK, shadow: 0 });
};
endCard = function (ctx, u, p, sh, t, post) {
  if (!KB_S()) return _kbEnd0(ctx, u, p, sh, t, post);
  kbYellow(ctx, t); post.noLogo = true;
  post.ui = c => {
    const a = ease(u, 0.05, 0.45), s = lerp(0.9, 1, backOut(map(u, 0.05, 0.6)));
    kbLogo(c, 540, 560, 0.85 * s, t, a);
    text(c, 'Aise aur facts ke liye', 540, 1000, { size: 54, weight: 900, color: KB.INK, alpha: ease(u, 0.5, 0.9), shadow: 0 });
    const b = backOut(map(u, 0.8, 1.25));
    if (b > 0) { const pu = 1 + Math.sin(u * 5) * 0.025; c.save(); c.translate(540, 1140); c.scale(b * pu, b * pu); const label = CTA.button; c.font = '900 64px Montserrat'; c.letterSpacing = '4px'; const tw = c.measureText(label).width, bw = Math.min(tw + 150, KB_SAFE_W);
      c.fillStyle = KB.INK; c.beginPath(); c.roundRect(-bw / 2 + 10, -64 + 10, bw, 128, 64); c.fill();
      c.fillStyle = KB.RED; c.strokeStyle = KB.INK; c.lineWidth = 9; c.beginPath(); c.roundRect(-bw / 2, -64, bw, 128, 64); c.fill(); c.stroke();
      text(c, label, 0, 23, { size: 64, weight: 900, color: KB.W, ls: 4, shadow: 0 }); c.restore(); }
    const handles = CTA.handles_line || SERIES.handles_line;
    if (handles) [].concat(handles).forEach((l, i) => text(c, l, 540, 1290 + i * 52, { size: 34, weight: 800, color: KB.INK, ls: 2, alpha: ease(u, 1.1, 1.5), shadow: 0 }));
  };
};
// safe zone: map pins keep their label clear of the action rail
const _kbPin0 = kbPin;
kbPin = function (c, x, y, label, u, at = 0.3, col = KB.RED) { return _kbPin0(c, KB_S() ? Math.min(Math.max(x, 220), 760) : x, KB_S() ? Math.min(y, 1140) : y, label, u, at, col); };

// ---- Motion kit (owner, 27 Nov 2026: "more and more motion graphics, to hold retention"). Opt-in per reel: `const KB_MOTION = true;` ----
// Everything here runs on top of the shots, so old reels are untouched and new reels get it for free:
//   FX_CAM  living camera on the art: slow push-in + drift every shot, a zoom PUNCH on every new sentence, a whip-in on each cut
//   FX_CUT  replaces the dark soft cut (the whip wipe is drawn on top in FX_UI)
//   FX_UI   a progress bar at the very top, the branded diagonal whip wipe at every cut, sparkle bursts on every new sentence
//   kbBurst / kbRays / kbPop / kbWiggle: helpers for shots (burst of stars, rotating sunburst, pop-in scale, idle wiggle)
const KB_M = () => typeof KB_MOTION !== 'undefined' && KB_MOTION;
const KB_WIPE = 0.14;                                      // seconds either side of a cut
function kbBeats(sh) { const n = (sh.sent || []).length; return n > 1 ? sentenceStarts(sh, n).slice(1) : []; }
function kbPop(u, at, len = 0.35) { return backOut(map(u, at, at + len)); }
function kbWiggle(t, amt = 0.04, sp = 3) { return Math.sin(t * sp) * amt; }
// a burst of 4-point stars flying out from (x, y), starting at `at`
function kbBurst(c, x, y, u, at, n = 10, R = 260, cols = [KB.Y, KB.W, KB.RED], seed = 1) {
  const d = u - at; if (d < 0 || d > 0.6) return; const k = easeOut(d / 0.6), a = 1 - d / 0.6;
  c.save(); c.globalAlpha = a;
  for (let j = 0; j < n; j++) {
    const ang = (j / n) * Math.PI * 2 + seed * 0.7, rr = R * (0.35 + 0.65 * k) * (0.8 + 0.4 * ((j * 37 + seed * 11) % 7) / 7), s = (16 + (j % 3) * 8) * (1 - 0.5 * k);
    const px = x + Math.cos(ang) * rr, py = y + Math.sin(ang) * rr;
    c.fillStyle = cols[j % cols.length]; c.strokeStyle = KB.INK; c.lineWidth = 4;
    c.beginPath(); for (let q = 0; q < 8; q++) { const r2 = q % 2 ? s * 0.38 : s, a2 = q * Math.PI / 4 + d * 6; c.lineTo(px + Math.cos(a2) * r2, py + Math.sin(a2) * r2); } c.closePath(); c.fill(); c.stroke();
  }
  c.restore();
}
// rotating sunburst rays behind a reveal (alpha 0..1)
function kbRays(c, x, y, t, a = 1, col = KB.W, n = 16, R = 1400) {
  if (a <= 0) return; c.save(); c.translate(x, y); c.rotate(t * 0.35); c.globalAlpha = 0.28 * a; c.fillStyle = col;
  for (let j = 0; j < n; j++) { c.rotate(Math.PI * 2 / n); c.beginPath(); c.moveTo(0, 0); c.lineTo(R, -R * 0.09); c.lineTo(R, R * 0.09); c.closePath(); c.fill(); }
  c.restore();
}
function FX_CAM(sh, u, i, t) {
  if (!KB_M() || sh.cta) return null;
  let z = 1.025 + 0.045 * clamp(u / sh.dur), dx = Math.sin(t * 0.6) * 7, dy = Math.cos(t * 0.45) * 6, rot = Math.sin(t * 0.33) * 0.004;
  for (const b of kbBeats(sh)) { const d = u - b; if (d >= 0 && d < 0.32) z += 0.05 * Math.pow(1 - d / 0.32, 2); }     // punch on each sentence
  if (i > 0 && u < 0.3) { const k = 1 - easeOut(u / 0.3); z += 0.08 * k; dx += 140 * k * (i % 2 ? 1 : -1); rot += 0.02 * k * (i % 2 ? 1 : -1); }   // whip-in
  return { z, dx, dy, rot };
}
function FX_CUT(ctx, TL, i, u, t) { if (!KB_M()) { const cut = 1 - map(u, 0, 3 / FPS); if (cut > 0 && i > 0) { ctx.fillStyle = `rgba(4,4,14,${cut * 0.5})`; ctx.fillRect(0, 0, FW, FH); } } }
function FX_UI(c, sh, u, t, i, TL) {
  if (!KB_M()) return;
  // 1. progress bar (top edge; YouTube shows it, Instagram's header gradient softens it)
  const tot = TL.total || TL.shots.reduce((s, x) => s + x.dur, 0), pr = clamp(t / tot);
  c.save(); c.fillStyle = rgba(KB.INK, 0.45); c.fillRect(0, 0, FW, 12); c.fillStyle = KB.Y; c.fillRect(0, 0, FW * pr, 12);
  c.fillStyle = KB.RED; c.beginPath(); c.arc(FW * pr, 6, 9, 0, Math.PI * 2); c.fill(); c.restore();
  // 2. sparkle burst on each new sentence (small, around the art's centre, alternating sides)
  if (!sh.cta) kbBeats(sh).forEach((b, j) => kbBurst(c, FW > FH ? (j % 2 ? 640 : 1280) : (j % 2 ? 300 : 780), FW > FH ? 640 : 1180, u, b, 8, 170, [KB.Y, KB.W, KB.RED], j + sh.id));
  // 3. branded whip wipe at each cut: an ink band then a yellow band sweep diagonally across
  for (let j = 1; j < TL.shots.length; j++) {
    const d = t - TL.shots[j].start; if (Math.abs(d) > KB_WIPE) continue;
    const k = (d + KB_WIPE) / (2 * KB_WIPE), dir = j % 2 ? 1 : -1, X = dir > 0 ? -700 + k * (FW + 1400) : FW + 700 - k * (FW + 1400);
    c.save(); c.translate(X, FH / 2); c.rotate(-0.32 * dir);
    c.fillStyle = KB.INK; c.fillRect(-330, -FH, 260, FH * 2); c.fillStyle = KB.Y; c.fillRect(-70, -FH, 300, FH * 2); c.fillStyle = KB.RED; c.fillRect(230, -FH, 40, FH * 2);
    c.restore();
  }
}
// the catchphrase gets a rotating sunburst + a star burst when motion is on (same layout as the safe-zone version, rays between wash and eyes)
{ const _kbKB1 = kbKyaBaat;
  kbKyaBaat = function (c, u, t, at) {
    if (!KB_M() || !KB_S()) return _kbKB1(c, u, t, at);
    if (u < at - 0.1) return; const q = backOut(map(u, at - 0.1, at + 0.3)), q1 = Math.min(1, q);
    c.save(); c.fillStyle = rgba(KB.Y, 0.93 * q1); c.fillRect(0, 0, W, H); c.restore();
    kbRays(c, 540, 820, t, q1);
    const wob = 1 + 0.03 * Math.sin((u - at) * 9) * Math.max(0, 1 - (u - at) / 1.5);
    c.save(); c.translate(540, 820); c.scale(q * 0.8 * wob, q * 0.8 * wob); kbEyes(c, 0, 0, 170, t, 'wow', 1); c.restore();
    textFit(c, 'KYA BAAT HAI!', 540, 1180, { size: 104 * q1, weight: 900, color: KB.INK, shadow: 0 });
    kbBurst(c, 540, 820, u, at + 0.05, 14, 420, [KB.RED, KB.W, KB.INK], 3);
  };
}

// ---- Wide frame (16:9 long videos, script.json "frame": "wide"; 3 Dec 2026) ----
// The same VIS as a reel, drawn as the reel's safe-zone column (tall y 300-1300) scaled 0.8 into the middle of the 1920x1080 frame
// (frame = tall*0.8 + (528, -180)); the background fills the whole width, logo + badge sit top-left, subtitles below (engine, y 958).
// Derived reels are made as normal tall reels from the same VIS + recorded beats.
const KB_WIDE = typeof FRAME_ !== 'undefined' && FRAME_ === 'wide';
const KB_WM = { s: 0.8, ax: 960 - 540 * 0.8, ay: 100 - 300 * 0.8 };
// wraps post.ui so a tall-layout UI lands in the wide frame; st() → { dim, kya } paints full-frame overlays the tall code can't reach
function kbWideUI(post, st) {
  if (!KB_WIDE) return;
  const inner = post.ui; if (!inner || inner._kbWide) return;
  const f = c => { const S = st ? st() : {};
    if (S.dim) { c.save(); c.fillStyle = rgba(KB.INK, 0.96); c.fillRect(0, 0, FW, FH); c.restore(); }
    if (S.kya) { c.save(); c.fillStyle = rgba(KB.Y, 0.93); c.fillRect(0, 0, FW, FH); c.restore(); }
    c.save(); c.translate(KB_WM.ax, KB_WM.ay); c.scale(KB_WM.s, KB_WM.s); try { inner(c); } finally { c.restore(); } };
  f._kbWide = true; post.ui = f;
}
if (KB_WIDE) {
  const _kbLogoW = logo, _kbBadgeW = kbBadge;
  logo = function (ctx, a = 1) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, -186); _kbLogoW(ctx, a); ctx.restore(); };
  // the badge is drawn inside the scaled UI: undo that transform and put it on the logo row (top-left)
  kbBadge = function (c, label, col, a = 1, y = 220) { c.save(); c.setTransform(1, 0, 0, 1, 0, -186); _kbBadgeW(c, label, col, a, y); c.restore(); };
}

// ---- kbAuto: data-driven reels (27 Nov 2026: prepare the whole plan ahead) ----
// A reel's shots.js describes each shot's visuals and kbAuto draws them with the brand + motion kit:
//   const VIS = { 1: { bg, hero, hero2, card, counter, labels, stamp, big, list, compare, proof, kya }, ... };  const SHOTS = kbAuto(VIS);
// Times: a number (seconds into the shot) or 's2' / 's2+0.4' / 's3-0.2' (sentence 2/3 start ± s) or 'end-1' (seconds before the shot ends).
//   bg: 'yellow' | 'night' | 'sky' | 'sea' | 'space'           hero: '🐦' (emoji in a sticker) or ['🚆','💨'] (row); { emoji, y, size, anim: 'bob'|'spin'|'pulse'|'shake'|'fly' }
//   hero2: { emoji, at }  swaps the hero at a time             card: true → the shot's `card` lines (hook) at the top
//   counter: { from, to, unit, at, dur, y }                    labels: [{ text, at, until, y, fill }]   stamp: { text, at, y, col, size }
//   big: { text, at, y, size, col }                            list: { items: [..], at, gap, y }        compare: { a: [label, value], b: [label, value], at, unit }
//   proof: { key, at, len, label, credit, focus, zoom, notes } (photo files: const PHOTOS = { key: 'file.jpg' })   kya: 's3' → "Kya baat hai!" at that time
function kbT(v, sh, u0 = 0) {
  if (v === undefined || v === null) return u0;
  if (typeof v === 'number') return v;
  const m = String(v).match(/^(s(\d)|end)\s*([+-]\s*[\d.]+)?$/); if (!m) return u0;
  const off = m[3] ? parseFloat(m[3].replace(/\s/g, '')) : 0;
  if (m[1] === 'end') return sh.dur + off;
  const n = +m[2], st = sentenceStarts(sh, Math.max(n, (sh.sent || []).length || 1)); return (st[n - 1] ?? 0) + off;
}
function kbBg(ctx, t, bg) {
  if (bg === 'night') return kbNight(ctx, t);
  if (bg === 'sky') return kbNight(ctx, t, '#3A6FB0', '#8FBBE8');
  if (bg === 'sea') return kbNight(ctx, t, '#0B3D6E', '#2E86DE');
  if (bg === 'space') { kbNight(ctx, t, '#05060f', '#141236'); ctx.fillStyle = 'rgba(255,255,255,0.8)'; for (let i = 0; i < 70; i++) { const x = (i * 211) % 1080, y = (i * 389) % 1920, r = 1 + (i % 3); ctx.globalAlpha = 0.4 + 0.6 * Math.abs(Math.sin(t * 1.5 + i)); ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill(); } ctx.globalAlpha = 1; return; }
  if (bg === 'ocean') return kbGrad(ctx, t, '#06345A', '#0E7C9E', 'rgba(255,255,255,0.07)', 'bubbles');
  if (bg === 'sunset') return kbGrad(ctx, t, '#C2185B', '#FF8A3D', 'rgba(255,214,120,0.16)', 'sun');
  if (bg === 'tech') return kbGrad(ctx, t, '#0B0F2E', '#1B2A6B', 'rgba(110,200,255,0.10)', 'grid');
  if (bg === 'jungle') return kbGrad(ctx, t, '#0F3D24', '#2E7D32', 'rgba(190,255,160,0.10)', 'leaves');
  if (bg === 'kitchen') return kbGrad(ctx, t, '#B4532A', '#F08A4B', 'rgba(255,240,220,0.14)', 'dots');
  return kbYellow(ctx, t);
}
// gradient backgrounds (ocean / sunset / tech / jungle / kitchen): a two-colour gradient plus a slow-moving brand texture
function kbGrad(ctx, t, top, bot, ink, kind) {
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, top); g.addColorStop(1, bot); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.fillStyle = ink; ctx.strokeStyle = ink;
  if (kind === 'grid') { ctx.lineWidth = 2; const st = 90, off = (t * 12) % st; ctx.beginPath(); for (let x = -st; x < W + st; x += st) { ctx.moveTo(x + off, 0); ctx.lineTo(x + off, H); } for (let y = -st; y < H + st; y += st) { ctx.moveTo(0, y + off); ctx.lineTo(W, y + off); } ctx.stroke(); }
  else if (kind === 'bubbles') { const r = rng(11); for (let i = 0; i < 40; i++) { const x = r() * W, sp = 30 + r() * 60, y = H - ((r() * H + t * sp) % (H + 80)), rr = 6 + r() * 22; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(x + Math.sin(t + i) * 10, y, rr, 0, Math.PI * 2); ctx.stroke(); } }
  else if (kind === 'sun') { const cx = W / 2, cy = H * 0.62; for (let i = 0; i < 18; i++) { const a0 = (i / 18) * Math.PI * 2 + t * 0.05; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.arc(cx, cy, H, a0, a0 + Math.PI / 18); ctx.closePath(); ctx.fill(); } }
  else if (kind === 'leaves') { const r = rng(5); for (let i = 0; i < 26; i++) { const x = r() * W, y = r() * H, sz = 30 + r() * 50, rot = r() * 6 + Math.sin(t * 0.8 + i) * 0.15; ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.beginPath(); ctx.ellipse(0, 0, sz, sz * 0.42, 0, 0, Math.PI * 2); ctx.fill(); ctx.restore(); } }
  else { const st = 54, off = (t * 8) % st; for (let y = -st; y < H + st; y += st) for (let x = -st; x < W + st; x += st) { ctx.beginPath(); ctx.arc(x + ((Math.round(y / st) % 2) ? st / 2 : 0) + off, y + off, 6, 0, Math.PI * 2); ctx.fill(); } }
  ctx.restore();
}
// an emoji as a sticker: white disc, ink rim, drop shadow; s = scale (0..), rot
function kbSticker(c, emoji, x, y, R, s = 1, rot = 0, disc = true) {
  if (s <= 0) return; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s);
  if (disc) { c.fillStyle = KB.INK; c.beginPath(); c.arc(14, 18, R, 0, Math.PI * 2); c.fill();
    c.fillStyle = KB.W; c.strokeStyle = KB.INK; c.lineWidth = 12; c.beginPath(); c.arc(0, 0, R, 0, Math.PI * 2); c.fill(); c.stroke(); }
  c.font = `${Math.round(R * 1.25)}px "Noto Color Emoji"`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(emoji, 0, R * 0.06);
  c.restore();
}
function kbHero(ctx, h, u, t, sh, from = 0.05) {
  if (!h) return;
  const o = typeof h === 'string' || Array.isArray(h) ? { emoji: h } : h, list = Array.isArray(o.emoji) ? o.emoji : [o.emoji];
  const y0 = o.y ?? 1020, R = o.size ?? (list.length > 3 ? 100 : list.length > 2 ? 125 : list.length > 1 ? 170 : 260), s = backOut(map(u, kbT(o.at, sh, from), kbT(o.at, sh, from) + 0.45));
  list.forEach((e, i) => {
    const cx = o.x ?? 540, x = list.length === 1 ? cx : cx + (i - (list.length - 1) / 2) * (R * (list.length > 2 ? 2.25 : 2.3));
    let y = y0, rot = 0, k = s;
    const a = o.anim ?? 'bob';
    if (a === 'bob') y += Math.sin(t * 2.2 + i) * 14;
    if (a === 'spin') rot = t * 1.6;
    if (a === 'pulse') k *= 1 + 0.06 * Math.sin(t * 6 + i);
    if (a === 'shake') { rot = Math.sin(t * 24 + i) * 0.08; }
    if (a === 'fly') { y += Math.sin(t * 3 + i) * 30; rot = Math.sin(t * 1.5) * 0.12; }
    kbSticker(ctx, e, x, y, R, k, rot + kbWiggle(t + i, 0.03, 2.4), o.disc !== false);
  });
}
function kbAuto(VIS) {
  kbVoxInit();
  if (KB_VOX()) {   // colours written into VIS before the skin switched on: map the brand colours onto the paper palette
    const MAP = { '#FFC83D': KBV.SKY, '#ffc83d': KBV.SKY, '#FF4B3E': KBV.TERRA, '#ff4b3e': KBV.TERRA, '#FFFFFF': KBV.PAPER, '#ffffff': KBV.PAPER, '#14123A': KBV.NAVY2, '#14123a': KBV.NAVY2 };
    const walk = (o) => { if (!o || typeof o !== 'object') return; for (const k of Object.keys(o)) { const v = o[k]; if (typeof v === 'string' && MAP[v]) o[k] = MAP[v]; else if (typeof v === 'object') walk(v); } };
    walk(VIS);
  }
  const S = {};
  for (const id of Object.keys(VIS)) {
    const v = VIS[id];
    S[id] = function (ctx, u, p, sh, t, post) {
      if (sh.cta || v.cta) { endCard(ctx, u, p, sh, t, post); return kbWideUI(post); }
      _voxShot = +id; kbBg(ctx, t, v.bg);
      if (KB_WIDE) { ctx.save(); ctx.translate(KB_WM.ax, KB_WM.ay + CROP.y); ctx.scale(KB_WM.s, KB_WM.s); }
      const swapAt = v.hero2 ? kbT(v.hero2.at, sh) : Infinity;
      if (u < swapAt) kbHero(ctx, v.hero, u, t, sh); else kbHero(ctx, { ...(typeof v.hero === 'object' && !Array.isArray(v.hero) ? v.hero : {}), ...v.hero2, at: swapAt }, u, t, sh, swapAt);
      if (v.draw) v.draw(ctx, u, t, sh);                           // optional custom art under the UI
      if (KB_WIDE) ctx.restore();
      const wst = () => { const pr = [].concat(v.proof || []).some(P => { const a = kbT(P.at, sh, 0.6), len = P.len !== undefined ? kbT(P.len, sh) : 4.2, L = Math.max(3.6, typeof P.len === 'string' ? len - a : len); return KB_IMG[P.key] && u >= a && u <= a + L; });
        return { dim: pr, kya: v.kya !== undefined && u >= kbT(v.kya, sh) - 0.1 }; };
      post.ui = c => {
        kbBadge(c, CAT.label, CAT.col, ease(u, 0, 0.3));
        if (v.card) (sh.card || []).forEach(([s, col], i) => { const st = sentenceStarts(sh, 2), q = i ? ease(u, st[1] - 0.05, st[1] + 0.3) : 1; if (q <= 0) return;
          if (KB_VOX()) { voxStrip(c, s, 540, 430 + i * 132 + (1 - q) * 22, q, i, col); return; }
          textFit(c, s, 540, 430 + i * 120 + (1 - q) * 22, { size: 86, weight: 900, color: col || KB.W, alpha: q, stroke: 14, shadow: 0 }, 980); });
        for (const L of v.labels ?? []) { const a = kbT(L.at, sh, 0.2), b = kbT(L.until, sh, 1e9); if (u >= a && u < b) kbLabel(c, L.text, L.y ?? 430, u, a, { size: L.size ?? 54, fill: L.fill ?? KB.W }); }
        if (v.counter && u >= kbT(v.counter.at, sh, 0.4) - 0.05 && u < kbT(v.counter.until, sh, 1e9)) { const C = v.counter, a = kbT(C.at, sh, 0.4), d = C.dur ?? 1.4, n = Math.round((C.from ?? 0) + ((C.to) - (C.from ?? 0)) * easeOut(map(u, a, a + d)));
          const land = u > a + d ? 1 + 0.12 * Math.max(0, 1 - (u - a - d) / 0.3) : 1;
          c.save(); c.translate(540, C.y ?? 690); c.scale(land, land); textFit(c, `${n.toLocaleString('en-IN')}${C.unit ? ' ' + C.unit : ''}`, 0, 0, { size: C.size ?? 96, weight: 900, color: C.col ?? KB.INK, stroke: 0, shadow: 0 }, 900); c.restore();
          kbBurst(c, 540, (C.y ?? 690) - 20, u, a + d, 10, 240, [KB.Y, KB.W, KB.RED], 2); }
        if (v.big) for (const B of [].concat(v.big)) { const a = kbT(B.at, sh, 0.3), q = kbPop(u, a); if (q > 0 && u < kbT(B.until, sh, 1e9) && KB_VOX()) { voxStrip(c, B.text, 540, (B.y ?? 690) + 26, Math.min(q, 1), /^#?(1|2)/i.test(B.col ?? '#1') ? 0 : 1); continue; }
          if (q > 0 && u < kbT(B.until, sh, 1e9)) { c.save(); c.translate(540, B.y ?? 690); c.scale(q, q); text(c, B.text, 0, 0, { size: B.size ?? 80, weight: 900, color: B.col ?? KB.INK, stroke: B.stroke ?? 0, shadow: 0 }); c.restore(); } }
        if (v.list) { const Lt = v.list, a0 = kbT(Lt.at, sh, 0.5); Lt.items.forEach((it, i) => { const a = Lt.times ? kbT(Lt.times[i], sh) : a0 + i * (Lt.gap ?? 0.9), q = kbPop(u, a); if (q > 0) { c.save(); c.translate(540, (Lt.y ?? 600) + i * 124); c.scale(q, q); kbPanel(c, -420, -52, 840, 104, KB.W, 52, 10); textFit(c, it, 0, 20, { size: 54, weight: 900, color: KB.INK, shadow: 0 }, 780); c.restore(); kbBurst(c, 900, (Lt.y ?? 600) + i * 124, u, a, 6, 90, [KB.Y, KB.RED], i); } }); }
        if (v.compare && u >= kbT(v.compare.at, sh, 0.5) && u < kbT(v.compare.until, sh, 1e9)) { const Cm = v.compare, a = kbT(Cm.at, sh, 0.5), k = easeOut(map(u, a, a + 1.2)), mx = Math.max(Cm.a[1], Cm.b[1]);
          [[Cm.a, KB.W], [Cm.b, KB.RED]].forEach(([[lab, val], col], i) => { const y = (Cm.y ?? 600) + i * 150, w = 440 * (val / mx) * k;
            text(c, lab, 220, y - 30, { size: 44, weight: 900, color: KB.W, align: 'left', stroke: 10, strokeCol: KB.INK, shadow: 0 });
            c.fillStyle = KB.INK; c.fillRect(224, y - 6, w, 60); c.fillStyle = col; c.strokeStyle = KB.INK; c.lineWidth = 8; c.fillRect(220, y - 10, w, 60); c.strokeRect(220, y - 10, w, 60);
            if (k > 0.95) text(c, `${val.toLocaleString('en-IN')}${Cm.unit ? ' ' + Cm.unit : ''}`, 220 + w + 20, y + 34, { size: 44, weight: 900, color: KB.Y, align: 'left', stroke: 10, strokeCol: KB.INK, shadow: 0 }); }); }
        if (v.stamp) for (const St of [].concat(v.stamp)) { const a = kbT(St.at, sh, 0.5); if (u >= a && u < kbT(St.until, sh, 1e9)) { kbStamp(c, St.text, 540, St.y ?? 470, u, a, St.col ?? KB.RED, St.size ?? 84, St.rot ?? -0.1); kbBurst(c, 540, St.y ?? 470, u, a + 0.1, 12, 300, [KB.Y, KB.W, KB.RED], +id); } }
        if (v.proof) for (const P of [].concat(v.proof)) { const a = kbT(P.at, sh, 0.6), len = P.len !== undefined ? kbT(P.len, sh) : 4.2; kbClipFrame(P.key, u - a);
          kbProof(c, P.key, u, a, Math.max(3.6, typeof P.len === 'string' ? len - a : len), P.label ?? 'ASLI PHOTO', P.credit ?? '', P.rot ?? -0.03, { focus: P.focus ?? [0.5, 0.5], zoomTo: P.zoom ?? 1.35, notes: P.notes ?? [] }); }
        if (v.ui) v.ui(c, u, t, sh);
        if (v.kya) kbKyaBaat(c, u, t, kbT(v.kya, sh));
      };
      kbWideUI(post, wst);
    };
  }
  return S;
}
// CLIPS (optional, in a reel's shots.js): { key: { dir: 'clip_key', n: 48, fps: 12 } } = a short real video clip cut to frames
// (dir/f001.jpg … by scripts/clip_add.py). Use it like a photo: proof: { key, ... } — the frame shown follows time, so it plays.
const KB_CLIP = {};
function kbClipFrame(key, s) { const C = KB_CLIP[key]; if (!C || !C.frames.length) return; const i = Math.max(0, Math.floor(s * C.fps)) % C.frames.length; if (C.frames[i]) KB_IMG[key] = C.frames[i]; }
function kbAutoScenes() {
  const clips = typeof CLIPS !== 'undefined' ? CLIPS : {};
  const loads = Object.entries(typeof PHOTOS !== 'undefined' ? PHOTOS : {}).map(([k, f]) => kbLoadImg(k, f));
  for (const [k, C] of Object.entries(clips)) {
    KB_CLIP[k] = { fps: C.fps || 12, frames: new Array(C.n) };
    for (let i = 0; i < C.n; i++) loads.push(new Promise(res => { const im = new Image(); im.onload = () => { KB_CLIP[k].frames[i] = im; if (i === 0) KB_IMG[k] = im; res(); }; im.onerror = () => { console.log('CLIP FRAME MISSING', C.dir, i + 1); res(); }; im.src = `${C.dir}/f${String(i + 1).padStart(3, '0')}.jpg`; }));
  }
  return Promise.all(loads);
}

// ===================== VOX LOOK (owner, 7 Dec 2026: "use this vox style") =====================
// Editorial cut-paper explainer look, opt-in per reel with `const KB_LOOK = 'vox';` in its shots.js. Everything kbAuto draws keeps
// working; the skin swaps the world to navy textured paper, cream / terracotta / sky-blue cut paper with soft shadows (no hard ink
// outlines), title lines on tilted paper strips INSIDE the frame, photos pinned as taped cream prints, and a torn-paper colour block
// behind every shot that keeps drifting to the end of the beat (nothing sits still).
const KB_VOX = () => typeof KB_LOOK !== 'undefined' && KB_LOOK === 'vox';
let _voxShot = 1;
// a title line set on a tilted paper strip inside the frame (vox hook card): line 0 cream with navy ink, line 1 terracotta with cream
function voxStrip(c, str, x, y, q, i, col) {
  c.save(); c.font = '900 78px Montserrat'; c.letterSpacing = '1px'; let s = 78; while (s > 40 && c.measureText(str).width + 90 > 900) { s -= 3; c.font = `900 ${s}px Montserrat`; }
  const w = c.measureText(str).width + 80, h = s * 1.45, rot = (i % 2 ? 1 : -1) * 0.035;
  c.globalAlpha = q; c.translate(x, y - s * 0.35); c.rotate(rot); voxShadow(c, 24, 12, 0.5);
  c.fillStyle = i ? KBV.TERRA : KBV.CREAM; c.fillRect(-w / 2, -h / 2, w, h); c.shadowColor = 'transparent';
  c.fillStyle = i ? KBV.PAPER : KBV.NAVY2; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(str, 0, 3); c.restore();
}
const KBV = { NAVY: '#202531', NAVY2: '#14171F', CREAM: '#F0E9DC', PAPER: '#F3EFE7', TERRA: '#D97557', SKY: '#8FC4E8' };
let _kbVoxOn = false;
function kbVoxInit() { if (_kbVoxOn || !KB_VOX()) return; _kbVoxOn = true; Object.assign(KB, { Y: KBV.SKY, DOT: KBV.NAVY, INK: KBV.NAVY2, INK2: KBV.NAVY, RED: KBV.TERRA, W: KBV.PAPER }); }
function voxShadow(c, blur = 26, dy = 12, a = 0.5) { c.shadowColor = `rgba(6,14,28,${a})`; c.shadowBlur = blur; c.shadowOffsetY = dy; c.shadowOffsetX = 0; }
// a torn-edged paper rectangle (deterministic jag from seed)
function voxTorn(c, x, y, w, h, col, seed = 1, jag = 14) {
  const r = rng(seed), pts = [], step = 34;
  for (let i = 0; i <= w; i += step) pts.push([x + i, y + (r() - 0.5) * jag]);
  for (let i = 0; i <= h; i += step) pts.push([x + w + (r() - 0.5) * jag, y + i]);
  for (let i = w; i >= 0; i -= step) pts.push([x + i, y + h + (r() - 0.5) * jag]);
  for (let i = h; i >= 0; i -= step) pts.push([x + (r() - 0.5) * jag, y + i]);
  c.beginPath(); pts.forEach(([px, py], i) => (i ? c.lineTo(px, py) : c.moveTo(px, py))); c.closePath(); c.fillStyle = col; c.fill();
}
// navy paper: graded base + fixed grain + fibres + vignette
let _voxGrain = null;
function voxPaper(ctx) {
  if (!_voxGrain) {
    _voxGrain = document.createElement('canvas'); _voxGrain.width = W; _voxGrain.height = H; const g = _voxGrain.getContext('2d');
    const gr = g.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, KBV.NAVY); gr.addColorStop(1, KBV.NAVY2); g.fillStyle = gr; g.fillRect(0, 0, W, H);
    const r = rng(42);
    for (let i = 0; i < 9000; i++) { g.fillStyle = r() < 0.5 ? 'rgba(255,255,255,0.035)' : 'rgba(0,0,0,0.08)'; g.fillRect(r() * W, r() * H, 1 + r() * 2, 1 + r() * 2); }
    g.strokeStyle = 'rgba(240,233,220,0.035)'; g.lineWidth = 1.2;
    for (let i = 0; i < 220; i++) { const x = r() * W, y = r() * H, a = r() * Math.PI, l = 20 + r() * 60; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + Math.cos(a) * l * 0.5 + 6, y + Math.sin(a) * l * 0.5, x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); }
    const v = g.createRadialGradient(W / 2, H / 2, H * 0.25, W / 2, H / 2, H * 0.75); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,0.35)'); g.fillStyle = v; g.fillRect(0, 0, W, H);
  }
  ctx.drawImage(_voxGrain, 0, 0);
}
const VOX_BLOCK = { yellow: KBV.TERRA, sunset: KBV.TERRA, kitchen: KBV.TERRA, sky: KBV.SKY, sea: KBV.SKY, ocean: KBV.SKY, jungle: '#7FA88B', tech: KBV.SKY, night: null, space: null };
function voxBg(ctx, t, bg, seed = 1) {
  voxPaper(ctx);
  const col = bg in VOX_BLOCK ? VOX_BLOCK[bg] : KBV.TERRA; if (!col) return;
  const r = rng(seed * 97 + 5), side = r() < 0.5 ? -1 : 1, drift = Math.sin(t * 0.35 + seed) * 18;
  ctx.save(); ctx.translate(540 + side * 330 + drift, 980 + (r() - 0.5) * 300); ctx.rotate(side * (0.08 + r() * 0.06));
  voxShadow(ctx, 30, 14, 0.45); voxTorn(ctx, -330, -520, 660, 1040, col, seed + 3, 18); ctx.restore();
  ctx.save(); ctx.globalAlpha = 0.9; ctx.translate(540 - side * 360 - drift * 0.6, 520 + (r() - 0.5) * 200); ctx.rotate(-side * 0.12);
  voxShadow(ctx, 18, 8, 0.35); voxTorn(ctx, -150, -60, 300, 120, KBV.CREAM, seed + 7, 10); ctx.restore();
}
// skins over the shared helpers (only when the reel opts in)
{
  const _bg = kbBg, _panel = kbPanel, _sticker = kbSticker, _proof0 = kbProof;
  kbBg = function (ctx, t, bg) { if (!KB_VOX()) return _bg(ctx, t, bg); return voxBg(ctx, t, bg, (typeof _voxShot !== 'undefined' ? _voxShot : 1)); };
  kbPanel = function (c, x, y, w, h, fill = KB.W, r = 40, sh = 14) {
    if (!KB_VOX()) return _panel(c, x, y, w, h, fill, r, sh);
    c.save(); c.translate(x + w / 2, y + h / 2); c.rotate(((Math.round(y) % 7) - 3) * 0.006); voxShadow(c, 22, 10, 0.45);
    c.fillStyle = fill; c.beginPath(); c.roundRect(-w / 2, -h / 2, w, h, Math.min(r, 10)); c.fill(); c.restore();
  };
  kbSticker = function (c, emoji, x, y, R, s = 1, rot = 0, disc = true) {
    if (!KB_VOX() || !disc) return _sticker(c, emoji, x, y, R, s, rot, disc);
    if (s <= 0) return; c.save(); c.translate(x, y); c.rotate(rot - 0.04); c.scale(s, s);
    c.save(); voxShadow(c, 28, 14, 0.5); c.fillStyle = KBV.CREAM; c.beginPath();
    for (let a = 0; a <= Math.PI * 2 + 0.01; a += 0.12) { const rr = R * (1 + 0.025 * Math.sin(a * 7 + x)); c.lineTo(Math.cos(a) * rr, Math.sin(a) * rr); } c.fill(); c.restore();
    c.font = `${Math.round(R * 1.2)}px "Noto Color Emoji"`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(emoji, 0, R * 0.06);
    c.restore();
  };
  // tape strips over the pinned print
  kbProof = function (c, key, u, at, len, label, credit, rot, o) {
    const r = _proof0(c, key, u, at, len, label, credit, KB_VOX() ? (rot ?? -0.03) * 1.6 : rot, o);
    if (r && KB_VOX()) { const q = Math.min(backOut(map(u, at, at + 0.3)), 1) * (1 - easeOut(map(u, at + len - 0.25, at + len)));
      c.save(); c.globalAlpha = 0.78 * q; c.fillStyle = '#EDE3CF';
      for (const [tx, tr] of [[-250, -0.5], [250, 0.45]]) { c.save(); c.translate(540 + tx * 0.72, 860 - 270); c.rotate(tr); c.fillRect(-70, -22, 140, 44); c.restore(); }
      c.restore(); }
    return r;
  };
}

// Vox look per category (owner, 7 Dec 2026: "all 8"): the desk takes a dark tint of the category colour, so a history reel reads
// differently from a money reel at a glance. Used by VOX.reel({ theme: '<category code>' }) in studio/engine/art/vox.js.
const VOX_THEMES = {"SCI": {"NAVY": "#19333A", "NAVY2": "#112428", "CAT": "#20B2A6"}, "HIS": {"NAVY": "#342A27", "NAVY2": "#251D1A", "CAT": "#C47832"}, "ANI": {"NAVY": "#223227", "NAVY2": "#18231A", "CAT": "#58AA32"}, "SPC": {"NAVY": "#262345", "NAVY2": "#1A1931", "CAT": "#6E50F0"}, "WON": {"NAVY": "#3B2825", "NAVY2": "#2A1C19", "CAT": "#F06E28"}, "MYT": {"NAVY": "#3D2329", "NAVY2": "#2C181C", "CAT": "#FF4B3E"}, "FOOD": {"NAVY": "#382234", "NAVY2": "#281724", "CAT": "#E24682"}, "MON": {"NAVY": "#1B2F2C", "NAVY2": "#12211E", "CAT": "#289650"}, "WRD": {"NAVY": "#1C2B42", "NAVY2": "#131F2F", "CAT": "#3282DC"}, "WHATIF": {"NAVY": "#39241F", "NAVY2": "#291914", "CAT": "#E65100"}, "WHY": {"NAVY": "#142D33", "NAVY2": "#0D1F23", "CAT": "#00897B"}, "BODY": {"NAVY": "#361F30", "NAVY2": "#271521", "CAT": "#D6336C"}, "TECH": {"NAVY": "#142C36", "NAVY2": "#0D1F25", "CAT": "#00838F"}, "REC": {"NAVY": "#322C21", "NAVY2": "#231F16", "CAT": "#B8860B"}, "INV": {"NAVY": "#282629", "NAVY2": "#1C1A1B", "CAT": "#7B5E3B"}, "ODD": {"NAVY": "#23283E", "NAVY2": "#181C2B", "CAT": "#5C6BC0"}, "MIND": {"NAVY": "#251B38", "NAVY2": "#1A1227", "CAT": "#6A1B9A"}, "SEA": {"NAVY": "#142A3D", "NAVY2": "#0D1D2B", "CAT": "#0277BD"}, "NUM": {"NAVY": "#1D222C", "NAVY2": "#14171E", "CAT": "#37474F"}, "FIRST": {"NAVY": "#331B2E", "NAVY2": "#24121F", "CAT": "#C2185B"}};
