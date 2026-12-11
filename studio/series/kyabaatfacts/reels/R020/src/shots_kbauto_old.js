// ===== R020 · Hichki kyun aati hai? (Sharir Ka Sach) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
// Motion upgrade (10 Dec 2026): every beat lands on a SPOKEN WORD ('w:<word>' = the time the narrator says it, from timeline words
// written by build_voice.py; resolved in buildScenes). Real visuals on almost every shot; notes/rings/labels point at what matters.
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "SHARIR KA SACH", col: '#D6336C' };
const PHOTOS = { soda: 'proof_soda.jpg', pig: 'proof_pig.jpg', gray: 'proof_gray.jpg', steth: 'proof_steth.jpg' };
const CLIPS = { breath: { dir: 'clip_breath', n: 30, fps: 12 }, strobo: { dir: 'clip_strobo', n: 48, fps: 12 },};

// ---------- word-exact timing ----------
// 'w:<word>' / 'w:<word>#2' (2nd time) / 'w:<word>+0.3' → seconds into the shot when the narrator starts that word
const _wn = s => s.replace(/[^\p{L}\p{M}\p{N}]/gu, '');
function wordU(id, tok) {
  const m = String(tok).match(/^w:([^#+]+?)(?:#(\d+))?([+-][\d.]+)?$/u); const s = TL.shots.find(x => x.id === +id); if (!m || !s) return 0;
  const hits = (s.words || []).filter(w => _wn(w.w) === _wn(m[1])), k = +(m[2] || 1), off = m[3] ? parseFloat(m[3]) : 0;
  if (hits.length < k) { console.log('WORD NOT FOUND', id, tok); return 0.3 + off; }
  return s.vStart - s.start + hits[k - 1].t + off;
}
function resolveWords(id, o) {
  if (Array.isArray(o)) return o.forEach((x, i) => { if (typeof x === 'string' && x.startsWith('w:')) o[i] = wordU(id, x); else resolveWords(id, x); });
  if (!o || typeof o !== 'object') return;
  if (o.key && (o.notes || o.at !== undefined)) {   // a proof slot: note times are seconds after the photo appears; len may be an end word
    const isW = v => typeof v === 'string' && v.startsWith('w:');
    if (isW(o.at)) o.at = wordU(id, o.at);
    if (isW(o.len)) o.len = wordU(id, o.len) - o.at;
    for (const n of o.notes || []) if (isW(n.at)) n.at = Math.max(0.35, wordU(id, n.at) - o.at);
  }
  for (const k of Object.keys(o)) { const v = o[k]; if (typeof v === 'string' && v.startsWith('w:')) o[k] = wordU(id, v); else if (v && typeof v === 'object') resolveWords(id, v); }
}
function buildScenes() { for (const id of Object.keys(VIS)) resolveWords(id, VIS[id]); return kbAutoScenes(); }

// ---------- small motion pieces (drawn on top, inside the safe zone) ----------
// a yellow sticker chip that pops in on a word (with a star burst) and leaves at `until`
function chip(c, ch, u) {
  if (u < ch.at || u >= (ch.until ?? 1e9)) return;
  const q = kbPop(u, ch.at), out = ch.until ? 1 - easeOut(map(u, ch.until - 0.2, ch.until)) : 1, s = Math.min(q, 1.2) * out; if (s <= 0) return;
  const size = ch.size ?? 52; c.save(); c.font = `900 ${size}px Montserrat`; const tw = Math.min(c.measureText(ch.text).width + 60, 640);
  c.translate(ch.x ?? 540, ch.y ?? 680); c.rotate((ch.rot ?? -0.03) + kbWiggle(u, 0.012, 3)); c.scale(s, s);
  c.fillStyle = KB.INK; c.beginPath(); c.roundRect(-tw / 2 + 10, -size * 0.75 + 10, tw, size * 1.5, size * 0.75); c.fill();
  c.fillStyle = ch.fill ?? KB.Y; c.strokeStyle = KB.INK; c.lineWidth = 8; c.beginPath(); c.roundRect(-tw / 2, -size * 0.75, tw, size * 1.5, size * 0.75); c.fill(); c.stroke();
  c.restore();
  textFit(c, ch.text, ch.x ?? 540, (ch.y ?? 680) + size * 0.36 + (1 - Math.min(q, 1)) * 10, { size, weight: 900, color: ch.ink ?? KB.INK, alpha: Math.min(1, s), stroke: 0, shadow: 0 }, 600);
  kbBurst(c, ch.x ?? 540, ch.y ?? 680, u, ch.at + 0.05, 10, 230, [KB.Y, KB.W, KB.RED], (ch.y ?? 1) % 7);
}
// a "HIC!" speech bubble that pops out on a word, floats up and fades (the reel's running gag: every hiccup is a jolt)
function hic(c, u, a, x, y, j = 0, size = 58) {
  const d = u - a; if (d < 0 || d > 1.0) return;
  const q = Math.min(kbPop(u, a, 0.25), 1.2), fade = 1 - easeOut(map(d, 0.7, 1.0)), yy = y - 70 * easeOut(d / 1.0), rot = (j % 2 ? 0.12 : -0.12) + Math.sin(d * 18) * 0.05 * (1 - d);
  c.save(); c.globalAlpha = fade; c.translate(x, yy); c.rotate(rot); c.scale(q, q);
  c.font = `900 ${size}px Montserrat`; const tw = c.measureText('HIC!').width + 48, h = size * 1.45, tail = j % 2 ? 1 : -1;
  const bubble = () => { c.beginPath(); c.roundRect(-tw / 2, -h / 2, tw, h, h / 2); c.moveTo(tail * tw * 0.12, h / 2 - 2); c.lineTo(tail * tw * 0.32, h / 2 + 30); c.lineTo(tail * tw * 0.3, h / 2 - 2); };
  c.save(); c.translate(8, 8); c.fillStyle = KB.INK; bubble(); c.fill(); c.restore();
  c.fillStyle = KB.W; c.strokeStyle = KB.INK; c.lineWidth = 7; bubble(); c.fill(); c.stroke();
  c.fillStyle = KB.RED; c.textAlign = 'center'; c.fillText('HIC!', 0, size * 0.36);
  c.restore();
  kbBurst(c, x, y, u, a, 7, 130, [KB.Y, KB.RED, KB.W], j + 2);
}
// shot 5: the years tick 1922 → 1990 on the spoken dates, then land with a burst
function years(c, u, a, e, until) {
  if (u < a || u >= until) return;
  const q = Math.min(kbPop(u, a), 1.15), k = easeOut(map(u, a + 0.1, e)), n = Math.round(1922 + 68 * k), land = u > e ? 1 + 0.15 * Math.max(0, 1 - (u - e) / 0.3) : 1;
  c.save(); c.translate(540, 640); c.scale(q * land, q * land);
  kbPanel(c, -330, -80, 660, 160, KB.W, 40, 12);
  textFit(c, `1922 → ${n}`, 0, 30, { size: 92, weight: 900, color: k >= 1 ? KB.RED : KB.INK, stroke: 0, shadow: 0 }, 600);
  c.restore();
  kbBurst(c, 540, 640, u, e, 12, 300, [KB.Y, KB.W, KB.RED], 6);
}
// hiccup jolts on the hero: a quick shake each time a "HIC!" lands
function jolts(ctx, u, list) { for (const a of list) kbShake(ctx, u, a, 14, 0.25); }

const VIS = {
  1: { bg: 'yellow', hero: { emoji: '😮', anim: 'shake' }, card: true,
       counter: { to: 68, unit: 'SAAL!', at: 'w:अड़सठ', dur: 1.2, y: 690, until: 's2' },
       chips: [{ text: 'LAGAATAAR! 😵', at: 'w:लगातार', until: 's2', y: 560, rot: 0.04 }, { text: 'KYUN? 🤔', at: 'w:क्यों', y: 690, fill: KB.RED, ink: KB.W, size: 60 }],
       hics: [{ at: 'w:हिचकी', x: 270, y: 930 }, { at: 'w:रही!', x: 810, y: 900 }, { at: 'w:हिचकी#2', x: 260, y: 1000 }, { at: 'w:आती#2', x: 820, y: 960 }, { at: 'w:है?', x: 280, y: 920 }] },
  2: { bg: 'sky', hero: { emoji: '🫁', anim: 'pulse' },
       proof: [{ key: 'gray', at: 'w:फेफड़ों', len: 'w:हर', label: "ASLI · DIAPHRAGM (GRAY'S ANATOMY)", credit: 'Henry Vandyke Carter · Wikimedia · Public domain', focus: [0.5, 0.35], zoom: 1.3,
                 notes: [{ x: 0.5, y: 0.5, r: 0.45, shape: 'box', at: 'w:बड़ी', text: 'BADI SI MAANSPESHI', tx: 0.5, ty: 1.08 }, { x: 0.5, y: 0.3, r: 0.16, at: 'w:डायफ्राम', text: 'DIAPHRAGM!', tx: 0.5, ty: -0.1 }] },
               { key: 'breath', at: 'w:हर', len: 3.6, label: 'ANIMATION · HAR SAANS MEIN', credit: 'User:Girabbit85 · Wikimedia · CC0', focus: [0.5, 0.55], zoom: 1.2,
                 notes: [{ x: 0.5, y: 0.4, r: 0.22, at: 'w:साँस', text: 'FEFDE', tx: 0.5, ty: -0.08 }, { x: 0.5, y: 0.66, r: 0.3, shape: 'box', at: 'w:ऊपर-नीचे', text: 'DIAPHRAGM: UPAR-NEECHE!', tx: 0.5, ty: 1.08 }] }] },
  3: { bg: 'yellow', hero: { emoji: '💨', anim: 'fly' }, hero2: { emoji: '🗣️', at: 's2', anim: 'shake' },
       labels: [{ text: 'JHATKA!', at: 'w:झटके', until: 's2', fill: KB.Y }],
       chips: [{ text: 'SIKUDTI HAI! 💥', at: 'w:सिकुड़ती', until: 'w:हवा', y: 690 }, { text: 'HAWA TEZI SE ANDAR 💨', at: 'w:हवा', until: 's2', y: 690, rot: 0.03 }],
       proof: { key: 'strobo', at: 'w:और', len: 3.6, label: 'ASLI · AAWAZ KI DORIYAN (VOCAL CORDS)', credit: 'James P. Thomas · Wikimedia · CC BY 3.0', focus: [0.5, 0.6], zoom: 1.35,
                notes: [{ x: 0.5, y: 0.62, r: 0.12, at: 'w:डोरियाँ', text: 'VOCAL CORDS', tx: 0.5, ty: -0.1 }, { x: 0.5, y: 0.62, r: 0.2, shape: 'box', at: 'w:बंद', text: 'YAHI BAND HOTI HAIN!', tx: 0.5, ty: 1.08 }] },
       stamp: { text: 'HIC!', at: 'w:हिक!', y: 640, size: 140 },
       hics: [{ at: 'w:झटके', x: 790, y: 900 }, { at: 'w:यही', x: 270, y: 940 }] },
  4: { bg: 'sky', hero: { emoji: ['🍛', '🥤', '🥶'], anim: 'bob', y: 1110 }, labels: [{ text: 'JHATKA KYUN?', at: 0.2, until: 's2' }],
       list: { items: ['ZYADA KHANA', 'COLD DRINK', 'HAWA NIGALNA', 'THANDA-GARAM', 'EXCITEMENT'], times: ['w:खाना', 'w:कोल्ड', 'w:हवा', 'w:ठंडा-गरम', 'w:एक्साइटमेंट'], y: 380 },
       proof: { key: 'soda', at: 'w:कोल्ड', len: 3.6, label: 'BUBBLES = HAWA', credit: 'Andrew The Professor · Flickr · CC BY 2.0', focus: [0.45, 0.6], zoom: 1.45,
                notes: [{ x: 0.45, y: 0.62, r: 0.1, at: 'w:ड्रिंक', text: 'GAS KE BULBULE', tx: 0.5, ty: -0.1 }, { x: 0.5, y: 0.75, r: 0.38, shape: 'box', at: 'w:निगलना', text: 'FIZZ = GAS', tx: 0.5, ty: 1.08 }] },
       stamp: { text: 'BAS ITNA KAAFI!', at: 'w:बस', y: 1010, size: 72 },
       hics: [{ at: 'w:आता', x: 800, y: 640 }, { at: 'w:काफ़ी', x: 270, y: 1200 }, { at: 'w:है#2', x: 810, y: 1180 }] },
  5: { bg: 'night', proof: { key: 'pig', at: 0.3, len: 3.6, label: '1922: SUAR TAULTE HUE SHURU HUI', credit: 'Kelly Hau Photography · Flickr · CC BY 2.0', focus: [0.55, 0.55], zoom: 1.4,
                notes: [{ x: 0.55, y: 0.55, r: 0.2, at: 'w:बाईस', text: 'YAHIN SE SHURU!', tx: 0.5, ty: -0.1 }] },
       hero: { emoji: '⏳', anim: 'pulse', y: 1080, size: 200 },
       fx: (c, u, t, sh, v) => years(c, u, 3.9, v.T.tak, kbT(v.T.s2, sh)),
       T: { tak: 'w:तक', s2: 's2' },
       chips: [{ text: 'HICHKI RUKI HI NAHI!', at: 'w:रुकी', until: 's2', y: 800, fill: KB.RED, ink: KB.W }, { text: 'ANDAAZAN · ESTIMATE', at: 'w:तैंतालीस', until: 's3', y: 820, size: 44 }],
       counter: { to: 43, unit: 'CRORE HICHKIYAN', at: 's2', dur: 1.3, col: KB.Y }, kya: 's3',
       hics: [{ at: 'w:हिचकी', x: 280, y: 900 }, { at: 'w:नहीं!', x: 800, y: 900 }, { at: 'w:हिचकियाँ', x: 290, y: 560 }] },
  6: { bg: 'yellow', hero: { emoji: '🩺', anim: 'bob' }, labels: [{ text: '48 GHANTE+ ? DOCTOR!', at: 0.2, until: 'w:डॉक्टर', fill: KB.Y }],
       counter: { to: 48, unit: 'GHANTE+', at: 'w:अड़तालीस', dur: 0.9, y: 690, until: 'w:डॉक्टर' },
       proof: { key: 'steth', at: 'w:डॉक्टर', len: 3.6, label: 'DOCTOR KO ZAROOR DIKHAO', credit: 'Stethoscopes · Wikimedia · CC BY-SA 3.0', focus: [0.45, 0.7], zoom: 1.3,
                notes: [{ x: 0.43, y: 0.82, r: 0.18, at: 'w:ज़रूर', text: '48 GHANTE+ ? DOCTOR!', tx: 0.5, ty: -0.1 }] },
       hero2: { emoji: '😮', at: 's2', anim: 'shake' },
       chips: [{ text: 'YAAD RAKHNA... 🧠', at: 'w:याद', until: 'w:अड़सठ', y: 680 }],
       stamp: { text: '"68 SAAL JHELI THI!"', at: 'w:अड़सठ' },
       hics: [{ at: 'w:किसी', x: 800, y: 880 }, { at: 'w:झेली', x: 270, y: 900 }, { at: 'w:थी!', x: 810, y: 1180 }] },
  7: { cta: true },
};
for (const v of Object.values(VIS)) if (v.chips || v.fx || v.hics) {
  v.ui = (c, u, t, sh) => { if (v.fx) v.fx(c, u, t, sh, v); for (const ch of v.chips || []) chip(c, { ...ch, until: typeof ch.until === 'string' ? kbT(ch.until, sh, 1e9) : ch.until }, u);
    (v.hics || []).forEach((h, j) => hic(c, u, h.at, h.x, h.y, j)); };
}
const SHOTS = kbAuto(VIS);
// hero jolts: shake the shot's art on every "HIC!" (wraps the kbAuto shot; the UI layer is untouched)
for (const id of Object.keys(VIS)) if (VIS[id].hics) { const S0 = SHOTS[id];
  SHOTS[id] = function (ctx, u, p, sh, t, post) { ctx.save(); jolts(ctx, u, VIS[id].hics.map(h => h.at)); S0(ctx, u, p, sh, t, post); ctx.restore(); }; }
// end card: HIC! bubbles pop around the logo and the button gets a ring pulse on "follow karo" (loop echo of the hook)
{ const _end = SHOTS[7];
  SHOTS[7] = function (ctx, u, p, sh, t, post) {
    _end(ctx, u, p, sh, t, post); const ui = post.ui, fol = wordU(7, 'w:फ़ॉलो'), karo = wordU(7, 'w:करो!');
    post.ui = c => { if (ui) ui(c);
      [[0.6, 260, 760], [1.35, 820, 720], [fol - 0.15, 250, 900], [karo + 0.5, 830, 880], [karo + 1.2, 270, 740]].forEach(([a, x, y], j) => hic(c, u, a, x, y, j, 50));
      for (const a of [fol, karo]) { const d = u - a; if (d < 0 || d > 0.7) continue; const k = easeOut(d / 0.7);
        c.save(); c.globalAlpha = 1 - k; c.strokeStyle = KB.RED; c.lineWidth = 22 * (1 - k) + 4; c.beginPath(); c.roundRect(540 - 260 - 160 * k, 1140 - 64 - 90 * k, 520 + 320 * k, 128 + 180 * k, 64 + 90 * k); c.stroke(); c.restore();
        kbBurst(c, 540, 1140, u, a, 14, 380, [KB.RED, KB.INK, KB.W], 3); }
    };
  };
}
