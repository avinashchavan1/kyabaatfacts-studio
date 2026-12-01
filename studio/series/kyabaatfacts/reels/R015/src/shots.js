// ===== R015 · Agar dharti ghoomna band kar de toh? (Agar Aisa Ho Toh?) — Kya Baat look =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const R15_CAT = { label: 'AGAR AISA HO TOH?', col: '#E65100' };
function buildScenes() { return Promise.all([kbLoadImg('storm', 'proof_storm.jpg'), kbLoadImg('earth', 'proof_earth.jpg'), kbLoadImg('sun', 'proof_sun.jpg'), kbLoadImg('wave', 'proof_wave.jpg')]); }

// cartoon Earth: ocean disc + wobbly continents that scroll with `spin` (radians), optional eyes; `belt` 0..1 moves the water to the poles
function r15Earth(c, x, y, R, spin, t, mood = 'kya', belt = 0, dayHalf = 0) {
  c.save(); c.translate(x, y);
  c.fillStyle = KB.INK; c.beginPath(); c.arc(10, 14, R, 0, Math.PI * 2); c.fill();                       // drop shadow
  c.save(); c.beginPath(); c.arc(0, 0, R, 0, Math.PI * 2); c.clip();
  c.fillStyle = '#2E86DE'; c.fillRect(-R, -R, 2 * R, 2 * R);
  // continents: blobs on a band that scrolls sideways with the spin
  c.fillStyle = '#58AA32'; c.strokeStyle = KB.INK; c.lineWidth = 8;
  const blobs = [[-0.9, -0.35, 0.34, 0.26], [-0.2, 0.15, 0.3, 0.42], [0.5, -0.4, 0.42, 0.24], [1.1, 0.3, 0.28, 0.3], [1.7, -0.2, 0.36, 0.3]];
  const off = ((spin / (Math.PI * 2)) % 1 + 1) % 1 * 2.6;
  for (const [bx, by, bw, bh] of blobs) for (const k of [-2.6, 0, 2.6]) {
    const px = (bx - off + k) * R, py = by * R;
    if (px < -R * 1.6 || px > R * 1.6) continue;
    c.beginPath(); c.ellipse(px, py, bw * R, bh * R, 0.3, 0, Math.PI * 2); c.fill(); c.stroke();
  }
  // the land belt: water drains from the middle towards the poles
  if (belt > 0) {
    const h = R * 0.62 * belt;
    c.fillStyle = '#C9A65A'; c.fillRect(-R, -h, 2 * R, 2 * h);
    c.fillStyle = '#58AA32'; c.globalAlpha = 0.55; c.fillRect(-R, -h * 0.5, 2 * R, h); c.globalAlpha = 1;
    c.strokeStyle = KB.INK; c.lineWidth = 8; c.beginPath(); c.moveTo(-R, -h); c.lineTo(R, -h); c.moveTo(-R, h); c.lineTo(R, h); c.stroke();
  }
  // night half (right side dark) for the year-long day
  if (dayHalf > 0) { c.fillStyle = rgba(KB.INK, 0.72 * dayHalf); c.fillRect(0, -R, R, 2 * R); }
  // shine
  c.fillStyle = 'rgba(255,255,255,0.18)'; c.beginPath(); c.ellipse(-R * 0.35, -R * 0.4, R * 0.35, R * 0.22, -0.5, 0, Math.PI * 2); c.fill();
  c.restore();
  c.strokeStyle = KB.INK; c.lineWidth = 12; c.beginPath(); c.arc(0, 0, R, 0, Math.PI * 2); c.stroke();
  c.restore();
  if (mood) kbEyes(c, x, y - R * 0.05, R * 0.2, t, mood, 4);
}
// curved spin arrows around the globe (a = alpha)
function r15SpinArrows(c, x, y, R, t, a) {
  if (a <= 0) return; c.save(); c.globalAlpha = a; c.strokeStyle = KB.INK; c.lineWidth = 14; c.lineCap = 'round';
  for (const s of [0, Math.PI]) { const a0 = s + t * 2.2, a1 = a0 + 1.1; c.beginPath(); c.arc(x, y, R + 60, a0, a1); c.stroke();
    const ex = x + Math.cos(a1) * (R + 60), ey = y + Math.sin(a1) * (R + 60), ang = a1 + Math.PI / 2;
    c.fillStyle = KB.INK; c.beginPath(); c.moveTo(ex + Math.cos(ang) * 30, ey + Math.sin(ang) * 30); c.lineTo(ex + Math.cos(ang + 2.4) * 26, ey + Math.sin(ang + 2.4) * 26); c.lineTo(ex + Math.cos(ang - 2.4) * 26, ey + Math.sin(ang - 2.4) * 26); c.closePath(); c.fill(); }
  c.restore();
}
// wind streaks racing to the right (k = strength 0..1)
function r15Wind(c, t, k, y0 = 700, y1 = 1350) {
  if (k <= 0) return; c.save(); c.strokeStyle = rgba('#FFFFFF', 0.85 * k); c.lineCap = 'round';
  for (let i = 0; i < 26; i++) { const y = y0 + ((i * 97) % (y1 - y0)), sp = 900 + (i % 5) * 260, len = 120 + (i % 4) * 90, x = ((t * sp + i * 211) % (1080 + len * 2)) - len;
    c.lineWidth = 6 + (i % 3) * 4; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + len / 2, y - 14, x + len, y); c.stroke(); }
  c.restore();
}
// a tiny person holding on (bob + lean against the wind)
function r15Person(c, x, y, s, t, lean) {
  c.save(); c.translate(x, y); c.rotate(-lean); c.scale(s, s); c.strokeStyle = KB.INK; c.lineCap = 'round'; c.lineWidth = 12;
  c.beginPath(); c.moveTo(0, -90); c.lineTo(0, -30); c.moveTo(0, -30); c.lineTo(-26, 10); c.moveTo(0, -30); c.lineTo(26, 10); c.moveTo(0, -75); c.lineTo(-44, -60 + Math.sin(t * 20) * 6); c.moveTo(0, -75); c.lineTo(40, -95); c.stroke();
  c.fillStyle = '#FFE2C2'; c.lineWidth = 8; c.beginPath(); c.arc(0, -118, 26, 0, Math.PI * 2); c.fill(); c.stroke();
  c.restore(); kbEyes(c, x - Math.sin(lean) * 118 * s, y - 118 * s, 9 * s, t, 'wow', 2);
}
// big cartoon wave
function r15Wave(c, x, y, s, t) {
  c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = '#2E86DE'; c.strokeStyle = KB.INK; c.lineWidth = 12; c.lineJoin = 'round';
  c.beginPath(); c.moveTo(-600, 200); c.lineTo(-600, 40);
  for (let i = 0; i <= 12; i++) { const xx = -600 + i * 100; c.lineTo(xx, 40 + Math.sin(i * 0.9 + t * 4) * 24); }
  c.lineTo(600, 200); c.closePath(); c.fill(); c.stroke();
  c.beginPath(); c.moveTo(-200, 40); c.bezierCurveTo(-200, -260, 260, -300, 300, -80); c.bezierCurveTo(220, -170, 60, -120, 80, 40); c.closePath(); c.fill(); c.stroke();
  c.fillStyle = '#FFFFFF'; c.beginPath(); c.arc(270, -110, 34, 0, Math.PI * 2); c.arc(220, -170, 26, 0, Math.PI * 2); c.arc(160, -200, 20, 0, Math.PI * 2); c.fill();
  c.restore();
}
// cartoon sun
function r15Sun(c, x, y, R, t) {
  c.save(); c.translate(x, y); c.rotate(t * 0.4); c.fillStyle = KB.Y; c.strokeStyle = KB.INK; c.lineWidth = 8;
  for (let i = 0; i < 12; i++) { c.rotate(Math.PI / 6); c.beginPath(); c.moveTo(R + 10, -14); c.lineTo(R + 50, 0); c.lineTo(R + 10, 14); c.closePath(); c.fill(); c.stroke(); }
  c.restore(); c.fillStyle = KB.Y; c.strokeStyle = KB.INK; c.lineWidth = 10; c.beginPath(); c.arc(x, y, R, 0, Math.PI * 2); c.fill(); c.stroke();
  kbEyes(c, x, y, R * 0.28, t, 'kya', 9);
}

const SHOTS = {
  // 1 — hook: the Earth spinning fast, speed counter to 1,670 km/h; then it SCREECHES to a stop
  1(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), stopAt = st[1] + 0.9, stopK = clamp((u - stopAt) / 0.6);
    kbYellow(ctx, t);
    const spin = u < stopAt ? u * 5 : stopAt * 5 + (1 - Math.pow(1 - stopK, 3)) * 1.2;
    r15SpinArrows(ctx, 540, 1040, 300, t, u < stopAt ? 1 : 1 - stopK);
    ctx.save(); if (u > stopAt && u < stopAt + 0.45) kbShake(ctx, u, stopAt, 22, 0.45);
    r15Earth(ctx, 540, 1040 + Math.sin(t * 2) * 8, 300 * backOut(map(u, 0.05, 0.45)), spin, t, u > stopAt ? 'wow' : 'kya'); ctx.restore();
    post.ui = c => { kbBadge(c, R15_CAT.label, R15_CAT.col, ease(u, 0, 0.3));
      (sh.card || []).forEach(([s, col], i) => { const q = i ? ease(u, st[1] - 0.05, st[1] + 0.3) : 1; if (q > 0) textFit(c, s, 540, 430 + i * 120 + (1 - q) * 22, { size: 88, weight: 900, color: col || KB.W, alpha: q, stroke: 14, shadow: 0 }, 980); });
      const n = kbCount(1670, u, 0.4, 2.0), land = u > 2.0 ? 1 + 0.12 * Math.max(0, 1 - (u - 2.0) / 0.3) : 1;
      if (u < stopAt) { c.save(); c.translate(540, 680); c.scale(land, land); text(c, `${n} KM/H`, 0, 0, { size: 72, weight: 900, color: KB.INK, stroke: 0, shadow: 0 }); c.restore(); }
      kbBurst(c, 540, 660, u, 2.0, 10, 230, [KB.Y, KB.W, KB.RED], 2);
      if (u > stopAt) { kbStamp(c, 'RUK GAYI!', 540, 760, u, stopAt, KB.RED, 92, -0.12); kbBurst(c, 540, 760, u, stopAt + 0.05, 12, 300, [KB.RED, KB.W, KB.Y], 4); } };
  },
  // 2 — the ground stops, the air doesn't: wind streaks + a person holding on; real storm photo from the ISS
  2(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), P0 = Math.max(0.8, st[1] - 0.5), PL = 4.2;
    kbNight(ctx, t, '#3A6FB0', '#8FBBE8');
    ctx.fillStyle = '#58AA32'; ctx.strokeStyle = KB.INK; ctx.lineWidth = 10; ctx.beginPath(); ctx.rect(-20, 1290, 1120, 700); ctx.fill(); ctx.stroke();
    r15Wind(ctx, t, ease(u, 0.3, 1.2));
    r15Person(ctx, 420, 1290, 1.5, t, 0.25 + 0.05 * Math.sin(t * 9));
    ctx.strokeStyle = KB.INK; ctx.lineWidth = 14; ctx.beginPath(); ctx.moveTo(500, 1290); ctx.lineTo(500, 1080); ctx.stroke();      // the pole he holds
    post.ui = c => { kbBadge(c, R15_CAT.label, R15_CAT.col);
      if (kbProof(c, 'storm', u, P0, PL, 'ASLI TOOFAN · SPACE SE', 'NASA (ISS) · Hurricane Michael 2018 · public domain', -0.03, {
        focus: [0.5, 0.45], zoomTo: 1.5, notes: [{ x: 0.5, y: 0.42, r: 0.16, at: 0.9, text: 'TOOFAN KI AANKH', tx: 0.5, ty: 0.86 }] })) return;
      kbLabel(c, u < st[1] ? 'DHARTI RUKI... HAWA NAHI!' : 'HAWA: 1,600+ KM/H!', 430, u, u < st[1] ? 0.2 : st[1], { size: 54, fill: u < st[1] ? KB.W : KB.Y });
      if (u > P0 + PL) { kbStamp(c, '4X SE ZYADA!', 540, 650, u, P0 + PL + 0.1, KB.RED, 84); text(c, 'SABSE TEZ TOOFAN: ~345 KM/H', 540, 790, { size: 40, weight: 900, color: KB.Y, stroke: 10, shadow: 0 }); kbBurst(c, 540, 650, u, P0 + PL + 0.2, 12, 300, [KB.Y, KB.W, KB.RED], 5); } };
  },
  // 3 — the oceans surge (cartoon wave + real wave photo), but you don't fly off: gravity holds you
  3(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), P0 = 0.5, PL = Math.max(4.0, st[1] - 0.4);
    kbYellow(ctx, t);
    if (u < st[1]) r15Wave(ctx, 540, 1180, 0.95 * backOut(map(u, 0.05, 0.5)), t);
    else { ctx.fillStyle = '#58AA32'; ctx.strokeStyle = KB.INK; ctx.lineWidth = 10; ctx.beginPath(); ctx.rect(-20, 1250, 1120, 700); ctx.fill(); ctx.stroke();
      const g = easeOut(map(u, st[1] + 0.2, st[1] + 1.0)), hop = Math.abs(Math.sin((u - st[1]) * 5)) * 60 * (1 - g);
      r15Person(ctx, 540, 1250 - hop, 1.6, t, 0); kbArrow(ctx, 760, 900, 760, 1180, KB.RED, 16);
      text(ctx, 'GRAVITY', 760, 860, { size: 52, weight: 900, color: KB.RED, stroke: 10, shadow: 0 }); }
    post.ui = c => { kbBadge(c, R15_CAT.label, R15_CAT.col);
      if (kbProof(c, 'wave', u, P0, PL, 'ASLI LEHAR', CREDIT_WAVE, 0.03, { focus: [0.5, 0.45], zoomTo: 1.35, notes: [{ x: 0.5, y: 0.4, r: 0.2, at: 1.0, text: 'BADI-BADI LEHREIN!', tx: 0.5, ty: 0.88 }] })) return;
      if (u >= st[1]) kbStamp(c, 'SPACE MEIN NAHI UDOGE!', 540, 470, u, st[1] + 0.2, KB.RED, 64); };
  },
  // 4 — the reveal: one day = one whole year; half-lit Earth, a real midnight-sun photo, then "Kya baat hai!"
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 3), P0 = Math.max(1.0, st[1] - 0.1), PL = Math.max(3.6, st[2] - P0 - 0.1);
    kbNight(ctx, t, '#0C0A26', '#262260');
    r15Sun(ctx, 230, 1000, 120, t);
    r15Earth(ctx, 680, 1000, 230 * backOut(map(u, 0.05, 0.45)), 0.4, t, 'wow', 0, ease(u, 0.3, 1.0));
    post.ui = c => { kbBadge(c, R15_CAT.label, R15_CAT.col);
      if (u < P0) kbLabel(c, 'AUR DIN?', 430, u, 0.2, { size: 60 });
      kbProof(c, 'sun', u, P0, PL, 'ASLI PHOTO · DIN AUR RAAT KI LINE', CREDIT_SUN, -0.03, { focus: [0.45, 0.4], zoomTo: 1.3,
        notes: [{ x: 0.42, y: 0.36, r: 0.16, at: 0.9, text: 'YAHAN DIN · NEECHE RAAT', tx: 0.5, ty: 0.86 }] });
      if (u > st[1] && u < st[2]) {          // on top of the photo: the reveal in words
        kbStamp(c, '1 DIN = 1 SAAL', 540, 360, u, st[1] + 0.1, KB.RED, 76); kbBurst(c, 540, 360, u, st[1] + 0.2, 12, 300, [KB.Y, KB.W, KB.RED], 3);
        if (u > st[1] + 0.8) text(c, '6 MAHINE ROSHNI · 6 MAHINE ANDHERA', 540, 1250, { size: 40, weight: 900, color: KB.Y, stroke: 10, shadow: 0, alpha: ease(u, st[1] + 0.8, st[1] + 1.1) }); }
      kbKyaBaat(c, u, t, st[2]); };
  },
  // 5 — slowly the water slides to the poles and a land belt circles the Earth (cartoon + the real Blue Marble)
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), P0 = 0.4, PL = Math.max(4.0, st[1] - 0.6);
    kbYellow(ctx, t);
    const b = easeOut(map(u, st[1] - 0.2, st[1] + 2.2));
    r15Earth(ctx, 540, 1020 + Math.sin(t * 1.8) * 8, 300 * backOut(map(u, 0.05, 0.45)), 0.2 + t * 0.15, t, 'kya', b);
    post.ui = c => { kbBadge(c, R15_CAT.label, R15_CAT.col);
      if (kbProof(c, 'earth', u, P0, PL, 'ASLI DHARTI · APOLLO 17 SE', 'NASA · Apollo 17, 1972 · public domain', 0.02, {
        focus: [0.5, 0.45], zoomTo: 1.25, notes: [{ x: 0.5, y: 0.42, r: 0.3, shape: 'box', at: 1.0, text: 'BHOOMADHYA REKHA (EQUATOR)', tx: 0.5, ty: 0.9 }] })) return;
      kbLabel(c, 'PAANI → POLES KI TARAF', 430, u, P0 + PL, { size: 52 });
      if (b > 0.6) { kbStamp(c, 'ZAMEEN KI PATTI!', 540, 600, u, st[1] + 1.6, KB.RED, 80); kbBurst(c, 540, 1020, u, st[1] + 1.7, 14, 360, [KB.Y, KB.W, KB.RED], 6); } };
  },
  // 6 — loop: good news, it isn't stopping (1.7 ms per century); "if it did, the wind would blow us away!"
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2);
    kbYellow(ctx, t);
    r15SpinArrows(ctx, 540, 1040, 260, t, 1);
    r15Earth(ctx, 540, 1040 + Math.sin(t * 2) * 8, 260 * backOut(map(u, 0.05, 0.45)), u * 4, t, u < st[1] ? 'kya' : 'wow');
    if (u > st[1] + 1.2) r15Wind(ctx, t, ease(u, st[1] + 1.2, st[1] + 2), 650, 1400);
    post.ui = c => { kbBadge(c, R15_CAT.label, R15_CAT.col);
      if (u < st[1]) { kbLabel(c, 'DHARTI RUKNE WALI NAHI', 430, u, 0.2, { size: 54, fill: KB.Y }); text(c, '+1.7 MILLISECOND / 100 SAAL', 540, 650, { size: 46, weight: 900, color: KB.INK, stroke: 0, shadow: 0 }); }
      else { kbStamp(c, '"RUKI, TO HAWA UDA LE JAAYEGI!"', 540, 450, u, st[1] + 0.3, KB.RED, 58); kbBurst(c, 540, 450, u, st[1] + 0.4, 12, 330, [KB.Y, KB.W, KB.RED], 7); } };
  },
  7(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
const CREDIT_WAVE = 'NASA/JPL-Caltech · S-MODE 2021 · public domain';
const CREDIT_SUN = 'NASA (ISS) · 2019 · public domain';
