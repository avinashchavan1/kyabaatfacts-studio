// ===== R019 · UPI payment kuch hi second mein kaise pahunch jaata hai? — VOX CUT on the shared VOX kit (engine/art/vox.js) =====
// One continuous paper world (TECH desk). The device is a cut-paper PAYMENT JOURNEY: phone → NPCI switch → your bank (debit) / their bank
// (credit) → back to the phone, with a paper packet that flies between stations and a stopwatch that sweeps (no exact number: the
// narration says "kuch hi second", script.json → avoid). Every cue is a spoken word (timeline words, VOX.word).
// Real visuals as taped prints: a data-centre photo (EXAMPLE, not NPCI's), a NASA server-room clip (EXAMPLE), the cutting chai.
const KB_SAFE = true;
const KB_MOTION = false;                                  // the kit has its own camera
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const { C: VC, SY, stp, pop, inn, paper, strip, head, marker, doodle, ring, tape, credit, glyph, print, shadow, noShadow } = VOX;
const vxArrow = VOX.arrowTo;
const TEAL = () => VC.CAT || VC.SKY2;

// ---------- the payment-journey kit (this reel only) ----------
// a point along an arc from a to b, moving in 12 fps steps; k = 0..1
function trip(T, t0, d, a, b, lift = 120) { const k = sm(map(stp(T), t0, t0 + d)); return [lerp(a[0], b[0], k), lerp(a[1], b[1], k) - Math.sin(Math.PI * k) * lift, k]; }
// the paper packet (an envelope with a label) + a dotted trail behind it
function packet(c, x, y, { s = 1, label = '₹', col = VC.MUSTARD, rot = -0.08, w = 130, trail = null } = {}) {
  if (s <= 0) return;
  if (trail) { c.save(); c.fillStyle = 'rgba(241,234,221,0.7)'; trail.forEach(([tx, ty], i) => { c.beginPath(); c.arc(tx, ty, 4 + i * 1.6, 0, 6.283); c.fill(); }); c.restore(); }
  const h = w * 0.62; paper(c, x, y, w, h, col, { rot, seed: 501, s, lift: 1.6 });
  const a = VOX.air(s); c.save(); c.translate(x, y - a * 46); c.rotate(rot); c.scale(s, s);
  c.strokeStyle = 'rgba(20,24,35,0.55)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-w / 2 + 6, -h / 2 + 6); c.lineTo(0, 2); c.lineTo(w / 2 - 6, -h / 2 + 6); c.stroke();
  c.font = `900 ${Math.round(w * 0.2)}px Montserrat`; c.fillStyle = VC.INK; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(label, 0, h * 0.24); c.restore();
}
// a packet flying from a to b over [t0, t0+d] (hidden before t0 and after it lands unless keep)
function fly(c, T, t0, d, a, b, o = {}) {
  if (T < t0 || (!o.keep && T > t0 + d + 0.08)) return null; const [x, y, k] = trip(T, t0, d, a, b, o.lift ?? 120);
  const tr = []; for (let i = 1; i <= 4; i++) { const [px, py] = trip(T - i * 0.06, t0, d, a, b, o.lift ?? 120); if (k < 1) tr.unshift([px, py]); }
  packet(c, x, y, Object.assign({ s: 1, trail: tr, rot: -0.1 + 0.2 * k }, o)); return [x, y, k];
}
// a cut-paper phone: QR (generic, no brand), PIN pad, or a tick; scan = 0..1 laser line
function phone(c, x, y, T, { s = 1, h = 440, rot = -0.04, mode = 'qr', pin = 0, scan = -1, tick = 0, seed = 511 } = {}) {
  if (s <= 0) return; const w = h * 0.52; paper(c, x, y, w + 18, h + 18, VC.INK, { rot, seed, s, lift: 1.3 });
  const a = VOX.air(s); c.save(); c.translate(x, y - a * 46); c.rotate(rot); c.scale(s, s);
  const sx = -w / 2 + 8, sy = -h / 2 + 34, sw = w - 16, sh = h - 68, cy = sy + sh / 2;
  c.fillStyle = VC.PAPER; c.fillRect(sx, sy, sw, sh); c.fillStyle = 'rgba(241,234,221,0.45)'; c.fillRect(-22, -h / 2 + 14, 44, 7);
  if (mode === 'qr') {
    const n = 11, q = sw * 0.74 / n, ox = -q * n / 2, oy = cy - q * n / 2 - h * 0.04, r = rng(13); c.fillStyle = VC.INK;
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const fin = (i < 3 && j < 3) || (i > n - 4 && j < 3) || (i < 3 && j > n - 4); if (!fin && r() < 0.48) c.fillRect(ox + i * q, oy + j * q, q - 1, q - 1); }
    [[0, 0], [n - 3, 0], [0, n - 3]].forEach(([i, j]) => { c.lineWidth = q * 0.7; c.strokeStyle = VC.INK; c.strokeRect(ox + i * q + q * 0.35, oy + j * q + q * 0.35, q * 2.3, q * 2.3); c.fillRect(ox + i * q + q, oy + j * q + q, q, q); });
    if (scan >= 0 && scan <= 1) { const ly = oy + scan * q * n; c.fillStyle = 'rgba(217,113,79,0.9)'; c.fillRect(ox - 12, ly - 3, q * n + 24, 6); c.fillStyle = 'rgba(217,113,79,0.18)'; c.fillRect(ox - 12, ly, q * n + 24, 40); }
    c.font = '800 20px Montserrat'; c.letterSpacing = '3px'; c.fillStyle = VC.INK; c.textAlign = 'center'; c.fillText('SCAN', 0, oy + q * n + 40);
  } else if (mode === 'pin') {
    c.font = '800 20px Montserrat'; c.letterSpacing = '3px'; c.fillStyle = VC.INK; c.textAlign = 'center'; c.fillText('ENTER PIN', 0, sy + 48); c.letterSpacing = '0px';
    for (let i = 0; i < 4; i++) { c.beginPath(); c.arc((i - 1.5) * 40, sy + 96, 12, 0, 6.283); c.lineWidth = 3; c.strokeStyle = VC.INK; c.stroke(); if (i < pin) { c.fillStyle = VC.TERRA; c.fill(); } }
    c.fillStyle = 'rgba(20,24,35,0.22)'; for (let i = 0; i < 12; i++) { c.beginPath(); c.arc(((i % 3) - 1) * sw * 0.28, sy + 160 + Math.floor(i / 3) * sh * 0.15, sw * 0.1, 0, 6.283); c.fill(); }
  } else {
    c.save(); c.translate(0, cy - 10); c.fillStyle = VC.GREEN; c.beginPath(); c.arc(0, 0, sw * 0.32 * Math.min(1, tick * 3), 0, 6.283); c.fill();
    c.strokeStyle = VC.PAPER; c.lineWidth = 12; c.lineCap = 'round'; c.restore();
    doodle(c, [[-sw * 0.14, cy - 10], [-sw * 0.03, cy + sw * 0.1], [sw * 0.17, cy - sw * 0.14]], clamp((tick - 0.3) / 0.7), VC.PAPER, 12);
    c.font = '800 22px Montserrat'; c.letterSpacing = '3px'; c.fillStyle = VC.INK; c.textAlign = 'center'; c.fillText('PAID', 0, cy + sw * 0.5);
  }
  c.restore();
}
// a cut-paper bank (pediment, columns, ₹), label strip under it
function bank(c, x, y, { s = 1, label = '', col = VC.CREAM, w = 230, rot = 0.02, seed = 521, lc = VC.MUSTARD } = {}) {
  if (s <= 0) return; const h = w * 0.86; paper(c, x, y + h * 0.12, w, h * 0.62, col, { rot, seed, s, lift: 1.2 });
  const a = VOX.air(s); c.save(); c.translate(x, y - a * 46); c.rotate(rot); c.scale(s, s); shadow(c, 1);
  c.fillStyle = VC.TERRA; c.beginPath(); c.moveTo(-w / 2 - 14, -h * 0.19); c.lineTo(0, -h * 0.5); c.lineTo(w / 2 + 14, -h * 0.19); c.closePath(); c.fill(); noShadow(c);
  c.fillStyle = 'rgba(20,24,35,0.72)'; for (let i = 0; i < 4; i++) c.fillRect(-w * 0.36 + i * w * 0.72 / 3 - 9, -h * 0.12, 18, h * 0.46);
  c.fillStyle = VC.INK; c.fillRect(-w / 2 - 6, h * 0.38, w + 12, 14);
  c.font = `900 ${Math.round(w * 0.17)}px Montserrat`; c.fillStyle = VC.PAPER; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('₹', 0, -h * 0.29); c.restore();
  if (label) strip(c, label, x, y + h * 0.62, { s, col: lc, font: '800 26px Montserrat', ls: '3px', rot: -rot });
}
// the NPCI switch: a teal box with a hub whose spokes turn in 12 fps steps
function switchBox(c, x, y, T, { s = 1, w = 300, label = 'NPCI SWITCH', glow = 0 } = {}) {
  if (s <= 0) return; const h = w * 0.7; paper(c, x, y, w, h, TEAL(), { rot: -0.02, seed: 531, s, lift: 1.4 });
  const a = VOX.air(s); c.save(); c.translate(x, y - a * 46); c.rotate(-0.02); c.scale(s, s);
  const r = h * 0.32, sp = stp(T) * 1.6; c.strokeStyle = VC.PAPER; c.lineWidth = 7; c.beginPath(); c.arc(0, -h * 0.04, r, 0, 6.283); c.stroke();
  for (let i = 0; i < 4; i++) { const an = sp + i * Math.PI / 2; c.beginPath(); c.moveTo(Math.cos(an) * r * 0.25, -h * 0.04 + Math.sin(an) * r * 0.25); c.lineTo(Math.cos(an) * r * 1.35, -h * 0.04 + Math.sin(an) * r * 1.35); c.stroke();
    c.fillStyle = VC.MUSTARD; c.beginPath(); c.arc(Math.cos(an) * r * 1.35, -h * 0.04 + Math.sin(an) * r * 1.35, 9, 0, 6.283); c.fill(); }
  c.fillStyle = glow > 0 ? VC.MUSTARD : VC.PAPER; c.beginPath(); c.arc(0, -h * 0.04, r * 0.3 * (1 + glow * 0.4), 0, 6.283); c.fill();
  c.restore();
  if (label) strip(c, label, x, y + h * 0.5 + 34, { s, col: VC.PAPER, font: '800 28px Montserrat', ls: '4px', rot: 0.02 });
}
// a stopwatch that sweeps from t0 for `run` seconds (no digits: "just seconds")
function stopwatch(c, x, y, r, T, t0, { s = 1, run = 1.6, label = 'IN SECONDS' } = {}) {
  if (s <= 0) return; const a = VOX.air(s), k = clamp((stp(T) - t0) / run), done = k >= 1;
  c.save(); c.translate(x, y - a * 46); c.rotate(0.05); c.scale(s, s); shadow(c, 1.3);
  c.fillStyle = VC.INK; c.fillRect(-r * 0.16, -r * 1.3, r * 0.32, r * 0.26); c.beginPath(); c.arc(0, 0, r * 1.08, 0, 6.283); c.fill(); noShadow(c);
  c.fillStyle = VC.PAPER; c.beginPath(); c.arc(0, 0, r, 0, 6.283); c.fill();
  c.fillStyle = 'rgba(217,113,79,0.35)'; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, r * 0.92, -Math.PI / 2, -Math.PI / 2 + 6.283 * k); c.closePath(); c.fill();
  c.strokeStyle = VC.INK; c.lineWidth = 4; for (let i = 0; i < 12; i++) { const an = i / 12 * 6.283; c.beginPath(); c.moveTo(Math.cos(an) * r * 0.8, Math.sin(an) * r * 0.8); c.lineTo(Math.cos(an) * r * 0.92, Math.sin(an) * r * 0.92); c.stroke(); }
  const an = -Math.PI / 2 + 6.283 * k; c.strokeStyle = VC.TERRA2; c.lineWidth = 8; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(an) * r * 0.78, Math.sin(an) * r * 0.78); c.stroke();
  c.fillStyle = VC.INK; c.beginPath(); c.arc(0, 0, 10, 0, 6.283); c.fill(); c.restore();
  if (label) strip(c, label, x, y + r * 1.45, { s: done ? pop(T, t0 + run, 0.3) : 0, col: VC.TERRA, ink: VC.PAPER, font: '900 32px Montserrat', ls: '3px', rot: -0.04 });
  if (done) ring(c, x, y, r * 1.3, r * 1.3, inn(T, t0 + run, 0.35), VC.MUSTARD, 7);
}
function stamp(c, str, x, y, T, t0, { col = VC.TERRA2, rot = -0.2, size = 46 } = {}) {
  if (T < t0) return; const sa = T < t0 + 0.17 ? 1.5 : 1; c.save(); c.translate(x, y); c.rotate(rot); c.scale(sa, sa); c.globalAlpha *= 0.94;
  c.font = `900 ${size}px Montserrat`; c.letterSpacing = '3px'; const w = c.measureText(str).width + 40; c.fillStyle = VC.PAPER; c.fillRect(-w / 2, -size * 0.8, w, size * 1.6); c.strokeStyle = col; c.lineWidth = 7; c.strokeRect(-w / 2, -size * 0.8, w, size * 1.6);
  c.fillStyle = col; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(str, 0, 3); c.restore();
}

// ---------- stations ----------
function st0(c, T, B) {   // "You scan, enter your PIN... and the money lands in another bank in seconds! But how does that happen?"
  const y = SY(0), tq = B.but, out = 1 - inn(T, tq - 0.1, 0.35);
  c.save(); c.globalAlpha *= out;
  // headline words land as they are said
  head(c, 'Scan.', 250, y + 450, { size: 96, s: pop(T, B.scan), rot: -0.04 });
  head(c, 'PIN.', 520, y + 450, { size: 96, s: pop(T, B.pin), rot: 0.02 });
  head(c, 'Done!', 800, y + 450, { size: 96, italic: true, col: VC.MUSTARD, s: pop(T, B.money), rot: -0.03 });
  // the phone: scanning a QR, then the PIN dots, then the tick
  const mode = T < B.pin ? 'qr' : T < B.money ? 'pin' : 'done', pinN = Math.floor(clamp((stp(T) - B.pin) / (B.money - B.pin - 0.15)) * 4.99);
  phone(c, 300, y + 820, T, { s: pop(T, 0.5, 0.4), mode, scan: T < B.pin ? ((stp(T) - B.scan) * 1.4) % 1 : -1, pin: pinN, tick: inn(T, B.money + 0.1, 0.5) });
  // their bank + the money flying there
  bank(c, 790, y + 720, { s: pop(T, B.other), label: 'ANOTHER BANK', lc: VC.SKY });
  const f = fly(c, T, B.money, B.bank1 + 0.25 - B.money, [360, y + 720], [790, y + 690], { label: '₹', lift: 170 });
  if (T > B.bank1 + 0.3) { ring(c, 790, y + 710, 170, 150, inn(T, B.bank1 + 0.3, 0.45), VC.MUSTARD, 8); }
  stopwatch(c, 790, y + 1010, 70, T, B.sec, { s: pop(T, B.sec), run: 1.2, label: 'SECONDS!' });
  c.restore();
  // "But how?"
  if (T > tq) {
    head(c, 'But how', 520, y + 640, { size: 150, italic: true, s: pop(T, tq, 0.35), rot: -0.03 });
    head(c, 'does it get there?', 540, y + 760, { size: 70, s: pop(T, B.how, 0.35), rot: -0.02 });
    marker(c, 220, y + 668, 600, 30, VC.TERRA, inn(T, tq + 0.3, 0.45), 4);
    doodle(c, [[860, y + 440], [905, y + 410], [930, y + 450], [905, y + 500], [880, y + 530], [880, y + 570]], inn(T, tq + 0.5, 0.6), VC.SKY, 12);
    if (T > tq + 1.1) { c.save(); c.fillStyle = VC.SKY; c.beginPath(); c.arc(880, y + 610, 9, 0, 6.283); c.fill(); c.restore(); }
    VOX.buddy(c, 840, y + 1040, 0.8, T, { pose: T < tq + 0.9 ? 'peek' : 'shock', at: tq + 0.15, out: B.st[1] - 0.35, look: [520, y + 640], seed: 1 });
    strip(c, 'INSIDE ONE UPI PAYMENT', 420, y + 1000, { s: pop(T, B.how + 0.4), col: VC.MUSTARD, font: '800 34px Montserrat', ls: '3px', rot: -0.03 });
  }
}
function st1(c, T, B) {   // "The moment you enter your PIN, your app sends a message... straight to NPCI. That's UPI's brain in the middle, called the switch."
  const y = SY(1), t0 = B.st[1];
  // the phone (PIN entered) at the bottom left
  phone(c, 210, y + 880, T, { s: pop(T, t0 + 0.15, 0.4), h: 330, mode: T < B.app ? 'pin' : 'done', pin: Math.floor(clamp((stp(T) - t0 - 0.3) / 0.9) * 4.99), tick: inn(T, B.app, 0.5), rot: -0.06 });
  strip(c, 'YOUR APP', 210, y + 1090, { s: pop(T, B.app), col: VC.CREAM, font: '800 28px Montserrat', ls: '4px', rot: 0.03 });
  // a real data-centre print (an EXAMPLE of where such systems run; not NPCI's)
  const tp = B.straight - 0.1;
  print(c, 'dc', 650, y + 620, 440, T, tp, { rot: 0.03, focus: [0.5, 0.5], push: 0.16, dur: 6, s: pop(T, tp, 0.4), cap: 'PiDatacenters · Wikimedia · CC BY-SA 4.0' });
  strip(c, "A DATA CENTRE · EXAMPLE, NOT NPCI'S", 650, y + 905, { s: pop(T, tp + 0.4) * (1 - inn(T, B.mid - 0.1, 0.3)), col: VC.CREAM, font: '700 22px Montserrat', ls: '2px', rot: -0.02 });
  // the message packet: phone → NPCI
  fly(c, T, B.sends, B.npci + 0.1 - B.sends, [240, y + 760], [650, y + 620], { label: 'MSG', col: VC.CREAM, lift: 200, w: 140 });
  strip(c, 'NPCI', 650, y + 390, { s: pop(T, B.npci), col: VC.TERRA, ink: VC.PAPER, font: '900 60px Montserrat', ls: '8px', rot: -0.03 });
  // "UPI's brain in the middle" → the switch lands on the print
  switchBox(c, 650, y + 640, T, { s: pop(T, B.brain, 0.4), w: 280, label: '', glow: T > B.sw ? 1 : 0 });
  if (T > B.mid) strip(c, "UPI'S BRAIN IN THE MIDDLE", 560, y + 1000, { s: pop(T, B.mid), col: VC.MUSTARD, font: '800 32px Montserrat', ls: '3px', rot: -0.02 });
  if (T > B.sw) { strip(c, 'THE SWITCH', 650, y + 830, { s: pop(T, B.sw, 0.3), col: VC.PAPER, font: '900 50px Montserrat', ls: '6px', rot: 0.03 }); ring(c, 650, y + 640, 230, 190, inn(T, B.sw + 0.2, 0.45), VC.TERRA, 8); }
  VOX.buddy(c, 900, y + 1110, 0.5, T, { pose: 'point', at: B.ye2, out: B.st[2] - 0.35, target: [650, y + 640], look: [650, y + 640], seed: 6 });
}
function st2(c, T, B) {   // "The switch finds out which bank the other person's account is in... then tells your bank: debit... and tells their bank: credit it!"
  const y = SY(2), t0 = B.st[2], tf = B.phir, sh = inn(T, tf - 0.2, 0.5);
  // the real server-room clip (EXAMPLE; NASA) plays inside the switch; it shrinks to the top once the debit/credit starts
  const cw = lerp(600, 360, sh), cx = 540, cyy = y + lerp(600, 560, sh);
  print(c, 'servers', cx, cyy, cw, T, t0 + 0.05, { rot: -0.02, push: 0.1, dur: 9, s: pop(T, t0 + 0.05, 0.4), cap: 'EXAMPLE SERVER ROOM · NASA (public domain)' });
  strip(c, 'INSIDE THE SWITCH', 540, cyy - cw * 0.28 - 60, { s: pop(T, B.sw3 + 0.3), col: TEAL(), ink: VC.PAPER, font: '800 34px Montserrat', ls: '4px', rot: -0.03 });
  switchBox(c, cx + cw * 0.42, cyy + cw * 0.2, T, { s: pop(T, B.finds), w: 150, label: '', glow: 0 });
  // "which bank is their account in?" — two banks, a question, then FOUND
  const by = y + 1000;
  bank(c, 260, by, { s: pop(T, B.which), w: 200, label: 'YOUR BANK', lc: VC.CREAM, seed: 522 });
  bank(c, 820, by, { s: pop(T, B.which + 0.25), w: 200, label: 'THEIR BANK', lc: VC.SKY, seed: 523, rot: -0.02 });
  if (T > B.acct && T < B.found + 0.4) { glyph(c, '?', 820, by - 140 + Math.sin(T * 6) * 6, 110, VC.MUSTARD, { s: pop(T, B.acct) }); glyph(c, '?', 260, by - 140 + Math.sin(T * 6 + 1) * 6, 90, VC.CREAM, { s: pop(T, B.acct + 0.2), alpha: 0.8 }); }
  if (T > B.found) { ring(c, 820, by + 10, 165, 150, inn(T, B.found, 0.45), VC.MUSTARD, 8); if (T < B.debit) strip(c, 'FOUND!', 820, by - 180, { s: pop(T, B.found + 0.1), col: VC.MUSTARD, font: '900 38px Montserrat', ls: '4px', rot: 0.05 }); }
  // switch → your bank: DEBIT
  const sx = cx, sy = cyy + cw * 0.28;
  fly(c, T, B.yourB, B.debit - B.yourB, [sx, sy], [260, by - 60], { label: '−₹', col: VC.CREAM, lift: 80 });
  if (T > B.debit) { stamp(c, 'DEBIT', 260, by - 10, T, B.debit, { col: VC.TERRA2, rot: -0.18 }); if (T < B.debit + 0.6) glyph(c, '−', 260, by - 200 - (T - B.debit) * 120, 90, VC.TERRA, { alpha: 1 - (T - B.debit) / 0.6 }); }
  // switch → their bank: CREDIT
  fly(c, T, B.theirB, B.credit - B.theirB, [sx, sy], [820, by - 60], { label: '+₹', col: VC.MUSTARD, lift: 80 });
  if (T > B.credit) { stamp(c, 'CREDIT', 820, by - 10, T, B.credit, { col: VC.GREEN, rot: 0.16 }); if (T < B.credit + 0.6) glyph(c, '+', 820, by - 200 - (T - B.credit) * 120, 100, VC.GREEN, { alpha: 1 - (T - B.credit) / 0.6 }); }
  // arrows of the route (draw as each leg starts)
  vxArrow(c, sx - 60, sy + 20, 300, by - 170, inn(T, B.yourB, 0.4), 'rgba(241,234,221,0.6)', 6);
  vxArrow(c, sx + 60, sy + 20, 780, by - 170, inn(T, B.theirB, 0.4), 'rgba(241,234,221,0.6)', 6);
}
function st3(c, T, B) {   // "And do you know how often this happens? In India, more than 800 million times a day! Kya baat hai!"
  const y = SY(3), t0 = B.st[3], tk = B.kya;
  head(c, 'How often?', 540, y + 470, { size: 120, italic: true, s: pop(T, B.often, 0.35), rot: -0.03, alpha: 1 - inn(T, B.india - 0.1, 0.3) * 0.0 });
  marker(c, 260, y + 495, 560, 24, VC.TERRA, inn(T, B.often + 0.4, 0.45), 14);
  // a stream of paper packets crossing the desk, faster and faster
  if (T > t0 + 0.2) { const r = rng(31), n = T > B.india ? 26 : 8, sp = T > B.india ? 1.6 : 0.7;
    for (let i = 0; i < n; i++) { const ph = (r() + (stp(T) - t0) * sp * (0.6 + r() * 0.6)) % 1, yy = y + 600 + r() * 520, xx = -120 + ph * 1320;
      packet(c, xx, yy - Math.sin(ph * Math.PI) * 60, { s: 1, w: 70 + r() * 40, label: '₹', col: [VC.MUSTARD, VC.CREAM, VC.PAPER][i % 3], rot: (r() - 0.5) * 0.5 }); } }
  if (T > B.india && T < tk + 0.1) {
    strip(c, 'IN INDIA', 300, y + 640, { s: pop(T, B.india), col: VC.SAFFRON, font: '900 40px Montserrat', ls: '5px', rot: -0.05 });
    strip(c, 'EVERY DAY', 780, y + 640, { s: pop(T, B.day), col: VC.CREAM, font: '900 40px Montserrat', ls: '5px', rot: 0.04 });
    const s8 = pop(T, B.n800, 0.4); paper(c, 540, y + 900, 760, 330, VC.PAPER, { rot: -0.02, seed: 61, s: s8, lift: 1.5 });
    head(c, '800 million+', 540, y + 935, { size: 112, col: VC.INK, s: s8, rot: -0.02 });
    strip(c, 'UPI PAYMENTS A DAY', 500, y + 1095, { s: pop(T, B.times), col: VC.TERRA, ink: VC.PAPER, font: '900 40px Montserrat', ls: '4px', rot: 0.02 });
    credit(c, 'NPCI data · September 2026 · via StartupTalky', 540, y + 1175, inn(T, B.times + 0.3)); }
  // Kya baat hai! — sunburst + confetti; Bean cheers
  if (T > tk - 0.05) { const a = inn(T, tk, 0.25) * (1 - inn(T, B.st[4] - 0.3, 0.6)); c.save(); c.globalAlpha = a; c.translate(540, y + 900); c.rotate(stp(T) * 0.25);
    for (let i = 0; i < 18; i++) { c.fillStyle = i % 2 ? VC.MUSTARD : TEAL(); c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1500, (i / 18) * 6.283, ((i + 1) / 18) * 6.283); c.closePath(); c.fill(); } c.restore();
    strip(c, 'Kya baat hai!', 540, y + 820, { font: 'italic 800 110px PlayfairI, Playfair', col: VC.PAPER, ink: VC.INK, s: pop(T, tk + 0.05, 0.3), rot: -0.04, padX: 50, padY: 30, ls: '0px' });
    strip(c, '800 MILLION+ A DAY', 540, y + 980, { s: pop(T, tk + 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 40px Montserrat', ls: '3px', rot: 0.03 });
    const r = rng(9); for (let i = 0; i < 40; i++) { const x = r() * W, sp = 300 + r() * 500, yy = y + 200 + ((stp(T) - tk) * sp + r() * 600) % 1500;
      paper(c, x, yy, 26 + r() * 20, 14 + r() * 10, [VC.PAPER, VC.SKY, VC.TERRA2, VC.CREAM][i % 4], { rot: r() * 6 + stp(T) * (r() - 0.5) * 4, seed: 100 + i, lift: 0.4 }); } }
  VOX.buddy(c, 890, y + 1110, 0.6, T, { pose: T < tk ? 'shock' : 'cheer', at: B.n800 + 0.2, out: B.st[4] - 0.3, look: [540, y + 900], seed: 3 });
}
function st4(c, T, B) {   // "In August 2026, more than 24 billion payments happened in a single month! And it all started just ten years ago, in 2016."
  const y = SY(4), t0 = B.st[4], tb = B.started, up = inn(T, tb - 0.1, 0.5);
  c.save(); c.globalAlpha *= 1 - up; c.translate(0, -up * 120);
  // a calendar page for August 2026
  const sc = pop(T, B.aug, 0.4); paper(c, 300, y + 720, 330, 360, VC.PAPER, { rot: -0.05, seed: 71, s: sc, lift: 1.3 });
  if (sc > 0) { c.save(); c.translate(300, y + 720); c.rotate(-0.05); c.scale(sc, sc); c.fillStyle = VC.TERRA2; c.fillRect(-165, -180, 330, 90); c.font = '900 50px Montserrat'; c.letterSpacing = '6px'; c.fillStyle = VC.PAPER; c.textAlign = 'center'; c.fillText('AUG', 0, -118);
    c.letterSpacing = '0px'; c.font = '800 96px Playfair'; c.fillStyle = VC.INK; c.fillText('2026', 0, 40); c.fillStyle = 'rgba(20,24,35,0.25)'; for (let i = 0; i < 14; i++) c.fillRect(-140 + (i % 7) * 42, 80 + Math.floor(i / 7) * 34, 28, 22); c.restore(); }
  tape(c, 300, y + 545, 0.06, 150);
  strip(c, 'ONE MONTH', 300, y + 950, { s: pop(T, B.month), col: VC.MUSTARD, font: '900 34px Montserrat', ls: '4px', rot: 0.04 });
  // 24.51 billion
  const sN = pop(T, B.n24, 0.4), n = 24.51 * easeOut(clamp((stp(T) - B.n24) / 1.0));
  if (sN > 0) { glyph(c, n.toFixed(2), 760, y + 690, 150, VC.PAPER, { font: 'Playfair', weight: 800, s: sN, rot: 0.03 });
    strip(c, 'BILLION', 760, y + 810, { s: pop(T, B.n24 + 0.4), col: VC.SKY, font: '900 44px Montserrat', ls: '6px', rot: -0.03 });
    strip(c, 'UPI PAYMENTS', 760, y + 900, { s: pop(T, B.pay), col: VC.TERRA, ink: VC.PAPER, font: '800 34px Montserrat', ls: '4px', rot: 0.03 }); }
  if (T > B.pay + 0.4) stamp(c, 'RECORD', 760, y + 1010, T, B.pay + 0.4, { col: VC.MUSTARD, rot: -0.12, size: 38 });
  c.restore();
  // ten years: a timeline 2016 → 2026
  if (T > tb - 0.1) { const ly = y + 960, x0 = 200, x1 = 880, p = inn(T, B.ten, 0.9);
    head(c, 'It all started', 540, y + 640, { size: 92, s: pop(T, tb, 0.35), rot: -0.02 });
    head(c, 'only 10 years ago', 540, y + 750, { size: 80, italic: true, col: VC.MUSTARD, s: pop(T, B.years, 0.35), rot: -0.02 });
    doodle(c, [[x0, ly], [x1, ly]], p, VC.CREAM, 8);
    for (let i = 0; i <= 10; i++) { const q = clamp(p * 10 - i); if (q <= 0) continue; c.save(); c.fillStyle = VC.CREAM; c.fillRect(x0 + i * (x1 - x0) / 10 - 3, ly - 16, 6, 32 * q); c.restore(); }
    strip(c, '2016', x0 + 10, ly + 80, { s: pop(T, B.y2016), col: VC.TERRA, ink: VC.PAPER, font: '900 44px Montserrat', ls: '2px', rot: -0.04 });
    strip(c, '2026', x1 - 10, ly + 80, { s: pop(T, B.ten + 0.9), col: VC.CREAM, font: '900 44px Montserrat', ls: '2px', rot: 0.04 });
    if (T > B.y2016) { c.save(); c.fillStyle = VC.TERRA; c.beginPath(); c.arc(x0, ly, 18, 0, 6.283); c.fill(); c.restore(); strip(c, 'UPI LAUNCHED', x0 + 120, ly - 70, { s: pop(T, B.y2016 + 0.25), col: VC.MUSTARD, font: '800 28px Montserrat', ls: '3px', rot: -0.03 }); }
    packet(c, lerp(x0, x1, p), ly - 50 - Math.abs(Math.sin(stp(T) * 6)) * 14, { s: p > 0 ? 1 : 0, w: 80, label: '₹' });
    credit(c, 'NPCI data via Inc42 · Outlook Business', 540, y + 1190, inn(T, B.ten + 0.6)); }
}
function st5(c, T, B) {   // "So next time you pay ten rupees for chai by UPI... remember, that money went bank to bank... in just seconds!"
  const y = SY(5), t0 = B.st[5], tr = B.remember, mv = inn(T, tr - 0.1, 0.5);
  head(c, 'Next time...', 540, y + 430, { size: 96, italic: true, s: pop(T, B.next, 0.35), rot: -0.03, alpha: 1 - mv });
  // the real chai print; it slides up-left to make room for the journey loop on "remember"
  const px = lerp(480, 330, mv), py = y + lerp(740, 620, mv), pw = lerp(520, 340, mv);
  print(c, 'chai', px, py, pw, T, B.chai, { rot: -0.03, focus: [0.52, 0.45], push: 0.12, dur: 7, s: pop(T, B.chai, 0.4), cap: 'Dev Jadiya · Wikimedia · CC BY-SA 4.0' });
  strip(c, '₹10', px + pw * 0.42, py - pw * 0.3, { s: pop(T, B.ten6), col: VC.MUSTARD, font: '900 64px Montserrat', ls: '2px', rot: 0.1 });
  phone(c, lerp(880, 800, mv), y + lerp(900, 600, mv), T, { s: pop(T, B.upi6), h: 300, mode: T < B.upi6 + 0.4 ? 'qr' : 'done', tick: inn(T, B.upi6 + 0.4, 0.5), rot: 0.06, scan: ((stp(T) - B.upi6) * 1.5) % 1 });
  if (T > tr) { strip(c, 'REMEMBER:', 640, y + 830, { s: pop(T, tr), col: VC.CREAM, font: '900 38px Montserrat', ls: '5px', rot: -0.03 }); }
  // the journey loop: phone → switch → your bank → their bank, with the packet running round it
  if (T > B.bb - 0.4) {
    const N = [[180, y + 1080, 'YOU'], [420, y + 980, 'SWITCH'], [660, y + 1080, 'BANK'], [900, y + 980, 'BANK']], k0 = B.bb - 0.4;
    N.forEach(([x, yy, l], i) => { const s = pop(T, k0 + i * 0.2); if (i === 1) switchBox(c, x, yy, T, { s, w: 150, label: '' }); else if (i === 0) phone(c, x, yy, T, { s, h: 180, mode: 'done', tick: 1 }); else bank(c, x, yy, { s, w: 130, label: '' });
      strip(c, l, x, yy + 115, { s, col: i === 1 ? VC.PAPER : VC.CREAM, font: '800 22px Montserrat', ls: '3px', rot: (i % 2 ? 0.03 : -0.03) }); });
    for (let i = 0; i < 3; i++) vxArrow(c, N[i][0] + 50, N[i][1] - 40, N[i + 1][0] - 50, N[i + 1][1] - 40, inn(T, k0 + 0.4 + i * 0.25, 0.3), 'rgba(241,234,221,0.6)', 5);
    if (T > B.bb) { const q = clamp((stp(T) - B.bb) / 1.65) * 3, seg = Math.min(2, Math.floor(q)), f = clamp(q - seg), a = N[seg], b = N[seg + 1];
      packet(c, lerp(a[0], b[0], sm(f)), lerp(a[1], b[1], sm(f)) - 90 - Math.sin(Math.PI * f) * 50, { s: 1, w: 80, label: '₹' }); }
  }
  stopwatch(c, 590, y + 640, 70, T, B.sec6, { s: pop(T, B.sec6), run: 1.0, label: 'SECONDS!' });
}
function st6(c, T, B) { VOX.endCard(c, T, SY(6), B.st[6]); }   // Bean holds up FOLLOW / SUBSCRIBE
const STATIONS = [st0, st1, st2, st3, st4, st5, st6];

const SHOTS = VOX.reel({
  photos: { dc: 'proof_dc.jpg', chai: 'proof_chai.jpg' },
  clips: { servers: { dir: 'clip_servers', n: 55, fps: 12 } },
  tagText: 'KYA BAAT FACTS',
  theme: 'TECH',
  beats: () => { const w = VOX.word; return {
    scan: w(1, 'स्कैन'), pin: w(1, 'पिन'), money: w(1, 'पैसे'), sec: w(1, 'सेकंड'), other: w(1, 'दूसरे'), bank1: w(1, 'बैंक'), but: w(1, 'पर'), how: w(1, 'कैसे'),
    app: w(2, 'ऐप'), sends: w(2, 'भेजता'), straight: w(2, 'सीधे'), npci: w(2, 'एनपीसीआई'), ye2: w(2, 'ये'), brain: w(2, 'दिमाग़'), mid: w(2, 'बीच'), sw: w(2, 'स्विच'),
    sw3: w(3, 'स्विच'), finds: w(3, 'पता'), which: w(3, 'किस'), acct: w(3, 'खाता'), found: w(3, 'है', 2), phir: w(3, 'फिर'), yourB: w(3, 'तुम्हारे'), debit: w(3, 'काटो...'), theirB: w(3, 'उनके'), credit: w(3, 'जोड़'),
    often: w(4, 'कितनी'), india: w(4, 'भारत'), day: w(4, 'दिन'), n800: w(4, 'अस्सी'), times: w(4, 'बार!'), kya: w(4, 'क्या'),
    aug: w(5, 'अगस्त'), month: w(5, 'महीने'), n24: w(5, 'चार'), pay: w(5, 'पेमेंट'), started: w(5, 'शुरू'), ten: w(5, 'दस'), years: w(5, 'साल'), y2016: w(5, 'सोलह'),
    next: w(6, 'अगली'), chai: w(6, 'चाय'), ten6: w(6, 'दस'), upi6: w(6, 'यूपीआई'), remember: w(6, 'याद'), bb: w(6, 'बैंक-बैंक'), sec6: w(6, 'सेकंड') }; },
  stations: STATIONS,
  focus: (B, add) => { const s = B.st;   // fy ≥ 960 keeps the art above the captions (a lower fy would push it down into them)
    add(s[0], 540, 0, 960, 1.0); add(B.pin, 420, 0, 960, 1.05); add(B.money, 560, 0, 960, 1.02); add(B.but, 540, 0, 980, 1.05);
    add(s[1], 540, 1, 960, 1.0); add(B.npci, 600, 1, 960, 1.05); add(B.sw, 620, 1, 960, 1.07); add(B.sw + 0.9, 540, 1, 970, 1.0);
    add(s[2], 540, 2, 960, 1.04); add(B.which, 540, 2, 980, 1.0); add(B.yourB, 420, 2, 980, 1.04); add(B.theirB, 660, 2, 980, 1.04); add(B.credit + 0.5, 540, 2, 980, 1.0);
    add(s[3], 540, 3, 960, 1.0); add(B.n800, 540, 3, 980, 1.06); add(B.kya, 540, 3, 960, 1.03);
    add(s[4], 540, 4, 960, 1.03); add(B.n24, 660, 4, 960, 1.06); add(B.started, 540, 4, 980, 1.0);
    add(s[5], 540, 5, 960, 1.0); add(B.chai, 520, 5, 960, 1.05); add(B.remember, 540, 5, 980, 1.0); add(B.bb, 540, 5, 1000, 1.03);
    add(s[6], 540, 6, 960, 1.0); },
  // frame 1: the claim on a paper sheet (Bean pops up shocked); it tears open onto the phone, and closes again on the last frame (loop)
  hook: { tear: true, kicker: 'SCAN · PIN · DONE', claim: ['Your money crosses', 'two banks', 'in seconds!'], size: 112 },
  loop: true,
  capKeys: ['NPCI', 'UPI', 'switch', 'debit', 'credit'],
  capAnchors: {
    1: [['scan,', 'स्कैन'], ['PIN...', 'पिन'], ['money', 'पैसे'], ['another', 'दूसरे'], ['bank', 'बैंक'], ['But', 'पर']],
    2: [['enter', 'डालते'], ['app', 'ऐप'], ['message...', 'मैसेज'], ['straight', 'सीधे'], ['NPCI.', 'एनपीसीआई'], ["That's", 'ये'], ["UPI's", 'यूपीआई'], ['middle,', 'बीच'], ['called', 'जिसे'], ['switch.', 'स्विच']],
    3: [['switch', 'स्विच'], ['finds', 'पता'], ['other', 'सामने'], ["account", 'खाता'], ['then', 'फिर'], ['your', 'तुम्हारे'], ['bank:', 'बैंक'], ['debit', 'पैसे'], ['and', 'और'], ['their', 'उनके'], ['bank:', 'बैंक'], ['credit', 'जोड़']],
    4: [['And', 'और'], ['know', 'जानते'], ['how', 'कितनी'], ['In', 'भारत'], ['800', 'अस्सी'], ['times', 'बार!'], ['Kya', 'क्या'], ['baat', 'बात'], ['hai!', 'है!']],
    5: [['August', 'अगस्त'], ['2026,', 'दो'], ['24', 'चार'], ['payments', 'पेमेंट'], ['And', 'और'], ['started', 'शुरू'], ['ten', 'दस'], ['years', 'साल'], ['ago,', 'पहले,'], ['2016.', 'सोलह']],
    6: [['So', 'तो'], ['next', 'अगली'], ['ten', 'दस'], ['rupees', 'रुपये'], ['UPI...', 'यूपीआई'], ['remember,', 'याद'], ['money', 'पैसे'], ['bank', 'बैंक-बैंक'], ['just', 'कुछ'], ['seconds!', 'सेकंड']],
  },
  punches: B => [[B.money, 0.03], [B.sw, 0.05], [B.debit, 0.04], [B.credit, 0.05], [B.n800, 0.05], [B.kya, 0.06], [B.n24, 0.04], [B.y2016, 0.03]],
  sounds: B => [[B.scan, 'scribble', { d: 0.5 }], [B.money, 'whoosh2'], [B.sends, 'whoosh2'], [B.sw, 'stamp'], [B.yourB, 'whoosh2'], [B.debit, 'stamp'], [B.theirB, 'whoosh2'], [B.credit, 'stamp'], [B.credit, 'hit', { g: 0.7 }],
    [B.india, 'riffle'], [B.kya - 0.9, 'riser'], [B.kya, 'hit'], [B.kya, 'kyaburst'], [B.pay + 0.4, 'stamp'], [B.ten, 'marker'], [B.bb, 'whoosh2'], [B.st[6], 'sting', { g: 0.6 }]],
  blocks: [[820, 600, 520, 1100, 'TERRA', 0.12], [60, 2600, 340, 1100, 'SKY', -0.06], [900, 3500, 420, 600, 'MUSTARD', 0.09], [860, 4600, 560, 1000, 'TERRA', 0.07], [60, 6300, 320, 1200, 'SKY', -0.05], [900, 8300, 480, 1100, 'CREAM', 0.1], [200, 9500, 420, 700, 'TERRA', -0.12], [880, 10600, 520, 1000, 'SKY', 0.08], [160, 12300, 500, 900, 'MUSTARD', -0.09], [880, 14300, 480, 1000, 'CREAM', 0.08]],
  near: [[-60, 900, 260, 520, 'TERRA', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [1150, 5200, 260, 560, 'MUSTARD', 0.18], [-70, 6700, 280, 600, 'CREAM', 0.12], [1140, 8000, 300, 520, 'TERRA', -0.2], [-80, 12000, 300, 600, 'TERRA', 0.16]],
  // cover (art-only, thumbnail "plain": true); words stay inside y 300–1600 (Instagram grid crop)
  cover: c => VOX.coverCard(c, { claim: ['Bank to bank', 'in seconds!'], sub: 'HOW UPI WORKS', bean: 'point',
    art: c => { phone(c, 250, 1060, 1, { mode: 'done', tick: 1, h: 400, rot: -0.06 }); bank(c, 640, 1000, { w: 200, label: '' }); packet(c, 450, 880, { w: 120, label: '₹', rot: -0.15 }); } }),
});
function buildScenes() { return VOX.load(); }
