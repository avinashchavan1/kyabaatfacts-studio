// ===== R116 · Shave karne se baal ghane aate hain? — VOX draft (scripts/vox_draft.py, Myth or Fact?). Refine the stations, then check with stills. =====
const KB_SAFE = true;
const KB_MOTION = false;
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const { C: VC, SY, stp, pop, inn, SENT, paper, strip, head, marker, doodle, ring, tape, credit, glyph, print } = VOX;

function st0(c, T, B) {   // Shaving makes hair grow back thicker? No! It's a myth, and science checked it almost 100 years ago.
  const y = SY(0), t0 = B.st[0], cue = k => SENT(1, Math.min(k, 2));
  head(c, "SHAVE SE BAAL", 540, y + 470, { size: 96, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  strip(c, "GHANE? MYTH!", 540, y + 560, { s: pop(T, cue(2) + 0.2), col: VC.MUSTARD, font: '800 40px Montserrat', ls: '4px', rot: -0.03 });
  glyph(c, "100", 540, y + 900, 200, VC.PAPER, { font: 'Playfair', weight: 800, s: pop(T, cue(1) + 0.3), rot: -0.04 });
  strip(c, "YEARS", 540, y + 1050, { s: pop(T, cue(1) + 0.5), col: VC.TERRA, font: '800 36px Montserrat', ls: '4px', rot: 0.02 });
}
function st1(c, T, B) {   // In 1928, scientist Mildred Trotter studied shaving and found it doesn't change hair's colour, texture, or how 
  const y = SY(1), t0 = B.st[1], cue = k => SENT(2, Math.min(k, 2));
  head(c, "IN 1928 SCIENTIST", 540, y + 470, { size: 74, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  glyph(c, "1928", 540, y + 900, 200, VC.PAPER, { font: 'Playfair', weight: 800, s: pop(T, cue(1) + 0.3), rot: -0.04 });
}
function st2(c, T, B) {   // Later research in the Journal of Investigative Dermatology confirmed it.
  const y = SY(2), t0 = B.st[2], cue = k => SENT(3, Math.min(k, 1));
  head(c, "LATER RESEARCH IN", 540, y + 470, { size: 74, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  VOX.paper(c, 540, y + 930, 760, 300, VC.PAPER, { rot: -0.015, seed: 42, s: pop(T, cue(1) + 0.1, 0.4), lift: 1.2 });
  if (T > cue(1) + 0.1) { c.save(); c.font = 'italic 600 44px PlayfairI, Playfair'; c.fillStyle = VC.INK; c.textAlign = 'center'; const ws = "Later research in the Journal of Investigative Dermatology confirmed it.".split(' '); let ln = '', yy = y + 870; for (const w of ws) { if (c.measureText(ln + w).width > 660) { c.fillText(ln, 540, yy); ln = ''; yy += 56; } ln += w + ' '; } c.fillText(ln, 540, yy); c.restore(); }
}
function st3(c, T, B) {   // So why does it feel thicker? A razor cuts the hair straight, leaving a blunt tip instead of a soft, thin one. 
  const y = SY(3), t0 = B.st[3], cue = k => SENT(4, Math.min(k, 3));
  head(c, "SO WHY DOES", 540, y + 470, { size: 96, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  VOX.paper(c, 540, y + 930, 760, 300, VC.PAPER, { rot: -0.015, seed: 43, s: pop(T, cue(3) + 0.1, 0.4), lift: 1.2 });
  if (T > cue(3) + 0.1) { c.save(); c.font = 'italic 600 44px PlayfairI, Playfair'; c.fillStyle = VC.INK; c.textAlign = 'center'; const ws = "A razor cuts the hair straight, leaving a blunt tip instead of a soft, thin one.".split(' '); let ln = '', yy = y + 870; for (const w of ws) { if (c.measureText(ln + w).width > 660) { c.fillText(ln, 540, yy); ln = ''; yy += 56; } ln += w + ' '; } c.fillText(ln, 540, yy); c.restore(); }
  VOX.buddy(c, 860, y + 1120, 0.8, T, { pose: 'cheer', at: cue(3), out: B.st[4] - 0.3, look: [540, y + 600], seed: 3 });
}
function st4(c, T, B) {   // And a razor only cuts the hair above the skin. The root, the follicle that makes the hair, isn't touched at al
  const y = SY(4), t0 = B.st[4], cue = k => SENT(5, Math.min(k, 2));
  head(c, "AND A RAZOR", 540, y + 470, { size: 96, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  VOX.paper(c, 540, y + 930, 760, 300, VC.PAPER, { rot: -0.015, seed: 44, s: pop(T, cue(2) + 0.1, 0.4), lift: 1.2 });
  if (T > cue(2) + 0.1) { c.save(); c.font = 'italic 600 44px PlayfairI, Playfair'; c.fillStyle = VC.INK; c.textAlign = 'center'; const ws = "The root, the follicle that makes the hair, isn't touched at all.".split(' '); let ln = '', yy = y + 870; for (const w of ws) { if (c.measureText(ln + w).width > 660) { c.fillText(ln, 540, yy); ln = ''; yy += 56; } ln += w + ' '; } c.fillText(ln, 540, yy); c.restore(); }
}
function st5(c, T, B) {   // So shaving doesn't make hair thicker... it just changes the tip!
  const y = SY(5), t0 = B.st[5], cue = k => SENT(6, Math.min(k, 2));
  head(c, "SO SHAVING DOESN'T", 540, y + 470, { size: 74, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  VOX.paper(c, 540, y + 930, 760, 300, VC.PAPER, { rot: -0.015, seed: 45, s: pop(T, cue(2) + 0.1, 0.4), lift: 1.2 });
  if (T > cue(2) + 0.1) { c.save(); c.font = 'italic 600 44px PlayfairI, Playfair'; c.fillStyle = VC.INK; c.textAlign = 'center'; const ws = "So shaving doesn't make hair thicker… it just changes the tip!".split(' '); let ln = '', yy = y + 870; for (const w of ws) { if (c.measureText(ln + w).width > 660) { c.fillText(ln, 540, yy); ln = ''; yy += 56; } ln += w + ' '; } c.fillText(ln, 540, yy); c.restore(); }
}
function st6(c, T, B) { VOX.endCard(c, T, SY(6), B.st[6]); }

const STATIONS = [st0, st1, st2, st3, st4, st5, st6];

const SHOTS = VOX.reel({
  photos: {},
  tagText: "KYA BAAT FACTS",
  theme: "MYT",
  hook: { tear: true, kicker: "SHAVE SE BAAL", claim: ["GHANE? MYTH!"] },
  loop: true,
  stations: STATIONS,
  focus: (B, add) => B.st.forEach((t, i) => { add(t, 540, i, 960, 1.0); add(t + 1.2, 540, i, 940, 1.04); }),
  punches: B => [], sounds: B => [],
  blocks: [[820, 600, 520, 1100, 'TERRA', 0.12], [60, 2600, 340, 1100, 'SKY', -0.06], [900, 3500, 420, 600, 'MUSTARD', 0.09], [860, 4600, 560, 1000, 'TERRA', 0.07], [60, 6300, 320, 1200, 'SKY', -0.05], [900, 8300, 480, 1100, 'CREAM', 0.1], [200, 9500, 420, 700, 'TERRA', -0.12], [880, 10600, 520, 1000, 'SKY', 0.08], [160, 12300, 500, 900, 'MUSTARD', -0.09], [880, 14300, 480, 1000, 'CREAM', 0.08]],
  near: [[-60, 900, 260, 520, 'TERRA', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [1150, 5200, 260, 560, 'MUSTARD', 0.18], [-70, 6700, 280, 600, 'CREAM', 0.12], [1140, 8000, 300, 520, 'TERRA', -0.2], [-80, 12000, 300, 600, 'TERRA', 0.16]],
  cover: c => VOX.coverCard(c, { claim: ["Shave", "karne"], sub: "GHANE? MYTH!", bean: 'point' }),
});
function buildScenes() { return VOX.load(); }
