// ===== R016 · Kauwe tumhara chehra yaad rakhte hain (Jaanwaron Ki Duniya) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
// Photo + clip style (animals). Every cue lands on a SPOKEN WORD (timeline words from build_voice.py; u = word time + 0.15 lead).
// Facts exactly as script.json says them; look-alike clips are labelled for what they really show.
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "JAANWARON KI DUNIYA", col: '#58AA32' };
const PHOTOS = { crow: 'proof_crow.jpg', eye: 'proof_eye.jpg' };
const CLIPS = {};
function buildScenes() { return kbAutoScenes(); }
// a sticker that pops in on a word, then keeps wiggling (idle motion)
const r16Pop = (c, e, x, y, R, u, t, at, until = 1e9) => { if (u < at || u > until) return; kbSticker(c, e, x, y + Math.sin(t * 3 + x) * 12, R, kbPop(u, at, 0.4) * (1 + kbWiggle(t + x, 0.04, 5)), kbWiggle(t, 0.12, 2.6)); };
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🐦‍⬛', anim: 'bob' }, card: true,
       draw: (c, u, t) => { r16Pop(c, '🧠', 820, 800, 90, u, t, 1.37);              // "याद"
                            r16Pop(c, '📅', 260, 800, 90, u, t, 2.81); },           // "सालों"
       ui: (c, u, t) => { kbBurst(c, 820, 800, u, 1.37, 8, 160, [KB.Y, KB.W, KB.RED], 3); kbBurst(c, 260, 800, u, 2.81, 10, 200, [KB.Y, KB.W, KB.RED], 4);
                          kbBurst(c, 540, 1020, u, 3.71, 12, 320, [KB.Y, KB.W, KB.RED], 5); },   // "भूलते!"
       proof: { key: 'hop', at: 5.05, len: 3.6, label: 'ASLI · AMERICAN CROW', credit: '', focus: [0.5, 0.45], zoom: 1.3,
                notes: [{ x: 0.5, y: 0.4, r: 0.14, at: 1.5, text: 'YE CHEHRE YAAD RAKHTA HAI', tx: 0.5, ty: 1.1 }] } },   // "असली" (u 6.62)
  2: { bg: 'sky', hero: { emoji: '🎭', anim: 'pulse' }, hero2: { emoji: '🐦‍⬛', at: 's2', anim: 'shake' },
       labels: [{ text: '2006 · UNIVERSITY OF WASHINGTON', at: 0.2, until: 's2' }, { text: 'PAKDA · CHHALLA · CHHODA', at: 's2+0.2', fill: KB.Y }],
       draw: (c, u, t) => { r16Pop(c, '😱', 820, 760, 80, u, t, 4.32, 6.2); },       // "डरावना"
       ui: (c, u, t) => { kbBurst(c, 820, 760, u, 4.32, 8, 160, [KB.Y, KB.W, KB.RED], 6);
                          if (u >= 10.47) { kbStamp(c, 'CHHOD DIYA!', 540, 1230, u, 10.47, KB.RED, 64, -0.06); kbBurst(c, 540, 1230, u, 10.5, 12, 260, [KB.Y, KB.W, KB.RED], 7); } },   // "छोड़ दिया"
       proof: { key: 'eye', at: 7.3, len: 'end', label: 'ASLI KAUWA', credit: 'Ianaré Sévi · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.62], zoom: 1.5,
                notes: [{ x: 0.66, y: 0.24, r: 0.07, at: 0.6, text: 'PAKDA!', tx: 0.3, ty: 0.12 },                        // "पकड़ा" (u 7.97)
                        { x: 0.48, y: 0.66, r: 0.16, at: 2.2, shape: 'box', text: 'CHHALLA PAIR PE LAGTA HAI', tx: 0.5, ty: 0.95 }] } },   // "छल्ला" (u 9.51)
  3: { bg: 'yellow', hero: { emoji: ['🐦‍⬛', '😱'], anim: 'shake' }, hero2: { emoji: '😴', at: 6.03, anim: 'bob' },   // "दूसरा"
       labels: [{ text: 'MASK WALE PE HAMLA!', at: 0.2, until: 's2', fill: KB.Y }],
       draw: (c, u, t) => { r16Pop(c, '💤', 800, 780, 80, u, t, 7.57); },             // "ध्यान"
       ui: (c, u, t) => { kbBurst(c, 800, 780, u, 7.57, 8, 160, [KB.Y, KB.W, KB.RED], 8); if (u >= 8.25) kbLabel(c, 'BAS IGNORE!', 1230, u, 8.25, { size: 50, fill: KB.Y }); },   // "नहीं"
       stamp: { text: 'DOOSRA MASK? IGNORE!', at: 6.47, y: 640, size: 70 },          // "मास्क?"
       proof: { key: 'mob', at: 2.45, len: 3.6, label: 'ASLI · KAUWON KA HAMLA', credit: '', focus: [0.5, 0.5], zoom: 1.25,
                notes: [{ x: 0.5, y: 0.5, r: 0.2, at: 1.2, text: 'YAHAN NISHANA: EK BAAZ', tx: 0.5, ty: 1.1 }] } },   // "चिल्लाते" (u 4.65)
  4: { bg: 'night', hero: { emoji: '⏳', anim: 'pulse' }, counter: { to: 7, unit: 'SAAL BAAD BHI', at: 0.4, dur: 1.2, col: KB.Y },
       stamp: { text: 'TAB PAIDA BHI NAHI HUE THE!', at: 's2+0.1', y: 470, size: 62 }, kya: 's3' },
  5: { bg: 'sky', proof: { key: 'call', at: 0.3, len: 's2', label: 'ASLI · KAUWA AWAAZ LAGATA HUA', credit: '', focus: [0.5, 0.45], zoom: 1.3,
       notes: [{ x: 0.5, y: 0.42, r: 0.15, at: 1.3, text: 'KAA-KAA!', tx: 0.5, ty: 1.08 }] },                           // "कौवे" (u 1.63)
       ui: (c, u, t) => { if (u >= 2.31 && u < 4.21) kbLabel(c, 'AAPAS MEIN BATA DETE HAIN?', 1235, u, 2.31, { size: 46, fill: KB.W });   // "आपस"
                          if (u >= 4.21 && u < 5.47) { kbLabel(c, 'KAUN KHATARNAAK HAI!', 1235, u, 4.21, { size: 50, fill: KB.Y }); kbBurst(c, 540, 1235, u, 4.25, 10, 240, [KB.Y, KB.W, KB.RED], 9); } },   // "ख़तरनाक"
       hero: { emoji: '🙃', anim: 'spin', at: 's2' }, stamp: { text: 'ULTA MASK? PHIR BHI PEHCHAANA!', at: 's2+0.3', y: 560, size: 58 } },
  6: { bg: 'yellow', hero: { emoji: '🐦‍⬛', anim: 'pulse' }, hero2: { emoji: '👀', at: 's2', anim: 'bob' },
       labels: [{ text: 'KAUWE KO PARESHAN MAT KARNA', at: 0.2, until: 's2' }], stamp: { text: '"SAALON TAK!"', at: 's2+0.3' },
       ui: (c, u, t) => { if (u >= 3.45 && u < 5.0) kbLabel(c, 'SOCH LENA...', 1235, u, 3.45, { size: 50, fill: KB.Y }); },   // "सोच"
       proof: { key: 'crow', at: 1.4, len: 3.65, label: 'ASLI KAUWA', credit: 'Charles J. Sharp · Wikimedia · CC BY-SA 4.0', focus: [0.52, 0.3], zoom: 1.7,   // "किसी कौवे"
                notes: [{ x: 0.515, y: 0.28, r: 0.08, at: 0.6, text: 'YE DEKH RAHA HAI!', tx: 0.5, ty: 0.88 }] } },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
// end card: keep it alive after the button lands (crow sticker hops in, sparkles on each hop)
{ const end0 = SHOTS[7]; SHOTS[7] = function (ctx, u, p, sh, t, post) { end0(ctx, u, p, sh, t, post); const ui0 = post.ui;
  post.ui = c => { if (ui0) ui0(c); for (const [at, x] of [[1.5, 250], [2.4, 830], [3.3, 250]]) { if (u < at || u > at + 0.9) continue; const k = kbPop(u, at, 0.3) * (1 - easeOut(map(u, at + 0.6, at + 0.9)));
      kbSticker(c, '🐦‍⬛', x, 1000 - Math.sin(map(u, at, at + 0.9) * Math.PI) * 60, 80, k, kbWiggle(t, 0.15, 6)); kbBurst(c, x, 1000, u, at, 8, 160, [KB.INK, KB.W, KB.RED], 10 + at); } }; }; }
