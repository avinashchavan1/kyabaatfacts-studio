// ===== R018 · Bijli ek jagah do baar nahi girti? (Myth or Fact?) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
// Upgrade (10 Dec 2026): real photos/clip on almost every shot, pops timed to the spoken words (timeline.json → words).
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "MYTH OR FACT?", col: '#FF4B3E' };
const PHOTOS = { l2014: 'proof_l2014.jpg', l2019: 'proof_l2019.jpg', esb: 'proof_esb.jpg', storm: 'proof_storm.jpg', l2011: 'proof_l2011.jpg' };
const CLIPS = { towers: { dir: 'clip_towers', n: 48, fps: 12 } };
function buildScenes() { return kbAutoScenes(); }
// lightning flash on a spoken word (soft white flicker over the whole frame, ~0.2 s, at most one every ~0.5 s)
function r18Flash(c, u, ats, a = 0.25) { for (const at of ats) { const d = u - at; if (d < 0 || d > 0.22) continue; const k = 1 - d / 0.22;   // one soft fade per word (photosensitivity: never a double flicker, ≤ ~1 per second)
  c.save(); c.globalAlpha = a * Math.max(0, k); c.fillStyle = '#FFFFFF'; c.fillRect(0, 0, W, H); c.restore(); } }
const VIS = {
  // hook: "kehte hain bijli EK JAGAH pe DO BAAR nahi girti... BILKUL GALAT! kuch jagahon pe har saal 20 se zyada baar"
  1: { bg: 'night', hero: { emoji: '⚡', anim: 'shake', y: 1060, size: 220 }, card: true,
       labels: [{ text: 'EK JAGAH PE...', at: 1.95, until: 's2', y: 600, fill: KB.Y }, { text: '...DO BAAR NAHI?', at: 2.6, until: 's2', y: 740 }],
       stamp: { text: 'BILKUL GALAT!', at: 4.85, y: 690, size: 76 },
       proof: { key: 'storm', at: 5.6, len: 3.95, label: 'ASLI · NASA LAUNCH PAD · 1983', credit: 'NASA · public domain', focus: [0.62, 0.7], zoom: 1.3,
                notes: [{ x: 0.62, y: 0.86, r: 0.08, at: 1.0, text: 'BIJLI!', tx: 0.85, ty: 0.55 },
                        { x: 0.42, y: 0.8, r: 0.14, at: 2.0, text: 'LAUNCH PAD 39A', tx: 0.3, ty: 0.98, shape: 'box' },
                        { x: 0.62, y: 0.22, r: 0.1, at: 2.9, text: 'TOOFAN!', tx: 0.25, ty: 0.3 }] },
       ui: (c, u) => r18Flash(c, u, [1.07, 6.72, 7.9, 8.79]) },
  // "New York ki Empire State Building... har saal ausatan 23 baar"
  2: { bg: 'night', hero: { emoji: '🏙️', anim: 'bob' },
       proof: { key: 'esb', at: 0.3, len: 4.3, label: 'ASLI · EMPIRE STATE PE BIJLI', credit: 'NOAA Photo Library · Wikimedia · public domain', focus: [0.45, 0.62], zoom: 1.35,
                notes: [{ x: 0.45, y: 0.69, r: 0.1, at: 0.6, text: 'EMPIRE STATE BUILDING', tx: 0.5, ty: 0.95, shape: 'box' },
                        { x: 0.44, y: 0.55, r: 0.05, at: 2.4, text: 'BIJLI NE CHHUA!', tx: 0.3, ty: 0.3 }] },
       labels: [{ text: 'HAR SAAL · AUSATAN', at: 4.3, fill: KB.Y }],
       counter: { to: 23, unit: 'BAAR!', at: 4.75, dur: 1.0, col: KB.Y },
       ui: (c, u) => r18Flash(c, u, [2.7, 5.76]) },
  // "lambi, nukeeli aur akeli cheezein... unchi imaaratein, tower, akele ped... baar-baar nishana"
  3: { bg: 'sky', hero: { emoji: ['🏢', '📡', '🌳'], anim: 'bob' },
       labels: [{ text: 'LAMBI', at: 0.8, until: 's2', y: 420, fill: KB.Y }, { text: 'NUKEELI', at: 1.7, until: 's2', y: 560, fill: KB.Y }, { text: 'AKELI', at: 2.75, until: 's2', y: 700, fill: KB.Y }],
       proof: { key: 'towers', at: 's2', len: 3.75, label: 'ASLI · NASA PAD 39B KE BIJLI-TOWER', credit: 'NASA · public domain', focus: [0.4, 0.3], zoom: 1.2,
                notes: [{ x: 0.4, y: 0.1, r: 0.06, at: 0.9, text: 'LAMBA + NUKEELA', tx: 0.72, ty: 0.12 },
                        { x: 0.55, y: 0.42, r: 0.06, at: 2.1, text: 'EK AUR TOWER', tx: 0.78, ty: 0.85 }] },
       stamp: { text: 'BAAR-BAAR NISHANA!', at: 8.0, y: 640, size: 72 } },
  // the reveal: NASA Pad 39B, 2014 ... and again 2019, same pad. Kya baat hai!
  4: { bg: 'night', proof: [
         { key: 'l2014', at: 0.3, len: 's2-0.1', label: 'ASLI · NASA PAD 39B · 2014', credit: 'NASA · public domain', focus: [0.5, 0.4], zoom: 1.3,
           notes: [{ x: 0.55, y: 0.8, r: 0.12, at: 0.6, text: 'LAUNCH PAD KA TOWER', tx: 0.25, ty: 0.97, shape: 'box' },
                   { x: 0.55, y: 0.35, r: 0.09, at: 1.95, text: 'TOWER PE BIJLI!', tx: 0.25, ty: 0.55 },
                   { x: 0.56, y: 0.07, r: 0.08, at: 2.75, text: '2014!', tx: 0.2, ty: 0.12 }] },
         { key: 'l2019', at: 's2', len: 's3-0.1', label: 'WAHI PAD · 2019 · PHIR SE!', credit: 'NASA · public domain', focus: [0.54, 0.45], zoom: 1.3,
           notes: [{ x: 0.54, y: 0.36, r: 0.08, at: 0.35, text: '2019 · PHIR SE!', tx: 0.25, ty: 0.15 },
                   { x: 0.55, y: 0.78, r: 0.1, at: 1.6, text: 'WAHI TOWER!', tx: 0.82, ty: 0.6, shape: 'box' },
                   { x: 0.3, y: 0.08, r: 0.08, at: 2.45, text: 'USI PAD PE!', tx: 0.2, ty: 0.4 }] }], kya: 's3',
       ui: (c, u) => r18Flash(c, u, [1.9, 3.05, 3.9, 6.65, 7.7]) },
  // Roy Sullivan: 7 times by Guinness's count, survived; then the safety line
  5: { bg: 'yellow', hero: { emoji: '🧍', anim: 'shake', size: 200, y: 1080 }, hero2: { emoji: '⛈️', at: 's2', anim: 'bob' },
       labels: [{ text: 'ROY SULLIVAN', at: 1.1, until: 2.1 }, { text: 'GUINNESS RECORD', at: 2.1, until: 7.1 }, { text: 'TOOFAN MEIN...', at: 8.55, y: 410 }],
       counter: { to: 7, unit: 'BAAR!', at: 3.9, dur: 0.8, y: 700, until: 's2' },
       stamp: [{ text: 'HAR BAAR BACH GAYE!', at: 7.1, until: 's2', y: 470, size: 66 },
               { text: 'UNCHI JAGAH SE DOOR!', at: 9.45, y: 650, size: 60, col: KB.INK },
               { text: 'AKELE PED SE DOOR!', at: 10.65, y: 790, size: 60, rot: 0.06 }],
       ui: (c, u) => { kbBurst(c, 540, 1080, u, 11.85, 12, 320, [KB.RED, KB.W, KB.INK], 55); r18Flash(c, u, [8.61]); } },
  // loop: "agli baar koi bole bijli ek jagah do baar nahi girti... bolna: Empire State Building se poochho!"
  6: { bg: 'night', hero: { emoji: '⚡', anim: 'pulse' }, hero2: { emoji: '🏙️', at: 's2', anim: 'shake' },
       labels: [{ text: 'DO BAAR NAHI GIRTI?', at: 0.2, until: 1.4 }],
       proof: { key: 'l2011', at: 1.4, len: 3.6, label: 'WAHI PAD 39B · 2011 MEIN BHI!', credit: 'NASA · public domain', focus: [0.35, 0.4], zoom: 1.3,
                notes: [{ x: 0.33, y: 0.37, r: 0.08, at: 1.0, text: 'TOWER PE BIJLI', tx: 0.62, ty: 0.2 },
                        { x: 0.33, y: 0.68, r: 0.1, at: 1.8, text: '2011 · 2014 · 2019!', tx: 0.6, ty: 0.85, shape: 'box' }] },
       stamp: { text: '"EMPIRE STATE SE POOCHO!"', at: 5.7 },
       ui: (c, u) => r18Flash(c, u, [1.43, 2.8, 3.95]) },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
// end card: sparkle bursts + soft flashes on "follow karo" so the last seconds never sit still
(() => { const base = SHOTS[7]; SHOTS[7] = function (ctx, u, p, sh, t, post) { base(ctx, u, p, sh, t, post); const ui0 = post.ui;
  post.ui = c => { if (ui0) ui0(c); for (const [at, s] of [[1.9, 71], [2.45, 72], [3.3, 73], [3.9, 74]]) kbBurst(c, 540, 1140, u, at, 12, 380, [KB.RED, KB.INK, KB.W], s); r18Flash(c, u, [1.9, 2.45, 3.4], 0.35); }; }; })();
