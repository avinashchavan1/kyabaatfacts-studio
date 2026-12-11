// ===== R020 · Hichki kyun aati hai? (Sharir Ka Sach) — VOX CUT on the shared VOX kit (engine/art/vox.js) =====
// One continuous paper world: the camera glides down the desk station to station and never cuts. Every beat lands on the spoken word
// (timeline words from build_voice.py). The device: a cut-paper chest (lungs + diaphragm + throat with vocal cords) that breathes,
// and JERKS on every "hic" moment. Real visuals are taped prints: Gray's diaphragm plate, the breathing diagram clip, a real
// stroboscopy clip of vocal cords, a fizzy drink, a farm pig, a stethoscope. Facts exactly as script.json says them (count "estimated").
// The old kbAuto version is kept as shots_kbauto_old.js.
const KB_SAFE = true;
const KB_MOTION = false;                                  // the kit has its own camera: no series camera / wipes / progress bar
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: 'SHARIR KA SACH', col: '#D6336C' };
const { C: VC, SY, stp, pop, inn, smo, paper, strip, head, marker, doodle, ring, tape, credit, glyph, print, shadow, noShadow } = VOX;
const vxArrow = VOX.arrowTo;
const PINK = '#F2939F', SKIN = '#E8B4A6', CORD = '#F7E9E3';

// ---------- small cut-paper pieces for this reel ----------
function cut(c, P, col, lift = 1) {   // fill a path as a paper piece (shadow + grain + light cut edge)
  c.save(); shadow(c, lift); c.fillStyle = col; c.fill(P); noShadow(c);
  c.save(); c.clip(P); c.globalAlpha = 0.45; c.globalCompositeOperation = 'multiply'; c.drawImage(VOX.texture(), -600, -600, 1200, 1200); c.restore();
  c.strokeStyle = 'rgba(255,255,255,0.35)'; c.lineWidth = 3; c.stroke(P); c.restore();
}
// a hiccup jerk: 1 on the frame it hits, then a quick decay (12 fps steps, so it snaps like stop-motion paper)
function jk(T, ts) { const t = stp(T); let v = 0; for (const t0 of ts) { const d = t - t0; if (d >= 0 && d < 0.55) v = Math.max(v, d < 1 / 12 ? 1 : Math.exp(-(d - 1 / 12) * 7)); } return v; }
// the device: a cut-paper chest. breath 0..1 (diaphragm down, lungs fuller), jerk 0..1 (a sudden spasm), cords 1 open → 0 shut,
// air ≥ 0 animates air chevrons rushing down the throat; hi: 'lungs' | 'dia' | 'cords' outlines that part
function chest(c, x, y, sc, T, { breath = 0, jerk = 0, cords = 1, air = -1, s = 1, hi = null, hiP = 1 } = {}) {
  if (s <= 0) return; const a = VOX.air(s);
  c.save(); c.translate(x, y - a * 46 - jerk * 10); c.rotate(-0.012 + a * 0.05); c.scale(sc * s, sc * s);
  paper(c, 0, -30, 600, 820, VC.CREAM, { seed: 501, rot: -0.008, lift: 1.3, crease: true });
  // throat + windpipe
  paper(c, 0, -330, 96, 190, SKIN, { seed: 502, lift: 0.5 });
  c.save(); c.strokeStyle = 'rgba(20,24,35,0.45)'; c.lineWidth = 6; c.lineCap = 'round';
  c.beginPath(); c.moveTo(0, -240); c.lineTo(0, -150); c.moveTo(0, -150); c.quadraticCurveTo(-30, -130, -70, -110); c.moveTo(0, -150); c.quadraticCurveTo(30, -130, 70, -110); c.stroke(); c.restore();
  // vocal cords: two pale flaps at the top of the throat; the gap closes when they snap shut
  const gap = 30 * cords;
  [-1, 1].forEach(d => { const P = new Path2D(); const x0 = d * (gap / 2 + 2), x1 = d * 44; P.moveTo(x0, -410); P.lineTo(x1, -420); P.lineTo(x1, -360); P.lineTo(x0, -372); P.closePath(); cut(c, P, CORD, 0.4);
    c.save(); c.strokeStyle = 'rgba(20,24,35,0.5)'; c.lineWidth = 3; c.stroke(P); c.restore(); });
  // lungs
  const k = 1 + 0.08 * breath + 0.06 * jerk;
  [-1, 1].forEach(d => { const P = new Path2D(); P.ellipse(d * 118, -20, 98 * k, 152 * k, d * -0.16, 0, 6.283); cut(c, P, PINK, 0.9);
    c.save(); c.globalAlpha = 0.35; c.strokeStyle = '#C9566A'; c.lineWidth = 4; for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(d * 70, -100 + i * 50); c.quadraticCurveTo(d * 120, -80 + i * 50, d * 160, -110 + i * 55); c.stroke(); } c.restore(); });
  // the diaphragm: a dome of muscle under the lungs; it flattens and drops when it tightens
  const peak = 70 + 34 * breath + 70 * jerk, ctl = 2 * peak - 205, D = new Path2D();
  D.moveTo(-275, 205); D.quadraticCurveTo(0, ctl, 275, 205); D.lineTo(275, 250); D.quadraticCurveTo(0, ctl + 46, -275, 250); D.closePath();
  cut(c, D, VC.TERRA, 1.1 + jerk);
  c.save(); c.globalAlpha = 0.3; c.strokeStyle = VC.TERRA2; c.lineWidth = 3; for (let i = -5; i <= 5; i++) { const xx = i * 46, yy = 205 + (ctl - 205) * (1 - (xx / 275) ** 2) * 0.5; c.beginPath(); c.moveTo(xx, yy + 6); c.lineTo(xx + 10, yy + 36); c.stroke(); } c.restore();
  // highlights
  if (hi === 'dia') { c.save(); c.globalAlpha = hiP; c.strokeStyle = VC.MUSTARD; c.lineWidth = 8; c.setLineDash([18, 12]); c.lineDashOffset = -stp(T) * 40; c.stroke(D); c.restore(); }
  if (hi === 'lungs') ring(c, 0, -20, 270, 200, hiP, VC.MUSTARD, 8);
  if (hi === 'cords') ring(c, 0, -390, 90, 56, hiP, VC.MUSTARD, 7);
  // air rushing in: chevrons racing down the throat into the lungs
  if (air >= 0) { c.save(); c.strokeStyle = VC.SKY2; c.lineWidth = 9; c.lineCap = 'round'; c.lineJoin = 'round';
    for (let i = 0; i < 4; i++) { const q = (stp(T) * 1.8 + i / 4) % 1, py = -470 + q * 330, al = Math.sin(q * Math.PI) * clamp(air);
      c.globalAlpha = al; c.beginPath(); c.moveTo(-26, py - 18); c.lineTo(0, py + 4); c.lineTo(26, py - 18); c.stroke(); } c.restore(); }
  c.restore();
}
// "hic!" bubble: a little paper speech bubble that pops and jerks
function hicBubble(c, x, y, T, t0, { size = 46, rot = -0.08, col = VC.PAPER, out = 1e9 } = {}) {
  const s = pop(T, t0, 0.25) * (1 - inn(T, out, 0.2)); if (s <= 0) return; const j = jk(T, [t0]);
  strip(c, 'hic!', x, y - j * 18, { s: s * (1 + j * 0.15), font: `italic 800 ${size}px PlayfairI, Playfair`, col, ink: VC.INK, rot: rot + j * 0.1, ls: '0px', padX: 26, padY: 14, seed: Math.round(x) % 17 + 2 });
}
// Bean with the hiccups: jumps on every hic time, eyes pop, a "hic!" bubble
function beanHic(c, x, y, sc, T, hics, o = {}) {
  const j = jk(T, hics);
  VOX.buddy(c, x, y - j * 70, sc, T, Object.assign({}, o, { pose: j > 0.3 ? 'shock' : (o.pose || 'idle') }));
  hics.forEach((t0, i) => { if (T >= t0 && T < t0 + 0.7 && T > (o.at ?? 0)) hicBubble(c, x + 120 * sc, y - 220 * sc - j * 30, T, t0, { size: 40, out: t0 + 0.55, rot: i % 2 ? 0.1 : -0.1 }); });
}
function sunburst(c, x, y, T, tk, tOut) {
  const a = inn(T, tk, 0.25) * (1 - inn(T, tOut, 0.6)); if (a <= 0) return; c.save(); c.globalAlpha = a; c.translate(x, y); c.rotate(stp(T) * 0.25);
  for (let i = 0; i < 18; i++) { c.fillStyle = i % 2 ? VC.MUSTARD : VC.TERRA; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1500, (i / 18) * Math.PI * 2, ((i + 1) / 18) * Math.PI * 2); c.closePath(); c.fill(); }
  c.restore();
}

// ---------- stations ----------
function st0(c, T, B) {   // "One man had hiccups non-stop for 68 years! But why do hiccups happen?"
  const y = SY(0), tq = B.par, mv = inn(T, tq, 0.45), hic0 = [B.n68, B.saal, B.lagatar, B.hichki1, B.rahi];
  const j = jk(T, hic0);
  // the big 68 hiccups on every word of the claim
  glyph(c, '68', lerp(540, 230, mv), y + lerp(760, 470, mv) - j * 40, lerp(400, 200, mv), VC.PAPER, { font: 'Playfair', weight: 800, s: (T < 0.04 ? 1.06 : 1) * (1 + j * 0.07), rot: -0.05 + j * 0.06, lift: 1.6 });
  strip(c, 'ONE MAN', 300, y + 450, { s: pop(T, B.man) * (1 - mv), col: VC.CREAM, font: '800 40px Montserrat', ls: '5px', rot: -0.05 });
  strip(c, 'YEARS', lerp(540, 230, mv), y + lerp(990, 590, mv) - j * 20, { s: pop(T, B.saal), col: VC.TERRA, ink: VC.PAPER, font: '900 54px Montserrat', ls: '8px', rot: 0.03 });
  strip(c, 'NON-STOP!', 770, y + 1110, { s: pop(T, B.lagatar) * (1 - mv), col: VC.MUSTARD, font: '900 50px Montserrat', ls: '4px', rot: -0.07 });
  // little hic! bubbles around the number
  [[230, 640], [850, 600], [210, 980], [880, 880], [560, 470]].forEach(([hx, hy], i) => { if (T < tq) hicBubble(c, hx, y + hy, T, hic0[i], { rot: i % 2 ? 0.09 : -0.09 }); });
  // "But why do hiccups happen?"
  if (T > tq) {
    head(c, 'But why do', 600, y + 760, { size: 104, s: pop(T, tq + 0.05, 0.35), rot: -0.03 });
    head(c, 'we hiccup?', 590, y + 890, { size: 124, italic: true, s: pop(T, B.kyun1, 0.35), rot: -0.03 });
    marker(c, 320, y + 915, 560, 28, VC.TERRA, inn(T, B.kyun1 + 0.3, 0.45), 4);
    chest(c, 250, y + 1120, 0.3, T, { s: pop(T, tq + 0.4, 0.35), jerk: jk(T, [B.kyun1, B.hai1 + 0.2]), breath: 0.5 + 0.5 * Math.sin(T * 2.4) });
    beanHic(c, 830, y + 1110, 0.72, T, [B.kyun1 + 0.1, B.hai1 + 0.35], { pose: 'peek', at: tq + 0.15, out: B.st[1] - 0.4, look: [600, y + 760], seed: 1 });
  }
}
function st1(c, T, B) {   // "Right below your lungs there's a big muscle... the diaphragm. It moves up and down with every breath."
  const y = SY(1), t0 = B.st[1], td = B.dia, th = B.har, side = inn(T, td, 0.5);
  const breathing = T > th ? 0.5 - 0.5 * Math.cos((T - th) * 2 * Math.PI / 2.5) : 0;
  const cx = lerp(540, 320, side), cy = y + lerp(840, 830, side), sc = lerp(1, 0.78, side);
  chest(c, cx, cy, sc, T, { s: pop(T, t0 + 0.15, 0.4), breath: breathing, hi: T < B.muscle ? (T > B.lungs ? 'lungs' : null) : 'dia', hiP: T < B.muscle ? inn(T, B.lungs + 0.2, 0.5) : inn(T, B.muscle + 0.2, 0.5) });
  strip(c, 'LUNGS', cx - 118 * sc, cy - 190 * sc, { s: pop(T, B.lungs + 0.1), col: PINK, font: '800 30px Montserrat', ls: '4px', rot: -0.03 });
  if (T > B.neeche && T < td + 0.3) { vxArrow(c, cx + 300 * sc, cy - 80, cx + 230 * sc, cy + 160 * sc, inn(T, B.neeche, 0.45), VC.MUSTARD, 8);
    strip(c, 'RIGHT BELOW', 830, cy - 160, { s: pop(T, B.neeche) * (1 - inn(T, td, 0.25)), col: VC.MUSTARD, font: '800 36px Montserrat', ls: '4px', rot: 0.05 }); }
  if (T > B.badi && T < td + 0.3) strip(c, 'A BIG MUSCLE', 800, cy + 300, { s: pop(T, B.badi) * (1 - inn(T, td, 0.25)), col: VC.CREAM, font: '800 38px Montserrat', ls: '4px', rot: -0.04 });
  strip(c, 'DIAPHRAGM', cx, y + 1150, { s: pop(T, td, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 50px Montserrat', ls: '6px', rot: -0.03 });
  // the real one: Gray's Anatomy plate (diaphragm seen from below), then the breathing diagram clip on "every breath"
  const gOut = inn(T, th, 0.35);
  if (T > td && gOut < 1) { const sG = pop(T, td + 0.15, 0.4) * (1 - gOut);
    const pr = print(c, 'gray', 790, y + 690, 400, T, td + 0.15, { rot: 0.04, focus: [0.5, 0.45], push: 0.1, s: sG, cap: "Gray's Anatomy (1918) · H. V. Carter · Public domain" });
    strip(c, 'THE REAL MUSCLE', 790, y + 420, { s: pop(T, td + 0.5) * (1 - gOut), col: VC.CREAM, font: '800 32px Montserrat', ls: '4px', rot: 0.04 });
    if (pr) ring(c, 790, y + 690, 170, 130, inn(T, td + 0.7, 0.5) * (1 - gOut), VC.MUSTARD, 7); }
  if (T > th) { const sB = pop(T, th + 0.1, 0.4);
    print(c, 'breath', 790, y + 700, 410, T, th + 0.1, { rot: -0.035, push: 0.04, s: sB, cap: 'Breathing diagram · Girabbit85 · Wikimedia · CC0' });
    strip(c, 'EVERY BREATH', 790, y + 420, { s: pop(T, B.saans), col: VC.SKY, font: '800 36px Montserrat', ls: '4px', rot: 0.04 });
    if (T > B.updown) { const p = inn(T, B.updown, 0.35), bob = Math.sin((T - th) * 2 * Math.PI / 2.5) * 16;
      vxArrow(c, cx - 300 * sc - 20, cy + 40 + bob, cx - 300 * sc - 20, cy - 120 + bob, p, VC.SKY, 8); vxArrow(c, cx - 300 * sc - 20, cy + 80 - bob, cx - 300 * sc - 20, cy + 240 - bob, p, VC.MUSTARD, 8);
      strip(c, 'UP & DOWN', 790, y + 1010, { s: pop(T, B.updown), col: VC.MUSTARD, font: '900 44px Montserrat', ls: '4px', rot: -0.04 }); } }
}
function st2(c, T, B) {   // "When it suddenly jerks and tightens, air rushes in... and the vocal cords in your throat snap shut. That's the sound... hic!"
  const y = SY(2), t0 = B.st[2], cx = 330, cy = y + 860, sc = 0.85, tc = B.aur3, rOut = inn(T, tc, 0.3);
  const jerk = jk(T, [B.jhatke, B.sikud, B.hic]), held = T > B.jhatke && T < B.aur3 ? 0.35 : 0;
  const cords = T < B.jhat ? 1 : T < B.hic + 0.4 ? 0 : 1, airP = T > B.hawa && T < B.aur3 + 0.6 ? inn(T, B.hawa, 0.3) * (1 - inn(T, B.aur3 + 0.2, 0.4)) : -1;
  chest(c, cx, cy, sc, T, { s: pop(T, t0 + 0.1, 0.4), jerk: Math.max(jerk, held), breath: 0.3, cords, air: airP, hi: T > B.gale ? 'cords' : (T > B.jhatke && T < B.aur3 ? 'dia' : null), hiP: T > B.gale ? inn(T, B.gale, 0.4) : 1 });
  // the steps, stacked on the right while they are said
  if (rOut < 1) { c.save(); c.globalAlpha *= 1 - rOut;
    strip(c, 'SUDDENLY', 790, y + 500, { s: pop(T, B.achanak), col: VC.CREAM, font: '800 40px Montserrat', ls: '5px', rot: 0.04 });
    strip(c, 'JERK!', 800, y + 650 - jk(T, [B.jhatke]) * 24, { s: pop(T, B.jhatke, 0.25), col: VC.TERRA, ink: VC.PAPER, font: '900 74px Montserrat', ls: '6px', rot: -0.08 });
    strip(c, 'TIGHTENS', 780, y + 800, { s: pop(T, B.sikud), col: VC.MUSTARD, font: '800 42px Montserrat', ls: '5px', rot: 0.03 });
    strip(c, 'AIR RUSHES IN', 780, y + 950, { s: pop(T, B.hawa), col: VC.SKY, font: '800 40px Montserrat', ls: '4px', rot: -0.03 });
    if (T > B.andar) vxArrow(c, 640, y + 960, cx + 40, y + 620, inn(T, B.andar, 0.45), VC.SKY, 7);
    c.restore(); }
  // the real thing: a stroboscopy clip of vocal cords (while speaking: labelled honestly), arrowed to the paper cords
  if (T > B.doriyan - 0.1) { const sS = pop(T, B.doriyan, 0.4);
    print(c, 'strobo', 800, y + 560, 400, T, B.doriyan, { rot: 0.035, push: 0.08, focus: [0.55, 0.55], s: sS, cap: 'James P. Thomas · Wikimedia · CC BY 3.0' });
    strip(c, 'VOCAL CORDS WHILE SPEAKING', 800, y + 790, { s: pop(T, B.doriyan + 0.3), col: VC.CREAM, font: '800 24px Montserrat', ls: '2px', rot: -0.02 });
    strip(c, 'STROBOSCOPY · REAL EXAM', 800, y + 850, { s: pop(T, B.doriyan + 0.45), col: VC.SKY, font: '800 22px Montserrat', ls: '2px', rot: 0.02 });
    vxArrow(c, 610, y + 600, cx + 60, y + 520, inn(T, B.doriyan + 0.5, 0.45), VC.MUSTARD, 7); }
  if (T > B.jhat) { strip(c, 'SNAP SHUT!', 790, y + 970 - jk(T, [B.band]) * 20, { s: pop(T, B.band, 0.25), col: VC.TERRA, ink: VC.PAPER, font: '900 56px Montserrat', ls: '4px', rot: -0.06 }); }
  if (T > B.yahi3) head(c, "that's the sound...", 790, y + 1110, { size: 54, italic: true, s: pop(T, B.yahi3, 0.3), rot: -0.03, alpha: 1 - inn(T, B.hic, 0.2) });
  // HIC!
  if (T > B.hic - 0.05) { const j = jk(T, [B.hic]), s = pop(T, B.hic, 0.25);
    c.save(); c.globalAlpha = inn(T, B.hic, 0.15) * 0.9; c.translate(560, y + 880); c.rotate(stp(T) * 0.3); for (let i = 0; i < 14; i++) { c.fillStyle = i % 2 ? VC.MUSTARD : VC.PAPER; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 420, (i / 14) * 6.283, ((i + 0.5) / 14) * 6.283); c.closePath(); c.fill(); } c.restore();
    strip(c, 'HIC!', 560, y + 880 - j * 40, { s: s * (1 + j * 0.2), font: 'italic 900 200px PlayfairI, Playfair', col: VC.TERRA, ink: VC.PAPER, rot: -0.08 + j * 0.08, padX: 60, padY: 30, ls: '0px' });
    beanHic(c, 860, y + 1160, 0.6, T, [B.hic + 0.15, B.hic + 0.75], { at: B.hic, out: B.st[3] - 0.3, look: [560, y + 880], seed: 3 }); }
}
function st3(c, T, B) {   // "And why does it jerk? Eating too much, fizzy drinks, swallowing air, a sudden hot-cold change, or lots of excitement... that's enough!"
  const y = SY(3), t0 = B.st[3], jb = jk(T, [B.bas, B.bas + 0.6]);
  head(c, 'Why the jerk?', 540, y + 440, { size: 104, italic: true, s: pop(T, B.jhatka, 0.35), rot: -0.02 });
  marker(c, 260, y + 462, 560, 24, VC.TERRA, inn(T, B.q4, 0.45), 7);
  strip(c, 'COMMON TRIGGERS', 330, y + 560, { s: pop(T, B.bahut), col: VC.CREAM, font: '800 32px Montserrat', ls: '5px', rot: -0.03 });
  // the real fizzy drink, with bubbles that keep rising out of it
  if (T > B.cold - 0.05) { const sS = pop(T, B.cold, 0.4);
    const pr = print(c, 'soda', 790, y + 760, 400, T, B.cold, { rot: 0.04, focus: [0.5, 0.6], push: 0.14, s: sS, cap: 'Andrew The Professor · Flickr · CC BY 2.0' });
    if (pr && sS >= 1) { const r = rng(4); for (let i = 0; i < 14; i++) { const bx = 620 + r() * 340, sp = 90 + r() * 120, by = y + 900 - ((stp(T) - B.cold) * sp + r() * 300) % 320; c.save(); c.globalAlpha = 0.7; c.strokeStyle = VC.PAPER; c.lineWidth = 3; c.beginPath(); c.arc(bx, by, 6 + r() * 8, 0, 6.283); c.stroke(); c.restore(); } } }
  // five triggers, each landing on its word; every chip jerks on "that's enough!"
  const L = [['TOO MUCH FOOD', B.khana, VC.MUSTARD, VC.INK], ['FIZZY DRINKS', B.cold, VC.SKY, VC.INK], ['SWALLOWED AIR', B.hawa4, VC.CREAM, VC.INK], ['HOT ↔ COLD', B.achanak4, VC.TERRA, VC.PAPER], ['EXCITEMENT', B.excite, PINK, VC.INK]];
  L.forEach(([txt, t, col, ink], i) => { const yy = y + 660 + i * 112 - jb * (14 + i * 4);
    strip(c, txt, 330 + (i % 2 ? 14 : -10), yy, { s: pop(T, t, 0.3) * (1 + jb * 0.05), col, ink, font: '800 38px Montserrat', ls: '3px', rot: (i % 2 ? 0.035 : -0.035) + jb * (i % 2 ? 0.05 : -0.05), seed: 20 + i }); });
  // little icons on the chips
  if (T > B.khana) { const s = pop(T, B.khana + 0.15); if (s > 0) { c.save(); c.translate(56, y + 660); c.scale(s, s); const P = new Path2D(); P.arc(0, 0, 30, 0, 6.283); cut(c, P, VC.PAPER, 0.8); const Q = new Path2D(); Q.arc(0, 0, 20, 0, 6.283); cut(c, Q, VC.CREAM, 0.3); c.restore(); } }
  if (T > B.hawa4) { const r = rng(8); for (let i = 0; i < 3; i++) { const q = ((stp(T) - B.hawa4) * 0.8 + i / 3) % 1; c.save(); c.globalAlpha = Math.sin(q * Math.PI); c.strokeStyle = VC.SKY; c.lineWidth = 4; c.beginPath(); c.arc(44 + i * 12, y + 884 - q * 60, 10 + i * 4, 0, 6.283); c.stroke(); c.restore(); } }
  if (T > B.excite) doodle(c, [[40, y + 1100], [60, y + 1070], [75, y + 1105], [95, y + 1065], [110, y + 1100]], inn(T, B.excite + 0.1, 0.3), VC.MUSTARD, 6);
  if (T > B.bas) { strip(c, "THAT'S ENOUGH!", 740, y + 1190 - jb * 30, { s: pop(T, B.bas, 0.25) * (1 + jb * 0.1), col: VC.TERRA, ink: VC.PAPER, font: '900 44px Montserrat', ls: '3px', rot: -0.06 + jb * 0.06 });
    hicBubble(c, 900, y + 1010, T, B.bas + 0.6, { size: 50, out: B.bas + 1.3 }); }
}
function st4(c, T, B) {   // "And that man? Charles Osborne... from 1922 to 1990, his hiccups never stopped! An estimated 430 million hiccups! Kya baat hai!"
  const y = SY(4), t0 = B.st[4], tA = B.y1922, tB = B.y1990 + 0.3, clr = inn(T, B.andaz, 0.35), tk = B.kya;
  if (clr < 1) { c.save(); c.globalAlpha *= 1 - clr;
    head(c, 'Charles Osborne', 540, y + 440, { size: 88, s: pop(T, B.charles, 0.35), rot: -0.02 });
    marker(c, 210, y + 460, 660, 22, VC.TERRA, inn(T, B.osb, 0.5), 11);
    strip(c, 'THE RECORD HOLDER', 540, y + 540, { s: pop(T, B.osb + 0.2), col: VC.MUSTARD, font: '800 32px Montserrat', ls: '5px', rot: 0.03 });
    // a farm pig: his hiccups began in 1922 while he was weighing a hog (a similar pig, labelled as one)
    print(c, 'pig', 770, y + 770, 340, T, B.charles + 0.3, { rot: 0.045, focus: [0.62, 0.45], push: 0.14, s: pop(T, B.charles + 0.3, 0.4), cap: 'A farm pig · Kelly Hau · Flickr · CC BY 2.0' });
    strip(c, 'IT BEGAN IN 1922', 770, y + 995, { s: pop(T, B.y1922 + 0.2), col: VC.CREAM, font: '800 26px Montserrat', ls: '2px', rot: -0.02 });
    strip(c, 'WHILE HE WEIGHED A HOG', 770, y + 1047, { s: pop(T, B.y1922 + 0.4), col: VC.CREAM, font: '800 24px Montserrat', ls: '2px', rot: 0.02 });
    // the year counter: 1922 → 1990 while it is said, then 68 YEARS
    const k = smo(T, tA, tB - tA), yr = Math.round(lerp(1922, 1990, k)), sY = pop(T, tA, 0.3);
    if (sY > 0) { paper(c, 300, y + 760, 400, 220, VC.PAPER, { rot: -0.03, seed: 77, s: sY, lift: 1.3 });
      head(c, String(yr), 300, y + 815, { size: 150, col: VC.INK, s: sY, rot: -0.03, font: 'Playfair' });
      doodle(c, [[120, y + 900], [120 + 360 * k, y + 900]], sY >= 1 ? 1 : 0, VC.TERRA, 10); }
    strip(c, '68 YEARS', 300, y + 980, { s: pop(T, B.tak5, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 54px Montserrat', ls: '5px', rot: -0.04 });
    const sa = T > B.ruki ? (T < B.ruki + 0.17 ? 1.4 : 1) : 0;
    if (sa) { c.save(); c.translate(320, y + 1120); c.rotate(-0.12); c.scale(sa, sa); c.globalAlpha *= 0.92; c.strokeStyle = VC.TERRA2; c.lineWidth = 8; c.strokeRect(-210, -46, 420, 92);
      c.font = '900 46px Montserrat'; c.letterSpacing = '3px'; c.fillStyle = VC.TERRA2; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('NEVER STOPPED', 0, 4); c.restore(); }
    c.restore(); }
  // ~430 million hiccups: chips fill the desk while the count rolls up
  if (T > B.andaz) {
    const cols = 50, rows = 24, pitch = 12.8, gx = 540 - (cols * pitch) / 2, r = rng(11), kk = clamp((T - B.crore43) / 1.6), shown = kk * cols * rows, pal = [VC.CREAM, PINK, VC.TERRA, VC.MUSTARD, VC.PAPER];
    if (T > B.crore43) { c.save(); for (let i = 0; i < cols * rows; i++) { if (r() * cols * rows > shown) continue; c.fillStyle = pal[i % 5]; c.fillRect(gx + (i % cols) * pitch, y + 470 + Math.floor(i / cols) * 12, 11, 8); } c.restore(); }
    strip(c, 'AN ESTIMATED', 540, y + 820, { s: pop(T, B.andaz + 0.05), col: VC.CREAM, font: '800 34px Montserrat', ls: '6px', rot: 0.02 });
    const n = Math.round(430e6 * easeOut(clamp((T - B.crore43) / Math.max(0.6, B.crore + 0.5 - B.crore43))));
    if (T > B.crore43) strip(c, n.toLocaleString('en-US'), 540, y + 925, { s: pop(T, B.crore43, 0.3), font: '800 84px Playfair', col: VC.TERRA, ink: VC.PAPER, rot: -0.03, ls: '1px' });
    strip(c, 'HICCUPS!', 540, y + 1030, { s: pop(T, B.crore + 0.3), col: VC.MUSTARD, font: '900 50px Montserrat', ls: '6px', rot: 0.03 });
    strip(c, 'GUINNESS WORLD RECORDS', 540, y + 1115, { s: pop(T, B.crore + 0.6), col: VC.PAPER, font: '800 26px Montserrat', ls: '4px', rot: -0.02 });
  }
  // Kya baat hai!
  if (T > tk - 0.05) { sunburst(c, 540, y + 920, T, tk, B.st[5] - 0.3);
    strip(c, 'Kya baat hai!', 540, y + 880, { font: 'italic 800 110px PlayfairI, Playfair', col: VC.PAPER, ink: VC.INK, s: pop(T, tk + 0.05, 0.3), rot: -0.04, padX: 50, padY: 30, ls: '0px' });
    const r = rng(9); for (let i = 0; i < 40; i++) { const x = r() * W, sp = 300 + r() * 500, yy = y + 200 + ((stp(T) - tk) * sp + r() * 600) % 1500, col = [VC.PAPER, PINK, VC.TERRA2, VC.CREAM][i % 4];
      if (T > tk) paper(c, x, yy, 26 + r() * 20, 14 + r() * 10, col, { rot: r() * 6 + stp(T) * (r() - 0.5) * 4, seed: 100 + i, lift: 0.4 }); }
    VOX.buddy(c, 850, y + 1170, 0.75, T, { pose: 'cheer', at: tk + 0.15, out: B.st[5] - 0.3, look: [540, y + 880], seed: 4 }); }
}
function st5(c, T, B) {   // "And if hiccups last more than 48 hours, do see a doctor. And next time you get hiccups, remember... someone put up with them for 68 years!"
  const y = SY(5), t0 = B.st[5], gone = inn(T, B.agli, 0.4);
  if (gone < 1) { c.save(); c.globalAlpha *= 1 - gone;
    strip(c, 'MORE THAN 48 HOURS?', 540, y + 440, { s: pop(T, B.hichki6), col: VC.CREAM, font: '800 40px Montserrat', ls: '3px', rot: -0.03 });
    // a paper clock whose hand spins through 48 hours (four turns of the dial) on "48"
    const sC = pop(T, t0 + 0.2, 0.4);
    if (sC > 0) { const cx = 310, cy = y + 740, P = new Path2D(); P.arc(0, 0, 170, 0, 6.283);
      c.save(); c.translate(cx, cy); c.scale(sC, sC); cut(c, P, VC.PAPER, 1.2); c.fillStyle = VC.INK; for (let i = 0; i < 12; i++) { c.save(); c.rotate(i / 12 * 6.283); c.fillRect(-4, -156, 8, i % 3 ? 14 : 26); c.restore(); }
      const spin = stp(T) < B.h48 ? 0 : 4 * easeOut(clamp((stp(T) - B.h48) / 1.3)); c.save(); c.rotate(spin * 6.283); c.fillStyle = VC.TERRA; c.fillRect(-6, -130, 12, 136); c.restore();
      c.save(); c.rotate(spin * 6.283 / 12 + 1.2); c.fillStyle = VC.INK; c.fillRect(-7, -90, 14, 96); c.restore(); c.beginPath(); c.arc(0, 0, 14, 0, 6.283); c.fill(); c.restore(); }
    strip(c, '48 HRS', 310, y + 960, { s: pop(T, B.h48 + 0.1), col: VC.TERRA, ink: VC.PAPER, font: '900 56px Montserrat', ls: '4px', rot: -0.04 });
    print(c, 'steth', 790, y + 720, 420, T, B.doctor, { rot: 0.04, focus: [0.4, 0.6], push: 0.12, s: pop(T, B.doctor, 0.4), cap: 'Stethoscopes · Wikimedia · CC BY-SA 3.0' });
    strip(c, 'SEE A DOCTOR', 790, y + 930, { s: pop(T, B.dikhana), col: VC.SKY, font: '900 46px Montserrat', ls: '4px', rot: 0.03 });
    strip(c, 'SOURCE: MAYO CLINIC', 790, y + 1015, { s: pop(T, B.dikhana + 0.3), col: VC.CREAM, font: '800 24px Montserrat', ls: '3px', rot: -0.02 });
    c.restore(); }
  if (T <= B.agli) return;
  // the loop: "next time... remember... someone put up with them for 68 years!" (echoes the hook)
  head(c, 'Next time...', 540, y + 470, { size: 96, italic: true, s: pop(T, B.agli + 0.05, 0.35), rot: -0.02, alpha: 1 - inn(T, B.n68b, 0.3) * 0.4 });
  strip(c, 'REMEMBER', 540, y + 580, { s: pop(T, B.yaad), col: VC.MUSTARD, font: '900 44px Montserrat', ls: '8px', rot: 0.03 });
  chest(c, 280, y + 950, 0.42, T, { s: pop(T, B.agli + 0.3, 0.35), breath: 0.5 + 0.5 * Math.sin(T * 2.4), jerk: jk(T, [B.hichki6b, B.n68b, B.n68b + 0.9]) });
  if (T > B.n68b - 0.05) { const j = jk(T, [B.n68b, B.n68b + 0.9, B.n68b + 1.6]);
    glyph(c, '68', 720, y + 860 - j * 40, 300, VC.PAPER, { font: 'Playfair', weight: 800, s: pop(T, B.n68b, 0.3) * (1 + j * 0.08), rot: -0.05 + j * 0.06, lift: 1.6 });
    strip(c, 'YEARS!', 720, y + 1060 - j * 20, { s: pop(T, B.n68b + 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 54px Montserrat', ls: '8px', rot: 0.03 });
    hicBubble(c, 930, y + 700, T, B.n68b + 0.9, { size: 44, out: B.n68b + 1.6 }); }
  else if (T > B.kisi) strip(c, 'SOMEONE PUT UP WITH THEM FOR...', 600, y + 760, { s: pop(T, B.kisi), col: VC.CREAM, font: '800 28px Montserrat', ls: '2px', rot: -0.02 });
}
function st6(c, T, B) { VOX.endCard(c, T, SY(6), B.st[6]); }   // end card: Bean holds up FOLLOW / SUBSCRIBE
const STATIONS = [st0, st1, st2, st3, st4, st5, st6];

const SHOTS = VOX.reel({
  photos: { pig: 'proof_pig.jpg', soda: 'proof_soda.jpg', gray: 'proof_gray.jpg', steth: 'proof_steth.jpg' },
  clips: { breath: { dir: 'clip_breath', n: 30, fps: 12 }, strobo: { dir: 'clip_strobo', n: 48, fps: 12 } },
  tagText: 'KYA BAAT FACTS',
  theme: 'BODY',
  palette: { KEY: '#FFC83D' },
  // every cue is a SPOKEN WORD (timeline words from build_voice.py): the art lands when Bunty says it
  beats: () => { const w = VOX.word; return {
    man: w(1, 'आदमी'), n68: w(1, 'अड़सठ'), saal: w(1, 'साल'), lagatar: w(1, 'लगातार'), hichki1: w(1, 'हिचकी'), rahi: w(1, 'रही!'), par: w(1, 'पर'), kyun1: w(1, 'क्यों'), hai1: w(1, 'है?'),
    lungs: w(2, 'फेफड़ों'), neeche: w(2, 'नीचे'), badi: w(2, 'बड़ी'), muscle: w(2, 'मांसपेशी'), dia: w(2, 'डायफ्राम.'), har: w(2, 'हर'), saans: w(2, 'साँस'), updown: w(2, 'ऊपर-नीचे'),
    achanak: w(3, 'अचानक'), jhatke: w(3, 'झटके'), sikud: w(3, 'सिकुड़ती'), hawa: w(3, 'हवा'), andar: w(3, 'अंदर'), aur3: w(3, 'और'), gale: w(3, 'गले'), doriyan: w(3, 'डोरियाँ'), jhat: w(3, 'झट'), band: w(3, 'बंद'), yahi3: w(3, 'यही'), hic: w(3, 'हिक!'),
    jhatka: w(4, 'झटका'), q4: w(4, 'है?'), bahut: w(4, 'बहुत'), khana: w(4, 'खाना,'), cold: w(4, 'कोल्ड'), hawa4: w(4, 'हवा'), achanak4: w(4, 'अचानक'), excite: w(4, 'एक्साइटमेंट...'), bas: w(4, 'बस'),
    charles: w(5, 'चार्ल्स'), osb: w(5, 'ऑसबॉर्न...'), y1922: w(5, 'उन्नीस'), y1990: w(5, 'नब्बे'), tak5: w(5, 'तक,'), ruki: w(5, 'रुकी'), andaz: w(5, 'अंदाज़न'), crore43: w(5, 'तैंतालीस'), crore: w(5, 'करोड़'), kya: w(5, 'क्या'),
    hichki6: w(6, 'हिचकी'), h48: w(6, 'अड़तालीस'), doctor: w(6, 'डॉक्टर'), dikhana: w(6, 'दिखाना.'), agli: w(6, 'अगली'), hichki6b: w(6, 'हिचकी', 2), yaad: w(6, 'याद'), kisi: w(6, 'किसी'), n68b: w(6, 'अड़सठ') }; },
  stations: STATIONS,
  // camera push-ins: [time, x, station, y at frame centre (station-relative), zoom]; zooms grow from just above the captions
  focus: (B, add) => { const s = B.st;
    add(s[0], 540, 0, 960, 1.0); add(B.n68, 540, 0, 940, 1.04); add(B.par, 560, 0, 960, 1.0); add(B.kyun1, 580, 0, 950, 1.04);
    add(s[1], 540, 1, 960, 1.0); add(B.lungs, 540, 1, 920, 1.05); add(B.dia, 560, 1, 960, 1.0); add(B.har, 640, 1, 950, 1.04);
    add(s[2], 520, 2, 960, 1.0); add(B.jhatke, 500, 2, 960, 1.05); add(B.hawa, 520, 2, 940, 1.02); add(B.gale, 560, 2, 900, 1.07); add(B.band, 520, 2, 940, 1.04); add(B.hic, 540, 2, 960, 1.02);
    add(s[3], 540, 3, 960, 1.0); add(B.cold, 600, 3, 940, 1.04); add(B.excite, 500, 3, 960, 1.03); add(B.bas, 540, 3, 960, 1.0);
    add(s[4], 540, 4, 960, 1.0); add(B.y1922, 520, 4, 940, 1.04); add(B.ruki, 520, 4, 960, 1.03); add(B.andaz, 540, 4, 960, 1.0); add(B.kya, 540, 4, 960, 1.05);
    add(s[5], 540, 5, 960, 1.0); add(B.h48, 520, 5, 920, 1.04); add(B.doctor, 580, 5, 920, 1.04); add(B.agli, 540, 5, 960, 1.0); add(B.n68b, 600, 5, 940, 1.05);
    add(s[6], 540, 6, 960, 1.0); },
  // frame 1 = the claim on a paper sheet (Bean pops up shocked); it tears open onto the hiccuping 68, and closes again on the last frame (loop)
  hook: { tear: true, kicker: 'ONE MAN HAD HICCUPS', claim: ['for 68 years', 'non-stop!'], size: 128 },
  loop: true,
  capKeys: ['diaphragm', 'hic', 'osborne', 'lungs'],
  capAnchors: {
    1: [['One', 'एक'], ['man', 'आदमी'], ['68', 'अड़सठ'], ['years!', 'साल'], ['But', 'पर'], ['why', 'क्यों'], ['happen?', 'है?']],
    2: [['lungs', 'फेफड़ों'], ['big', 'बड़ी'], ['muscle...', 'मांसपेशी'], ['diaphragm.', 'डायफ्राम.'], ['It', 'हर'], ['up', 'ऊपर-नीचे']],
    3: [['When', 'जब'], ['suddenly', 'अचानक'], ['jerks', 'झटके'], ['tightens,', 'सिकुड़ती'], ['air', 'हवा'], ['in...', 'अंदर'], ['and', 'और'], ['vocal', 'आवाज़'], ['snap', 'झट'], ['shut.', 'बंद'],
        ["That's", 'यही'], ['sound...', 'आवाज़'], ['hic!', 'हिक!']],
    4: [['And', 'और'], ['jerk?', 'है?'], ['Eating', 'बहुत'], ['much,', 'खाना,'], ['fizzy', 'कोल्ड'], ['drinks,', 'ड्रिंक,'], ['swallowing', 'हवा'], ['air,', 'निगलना,'], ['sudden', 'अचानक'], ['hot-cold', 'ठंडा-गरम,'],
        ['or', 'या'], ['excitement...', 'एक्साइटमेंट...'], ["that's", 'बस'], ['enough!', 'काफ़ी']],
    5: [['And', 'और'], ['man?', 'आदमी?'], ['Charles', 'चार्ल्स'], ['Osborne...', 'ऑसबॉर्न...'], ['from', 'उन्नीस'], ['to', 'से'], ['1990,', 'नब्बे'], ['hiccups', 'हिचकी'], ['never', 'रुकी'], ['stopped!', 'नहीं!'],
        ['An', 'अंदाज़न'], ['430', 'तैंतालीस'], ['million', 'करोड़'], ['hiccups!', 'हिचकियाँ!'], ['Kya', 'क्या'], ['baat', 'बात'], ['hai!', 'है!']],
    6: [['And', 'हाँ,'], ['if', 'अगर'], ['hiccups', 'हिचकी'], ['48', 'अड़तालीस'], ['hours,', 'घंटे'], ['doctor.', 'डॉक्टर'], ['And', 'और'], ['next', 'अगली'], ['hiccups,', 'हिचकी'], ['remember...', 'याद'],
        ['someone', 'किसी'], ['68', 'अड़सठ'], ['years!', 'साल']],
  },
  punches: B => [[B.jhatke, 0.04], [B.band, 0.035], [B.hic, 0.07], [B.bas, 0.04], [B.ruki, 0.035], [B.kya, 0.06], [B.n68b, 0.04], [B.n68, 0.03]],
  sounds: B => [[B.n68, 'gasp'], [B.lagatar, 'gasp'], [B.rahi, 'gasp'], [B.kyun1 + 0.1, 'gasp'], [B.hai1 + 0.35, 'gasp'],
    [B.jhatke, 'hit', { g: 0.7 }], [B.band, 'stamp'], [B.hic - 0.6, 'riser', { d: 0.6 }], [B.hic, 'hit'], [B.hic, 'gasp'], [B.hic + 0.75, 'boing'],
    [B.bas, 'hit', { g: 0.6 }], [B.bas + 0.6, 'gasp'], [B.y1922, 'riffle', { d: 2.0 }], [B.ruki, 'stamp'], [B.crore43, 'riffle', { d: 1.6 }],
    [B.kya - 0.9, 'riser'], [B.kya, 'hit'], [B.kya, 'kyaburst'], [B.h48, 'riffle', { d: 1.3 }], [B.n68b, 'hit', { g: 0.6 }], [B.n68b + 0.9, 'gasp'], [B.st[6], 'sting', { g: 0.6 }]],
  // collage blocks on the desk (far, soft focus) and out-of-focus scraps passing the lens (near)
  blocks: [[820, 600, 520, 1100, 'TERRA', 0.12], [180, 1500, 460, 700, 'CREAM', -0.08], [40, 2700, 340, 1100, 'SKY', -0.06], [900, 3500, 420, 600, 'MUSTARD', 0.09],
    [860, 4600, 560, 1000, 'TERRA', 0.07], [50, 6300, 320, 1200, 'SKY', -0.05], [900, 8300, 480, 1100, 'CREAM', 0.1], [200, 9500, 420, 700, 'TERRA', -0.12], [880, 10600, 520, 1000, 'SKY', 0.08], [160, 12300, 500, 900, 'MUSTARD', -0.09]],
  near: [[-60, 900, 260, 520, 'TERRA', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [-80, 3900, 300, 480, 'CREAM', -0.25], [1150, 5200, 260, 560, 'MUSTARD', 0.18],
    [-70, 6700, 280, 600, 'CREAM', 0.12], [1140, 8000, 300, 520, 'TERRA', -0.2], [-60, 9300, 260, 560, 'MUSTARD', 0.22], [1150, 10700, 280, 480, 'CREAM', -0.12], [-80, 12000, 300, 600, 'TERRA', 0.16]],
  // cover (art-only frame, thumbnail "plain": true); Instagram grid crop = centre 1080 x 1440, so words stay between y 300 and 1600
  cover: c => VOX.coverCard(c, { claim: ['Why do we', 'hiccup?'], sub: '68 YEARS!', bean: 'shock',
    art: c => { chest(c, 320, 1060, 0.62, 1, { jerk: 0.6, cords: 0, hi: 'dia' }); strip(c, 'HIC!', 330, 790, { font: 'italic 900 110px PlayfairI, Playfair', col: VC.TERRA, ink: VC.PAPER, rot: -0.1, ls: '0px' }); } }),
});
function buildScenes() { return VOX.load(); }
