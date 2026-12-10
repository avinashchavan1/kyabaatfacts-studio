// ===== R162 · Pehli vaccine: Edward Jenner aur gaay ki chechak (1796) — VOX draft (scripts/vox_draft.py, Kisne Banaya?). Refine the stations, then check with stills. =====
const KB_SAFE = true;
const KB_MOTION = false;
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const { C: VC, SY, stp, pop, inn, SENT, paper, strip, head, marker, doodle, ring, tape, credit, glyph, print } = VOX;

function st0(c, T, B) {   // The world's first vaccine came from a cow's disease! Even the word 'vaccine' comes from 'cow'!
  const y = SY(0), t0 = B.st[0], cue = k => SENT(1, Math.min(k, 2));
  head(c, "PEHLI VACCINE", 540, y + 470, { size: 96, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  strip(c, "GAAY SE AAYI!", 540, y + 560, { s: pop(T, cue(2) + 0.2), col: VC.MUSTARD, font: '800 40px Montserrat', ls: '4px', rot: -0.03 });
  VOX.paper(c, 540, y + 930, 760, 300, VC.PAPER, { rot: -0.015, seed: 40, s: pop(T, cue(2) + 0.1, 0.4), lift: 1.2 });
  if (T > cue(2) + 0.1) { c.save(); c.font = 'italic 600 44px PlayfairI, Playfair'; c.fillStyle = VC.INK; c.textAlign = 'center'; const ws = "The world's first vaccine came from a cow's disease!".split(' '); let ln = '', yy = y + 870; for (const w of ws) { if (c.measureText(ln + w).width > 660) { c.fillText(ln, 540, yy); ln = ''; yy += 56; } ln += w + ' '; } c.fillText(ln, 540, yy); c.restore(); }
}
function st1(c, T, B) {   // The enemy was smallpox. About 30 percent of patients died, and it may have killed up to 300 million people in 
  const y = SY(1), t0 = B.st[1], cue = k => SENT(2, Math.min(k, 2));
  head(c, "THE ENEMY WAS", 540, y + 470, { size: 96, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  glyph(c, "30", 310, y + 900, 200, VC.PAPER, { font: 'Playfair', weight: 800, s: pop(T, cue(1) + 0.3), rot: -0.04 });
  strip(c, "PERCENT", 310, y + 1050, { s: pop(T, cue(1) + 0.5), col: VC.TERRA, font: '800 36px Montserrat', ls: '4px', rot: 0.02 });
  glyph(c, "300", 770, y + 900, 200, VC.PAPER, { font: 'Playfair', weight: 800, s: pop(T, cue(2) + 0.3), rot: 0.04 });
  strip(c, "MILLION", 770, y + 1050, { s: pop(T, cue(2) + 0.5), col: VC.SKY, font: '800 36px Montserrat', ls: '4px', rot: 0.02 });
}
function st2(c, T, B) {   // People had noticed that those who caught cowpox, a mild cow disease, didn't get smallpox.
  const y = SY(2), t0 = B.st[2], cue = k => SENT(3, Math.min(k, 2));
  head(c, "PEOPLE HAD NOTICED", 540, y + 470, { size: 74, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  VOX.paper(c, 540, y + 930, 760, 300, VC.PAPER, { rot: -0.015, seed: 42, s: pop(T, cue(2) + 0.1, 0.4), lift: 1.2 });
  if (T > cue(2) + 0.1) { c.save(); c.font = 'italic 600 44px PlayfairI, Playfair'; c.fillStyle = VC.INK; c.textAlign = 'center'; const ws = "People had noticed that those who caught cowpox, a mild cow disease, didn't get smallpox.".split(' '); let ln = '', yy = y + 870; for (const w of ws) { if (c.measureText(ln + w).width > 660) { c.fillText(ln, 540, yy); ln = ''; yy += 56; } ln += w + ' '; } c.fillText(ln, 540, yy); c.restore(); }
}
function st3(c, T, B) {   // On 14 May 1796, English doctor Edward Jenner took cowpox material from milkmaid Sarah Nelmes's hand and put it
  const y = SY(3), t0 = B.st[3], cue = k => SENT(4, Math.min(k, 4));
  head(c, "ON 14 MAY", 540, y + 470, { size: 96, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  glyph(c, "14", 310, y + 900, 200, VC.PAPER, { font: 'Playfair', weight: 800, s: pop(T, cue(1) + 0.3), rot: -0.04 });
  glyph(c, "1796", 770, y + 900, 200, VC.PAPER, { font: 'Playfair', weight: 800, s: pop(T, cue(2) + 0.3), rot: 0.04 });
  VOX.buddy(c, 860, y + 1120, 0.8, T, { pose: 'cheer', at: cue(4), out: B.st[4] - 0.3, look: [540, y + 600], seed: 3 });
}
function st4(c, T, B) {   // Sarah got cowpox from a cow named Blossom! Jenner called it 'Variolae vaccinae', cow's smallpox, from Latin 'v
  const y = SY(4), t0 = B.st[4], cue = k => SENT(5, Math.min(k, 2));
  head(c, "SARAH GOT COWPOX", 540, y + 470, { size: 74, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  VOX.paper(c, 540, y + 930, 760, 300, VC.PAPER, { rot: -0.015, seed: 44, s: pop(T, cue(2) + 0.1, 0.4), lift: 1.2 });
  if (T > cue(2) + 0.1) { c.save(); c.font = 'italic 600 44px PlayfairI, Playfair'; c.fillStyle = VC.INK; c.textAlign = 'center'; const ws = "Jenner called it 'Variolae vaccinae', cow's smallpox, from Latin 'vacca', cow.".split(' '); let ln = '', yy = y + 870; for (const w of ws) { if (c.measureText(ln + w).width > 660) { c.fillText(ln, 540, yy); ln = ''; yy += 56; } ln += w + ' '; } c.fillText(ln, 540, yy); c.restore(); }
}
function st5(c, T, B) {   // Honest twist: farmer Benjamin Jesty tried cowpox on his family back in 1774. But Jenner's work made the method
  const y = SY(5), t0 = B.st[5], cue = k => SENT(6, Math.min(k, 2));
  head(c, "HONEST TWIST FARMER", 540, y + 470, { size: 74, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  glyph(c, "1774", 310, y + 900, 200, VC.PAPER, { font: 'Playfair', weight: 800, s: pop(T, cue(1) + 0.3), rot: -0.04 });
  glyph(c, "1980", 770, y + 900, 200, VC.PAPER, { font: 'Playfair', weight: 800, s: pop(T, cue(2) + 0.3), rot: 0.04 });
}
function st6(c, T, B) {   // So next time you get a vaccine... say a little thank you to a cow named Blossom!
  const y = SY(6), t0 = B.st[6], cue = k => SENT(7, Math.min(k, 2));
  head(c, "SO NEXT TIME", 540, y + 470, { size: 96, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  VOX.paper(c, 540, y + 930, 760, 300, VC.PAPER, { rot: -0.015, seed: 46, s: pop(T, cue(2) + 0.1, 0.4), lift: 1.2 });
  if (T > cue(2) + 0.1) { c.save(); c.font = 'italic 600 44px PlayfairI, Playfair'; c.fillStyle = VC.INK; c.textAlign = 'center'; const ws = "So next time you get a vaccine… say a little thank you to a cow named Blossom!".split(' '); let ln = '', yy = y + 870; for (const w of ws) { if (c.measureText(ln + w).width > 660) { c.fillText(ln, 540, yy); ln = ''; yy += 56; } ln += w + ' '; } c.fillText(ln, 540, yy); c.restore(); }
}
function st7(c, T, B) { VOX.endCard(c, T, SY(7), B.st[7]); }

const STATIONS = [st0, st1, st2, st3, st4, st5, st6, st7];

const SHOTS = VOX.reel({
  photos: {},
  tagText: "KYA BAAT FACTS",
  theme: "INV",
  hook: { tear: true, kicker: "PEHLI VACCINE", claim: ["GAAY SE AAYI!"] },
  loop: true,
  stations: STATIONS,
  focus: (B, add) => B.st.forEach((t, i) => { add(t, 540, i, 960, 1.0); add(t + 1.2, 540, i, 940, 1.04); }),
  punches: B => [], sounds: B => [],
  blocks: [[820, 600, 520, 1100, 'TERRA', 0.12], [60, 2600, 340, 1100, 'SKY', -0.06], [900, 3500, 420, 600, 'MUSTARD', 0.09], [860, 4600, 560, 1000, 'TERRA', 0.07], [60, 6300, 320, 1200, 'SKY', -0.05], [900, 8300, 480, 1100, 'CREAM', 0.1], [200, 9500, 420, 700, 'TERRA', -0.12], [880, 10600, 520, 1000, 'SKY', 0.08], [160, 12300, 500, 900, 'MUSTARD', -0.09], [880, 14300, 480, 1000, 'CREAM', 0.08]],
  near: [[-60, 900, 260, 520, 'TERRA', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [1150, 5200, 260, 560, 'MUSTARD', 0.18], [-70, 6700, 280, 600, 'CREAM', 0.12], [1140, 8000, 300, 520, 'TERRA', -0.2], [-80, 12000, 300, 600, 'TERRA', 0.16]],
  cover: c => VOX.coverCard(c, { claim: ["Pehli", "vaccine"], sub: "GAAY SE AAYI!", bean: 'point' }),
});
function buildScenes() { return VOX.load(); }
