// ===== R021 · Kohinoor: India se London tak ka safar (Itihaas Ke Raaz) — VOX CUT on the shared VOX kit (engine/art/vox.js) =====
// One continuous paper world: the camera glides down the desk station to station and never cuts. Every beat lands on the spoken word
// (timeline words from build_voice.py). Facts exactly as script.json says them (origin "believed", the naming "they say").
// The old kbAuto version is kept as shots_kbauto_old.js.
const KB_SAFE = true;
const KB_MOTION = false;                                  // the kit has its own camera: no series camera / wipes / progress bar
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: 'ITIHAAS KE RAAZ', col: '#C47832' };
const { C: VC, SY, stp, pop, inn, smo, paper, strip, head, marker, doodle, ring, tape, credit, glyph, print, shadow, noShadow } = VOX;
const vxArrow = VOX.arrowTo;

// ---------- small cut-paper pieces for this reel ----------
// a filled polygon with a paper look (shadow + grain + light cut edge)
function shape(c, pts, col, lift = 1) {
  const P = new Path2D(); pts.forEach(([x, y], i) => (i ? P.lineTo(x, y) : P.moveTo(x, y))); P.closePath();
  c.save(); shadow(c, lift); c.fillStyle = col; c.fill(P); noShadow(c);
  c.save(); c.clip(P); c.globalAlpha = 0.45; c.globalCompositeOperation = 'multiply'; const G = VOX.texture(); c.drawImage(G, -600, -600, 1200, 1200); c.restore();
  c.strokeStyle = 'rgba(255,255,255,0.35)'; c.lineWidth = 3; c.stroke(P); c.restore();
}
// the diamond: a cut-paper gem (crown + pavilion facets) with a glint
function gem(c, x, y, r, T, { s = 1, rot = 0, glint = true } = {}) {
  if (s <= 0) return; const a = VOX.air(s);
  c.save(); c.translate(x, y - a * 46); c.rotate(rot + a * 0.07 + Math.sin(stp(T) * 1.6) * 0.02); c.scale(s, s);
  const tw = r * 0.55, th = r * 0.42, top = [-tw, -tw / 3, tw / 3, tw].map(px => [px, -th]), gir = [-r, -r / 2, 0, r / 2, r].map(px => [px, 0]), cul = [0, r * 1.05];
  shape(c, [[-r, 0], [-tw, -th], [tw, -th], [r, 0], cul], VC.SKY, 1.3 + a * 2);
  // crown facets
  const crown = [[gir[0], top[0], gir[1]], [top[0], top[1], gir[1]], [top[1], gir[2], gir[1]], [top[1], top[2], gir[2]], [top[2], gir[3], gir[2]], [top[2], top[3], gir[3]], [top[3], gir[4], gir[3]]];
  crown.forEach((tri, i) => { c.fillStyle = i % 2 ? '#DDEFFA' : '#B4D9F0'; c.beginPath(); tri.forEach(([px, py], k) => (k ? c.lineTo(px, py) : c.moveTo(px, py))); c.closePath(); c.fill(); });
  for (let i = 0; i < 4; i++) { c.fillStyle = i % 2 ? '#8EC3E6' : '#5E9CC8'; c.beginPath(); c.moveTo(...gir[i]); c.lineTo(...gir[i + 1]); c.lineTo(...cul); c.closePath(); c.fill(); }
  c.save(); const P = new Path2D(); [[-r, 0], [-tw, -th], [tw, -th], [r, 0], cul].forEach(([px, py], i) => (i ? P.lineTo(px, py) : P.moveTo(px, py))); P.closePath();
  c.clip(P); c.globalAlpha = 0.4; c.globalCompositeOperation = 'multiply'; c.drawImage(VOX.texture(), -r * 1.3, -r * 1.3, r * 2.6, r * 2.6); c.restore();
  c.strokeStyle = 'rgba(255,255,255,0.75)'; c.lineWidth = Math.max(2, r / 40); c.beginPath(); c.moveTo(-r, 0); c.lineTo(r, 0); c.stroke();
  if (glint) { const k = 0.6 + 0.4 * Math.sin(stp(T) * 5), gx = -tw * 0.45, gy = -th * 0.55, gs = r * 0.28 * k; c.fillStyle = '#FFFFFF'; c.beginPath();
    c.moveTo(gx, gy - gs); c.lineTo(gx + gs * 0.18, gy - gs * 0.18); c.lineTo(gx + gs, gy); c.lineTo(gx + gs * 0.18, gy + gs * 0.18); c.lineTo(gx, gy + gs); c.lineTo(gx - gs * 0.18, gy + gs * 0.18); c.lineTo(gx - gs, gy); c.lineTo(gx - gs * 0.18, gy - gs * 0.18); c.closePath(); c.fill(); }
  c.restore();
}
// a round rubber stamp (lands big, settles)
function stampMark(c, x, y, T, t, text, sub = '', rot = -0.2, col = VC.TERRA2, k = 1, fs = 32) {
  if (T < t) return; const sa = (T < t + 0.17 ? 1.5 : 1) * k;
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(sa, sa); c.globalAlpha = 0.92; c.strokeStyle = col; c.lineWidth = 10; c.beginPath(); c.arc(0, 0, 130, 0, Math.PI * 2); c.stroke();
  c.lineWidth = 3; c.beginPath(); c.arc(0, 0, 108, 0, Math.PI * 2); c.stroke(); c.font = `900 ${fs}px Montserrat`; c.letterSpacing = '1px'; c.fillStyle = col; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.fillText(text, 0, sub ? -10 * fs / 32 : 0); if (sub) { c.font = `800 ${Math.round(22 * fs / 32)}px Montserrat`; c.fillText(sub, 0, 32 * fs / 32 + 4 * (fs - 32) / 32); } c.restore();
}
// a cut-paper crown
function crown(c, x, y, w, s) {
  if (s <= 0) return; const h = w * 0.6; c.save(); c.translate(x, y - VOX.air(s) * 40); c.rotate(-0.06); c.scale(s, s);
  shape(c, [[-w / 2, h / 2], [-w / 2, -h / 4], [-w / 4, h / 8], [0, -h / 2], [w / 4, h / 8], [w / 2, -h / 4], [w / 2, h / 2]], VC.MUSTARD, 1.2);
  c.fillStyle = VC.TERRA2; [[-w / 2, -h / 4], [0, -h / 2], [w / 2, -h / 4]].forEach(([px, py]) => { c.beginPath(); c.arc(px, py, w * 0.06, 0, 6.283); c.fill(); });
  c.fillStyle = VC.SKY2; c.beginPath(); c.arc(0, h * 0.25, w * 0.08, 0, 6.283); c.fill(); c.restore();
}

// ---------- stations ----------
function st0(c, T, B) {   // "The world's most famous diamond, the Kohinoor... is in London today! But how did it get there from India?"
  const y = SY(0), tL = B.london, tI = B.india;
  // the gem: centre, then it slides over to "LONDON"
  const mv = smo(T, tL, 0.6), gx = lerp(540, 790, mv), gy = y + lerp(860, 760, mv), gr = lerp(190, 120, mv);
  gem(c, gx, gy + Math.sin(T * 1.4) * 6, gr, T, { s: pop(T, 0.55, 0.4) });
  strip(c, "THE WORLD'S MOST FAMOUS DIAMOND", 540, y + 620, { s: pop(T, B.famous), col: VC.CREAM, font: '800 34px Montserrat', ls: '3px', rot: -0.02, alpha: 1 - inn(T, tL - 0.2, 0.3) });
  head(c, 'Kohinoor', 540, y + 520, { size: 150, italic: true, s: pop(T, B.koh, 0.35), rot: -0.03 });
  marker(c, 300, y + 545, 480, 24, VC.TERRA, inn(T, B.koh + 0.35, 0.45), 5);
  // LONDON (today) on the right, INDIA on the left: a dotted route with a question mark
  if (T > tL) { strip(c, 'LONDON', 790, y + 940, { s: pop(T, tL), col: VC.TERRA, ink: VC.PAPER, font: '800 48px Montserrat', ls: '5px', rot: 0.03 });
    strip(c, 'TODAY', 790, y + 1025, { s: pop(T, tL + 0.3), col: VC.MUSTARD, font: '800 30px Montserrat', ls: '4px', rot: -0.03 }); }
  if (T > tI) { strip(c, 'INDIA', 280, y + 1000, { s: pop(T, tI), col: VC.SAFFRON, font: '800 48px Montserrat', ls: '5px', rot: -0.04 });
    const pts = []; for (let i = 0; i <= 24; i++) { const t = i / 24; pts.push([lerp(300, 700, t), y + lerp(930, 820, t) - Math.sin(t * Math.PI) * 220]); }
    const p = inn(T, tI + 0.3, 1.2); for (let i = 0; i < 24; i += 2) { const q = clamp(p * 12 - i / 2); if (q > 0) doodle(c, [pts[i], pts[i + 1]], q, VC.CREAM, 8); } }
  if (T > B.how) head(c, '?', 500, y + 760, { size: 200, col: VC.MUSTARD, s: pop(T, B.how, 0.3), rot: 0.1 + Math.sin(stp(T) * 3) * 0.05 });
  // Bean peeks up from below to wonder about the route
  VOX.buddy(c, 560, y + 1150, 0.62, T, { pose: T < B.how ? 'peek' : 'shock', at: B.par, out: B.st[1] - 0.35, look: [500, y + 760], seed: 3 });
}
function st1(c, T, B) {   // "Where exactly it was mined, nobody knows for sure... it's believed to be the Golconda mines, in today's Telangana and Andhra."
  const y = SY(1), tb = B.maana, q = 1 - inn(T, tb - 0.15, 0.3);
  if (q > 0) { c.save(); c.globalAlpha *= q;
    head(c, 'Where was it', 540, y + 500, { size: 100, s: pop(T, B.where, 0.35), rot: -0.02 });
    head(c, 'mined?', 540, y + 610, { size: 110, italic: true, s: pop(T, B.where + 0.2, 0.35), rot: -0.02 });
    glyph(c, '?', 400, y + 880, 330, VC.TERRA, { font: 'Playfair', weight: 800, s: pop(T, B.where + 0.4), rot: -0.08 + Math.sin(stp(T) * 2) * 0.04 });
    strip(c, 'NOBODY KNOWS FOR SURE', 540, y + 1140, { s: pop(T, B.pakka), col: VC.CREAM, font: '800 42px Montserrat', ls: '3px', rot: -0.03 });
    stampMark(c, 740, y + 880, T, B.nahi, 'UNCERTAIN', 'ORIGIN', -0.18);
    c.restore(); }
  if (T <= tb - 0.1) return;
  strip(c, 'BELIEVED TO BE:', 330, y + 420, { s: pop(T, tb), col: VC.MUSTARD, font: '800 36px Montserrat', ls: '4px', rot: -0.04 });
  // India (official boundary) with a pin on Golconda (Hyderabad)
  const M = VOX_MAPS.india, mx = 300, my = y + 690, ms = 420, [gu, gv] = M.pt(78.40, 17.38);
  VOX.mapDraw(c, mx, my, ms, ms, M.outlines, [[gu, gv, '', Math.max(0, B.golc - (tb + 0.1 + 0.8 + 0.1))]], T, tb + 0.1, { draw: 0.8, col: VC.CREAM, sheet: VC.SKY });
  if (T > tb + 0.9) { c.save(); c.translate(mx - ms / 2 - 58, my); c.rotate(-Math.PI / 2); credit(c, "Map: Natural Earth · India's official view", 0, 0, inn(T, tb + 0.9)); c.restore(); }
  head(c, 'Golconda', 770, y + 540, { size: 96, italic: true, s: pop(T, B.golc, 0.35), rot: -0.03 });
  marker(c, 590, y + 560, 360, 18, VC.TERRA, inn(T, B.golc + 0.3, 0.4), 11);
  strip(c, 'MINES · REGION', 770, y + 630, { s: pop(T, B.mines), col: VC.CREAM, font: '800 32px Montserrat', ls: '4px', rot: 0.03 });
  const px = mx + (gu - 0.5) * ms, py = my + (gv - 0.5) * ms;
  vxArrow(c, 610, y + 560, px + 20, py - 50, inn(T, B.golc + 0.2, 0.5), VC.MUSTARD, 7);
  // real photo: Golconda Fort (taped print), ring on the hill fort
  const tp = B.golc + 0.15, pr = print(c, 'golconda', 610, y + 1020, 600, T, tp, { rot: 0.025, focus: [0.5, 0.42], push: 0.14, s: pop(T, tp, 0.4), cap: 'Golconda Fort, Hyderabad · Bernard Gagnon · Wikimedia · CC BY-SA 3.0' });
  if (pr) ring(c, 640, y + 985, 210, 75, inn(T, tp + 0.9, 0.6), VC.TERRA, 8);
  if (T > B.telangana) { strip(c, 'TODAY: TELANGANA', 770, y + 705, { s: pop(T, B.telangana), col: VC.SAFFRON, font: '800 32px Montserrat', ls: '3px', rot: -0.02 });
    strip(c, '& ANDHRA PRADESH', 770, y + 768, { s: pop(T, B.telangana + 0.5), col: VC.SAFFRON, font: '800 32px Montserrat', ls: '3px', rot: 0.02 }); }
}
function st2(c, T, B) {   // "In 1739, the Persian ruler Nadir Shah looted Delhi and took it away... they say on seeing it he cried 'Koh-i-noor!', meaning mountain of light!"
  const y = SY(2), tk = B.kahte, o1 = 1 - inn(T, tk - 0.15, 0.35);
  if (o1 > 0) { c.save(); c.globalAlpha *= o1;
    ['1', '7', '3', '9'].forEach((d, i) => glyph(c, d, 300 + i * 160, y + 480, 220, i % 2 ? VC.SKY : VC.CREAM, { font: 'Playfair', weight: 800, s: pop(T, B.y1739 + i * 0.12), rot: (i % 2 ? 0.05 : -0.04) }));
    strip(c, 'PERSIAN RULER', 540, y + 740, { s: pop(T, B.iran), col: VC.CREAM, font: '800 34px Montserrat', ls: '4px', rot: 0.03 });
    strip(c, 'NADIR SHAH', 540, y + 655, { s: pop(T, B.nadir), col: VC.TERRA, ink: VC.PAPER, font: '800 60px Montserrat', ls: '5px', rot: -0.03 });
    // Delhi card with the gem on it; "looted" stamp; the gem is carried off
    if (T > B.delhi) { paper(c, 340, y + 990, 360, 230, VC.PAPER, { rot: -0.04, seed: 23, s: pop(T, B.delhi), lift: 1.2 });
      head(c, 'Delhi', 340, y + 1030, { size: 80, col: VC.INK, rot: -0.04, s: pop(T, B.delhi) }); credit(c, '1739', 340, y + 1080, inn(T, B.delhi + 0.3)); }
    const go = smo(T, B.le, 0.8); if (T > B.delhi + 0.1) gem(c, lerp(340, 860, go), y + lerp(890, 860, go) - Math.sin(go * Math.PI) * 160, 70, T, { s: pop(T, B.delhi + 0.15), rot: go * 0.6 });
    if (T > B.le) vxArrow(c, 420, y + 860, 800, y + 830, inn(T, B.le, 0.6), VC.MUSTARD, 8);
    stampMark(c, 380, y + 960, T, B.loot, 'LOOTED', 'DELHI · 1739', -0.25);
    VOX.buddy(c, 840, y + 1110, 0.6, T, { pose: 'shock', at: B.loot, out: tk - 0.2, look: [380, y + 960], seed: 7 });
    c.restore(); }
  if (T <= tk - 0.1) return;
  // the legend: "Koh-i-Noor!" = mountain of light
  strip(c, 'LEGEND SAYS...', 540, y + 395, { s: pop(T, tk), col: VC.MUSTARD, font: '800 38px Montserrat', ls: '5px', rot: -0.03 });
  if (T > tk + 0.2) { const ra = inn(T, B.roshni, 0.5); if (ra > 0) { c.save(); c.globalAlpha *= ra * 0.85; c.translate(540, y + 820); c.rotate(stp(T) * 0.2);
      for (let i = 0; i < 16; i++) { c.fillStyle = i % 2 ? VC.MUSTARD : '#F3D27A'; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 420, (i / 16) * 6.283, ((i + 0.5) / 16) * 6.283); c.closePath(); c.fill(); } c.restore(); }
    const ms = pop(T, B.roshni, 0.4); if (ms > 0) { c.save(); c.translate(540, y + 1150); c.scale(ms, ms);
      shape(c, [[-420, 0], [-220, -230], [-60, -60], [0, -300], [190, -110], [260, -180], [420, 0]], VC.GREY, 1.2);
      shape(c, [[-110, -170], [0, -300], [80, -205], [30, -190], [-20, -220], [-60, -170]], VC.PAPER, 0.6); c.restore(); }
    gem(c, 540, y + 790 - inn(T, B.roshni, 0.5) * 20, lerp(80, 110, inn(T, B.dekhte, 0.4)), T, { s: pop(T, tk + 0.25, 0.4) }); }
  // pacing: "on seeing it, he cried..." (still the legend, framed by LEGEND SAYS)
  if (T > B.dekhte && T < B.kohnoor + 0.1) strip(c, 'ON SEEING IT,', 360, y + 478, { s: pop(T, B.dekhte, 0.3), col: VC.SKY, font: '800 40px Montserrat', ls: '3px', rot: -0.04, alpha: 1 - inn(T, B.kohnoor - 0.12, 0.2) });
  if (T > B.kaha && T < B.kohnoor + 0.1) strip(c, 'HE CRIED:', 760, y + 478, { s: pop(T, B.kaha, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '800 40px Montserrat', ls: '3px', rot: 0.04, alpha: 1 - inn(T, B.kohnoor - 0.12, 0.2) });
  if (T > B.usne - 0.05) VOX.buddy(c, 850, y + 1060, 0.55, T, { pose: 'shock', at: B.usne, out: B.roshni - 0.15, look: [540, y + 790], seed: 11 });
  if (T > B.kohnoor) { head(c, '“Koh-i-Noor!”', 540, y + 585, { size: 120, italic: true, s: pop(T, B.kohnoor, 0.35), rot: -0.03 });
    marker(c, 250, y + 610, 580, 22, VC.TERRA, inn(T, B.kohnoor + 0.35, 0.45), 13); }
  if (T > B.roshni + 0.3) strip(c, '= MOUNTAIN OF LIGHT', 540, y + 1215, { s: pop(T, B.roshni + 0.3), col: VC.CREAM, font: '800 44px Montserrat', ls: '4px', rot: -0.02 });
}
function st3(c, T, B) {   // "Then it went to the Afghan rulers... and in 1813 it came to Maharaja Ranjit Singh in Lahore."
  const y = SY(3), t0 = B.st[3], lx = 190, N = [y + 470, y + 700, y + 940, y + 1180];
  // the owners' timeline: a line draws down the left, a card for each owner
  const lineP = inn(T, t0 - 0.2, 0.5) * 0.36 + inn(T, B.afghan - 0.2, 0.5) * 0.3 + inn(T, B.y1813 - 0.3, 0.6) * 0.34;
  doodle(c, [[lx, N[0]], [lx, N[3]]], lineP, VC.CREAM, 8);
  const node = (i, t, col) => { const s = pop(T, t, 0.3); if (s <= 0) return; c.save(); c.translate(lx, N[i]); c.scale(s, s); shadow(c, 0.8); c.fillStyle = col; c.beginPath(); c.arc(0, 0, 22, 0, 6.283); c.fill(); noShadow(c); c.restore(); };
  const card = (i, t, a, b, col, seed) => { const s = pop(T, t, 0.35); if (s <= 0) return; paper(c, 590, N[i], 680, 170, VC.PAPER, { rot: (i % 2 ? 0.02 : -0.02), seed, s, lift: 1.2 });
    c.save(); c.translate(590, N[i] - VOX.air(s) * 46); c.rotate(i % 2 ? 0.02 : -0.02); c.scale(s, s); c.textAlign = 'left'; c.textBaseline = 'middle';
    c.font = '800 30px Montserrat'; c.letterSpacing = '4px'; c.fillStyle = col; c.fillText(a, -300, -34); c.letterSpacing = '0px'; c.font = '800 50px Playfair'; c.fillStyle = VC.INK; c.fillText(b, -300, 28); c.restore(); };
  node(0, t0 - 0.1, VC.TERRA); card(0, t0, '1739 · FROM DELHI', 'Nadir Shah', VC.TERRA2, 31);
  node(1, B.afghan, VC.SKY2); card(1, B.afghan, 'THEN', 'Afghan rulers', VC.SKY2, 32);
  node(2, B.y1813, VC.MUSTARD); card(2, B.y1813, '1813 · LAHORE', 'Maharaja Ranjit Singh', '#9A6A1C', 33);
  if (T > B.lahore) strip(c, 'LAHORE', 860, N[2] - 92, { s: pop(T, B.lahore), col: VC.MUSTARD, font: '800 30px Montserrat', ls: '4px', rot: 0.05 });
  if (T > B.maharaja) ring(c, 590, N[2] + 30, 320, 40, inn(T, B.maharaja, 0.6), VC.TERRA, 7);
  // pacing: who the Afghan ruler was (claims: Ahmad Shah Durrani, 1751), then Ranjit Singh takes it (1813, Lahore)
  if (T > B.shasak && T < B.y1813) strip(c, 'FIRST: AHMAD SHAH DURRANI', 600, N[1] + 112, { s: pop(T, B.shasak, 0.3), col: VC.SKY, font: '800 34px Montserrat', ls: '3px', rot: 0.02, alpha: 1 - inn(T, B.y1813 - 0.3, 0.25) });
  stampMark(c, 850, N[1] - 30, T, B.gaya4, '1751', '', 0.18, VC.SKY2, 0.7, 62);
  if (T > B.ranjit) crown(c, 300, N[2] - 108, 110, pop(T, B.ranjit, 0.35));
  stampMark(c, 870, N[2] + 125, T, B.singh, '1813', 'LAHORE', -0.16, VC.TERRA2, 0.7, 52);
  if (T > B.maharaja - 0.05) VOX.buddy(c, 680, N[3] + 40, 0.55, T, { pose: 'point', at: B.maharaja, out: B.aaya - 0.15, target: [590, N[2]], look: [590, N[2]], seed: 13 });
  node(3, B.aaya, VC.GREY); if (T > B.aaya) strip(c, 'NEXT OWNER?', 470, N[3], { s: pop(T, B.aaya), col: VC.CREAM, font: '800 36px Montserrat', ls: '4px', rot: -0.03 });
  // the gem rides down the timeline to the current owner
  const k = T < B.afghan ? 0 : T < B.y1813 ? smo(T, B.afghan, 0.6) : 1 + smo(T, B.y1813, 0.6), gy = k < 1 ? lerp(N[0], N[1], k) : lerp(N[1], N[2], k - 1);
  gem(c, lx + 2, gy - 4, 44, T, { s: pop(T, t0, 0.3), rot: Math.sin(stp(T) * 3) * 0.08 });
}
function st4(c, T, B) {   // "In 1849 the British annexed Punjab, and the treaty said it plainly: the Kohinoor shall be surrendered to the Queen of England! Then it was recut... and it shrank to about half! Kya baat hai!"
  const y = SY(4), tf = B.phir, o1 = 1 - inn(T, tf - 0.1, 0.4);
  if (o1 > 0) { c.save(); c.globalAlpha *= o1;
    strip(c, '1849', 260, y + 430, { s: pop(T, B.y1849), font: '800 72px Playfair', col: VC.TERRA, ink: VC.PAPER, rot: -0.04, ls: '1px' });
    strip(c, 'BRITISH ANNEX PUNJAB', 660, y + 440, { s: pop(T, B.punjab), col: VC.CREAM, font: '800 36px Montserrat', ls: '3px', rot: 0.03 });
    // the treaty (Article III): the quoted words, written in as they are said
    const ts = pop(T, B.sandhi, 0.4), dy = -inn(T, tf - 0.1, 0.4) * 200;
    if (ts > 0) { paper(c, 540, y + 860 + dy, 820, 640, VC.PAPER, { rot: -0.02, seed: 41, s: ts, lift: 1.3, crease: true });
      c.save(); c.translate(540, y + 860 + dy); c.rotate(-0.02); c.scale(ts, ts); c.textAlign = 'center';
      c.fillStyle = VC.TERRA2; c.fillRect(-410, -320, 820, 84); c.font = '800 36px Montserrat'; c.letterSpacing = '5px'; c.fillStyle = VC.PAPER; c.fillText('TREATY OF LAHORE · 1849', 0, -266);
      c.letterSpacing = '4px'; c.font = '800 28px Montserrat'; c.fillStyle = VC.TERRA2; c.fillText('ARTICLE III', 0, -185); c.letterSpacing = '0px';
      const L = [['“...the gem called the Koh-i-Noor...', B.koh5], ['shall be surrendered by the', B.koh5 + 0.5], ['Maharajah of Lahore', B.england - 0.2], ['to the Queen of England.”', B.england + 0.25]];
      c.font = 'italic 700 40px PlayfairI, Playfair'; c.fillStyle = VC.INK;
      L.forEach(([ln, t], i) => { const p = inn(T, t, 0.5); if (p <= 0) return; c.save(); const wl = c.measureText(ln).width; c.beginPath(); c.rect(-wl / 2 - 10, -110 + i * 62, (wl + 20) * p, 70); c.clip(); c.fillText(ln, 0, -60 + i * 62); c.restore(); });
      c.restore();
      marker(c, 400, y + 860 + dy + 134, 340, 16, VC.MUSTARD, inn(T, B.rani, 0.4), 21);
      credit(c, 'Treaty of Lahore (1849), Art. III · via World History Encyclopedia', 540, y + 1218 + dy, inn(T, B.sandhi + 0.6));
      stampMark(c, 840, y + 860 + dy + 235, T, B.saunpa, 'TO THE', 'QUEEN', 0.2, VC.TERRA2, 0.7); }
    c.restore(); }
  if (T <= tf - 0.1) return;
  // recut: a replica print, then the before/after carats as bars (186 → 105.6 ct)
  strip(c, 'RECUT · 1852', 720, y + 440, { s: pop(T, B.katwaya), col: VC.TERRA, ink: VC.PAPER, font: '800 44px Montserrat', ls: '4px', rot: 0.03 });
  const tp = B.dobara; print(c, 'replica', 300, y + 690, 340, T, tp, { rot: -0.04, focus: [0.55, 0.42], push: 0.12, s: pop(T, tp, 0.4), cap: 'aiva. · Wikimedia · CC BY 2.0' });
  strip(c, 'A REPLICA', 300, y + 920, { s: pop(T, tp + 0.4), col: VC.MUSTARD, font: '800 30px Montserrat', ls: '4px', rot: -0.04 });
  const tc = B.katwaya + 0.3, cx = 750, cy = y + 790, cw = 360, ch = 280;
  if (T > tc) { VOX.chart(c, cx, cy, cw, ch, [186 / 200, 105.6 / 200], Math.max(0.001, inn(T, B.aadha - 0.15, 0.6)), { kind: 'bar', col: VC.TERRA, labels: ['BEFORE', 'AFTER'] });
    const bx = i => cx - cw / 2 + (i + 0.5) * cw / 2, by = v => cy + ch / 2 - v / 200 * ch - 34;
    strip(c, '186 ct', bx(0), by(186), { s: pop(T, tc + 0.2), col: VC.CREAM, font: '800 30px Montserrat', ls: '1px', rot: -0.03 });
    if (T > B.aadha + 0.4) strip(c, '105.6 ct', bx(1), by(105.6), { s: pop(T, B.aadha + 0.4), col: VC.CREAM, font: '800 30px Montserrat', ls: '1px', rot: 0.03 }); }
  if (T > B.aadha + 0.2 && T < B.kya + 0.1) strip(c, '≈ HALF!', 740, y + 1060, { s: pop(T, B.aadha + 0.2, 0.3), col: VC.MUSTARD, font: '900 64px Montserrat', ls: '3px', rot: -0.04 });
  // Kya baat hai! — a paper sunburst + confetti
  const tk = B.kya;
  if (T > tk - 0.05) { const a = inn(T, tk, 0.25) * (1 - inn(T, B.st[5] - 0.3, 0.6)); c.save(); c.globalAlpha = a; c.translate(540, y + 920); c.rotate(stp(T) * 0.25);
      for (let i = 0; i < 18; i++) { c.fillStyle = i % 2 ? VC.MUSTARD : VC.TERRA; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1500, (i / 18) * Math.PI * 2, ((i + 1) / 18) * Math.PI * 2); c.closePath(); c.fill(); }
      c.restore();
    strip(c, 'Kya baat hai!', 540, y + 860, { font: 'italic 800 110px PlayfairI, Playfair', col: VC.PAPER, ink: VC.INK, s: pop(T, tk + 0.05, 0.3), rot: -0.04, padX: 50, padY: 30, ls: '0px', alpha: 1 - inn(T, B.st[5] - 0.3, 0.6) });
    const r = rng(9); for (let i = 0; i < 40; i++) { const x = r() * W, sp = 300 + r() * 500, yy = y + 200 + ((stp(T) - tk) * sp + r() * 600) % 1500, col = [VC.PAPER, VC.SKY, VC.TERRA2, VC.CREAM][i % 4];
      if (T > tk) paper(c, x, yy, 26 + r() * 20, 14 + r() * 10, col, { rot: r() * 6 + stp(T) * (r() - 0.5) * 4, seed: 100 + i, lift: 0.4 }); } }
  // Bean points at the shrunken bar, then cheers on "Kya baat hai!"
  VOX.buddy(c, 250, y + 1120, 0.62, T, { pose: T < tk ? 'point' : 'cheer', at: B.lagbhag - 0.2, out: B.st[5] - 0.3, target: [840, y + 820], look: T < tk ? [840, y + 820] : [540, y + 860], seed: 2 });
}
function st5(c, T, B) {   // "Today it sits with the British Crown Jewels in the Tower of London... and several countries, India included, say: it's ours!"
  const y = SY(5), tB = B.bharat, o = 1 - inn(T, tB - 0.1, 0.35);
  strip(c, 'TODAY', 250, y + 420, { s: pop(T, B.aaj6), col: VC.MUSTARD, font: '800 40px Montserrat', ls: '5px', rot: -0.04, alpha: o });
  strip(c, 'BRITISH CROWN JEWELS', 600, y + 500, { s: pop(T, B.shahi), col: VC.CREAM, font: '800 38px Montserrat', ls: '3px', rot: 0.02, alpha: o });
  crown(c, 850, y + 650, 150, pop(T, B.taj, 0.35));
  // real photo: the White Tower, Tower of London
  const tp = B.london6, pr = print(c, 'tower', 320, y + 880, 360, T, tp, { rot: -0.03, focus: [0.5, 0.35], push: 0.12, s: pop(T, tp, 0.4), cap: 'D. Rabich · Wikimedia · CC BY-SA 4.0' });
  if (pr) ring(c, 320, y + 770, 150, 120, inn(T, B.tower + 0.2, 0.6), VC.TERRA, 8);
  if (T > B.tower) { strip(c, 'TOWER OF LONDON', 740, y + 790, { s: pop(T, B.tower), col: VC.TERRA, ink: VC.PAPER, font: '800 36px Montserrat', ls: '3px', rot: 0.03 });
    vxArrow(c, 600, y + 760, 470, y + 740, inn(T, B.tower + 0.2, 0.4), VC.MUSTARD, 7); }
  // claimed by several countries, India included
  if (T > tB) { strip(c, 'CLAIMED BY', 780, y + 880, { s: pop(T, tB), col: VC.CREAM, font: '800 28px Montserrat', ls: '4px', rot: -0.02 });
    strip(c, 'INDIA', 780, y + 955, { s: pop(T, tB + 0.15), col: VC.SAFFRON, font: '800 40px Montserrat', ls: '4px', rot: 0.03 });
    ['PAKISTAN', 'AFGHANISTAN', 'IRAN'].forEach((n, i) => strip(c, n, 780 + (i % 2 ? -20 : 20), y + 1030 + i * 72, { s: pop(T, B.kai + i * 0.25), col: VC.PAPER, font: '800 34px Montserrat', ls: '3px', rot: (i % 2 ? 0.03 : -0.03) })); }
  if (T > B.hamara) { head(c, '“It’s ours!”', 560, y + 520, { size: 120, italic: true, s: pop(T, B.hamara, 0.3), rot: -0.04 });
    marker(c, 300, y + 545, 520, 22, VC.TERRA, inn(T, B.hamara + 0.3, 0.4), 17); }
}
function st6(c, T, B) { VOX.endCard(c, T, SY(6), B.st[6]); }   // end card: Bean holds up FOLLOW / SUBSCRIBE
const STATIONS = [st0, st1, st2, st3, st4, st5, st6];

const SHOTS = VOX.reel({
  photos: { golconda: 'proof_golconda.jpg', replica: 'proof_replica.jpg', tower: 'proof_tower.jpg' },
  tagText: 'KYA BAAT FACTS',
  // every cue is a SPOKEN WORD (timeline words from build_voice.py)
  beats: () => { const w = VOX.word; return {
    famous: w(1, 'मशहूर'), koh: w(1, 'कोहिनूर...'), london: w(1, 'लंदन'), par: w(1, 'पर'), india: w(1, 'भारत'), how: w(1, 'कैसे?'),
    where: w(2, 'कहाँ'), pakka: w(2, 'पक्का'), nahi: w(2, 'नहीं'), maana: w(2, 'माना'), golc: w(2, 'गोलकुंडा'), mines: w(2, 'खदानों'), telangana: w(2, 'तेलंगाना'),
    y1739: w(3, 'सत्रह'), iran: w(3, 'ईरान'), nadir: w(3, 'नादिर'), delhi: w(3, 'दिल्ली'), loot: w(3, 'लूट'), le: w(3, 'ले'), kahte: w(3, 'कहते'), dekhte: w(3, 'देखते'), usne: w(3, 'उसने'), kaha: w(3, 'कहा,'), kohnoor: w(3, 'कोह-ए-नूर!'), roshni: w(3, 'रोशनी'),
    afghan: w(4, 'अफ़ग़ान'), shasak: w(4, 'शासकों'), gaya4: w(4, 'गया...'), ranjit: w(4, 'रणजीत'), singh: w(4, 'सिंह'), y1813: w(4, 'अठारह'), lahore: w(4, 'लाहौर'), maharaja: w(4, 'महाराजा'), aaya: w(4, 'आया.'),
    y1849: w(5, 'अठारह'), punjab: w(5, 'पंजाब'), sandhi: w(5, 'संधि'), koh5: w(5, 'कोहिनूर'), england: w(5, 'इंग्लैंड'), rani: w(5, 'रानी'), saunpa: w(5, 'सौंपा'),
    phir: w(5, 'फिर'), dobara: w(5, 'दोबारा'), katwaya: w(5, 'कटवाया'), lagbhag: w(5, 'लगभग'), aadha: w(5, 'आधा'), kya: w(5, 'क्या'),
    aaj6: w(6, 'आज'), shahi: w(6, 'शाही'), taj: w(6, 'ताज'), london6: w(6, 'लंदन'), tower: w(6, 'टावर'), bharat: w(6, 'भारत'), kai: w(6, 'कई'), hamara: w(6, 'हमारा') }; },
  stations: STATIONS,
  // camera push-ins: [time, x, station, y at frame centre (station-relative), zoom]
  focus: (B, add) => { const s = B.st;
    add(s[0], 540, 0, 960, 1.0); add(B.koh, 540, 0, 920, 1.05); add(B.london, 600, 0, 960, 1.0); add(B.how, 540, 0, 940, 1.04);
    add(s[1], 540, 1, 960, 1.0); add(B.nahi, 600, 1, 960, 1.05); add(B.maana, 540, 1, 960, 1.0); add(B.golc + 0.4, 580, 1, 980, 1.05); add(B.telangana, 540, 1, 940, 1.0);
    add(s[2], 540, 2, 960, 1.02); add(B.loot, 460, 2, 960, 1.07); add(B.kahte, 540, 2, 960, 1.0); add(B.roshni, 540, 2, 960, 1.05);
    add(s[3], 540, 3, 900, 1.03); add(B.y1813, 540, 3, 1000, 1.05);
    add(s[4], 540, 4, 940, 1.02); add(B.koh5, 540, 4, 960, 1.06); add(B.phir, 540, 4, 960, 1.0); add(B.aadha, 640, 4, 920, 1.06); add(B.kya, 540, 4, 960, 1.04);
    add(s[5], 540, 5, 960, 1.0); add(B.london6, 440, 5, 960, 1.05); add(B.bharat, 600, 5, 960, 1.02); add(B.hamara, 540, 5, 900, 1.04);
    add(s[6], 540, 6, 960, 1.0); },
  // frame 1: the most surprising claim on a paper sheet; it tears open onto the gem, and closes again on the last frame (loop)
  hook: { tear: true, kicker: 'THE KOHINOOR', claim: ['was recut to', 'about half!'], size: 124 },
  theme: 'HIS',
  loop: true,
  capAnchors: {
    1: [['famous', 'मशहूर'], ['diamond,', 'हीरा,'], ['Kohinoor...', 'कोहिनूर...'], ['is', 'आज'], ['London', 'लंदन'], ['But', 'पर'], ['get', 'पहुँचा']],
    2: [['Where', 'कहाँ'], ['mined,', 'निकला,'], ['nobody', 'किसी'], ['sure...', 'पता...'], ["it's", 'माना'], ['Golconda', 'गोलकुंडा'], ['mines,', 'खदानों'], ["today's", 'आज'], ['Telangana', 'तेलंगाना'], ['Andhra.', 'आंध्र']],
    3: [['1739,', 'सत्रह'], ['Persian', 'ईरान'], ['ruler', 'बादशाह'], ['Nadir', 'नादिर'], ['Delhi', 'दिल्ली'], ['took', 'ले'], ['they', 'कहते'], ['seeing', 'देखते'], ['cried', 'कहा,'],
        ["'Koh-i-noor!',", 'कोह-ए-नूर!'], ['meaning', 'यानी,'], ['light!', 'पहाड़!']],
    4: [['Then', 'फिर'], ['Afghan', 'अफ़ग़ान'], ['rulers...', 'शासकों'], ['and', 'और'], ['1813', 'अठारह'], ['Maharaja', 'महाराजा'], ['Ranjit', 'रणजीत'], ['Singh', 'सिंह']],
    5: [['1849', 'अठारह'], ['British', 'अंग्रेज़ों'], ['Punjab,', 'पंजाब'], ['and', 'और'], ['treaty', 'संधि'], ['plainly:', 'साफ़'], ['Kohinoor', 'कोहिनूर'], ['Queen', 'रानी'],
        ['Then', 'फिर'], ['recut...', 'दोबारा'], ['and', 'और'], ['about', 'लगभग'], ['half!', 'आधा'], ['Kya', 'क्या'], ['baat', 'बात'], ['hai!', 'है!']],
    6: [['Today', 'आज'], ['British', 'ब्रिटेन'], ['Crown', 'शाही'], ['Jewels', 'गहनों'], ['Tower', 'टावर'], ['and', 'और'], ['countries,', 'देश'], ['say:', 'कहते'], ["it's", 'ये'], ['ours!', 'हमारा']],
  },
  punches: B => [[B.loot, 0.04], [B.saunpa, 0.05], [B.aadha, 0.04], [B.kya, 0.06]],
  sounds: B => [[B.loot, 'stamp'], [B.loot, 'hit', { g: 0.7 }], [B.nahi, 'stamp', { g: 0.7 }], [B.saunpa, 'stamp'], [B.gaya4, 'stamp', { g: 0.5 }], [B.singh, 'stamp', { g: 0.6 }], [B.koh5, 'scribble', { d: 1.6 }], [B.aadha, 'hit', { g: 0.8 }],
    [B.kya - 0.9, 'riser'], [B.kya, 'hit'], [B.kya, 'kyaburst'], [B.roshni, 'sting', { g: 0.5 }], [B.st[6], 'sting', { g: 0.6 }]],
  // collage blocks on the desk (far, soft focus) and out-of-focus scraps passing the lens (near)
  blocks: [[820, 600, 520, 1100, 'TERRA', 0.12], [180, 1500, 460, 700, 'CREAM', -0.08], [40, 2700, 340, 1100, 'SKY', -0.06], [900, 3500, 420, 600, 'MUSTARD', 0.09],
    [860, 4600, 560, 1000, 'TERRA', 0.07], [50, 6300, 320, 1200, 'SKY', -0.05], [900, 8300, 480, 1100, 'CREAM', 0.1], [200, 9500, 420, 700, 'TERRA', -0.12], [880, 10600, 520, 1000, 'SKY', 0.08], [160, 12300, 500, 900, 'MUSTARD', -0.09]],
  near: [[-60, 900, 260, 520, 'TERRA', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [-80, 3900, 300, 480, 'CREAM', -0.25], [1150, 5200, 260, 560, 'MUSTARD', 0.18],
    [-70, 6700, 280, 600, 'CREAM', 0.12], [1140, 8000, 300, 520, 'TERRA', -0.2], [-60, 9300, 260, 560, 'MUSTARD', 0.22], [1150, 10700, 280, 480, 'CREAM', -0.12], [-80, 12000, 300, 600, 'TERRA', 0.16]],
  // cover (art-only frame, thumbnail "plain": true); Instagram grid crop = centre 1080 x 1440, so words stay between y 300 and 1600
  cover: c => VOX.coverCard(c, { claim: ['Kohinoor', 'cut to half!'], sub: 'INDIA TO LONDON', bean: 'point',
    art: c => gem(c, 470, 1020, 260, 0, { rot: -0.08 }) }),
});
function buildScenes() { return VOX.load(); }
