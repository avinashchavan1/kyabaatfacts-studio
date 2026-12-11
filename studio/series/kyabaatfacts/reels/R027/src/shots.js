// ===== R027 · Shampoo, Jungle, Pyjama, Thug — English ne Hindi se liye shabd — VOX CUT on the shared VOX kit (engine/art/vox.js) =====
// One continuous paper world on the blue "Words" desk: the camera glides station to station and never cuts. Every beat lands on a SPOKEN
// word (timeline words from build_voice.py). Real visuals: NASA rainforest canopy clip + forest trail, Thar dry land, a museum pyjama,
// an Allahabad bungalow (all taped prints, credited on screen and in script.json → media).
const KB_SAFE = true;
const KB_MOTION = false;                                  // the kit has its own camera: no series camera / wipes / progress bar
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const { C: VC, SY, stp, pop, inn, smo, SENT, paper, strip, head, marker, doodle, ring, tape, credit, glyph, print, shadow, noShadow } = VOX;
const r27Arrow = VOX.arrowTo;

// a word tile: cut-paper card with the English word and a small line under it
function r27Tile(c, x, y, word, sub, s, { col = VC.PAPER, ink = VC.INK, rot = 0, seed = 1, w = 400, h = 190, size = 76, subCol = VC.TERRA2 } = {}) {
  if (s <= 0) return;
  paper(c, x, y, w, h, col, { rot, seed, s, lift: 1.2 });
  c.save(); c.translate(x, y - VOX.air(s) * 30); c.rotate(rot); c.scale(s, s); c.textAlign = 'center'; c.textBaseline = 'middle';
  c.font = `800 ${size}px Playfair`; c.fillStyle = ink; c.fillText(word, 0, sub ? -18 : 0);
  if (sub) { c.font = /[ऀ-ॿ]/.test(sub) ? '700 40px Mukta' : '800 26px Montserrat'; c.letterSpacing = /[ऀ-ॿ]/.test(sub) ? '0px' : '4px'; c.fillStyle = subCol; c.fillText(sub, 0, 50); }
  c.restore();
}
// "SOURCE: …" chip (source on screen on every fact)
function r27Src(c, str, x, y, s) { strip(c, 'SOURCE: ' + str, x, y, { s, col: VC.NAVY2, ink: VC.CREAM, font: '700 24px Montserrat', ls: '3px', rot: -0.015, padX: 22, padY: 14, lift: 0.6 }); }

// ---------- stations ----------
function st0(c, T, B) {   // "Shampoo, jungle, pyjama, thug... these English words actually came from Hindi! Don't believe it? Let's go one by one."
  const y = SY(0), th = B.hindi1, tq = B.yaqeen;
  head(c, 'ENGLISH WORDS', 540, y + 380, { size: 64, col: VC.CREAM, s: pop(T, 0.5, 0.35), rot: -0.02 });
  // four tiles land on their spoken words; each flips to its Hindi root on "हिंदी"
  const flip = inn(T, th, 0.35);
  const tiles = [['SHAMPOO', 'चाँपो', 300, 560, -0.05, B.w_sh], ['JUNGLE', 'जंगल', 760, 600, 0.04, B.w_ju], ['PYJAMA', 'पाजामा', 310, 820, 0.03, B.w_py], ['THUG', 'ठग', 770, 860, -0.04, B.w_th]];
  tiles.forEach(([en, hi, x, yy, rot, t], i) => {
    const s = pop(T, t, 0.32), bob = Math.sin(stp(T) * 2 + i) * 6;
    r27Tile(c, x, y + yy + bob, en, T > th + i * 0.12 ? hi : '', s, { rot, seed: 10 + i, col: i % 2 ? VC.CREAM : VC.PAPER, w: 400, h: 200, size: en.length > 6 ? 66 : 76 });
    if (T > th + i * 0.12) marker(c, x - 110, y + yy + bob + 72, 220, 12, VC.TERRA, inn(T, th + i * 0.12, 0.3), 20 + i);
  });
  strip(c, 'FROM HINDI!', 540, y + 1060, { s: pop(T, th, 0.3) * (1 - inn(T, tq - 0.1, 0.25)), col: VC.TERRA, ink: VC.PAPER, font: '900 60px Montserrat', ls: '5px', rot: -0.04 });
  if (flip > 0 && T < tq) { const r = rng(4); for (let i = 0; i < 10; i++) { const a = r() * 6.28, d = 60 + 180 * inn(T, th, 0.5); paper(c, 540 + Math.cos(a) * d * 2, y + 1060 + Math.sin(a) * d, 18, 10, [VC.MUSTARD, VC.PAPER, VC.SKY][i % 3], { rot: a, seed: 30 + i, lift: 0.3, alpha: 1 - inn(T, th + 0.4, 0.4) }); } }
  // "Don't believe it?" → Bean, shocked; "one by one" → 1 2 3 4 chips
  if (T > tq) {
    strip(c, 'REALLY?', 380, y + 1080, { s: pop(T, tq, 0.3), col: VC.MUSTARD, font: '900 54px Montserrat', ls: '4px', rot: -0.08 });
    ['1', '2', '3', '4'].forEach((n, i) => { const s = pop(T, B.ekek + i * 0.14, 0.3); if (s > 0) { paper(c, 300 + i * 110, y + 1210, 80, 80, [VC.TERRA, VC.SKY, VC.MUSTARD, VC.CREAM][i], { rot: (i % 2 ? 0.08 : -0.06), seed: 50 + i, s, lift: 0.8 });
      glyph(c, n, 300 + i * 110, y + 1214, 54, VC.INK, { s, rot: (i % 2 ? 0.08 : -0.06), lift: 0 }); } });
  }
  VOX.buddy(c, 860, y + 1130, 0.75, T, { pose: T < tq ? 'peek' : (T < B.ekek ? 'shock' : 'point'), at: th + 0.2, out: B.st[1] - 0.3, look: T < tq ? [540, y + 700] : [450, y + 1210], target: [520, y + 1210], seed: 1 });
}
function st1(c, T, B) {   // "Shampoo came from 'champo'... meaning press, massage! In English too it first meant massage... washing hair came later!"
  const y = SY(1), t0 = B.st[1], tE = B.eng2, out1 = 1 - inn(T, tE - 0.15, 0.3);
  // top: SHAMPOO ← चाँपो
  r27Tile(c, 300, y + 430, 'SHAMPOO', 'ENGLISH', pop(T, B.sh2, 0.32), { rot: -0.04, seed: 61, w: 420, h: 190, size: 66, subCol: VC.SKY2 });
  if (T > B.champo) { paper(c, 790, y + 430, 330, 190, VC.TERRA, { rot: 0.05, seed: 62, s: pop(T, B.champo), lift: 1.3 });
    glyph(c, 'चाँपो', 790, y + 420, 110, VC.PAPER, { font: 'Mukta', weight: 700, rot: 0.05, s: pop(T, B.champo), lift: 0.2 });
    strip(c, "HINDI 'CHAMPO'", 790, y + 560, { s: pop(T, B.champo + 0.25), col: VC.CREAM, font: '800 28px Montserrat', ls: '3px', rot: 0.03 });
    r27Arrow(c, 610, y + 440, 520, y + 440, inn(T, B.champo + 0.3, 0.4), VC.MUSTARD, 9); }
  // middle: "press, massage!" — two paper hands pressing a head, in 12 fps steps
  c.save(); c.globalAlpha *= out1;
  const sm1 = pop(T, B.dabao - 0.1, 0.4);
  if (sm1 > 0) { const hx = 540, hy = y + 900;
    paper(c, hx, hy + 150, 420, 160, VC.SKY2, { rot: 0, seed: 63, s: sm1, lift: 1 });                // shoulders
    c.save(); c.translate(hx, hy); c.scale(sm1, sm1); shadow(c, 1); c.fillStyle = '#E2B48C'; c.beginPath(); c.arc(0, 0, 120, 0, 6.283); c.fill(); noShadow(c);
    c.fillStyle = VC.INK; c.beginPath(); c.arc(0, -20, 124, Math.PI * 1.05, Math.PI * 1.95); c.fill();                                   // hair
    c.fillStyle = VC.INK; [-40, 40].forEach(dx => { c.beginPath(); c.arc(dx, 10, 9, 0, 6.283); c.fill(); });                          // eyes (closed-ish, relaxed)
    c.strokeStyle = VC.INK; c.lineWidth = 6; c.beginPath(); c.arc(0, 40, 26, 0.2, Math.PI - 0.2); c.stroke(); c.restore();
    const press = T > B.dabao && T < tE ? Math.abs(Math.sin(stp(T) * 7)) : 0;
    [-1, 1].forEach(d => { c.save(); c.translate(hx + d * 120, hy - 150 + press * 34); c.rotate(d * 0.35); c.scale(sm1, sm1); shadow(c, 1.2); c.fillStyle = '#E8BE96';
      c.beginPath(); c.ellipse(0, 0, 62, 44, 0, 0, 6.283); c.fill(); for (let f = 0; f < 4; f++) { c.beginPath(); c.ellipse(-36 + f * 24, -44, 11, 26, 0, 0, 6.283); c.fill(); } noShadow(c); c.restore();
      if (press > 0.7) doodle(c, [[hx + d * 210, hy - 200], [hx + d * 250, hy - 230]], 1, VC.MUSTARD, 6); });
  }
  strip(c, 'PRESS!', 290, y + 1170, { s: pop(T, B.dabao, 0.3), col: VC.MUSTARD, font: '900 54px Montserrat', ls: '4px', rot: -0.06 });
  strip(c, 'MASSAGE!', 760, y + 1170, { s: pop(T, B.malish1, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 54px Montserrat', ls: '4px', rot: 0.05 });
  c.restore();
  // "In English too it first meant massage" → an old dictionary slip; then MASSAGE → HAIR WASH
  if (T > tE - 0.15) {
    const sD = pop(T, tE, 0.4); paper(c, 540, y + 860, 760, 420, VC.PAPER, { rot: -0.02, seed: 64, s: sD, lift: 1.3, crease: true });
    if (sD > 0) { c.save(); c.translate(540, y + 860); c.rotate(-0.02); c.scale(sD, sD); c.textAlign = 'left';
      c.font = '800 64px Playfair'; c.fillStyle = VC.INK; c.fillText('sham·poo', -330, -100);
      c.font = 'italic 600 34px PlayfairI, Playfair'; c.fillStyle = VC.TERRA2; c.globalAlpha = inn(T, B.pehle, 0.3); c.fillText('verb · first known use 1762', -330, -40); c.globalAlpha = 1;
      c.font = '700 40px Montserrat'; c.fillStyle = VC.INK; c.fillText('1.  to massage', -330, 40);
      const p2 = inn(T, B.baal, 0.4); c.globalAlpha = p2; c.fillText('2.  to wash the hair', -330, 110); c.globalAlpha = 1;
      c.font = '700 26px Montserrat'; c.fillStyle = 'rgba(20,24,35,0.55)'; c.fillText('(sense 1 is now archaic)', -330, 170); c.restore();
      tape(c, 220, y + 650, -0.4); tape(c, 860, y + 660, 0.4); }
    ring(c, 380, y + 898, 210, 50, inn(T, B.malish2, 0.4), VC.TERRA, 8);
    strip(c, 'FIRST MEANING', 740, y + 1150, { s: pop(T, B.pehle, 0.3) * (1 - inn(T, B.baal, 0.3)), col: VC.TERRA, ink: VC.PAPER, font: '900 36px Montserrat', ls: '3px', rot: 0.06 });
    strip(c, 'CAME LATER!', 760, y + 1150, { s: pop(T, B.baad, 0.3), col: VC.MUSTARD, font: '900 48px Montserrat', ls: '4px', rot: 0.05 });
    r27Src(c, 'MERRIAM-WEBSTER', 330, y + 1245, pop(T, tE + 0.5));
  }
  VOX.buddy(c, 170, y + 680, 0.55, T, { pose: T < tE ? 'idle' : 'point', at: B.champo, out: B.eng2 - 0.2, look: [540, y + 900], target: [380, y + 900], seed: 3 });
}
function st2(c, T, B) {   // "Jungle came from the Hindi 'jangal', which came from Sanskrit 'jangala'. The fun part? In Sanskrit it meant dry, barren land!"
  const y = SY(2), t0 = B.st[2], tD = B.par3, out1 = 1 - inn(T, tD + 0.3, 0.35);
  // the jungle today: a moving NASA print of a rainforest canopy, then the forest trail beside it
  if (out1 > 0) {
    print(c, 'canopy', 560, y + 660, 620, T, B.ju3 - 0.1, { rot: -0.03, focus: [0.5, 0.55], push: 0.08, s: pop(T, B.ju3 - 0.1, 0.4) * out1, cap: 'Rainforest canopy, Gabon · NASA (AfriSAR) · public domain' });
    strip(c, 'JUNGLE TODAY', 360, y + 400, { s: pop(T, B.ju3 + 0.3) * out1, col: VC.CREAM, font: '800 36px Montserrat', ls: '4px', rot: -0.04 });
    // the chain: JUNGLE ← जंगल (Hindi) ← जङ्गल (Sanskrit)
    const chain = [['JUNGLE', 'ENGLISH', 210, B.ju3 + 0.4, VC.PAPER], ['जंगल', 'HINDI', 540, B.hindi3, VC.CREAM], ['जङ्गल', 'SANSKRIT', 870, B.skt3a, VC.MUSTARD]];
    chain.forEach(([w, lab, x, t, col], i) => { const s = pop(T, t, 0.32) * out1; if (s <= 0) return;
      paper(c, x, y + 1110, 250, 160, col, { rot: (i - 1) * 0.04, seed: 70 + i, s, lift: 1.1 });
      glyph(c, w, x, y + 1095, /[ऀ-ॿ]/.test(w) ? 76 : 52, VC.INK, { font: /[ऀ-ॿ]/.test(w) ? 'Mukta' : 'Playfair', weight: 800, s, rot: (i - 1) * 0.04, lift: 0 });
      credit(c, lab, x, y + 1240, s > 0.9 ? 1 : 0); });
    if (T > B.hindi3) r27Arrow(c, 410, y + 1110, 350, y + 1110, inn(T, B.hindi3 + 0.2, 0.3), VC.TERRA, 8);
    if (T > B.skt3a) r27Arrow(c, 730, y + 1110, 670, y + 1110, inn(T, B.skt3a + 0.2, 0.3), VC.TERRA, 8);
  }
  // "The fun part?" → the Sanskrit meaning: dry, waterless land (Thar Desert print, labelled honestly)
  if (T > tD) {
    head(c, 'In Sanskrit:', 540, y + 380, { size: 80, col: VC.PAPER, s: pop(T, B.skt3b, 0.35), rot: -0.02 });
    const pr = print(c, 'dry', 540, y + 790, 560, T, B.skt3b, { rot: 0.03, focus: [0.5, 0.62], push: 0.12, s: pop(T, B.skt3b, 0.4), cap: 'Similar dry land: Thar Desert · Jakub Hałun · CC BY-SA 4.0' });
    strip(c, 'DRY', 250, y + 1135, { s: pop(T, B.sookhi, 0.3), col: VC.MUSTARD, font: '900 58px Montserrat', ls: '5px', rot: -0.07 });
    strip(c, 'WATERLESS LAND', 690, y + 1140, { s: pop(T, B.banjar, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 48px Montserrat', ls: '4px', rot: 0.04 });
    if (pr) ring(c, 540, y + 900, 230, 70, inn(T, B.zameen, 0.45), VC.MUSTARD, 8);
    r27Src(c, 'DICTIONARY.COM · M-W', 540, y + 1228, pop(T, B.skt3b + 0.6));
    // the sun beats down (idle motion on the dry land)
    const sS = pop(T, B.sookhi + 0.1); if (sS > 0) { c.save(); c.translate(840, y + 560); c.rotate(stp(T) * 0.6); c.scale(sS, sS); c.fillStyle = VC.MUSTARD; shadow(c, 0.8);
      c.beginPath(); c.arc(0, 0, 54, 0, 6.283); c.fill(); for (let i = 0; i < 10; i++) { c.rotate(0.628); c.fillRect(64, -7, 30, 14); } noShadow(c); c.restore(); }
  }
  VOX.buddy(c, 900, y + 1300, 0.55, T, { pose: T < tD ? 'idle' : (T < B.sookhi ? 'peek' : 'shock'), at: B.ju3 + 1.0, out: B.st[3] - 0.3, look: T < tD ? [560, y + 660] : [540, y + 790], seed: 5 });
}
function st3(c, T, B) {   // "Pyjama? 'Pay' means leg and 'jama' means garment... a leg garment! And thug? Straight from Hindi 'thag', it became 'thug' in English! Kya baat hai!"
  const y = SY(3), t0 = B.st[3], tT = B.thug4, out1 = 1 - inn(T, tT - 0.1, 0.35), tk = B.kya;
  if (out1 > 0) { c.save(); c.globalAlpha *= out1;
    head(c, 'Pyjama?', 540, y + 380, { size: 104, italic: true, col: VC.PAPER, s: pop(T, B.py4, 0.35), rot: -0.03 });
    const pr = print(c, 'pyjama', 540, y + 720, 640, T, B.py4 + 0.1, { rot: -0.025, focus: [0.5, 0.55], push: 0.1, s: pop(T, B.py4 + 0.1, 0.4) * out1, cap: "A boy's pyjama from India (museum object) · Chirayu · DPLA · public domain" });
    if (pr) { ring(c, 470, y + 800, 70, 150, inn(T, B.pair, 0.4), VC.TERRA, 8); ring(c, 560, y + 610, 230, 70, inn(T, B.jama, 0.4), VC.SKY2, 8); }
    strip(c, 'PAY = LEG', 320, y + 1055, { s: pop(T, B.pay, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 46px Montserrat', ls: '3px', rot: -0.05 });
    strip(c, 'JAMA = GARMENT', 680, y + 1135, { s: pop(T, B.jama, 0.3), col: VC.SKY, font: '900 46px Montserrat', ls: '3px', rot: 0.04 });
    strip(c, 'A LEG GARMENT!', 520, y + 1230, { s: pop(T, B.pairon, 0.3), col: VC.MUSTARD, font: '900 52px Montserrat', ls: '4px', rot: -0.03 });
    credit(c, 'Persian roots · came to English via Hindi/Urdu · SOURCE: MERRIAM-WEBSTER', 540, y + 470, inn(T, B.pay + 0.3));
    c.restore(); }
  // "And thug?" → ठग card → arrow → THUG
  if (T > tT - 0.1 && T < tk + 0.1) {
    head(c, 'And thug?', 540, y + 400, { size: 104, italic: true, col: VC.PAPER, s: pop(T, tT, 0.35), rot: -0.03 });
    const sH = pop(T, B.thag2, 0.35); if (sH > 0) { paper(c, 300, y + 760, 340, 300, VC.TERRA, { rot: -0.06, seed: 81, s: sH, lift: 1.4 });
      glyph(c, 'ठग', 300, y + 745, 170, VC.PAPER, { font: 'Mukta', weight: 800, rot: -0.06, s: sH, lift: 0.2 });
      strip(c, 'HINDI · THAG', 300, y + 950, { s: pop(T, B.thag2 + 0.25), col: VC.CREAM, font: '800 30px Montserrat', ls: '4px', rot: -0.04 }); }
    const sE = pop(T, B.thug2, 0.35); if (sE > 0) { paper(c, 790, y + 760, 340, 300, VC.PAPER, { rot: 0.05, seed: 82, s: sE, lift: 1.4 });
      glyph(c, 'thug', 790, y + 750, 120, VC.INK, { font: 'Playfair', weight: 800, rot: 0.05, s: sE, lift: 0.2 });
      strip(c, 'ENGLISH', 790, y + 950, { s: pop(T, B.thug2 + 0.25), col: VC.SKY, font: '800 30px Montserrat', ls: '4px', rot: 0.04 }); }
    r27Arrow(c, 480, y + 760, 610, y + 760, inn(T, B.angr4, 0.4), VC.MUSTARD, 10);
    strip(c, "'CHEAT, SWINDLER'", 540, y + 1100, { s: pop(T, B.seedha, 0.3), col: VC.MUSTARD, font: '900 44px Montserrat', ls: '3px', rot: -0.03 });
    r27Src(c, 'DICTIONARY.COM · ETYMONLINE', 540, y + 1200, pop(T, B.seedha + 0.4));
  }
  // Kya baat hai! — a paper sunburst + confetti, the four words around it
  if (T > tk - 0.05) { const a = inn(T, tk, 0.25) * (1 - inn(T, B.st[4] - 0.3, 0.6)); c.save(); c.globalAlpha = a; c.translate(540, y + 900); c.rotate(stp(T) * 0.25);
      for (let i = 0; i < 18; i++) { c.fillStyle = i % 2 ? VC.MUSTARD : VC.TERRA; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1500, (i / 18) * Math.PI * 2, ((i + 1) / 18) * Math.PI * 2); c.closePath(); c.fill(); }
      c.restore();
    strip(c, 'Kya baat hai!', 540, y + 900, { font: 'italic 800 110px PlayfairI, Playfair', col: VC.PAPER, ink: VC.INK, s: pop(T, tk + 0.05, 0.3), rot: -0.04, padX: 50, padY: 30, ls: '0px' });
    ['SHAMPOO', 'JUNGLE', 'PYJAMA', 'THUG'].forEach((w, i) => strip(c, w, [290, 790, 290, 790][i], y + [620, 640, 1160, 1180][i], { s: pop(T, tk + 0.2 + i * 0.1, 0.3), col: [VC.CREAM, VC.SKY, VC.PAPER, VC.CREAM][i], font: '800 40px Montserrat', ls: '4px', rot: [-0.06, 0.05, 0.04, -0.05][i] }));
    const r = rng(9); for (let i = 0; i < 40; i++) { const x = r() * W, sp = 300 + r() * 500, yy = y + 200 + ((stp(T) - tk) * sp + r() * 600) % 1500, col = [VC.PAPER, VC.SKY, VC.TERRA2, VC.CREAM][i % 4];
      if (T > tk) paper(c, x, yy, 26 + r() * 20, 14 + r() * 10, col, { rot: r() * 6 + stp(T) * (r() - 0.5) * 4, seed: 100 + i, lift: 0.4 }); } }
  VOX.buddy(c, 880, y + 1290, 0.6, T, { pose: T < tT ? 'idle' : (T < tk ? 'point' : 'cheer'), at: B.py4 + 0.6, out: B.st[4] - 0.3, look: T < tT ? [540, y + 750] : [790, y + 760], target: [790, y + 800], seed: 2 });
}
function st4(c, T, B) {   // "And the list doesn't end there... 'bangla', a Bengal-style house, became bungalow! And loot? In English it's 'loot' too!"
  const y = SY(4), t0 = B.st[4], tb = B.bangla, tl = B.loot5, outL = 1 - inn(T, tb - 0.15, 0.3), outB = 1 - inn(T, tl - 0.1, 0.3);
  // the list so far, ticked, with "+ more…"
  if (outL > 0) { const sL = pop(T, t0 + 0.05, 0.4) * outL; paper(c, 540, y + 820, 640, 700, VC.PAPER, { rot: 0.02, seed: 91, s: sL, lift: 1.3, crease: true });
    if (sL > 0) { c.save(); c.translate(540, y + 820); c.rotate(0.02); c.scale(sL, sL); c.strokeStyle = 'rgba(94,156,200,0.45)'; c.lineWidth = 3; for (let i = -5; i <= 5; i++) { c.beginPath(); c.moveTo(-320, i * 64); c.lineTo(320, i * 64); c.stroke(); }
      c.font = '700 54px Playfair'; c.fillStyle = VC.INK; c.textAlign = 'left'; ['shampoo', 'jungle', 'pyjama', 'thug'].forEach((w, i) => { c.fillText(w, -200, -230 + i * 100); });
      c.restore();
      ['shampoo', 'jungle', 'pyjama', 'thug'].forEach((w, i) => doodle(c, [[300, y + 575 + i * 100], [325, y + 600 + i * 100], [370, y + 550 + i * 100]], inn(T, t0 + 0.2 + i * 0.25, 0.25), VC.TERRA, 9));
      strip(c, '+ MORE...', 560, y + 1060, { s: pop(T, B.list, 0.3) * outL, col: VC.MUSTARD, font: '900 50px Montserrat', ls: '4px', rot: -0.04 }); } }
  // bangla → bungalow (a real colonial-style bungalow)
  if (T > tb - 0.15 && outB > 0) { c.save(); c.globalAlpha *= outB;
    const pr = print(c, 'bungalow', 540, y + 720, 640, T, tb, { rot: 0.025, focus: [0.5, 0.45], push: 0.1, s: pop(T, tb, 0.4) * outB, cap: 'Colonial-style bungalow, Allahabad · Adam Jones · Wikimedia · CC BY-SA 2.0' });
    if (pr) ring(c, 600, y + 680, 200, 110, inn(T, B.ghar, 0.4), VC.MUSTARD, 8);
    const sg = pop(T, B.ghar, 0.3); if (sg > 0) { paper(c, 910, y + 1120, 150, 110, VC.MUSTARD, { rot: 0.08, seed: 95, s: sg, lift: 1 }); glyph(c, 'घर', 910, y + 1118, 70, VC.INK, { font: 'Mukta', weight: 800, s: sg, rot: 0.08, lift: 0 }); }
    strip(c, "'BANGLA'", 280, y + 410, { s: pop(T, tb + 0.1, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 46px Montserrat', ls: '3px', rot: -0.05 });
    strip(c, 'HOUSE IN THE BENGAL STYLE', 520, y + 1030, { s: pop(T, B.bengal, 0.3), col: VC.CREAM, font: '800 36px Montserrat', ls: '3px', rot: 0.02 });
    const sb = pop(T, B.bungalow, 0.3); if (sb > 0) strip(c, '= BUNGALOW', 560, y + 1140, { s: sb, col: VC.MUSTARD, font: '900 58px Montserrat', ls: '4px', rot: -0.04 });
    c.restore(); }
  // loot → loot
  if (T > tl - 0.1) {
    const sH = pop(T, tl, 0.35); paper(c, 300, y + 760, 340, 280, VC.TERRA, { rot: -0.05, seed: 93, s: sH, lift: 1.4 });
    glyph(c, 'लूट', 300, y + 750, 150, VC.PAPER, { font: 'Mukta', weight: 800, rot: -0.05, s: sH, lift: 0.2 });
    const sE = pop(T, B.angr5, 0.35); paper(c, 790, y + 760, 340, 280, VC.PAPER, { rot: 0.05, seed: 94, s: sE, lift: 1.4 });
    glyph(c, 'loot', 790, y + 750, 110, VC.INK, { font: 'Playfair', weight: 800, rot: 0.05, s: sE, lift: 0.2 });
    r27Arrow(c, 480, y + 760, 610, y + 760, inn(T, B.angr5, 0.4), VC.MUSTARD, 10);
    strip(c, 'SAME WORD!', 540, y + 1060, { s: pop(T, B.loot5b, 0.3), col: VC.MUSTARD, font: '900 60px Montserrat', ls: '5px', rot: -0.04 });
    // coins tumbling out of the loot card
    const r = rng(12); for (let i = 0; i < 8; i++) { const st = tl + 0.3 + i * 0.12, k = clamp((stp(T) - st) / 1.2); if (k <= 0) continue;
      const cx = 300 + (r() - 0.5) * 260, cy = y + 900 + k * k * 260; c.save(); c.translate(cx, Math.min(cy, y + 1180)); c.fillStyle = VC.MUSTARD; shadow(c, 0.5); c.beginPath(); c.ellipse(0, 0, 26, 18, 0, 0, 6.283); c.fill(); noShadow(c); c.restore(); }
  }
  if (T > tl) r27Src(c, 'MERRIAM-WEBSTER', 560, y + 1245, pop(T, tl + 0.4));
  if (T < tl) r27Src(c, 'MERRIAM-WEBSTER', 720, y + 412, pop(T, tb + 0.5) * outB);
  VOX.buddy(c, 880, y + 1180, 0.55, T, { pose: 'cheer', at: B.loot5 + 0.4, out: B.st[5] - 0.3, look: [540, y + 760], seed: 6 });
}
function st5(c, T, B) {   // "So next time someone says 'shampoo' in English... say: bro, that word is ours!"
  const y = SY(5), t0 = B.st[5];
  // a plain paper shampoo bottle (no brand) with a speech bubble
  const sb = pop(T, t0 + 0.1, 0.4); const wob = Math.sin(stp(T) * 3) * 0.04;
  if (sb > 0) { c.save(); c.translate(330, y + 860); c.rotate(-0.06 + wob); c.scale(sb, sb); shadow(c, 1.3);
    c.fillStyle = VC.SKY; c.beginPath(); c.roundRect(-110, -170, 220, 360, 50); c.fill(); c.fillStyle = VC.TERRA; c.fillRect(-46, -250, 92, 90); c.fillRect(-20, -280, 70, 34);
    noShadow(c); c.fillStyle = VC.PAPER; c.fillRect(-80, -40, 160, 120); c.font = '800 28px Montserrat'; c.letterSpacing = '2px'; c.fillStyle = VC.INK; c.textAlign = 'center'; c.fillText('SHAMPOO', 0, 30); c.restore();
    // bubbles
    const r = rng(21); for (let i = 0; i < 9; i++) { const ph = (stp(T) * 0.6 + r()) % 1; c.save(); c.globalAlpha = (1 - ph) * 0.8; c.strokeStyle = VC.PAPER; c.lineWidth = 4; c.beginPath(); c.arc(300 + (r() - 0.5) * 220, y + 600 - ph * 240, 10 + r() * 16, 0, 6.283); c.stroke(); c.restore(); } }
  const sq = pop(T, B.sh6, 0.32); if (sq > 0) { paper(c, 720, y + 520, 380, 150, VC.PAPER, { rot: 0.04, seed: 101, s: sq, lift: 1.1 }); head(c, '"Shampoo!"', 720, y + 545, { size: 64, italic: true, col: VC.INK, s: sq, rot: 0.04 }); }
  // "say: bro, that word is ours!"
  if (T > B.bolna) {
    head(c, 'Bhai,', 560, y + 1010, { size: 96, italic: true, col: VC.PAPER, s: pop(T, B.bhai, 0.35), rot: -0.03 });
    strip(c, 'THAT WORD IS OURS!', 560, y + 1140, { s: pop(T, B.hamara, 0.3), col: VC.TERRA, ink: VC.PAPER, font: '900 54px Montserrat', ls: '4px', rot: -0.03 });
    marker(c, 330, y + 1180, 460, 16, VC.MUSTARD, inn(T, B.hamara + 0.3, 0.4), 41);
  }
  VOX.buddy(c, 840, y + 860, 0.85, T, { pose: T < B.bolna ? 'peek' : (T < B.hamara ? 'wave' : 'cheer'), at: B.sh6 - 0.4, out: B.st[6] - 0.3, look: [330, y + 860], seed: 7 });
}
function st6(c, T, B) { VOX.endCard(c, T, SY(6), B.st[6]); }   // end card: Bean holds up FOLLOW / SUBSCRIBE
const STATIONS = [st0, st1, st2, st3, st4, st5, st6];

const SHOTS = VOX.reel({
  photos: { dry: 'proof_dry.jpg', pyjama: 'proof_pyjama.jpg', bungalow: 'proof_bungalow.jpg' },
  clips: { canopy: { dir: 'clip_canopy', n: 48, fps: 12 } },
  tagText: 'KYA BAAT FACTS',
  theme: 'WRD',
  // every cue is a SPOKEN WORD (timeline words from build_voice.py): the art lands when Bunty says it
  beats: () => { const w = VOX.word; return {
    w_sh: w(1, 'शैम्पू,'), w_ju: w(1, 'जंगल,'), w_py: w(1, 'पजामा,'), w_th: w(1, 'ठग...'), hindi1: w(1, 'हिंदी'), yaqeen: w(1, 'यक़ीन'), ekek: w(1, 'एक-एक'),
    sh2: w(2, 'शैम्पू'), champo: w(2, "'चाँपो'"), dabao: w(2, 'दबाओ,'), malish1: w(2, 'मालिश'), eng2: w(2, 'अंग्रेज़ी'), malish2: w(2, 'मालिश', 2), pehle: w(2, 'पहले'), baal: w(2, 'बाल'), baad: w(2, 'बाद'),
    ju3: w(3, 'जंगल'), hindi3: w(3, 'हिंदी'), skt3a: w(3, 'संस्कृत'), par3: w(3, 'पर'), skt3b: w(3, 'संस्कृत', 2), sookhi: w(3, 'सूखी,'), banjar: w(3, 'बंजर'), zameen: w(3, 'ज़मीन!'),
    py4: w(4, 'पजामा?'), pay: w(4, "'पाय'"), pair: w(4, 'पैर,'), jama: w(4, "'जामा'"), pairon: w(4, 'पैरों'), thug4: w(4, 'ठग?'), seedha: w(4, 'सीधा'), thag2: w(4, "'ठग',"), angr4: w(4, 'अंग्रेज़ी'), thug2: w(4, "'थग'"), kya: w(4, 'क्या'),
    list: w(5, 'लिस्ट'), bangla: w(5, "'बंगला',"), bengal: w(5, 'बंगाल'), ghar: w(5, 'घर,'), bungalow: w(5, 'बंगलो!'), loot5: w(5, 'लूट?'), angr5: w(5, 'अंग्रेज़ी'), loot5b: w(5, "'लूट'"),
    sh6: w(6, 'शैम्पू'), bolna: w(6, 'बोलना:'), bhai: w(6, 'भाई,'), hamara: w(6, 'हमारा') }; },
  stations: STATIONS,
  // camera push-ins: [time, x, station, y at frame centre (station-relative), zoom]
  focus: (B, add) => { const s = B.st;
    add(s[0], 540, 0, 960, 1.0); add(B.hindi1, 540, 0, 900, 1.04); add(B.yaqeen, 560, 0, 1000, 1.02);
    add(s[1], 540, 1, 960, 1.0); add(B.dabao, 540, 1, 940, 1.05); add(B.eng2, 540, 1, 960, 1.0); add(B.baal, 540, 1, 940, 1.05);
    add(s[2], 540, 2, 900, 1.03); add(B.hindi3, 540, 2, 980, 1.0); add(B.par3, 540, 2, 960, 1.0); add(B.sookhi, 540, 2, 940, 1.06);
    add(s[3], 540, 3, 900, 1.03); add(B.jama, 540, 3, 960, 1.0); add(B.thug4, 540, 3, 900, 1.0); add(B.thug2, 600, 3, 900, 1.05); add(B.kya, 540, 3, 960, 1.04);
    add(s[4], 540, 4, 960, 1.0); add(B.bangla, 540, 4, 900, 1.04); add(B.loot5, 540, 4, 960, 1.0);
    add(s[5], 540, 5, 900, 1.0); add(B.bolna, 560, 5, 980, 1.05);
    add(s[6], 540, 6, 960, 1.0); },
  // frame 1 = the claim on a paper sheet (Bean shocked); it tears open onto the four words, and closes again on the last frame (loop)
  hook: { tear: true, kicker: 'THESE ENGLISH WORDS', claim: ['Shampoo, Jungle,', 'Pyjama, Thug:', 'from Hindi!'], size: 100 },
  loop: true,
  capKeys: ['shampoo', 'jungle', 'pyjama', 'thug', 'bungalow', 'loot', 'champo', 'jangal', 'jangala', 'thag', 'bangla'],
  capAnchors: {
    1: [['Shampoo,', 'शैम्पू,'], ['jungle,', 'जंगल,'], ['pyjama,', 'पजामा,'], ['thug...', 'ठग...'], ['these', 'ये'], ['English', 'अंग्रेज़ी'], ['Hindi!', 'हिंदी'], ["Don't", 'यक़ीन'], ['Let\'s', 'एक-एक']],
    2: [['Shampoo', 'शैम्पू'], ["'champo'...", "'चाँपो'"], ['press,', 'दबाओ,'], ['massage!', 'मालिश'], ['In', 'अंग्रेज़ी'], ['first', 'पहले'], ['massage...', 'मालिश'], ['washing', 'बाल'], ['later!', 'बाद']],
    3: [['Jungle', 'जंगल'], ['Hindi', 'हिंदी'], ['Sanskrit', 'संस्कृत'], ['The', 'पर'], ['fun', 'मज़े'], ['In', 'संस्कृत'], ['dry,', 'सूखी,'], ['barren', 'बंजर'], ['land!', 'ज़मीन!']],
    4: [['Pyjama?', 'पजामा?'], ["'Pay'", "'पाय'"], ['leg', 'पैर,'], ["'jama'", "'जामा'"], ['garment...', 'कपड़ा...'], ['a', 'पैरों'], ['And', 'और'], ['thug?', 'ठग?'], ['Straight', 'सीधा'], ["'thag',", "'ठग',"], ['it', 'अंग्रेज़ी'], ["'thug'", "'थग'"], ['Kya', 'क्या'], ['baat', 'बात'], ['hai!', 'है!']],
    5: [['And', 'और'], ['list', 'लिस्ट'], ["'bangla',", "'बंगला',"], ['Bengal-style', 'बंगाल'], ['house,', 'घर,'], ['became', 'बन'], ['bungalow!', 'बंगलो!'], ['loot?', 'लूट?'], ['In', 'अंग्रेज़ी'], ["'loot'", "'लूट'"]],
    6: [['So', 'तो'], ['next', 'अगली'], ['someone', 'कोई'], ["'shampoo'", 'शैम्पू'], ['say:', 'बोलना:'], ['bro,', 'भाई,'], ['that', 'ये'], ['word', 'शब्द'], ['ours!', 'हमारा']],
  },
  punches: B => [[B.hindi1, 0.04], [B.thug2, 0.04], [B.kya, 0.06], [B.bungalow, 0.03], [B.hamara, 0.035]],
  sounds: B => [[B.hindi1, 'riffle'], [B.dabao, 'paper'], [B.eng2, 'riffle'], [B.thug2, 'stamp'], [B.kya - 0.9, 'riser'], [B.kya, 'hit'], [B.kya, 'kyaburst'], [B.bungalow, 'stamp'], [B.loot5b, 'hit', { g: 0.7 }], [B.st[6], 'sting', { g: 0.6 }],
    [B.st[4] + 0.2, 'scribble', { d: 1.0 }], [B.hamara + 0.3, 'scribble', { d: 0.5 }]],
  // collage blocks on the desk (far, soft focus) and out-of-focus scraps passing the lens (near)
  blocks: [[820, 600, 520, 1100, 'TERRA', 0.12], [180, 1500, 460, 700, 'CREAM', -0.08], [40, 2700, 340, 1100, 'SKY', -0.06], [900, 3500, 420, 600, 'MUSTARD', 0.09],
    [860, 4600, 560, 1000, 'TERRA', 0.07], [50, 6300, 320, 1200, 'SKY', -0.05], [900, 8300, 480, 1100, 'CREAM', 0.1], [200, 9500, 420, 700, 'TERRA', -0.12], [880, 10600, 520, 1000, 'SKY', 0.08], [160, 12300, 500, 900, 'MUSTARD', -0.09]],
  near: [[-60, 900, 260, 520, 'TERRA', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [-80, 3900, 300, 480, 'CREAM', -0.25], [1150, 5200, 260, 560, 'MUSTARD', 0.18],
    [-70, 6700, 280, 600, 'CREAM', 0.12], [1140, 8000, 300, 520, 'TERRA', -0.2], [-60, 9300, 260, 560, 'MUSTARD', 0.22], [1150, 10700, 280, 480, 'CREAM', -0.12]],
  // cover (art-only frame, thumbnail "plain": true); Instagram grid crop keeps words between y 300 and 1600
  cover: c => VOX.coverCard(c, { claim: ['Shampoo?', 'Hindi hai!'], sub: 'JUNGLE · PYJAMA · THUG BHI!', bean: 'point',
    art: c => { r27Tile(c, 330, 1060, 'SHAMPOO', 'चाँपो', 1, { rot: -0.06, seed: 10, w: 420, h: 210, size: 66 }); r27Tile(c, 700, 1230, 'JUNGLE', 'जंगल', 1, { rot: 0.05, seed: 11, col: VC.CREAM, w: 400, h: 210, size: 66 }); } }),
});
function buildScenes() { return VOX.load(); }
