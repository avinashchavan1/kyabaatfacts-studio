// ===== R164 · Golconda qila: neeche taali bajao, upar sunai de — VOX draft (scripts/vox_draft.py, Desh Ke Ajoobe). Refine the stations, then check with stills. =====
const KB_SAFE = true;
const KB_MOTION = false;
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const { C: VC, SY, stp, pop, inn, SENT, paper, strip, head, marker, doodle, ring, tape, credit, glyph, print } = VOX;

function st0(c, T, B) {   // Clap at the gate of a fort in Hyderabad... and it's said the sound reaches the top, almost a kilometre away!
  const y = SY(0), t0 = B.st[0], cue = k => SENT(1, Math.min(k, 2));
  head(c, "NEECHE TAALI,", 540, y + 470, { size: 96, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  strip(c, "UPAR AAWAAZ?!", 540, y + 560, { s: pop(T, cue(2) + 0.2), col: VC.MUSTARD, font: '800 40px Montserrat', ls: '4px', rot: -0.03 });
  VOX.paper(c, 540, y + 930, 760, 300, VC.PAPER, { rot: -0.015, seed: 40, s: pop(T, cue(2) + 0.1, 0.4), lift: 1.2 });
  if (T > cue(2) + 0.1) { c.save(); c.font = 'italic 600 44px PlayfairI, Playfair'; c.fillStyle = VC.INK; c.textAlign = 'center'; const ws = "Clap at the gate of a fort in Hyderabad… and it's said the sound reaches the top, almost a".split(' '); let ln = '', yy = y + 870; for (const w of ws) { if (c.measureText(ln + w).width > 660) { c.fillText(ln, 540, yy); ln = ''; yy += 56; } ln += w + ' '; } c.fillText(ln, 540, yy); c.restore(); }
}
function st1(c, T, B) {   // This is Golconda Fort. It began as a Kakatiya mud fort, and from 1518 the Qutb Shahi sultans turned it into a 
  const y = SY(1), t0 = B.st[1], cue = k => SENT(2, Math.min(k, 2));
  head(c, "THIS IS GOLCONDA", 540, y + 470, { size: 74, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  const pr = print(c, 'fort', 540, y + 930, 560, T, cue(1) + 0.4, { rot: 0.03, push: 0.12, s: pop(T, cue(1) + 0.4, 0.4), cap: "Joydeep / Wikimedia Commons" });
  if (pr) ring(c, 540, y + 930, 150, 90, inn(T, cue(2) + 0.3, 0.5), VC.TERRA, 8);
}
function st2(c, T, B) {   // Its outer wall is about 10 kilometres long with 87 bastions. And the Fateh Darwaza gate has giant iron spikes,
  const y = SY(2), t0 = B.st[2], cue = k => SENT(3, Math.min(k, 2));
  head(c, "ITS OUTER WALL", 540, y + 470, { size: 96, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  glyph(c, "10", 310, y + 900, 200, VC.PAPER, { font: 'Playfair', weight: 800, s: pop(T, cue(1) + 0.3), rot: -0.04 });
  strip(c, "KILOMETRES", 310, y + 1050, { s: pop(T, cue(1) + 0.5), col: VC.TERRA, font: '800 36px Montserrat', ls: '4px', rot: 0.02 });
  glyph(c, "87", 770, y + 900, 200, VC.PAPER, { font: 'Playfair', weight: 800, s: pop(T, cue(2) + 0.3), rot: 0.04 });
}
function st3(c, T, B) {   // Now the famous trick: clap at one spot under the dome at the entrance, and it's said the sound can be heard at
  const y = SY(3), t0 = B.st[3], cue = k => SENT(4, Math.min(k, 3));
  head(c, "NOW THE FAMOUS", 540, y + 470, { size: 96, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  const pr = print(c, 'dome', 540, y + 930, 560, T, cue(1) + 0.4, { rot: 0.03, push: 0.12, s: pop(T, cue(1) + 0.4, 0.4), cap: "Kuldeepburjbhalaike / Wikimedia Commons" });
  if (pr) ring(c, 540, y + 930, 150, 90, inn(T, cue(2) + 0.3, 0.5), VC.TERRA, 8);
  VOX.buddy(c, 860, y + 1120, 0.8, T, { pose: 'cheer', at: cue(3), out: B.st[4] - 0.3, look: [540, y + 600], seed: 3 });
}
function st4(c, T, B) {   // To be honest: guides show this to visitors every day, but we found no scientific measurement of it. Experts sa
  const y = SY(4), t0 = B.st[4], cue = k => SENT(5, Math.min(k, 2));
  head(c, "TO BE HONEST", 540, y + 470, { size: 96, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  const pr = print(c, 'top', 540, y + 930, 560, T, cue(1) + 0.4, { rot: 0.03, push: 0.12, s: pop(T, cue(1) + 0.4, 0.4), cap: "Bernard Gagnon / Wikimedia Commons" });
  if (pr) ring(c, 540, y + 930, 150, 90, inn(T, cue(2) + 0.3, 0.5), VC.TERRA, 8);
}
function st5(c, T, B) {   // And this fort's strength was real: in 1687, Mughal emperor Aurangzeb needed an eight-month siege to take it.
  const y = SY(5), t0 = B.st[5], cue = k => SENT(6, Math.min(k, 1));
  head(c, "AND THIS FORT'S", 540, y + 470, { size: 96, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  glyph(c, "1687", 540, y + 900, 200, VC.PAPER, { font: 'Playfair', weight: 800, s: pop(T, cue(1) + 0.3), rot: -0.04 });
}
function st6(c, T, B) {   // So if you visit Golconda, clap at the gate... and ask your friend at the top: did you hear it?
  const y = SY(6), t0 = B.st[6], cue = k => SENT(7, Math.min(k, 2));
  head(c, "SO IF YOU", 540, y + 470, { size: 96, s: pop(T, cue(1) + 0.1, 0.35), rot: -0.02 });
  VOX.paper(c, 540, y + 930, 760, 300, VC.PAPER, { rot: -0.015, seed: 46, s: pop(T, cue(2) + 0.1, 0.4), lift: 1.2 });
  if (T > cue(2) + 0.1) { c.save(); c.font = 'italic 600 44px PlayfairI, Playfair'; c.fillStyle = VC.INK; c.textAlign = 'center'; const ws = "So if you visit Golconda, clap at the gate… and ask your friend at the top: did you hear i".split(' '); let ln = '', yy = y + 870; for (const w of ws) { if (c.measureText(ln + w).width > 660) { c.fillText(ln, 540, yy); ln = ''; yy += 56; } ln += w + ' '; } c.fillText(ln, 540, yy); c.restore(); }
}
function st7(c, T, B) { VOX.endCard(c, T, SY(7), B.st[7]); }

const STATIONS = [st0, st1, st2, st3, st4, st5, st6, st7];

const SHOTS = VOX.reel({
  photos: {"dome": "proof_dome.jpg", "fort": "proof_fort.jpg", "top": "proof_top.jpg"},
  tagText: "KYA BAAT FACTS",
  theme: "WON",
  hook: { tear: true, kicker: "NEECHE TAALI,", claim: ["UPAR AAWAAZ?!"] },
  loop: true,
  stations: STATIONS,
  focus: (B, add) => B.st.forEach((t, i) => { add(t, 540, i, 960, 1.0); add(t + 1.2, 540, i, 940, 1.04); }),
  punches: B => [], sounds: B => [],
  blocks: [[820, 600, 520, 1100, 'TERRA', 0.12], [60, 2600, 340, 1100, 'SKY', -0.06], [900, 3500, 420, 600, 'MUSTARD', 0.09], [860, 4600, 560, 1000, 'TERRA', 0.07], [60, 6300, 320, 1200, 'SKY', -0.05], [900, 8300, 480, 1100, 'CREAM', 0.1], [200, 9500, 420, 700, 'TERRA', -0.12], [880, 10600, 520, 1000, 'SKY', 0.08], [160, 12300, 500, 900, 'MUSTARD', -0.09], [880, 14300, 480, 1000, 'CREAM', 0.08]],
  near: [[-60, 900, 260, 520, 'TERRA', 0.2], [1130, 2300, 240, 600, 'CREAM', -0.15], [1150, 5200, 260, 560, 'MUSTARD', 0.18], [-70, 6700, 280, 600, 'CREAM', 0.12], [1140, 8000, 300, 520, 'TERRA', -0.2], [-80, 12000, 300, 600, 'TERRA', 0.16]],
  cover: c => VOX.coverCard(c, { claim: ["Golconda", "qila"], sub: "UPAR AAWAAZ?!", bean: 'point' }),
});
function buildScenes() { return VOX.load(); }
