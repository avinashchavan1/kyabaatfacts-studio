// ===== R022 · Mawsynram: duniya ki sabse geeli jagah (Duniya Ke Record) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
// Motion upgrade (10 Dec 2026): every beat lands on a SPOKEN WORD ('w:<word>' = the time the narrator says it, from timeline words
// written by build_voice.py; resolved in buildScenes). Real visuals on almost every shot; notes/rings/labels point at what matters.
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "DUNIYA KE RECORD", col: '#B8860B' };
const PHOTOS = { hills: 'proof_hills.jpg', mawsyn: 'proof_mawsyn.jpg', space: 'proof_space.jpg', falls: 'proof_falls.jpg', forest: 'proof_forest.jpg', knup: 'proof_knup.jpg' };
const CLIPS = { monsoon: { dir: 'clip_monsoon', n: 72, fps: 12 }, storm: { dir: 'clip_storm', n: 46, fps: 12 }, paddy: { dir: 'clip_paddy', n: 53, fps: 12 } };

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
  if (Array.isArray(o)) return o.forEach(x => resolveWords(id, x));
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
// shot 1: a rain gauge that fills 0 → 12 METER on "baarah meter"
function gauge(c, u, a, e, until) {
  if (u < a - 0.02 || u >= until) return;
  const q = Math.min(kbPop(u, a, 0.4), 1.15), k = easeOut(map(u, a + 0.15, e)), x = 196, top = 700, bot = 1290, hgt = bot - top;
  c.save(); c.translate(x, (top + bot) / 2); c.scale(q, q); c.translate(-x, -(top + bot) / 2);
  c.fillStyle = KB.INK; c.beginPath(); c.roundRect(x - 44 + 10, top + 10, 88, hgt, 44); c.fill();
  c.fillStyle = KB.W; c.strokeStyle = KB.INK; c.lineWidth = 8; c.beginPath(); c.roundRect(x - 44, top, 88, hgt, 44); c.fill();
  c.save(); c.beginPath(); c.roundRect(x - 40, top + 4, 80, hgt - 8, 40); c.clip();
  const lvl = bot - 6 - (hgt - 12) * k; c.fillStyle = '#2E86DE'; c.beginPath(); c.moveTo(x - 50, bot);
  for (let px = -50; px <= 50; px += 5) c.lineTo(x + px, lvl + Math.sin(px * 0.12 + u * 9) * 7); c.lineTo(x + 50, bot); c.closePath(); c.fill(); c.restore();
  c.beginPath(); c.roundRect(x - 44, top, 88, hgt, 44); c.stroke();
  c.strokeStyle = KB.INK; c.lineWidth = 4; for (let i = 1; i < 12; i++) { const y = bot - 6 - (hgt - 12) * i / 12; c.beginPath(); c.moveTo(x - 44, y); c.lineTo(x - (i % 3 ? 26 : 12), y); c.stroke(); }
  c.restore();
  const n = Math.round(12 * k), land = u > e ? 1 + 0.18 * Math.max(0, 1 - (u - e) / 0.3) : 1;
  c.save(); c.translate(x + 6, top - 52); c.scale(q * land, q * land); text(c, `${n} M`, 0, 0, { size: 64, weight: 900, color: KB.Y, stroke: 12, strokeCol: KB.INK, shadow: 0 }); c.restore();
  kbBurst(c, x, top - 60, u, e, 12, 220, [KB.Y, KB.W, KB.RED], 4);
}
// shot 2: water rises over the building sticker and the floors tick off 1-2-3-4
function flood(c, u, a, e, until) {
  if (u < a || u >= until) return;
  const k = ease(u, a, e), cx = 540, cy = 1020, R = 262, lvl = cy + R - 2 * R * 0.95 * k;
  c.save(); c.beginPath(); c.arc(cx, cy, R - 6, 0, Math.PI * 2); c.clip();
  c.fillStyle = 'rgba(46,134,222,0.78)'; c.beginPath(); c.moveTo(cx - R, cy + R);
  for (let px = -R; px <= R; px += 8) c.lineTo(cx + px, lvl + Math.sin(px * 0.04 + u * 7) * 12); c.lineTo(cx + R, cy + R); c.closePath(); c.fill();
  c.restore();
  for (let f = 1; f <= 4; f++) { const at = a + (e - a) * f / 4 - 0.15, yf = cy + R - 2 * R * 0.95 * f / 4;
    if (u < at) continue; const q = Math.min(kbPop(u, at), 1.2); c.save(); c.translate(215, yf); c.scale(q, q);
    c.fillStyle = KB.INK; c.beginPath(); c.arc(6, 6, 40, 0, Math.PI * 2); c.fill(); c.fillStyle = f === 4 ? KB.RED : KB.Y; c.strokeStyle = KB.INK; c.lineWidth = 6; c.beginPath(); c.arc(0, 0, 40, 0, Math.PI * 2); c.fill(); c.stroke();
    c.restore(); text(c, String(f), 215, yf + 16, { size: 46 * q, weight: 900, color: f === 4 ? KB.W : KB.INK, stroke: 0, shadow: 0 });
    kbBurst(c, 215, yf, u, at, 6, 110, [KB.Y, KB.W], f); }
}
// shot 5: an umbrella that gets crossed out on "chhaata nahi"
function noUmbrella(c, u, t, a, x0, until) {
  if (u < a || u >= until) return;
  const q = Math.min(kbPop(u, a), 1.2), out = 1 - easeOut(map(u, until - 0.2, until));
  kbSticker(c, '☂️', 540, 1000 + Math.sin(t * 2.2) * 12, 220, q * out, kbWiggle(t, 0.06, 4));
  const k = easeOut(map(u, x0, x0 + 0.3)); if (k <= 0) return;
  c.save(); c.globalAlpha = out; c.lineCap = 'round';
  for (const [col, w] of [[KB.INK, 64], [KB.RED, 44]]) { c.strokeStyle = col; c.lineWidth = w; c.beginPath(); c.moveTo(360, 820); c.lineTo(360 + 360 * k, 820 + 360 * k); c.stroke();
    if (k > 0.5) { const k2 = (k - 0.5) * 2; c.beginPath(); c.moveTo(720, 820); c.lineTo(720 - 360 * k2, 820 + 360 * k2); c.stroke(); } }
  c.restore(); kbBurst(c, 540, 1000, u, x0 + 0.25, 12, 300, [KB.RED, KB.Y, KB.W], 5);
}

const VIS = {
  1: { bg: 'sky', hero: { emoji: '🌧️', anim: 'bob' }, card: true,
       chips: [{ text: 'BHARAT KA EK GAANV 📍', at: 'w:गाँव', until: 'w:साल', y: 680 }, { text: 'SAAL BHAR MEIN...', at: 'w:साल', until: 'w:बारह', y: 680, rot: 0.03 }],
       fx: (c, u, t, sh, v) => gauge(c, u, v.T.baarah, v.T.baarish + 0.3, kbT('s2', sh) + 0.25),
       T: { baarah: 'w:बारह', baarish: 'w:बारिश' },
       proof: { key: 'mawsyn', at: 's2', len: 3.7, label: 'ASLI · MAWSYNRAM', credit: 'Donvikro · Wikimedia · CC BY-SA 4.0', focus: [0.3, 0.5], zoom: 1.45,
                notes: [{ x: 0.25, y: 0.58, r: 0.07, at: 'w:मॉसिनराम', text: 'PAHAADI PAR IMAARAT', tx: 0.27, ty: 0.82 }, { x: 0.6, y: 0.28, r: 0.16, at: 'w:मेघालय', text: 'KAALE BAADAL!', tx: 0.66, ty: 0.06 }, { x: 0.5, y: 0.66, r: 0.45, shape: 'box', at: 'w:में#3', text: 'MEGHALAYA, BHARAT', tx: 0.7, ty: 0.97 }] } },
  2: { bg: 'sky', hero: { emoji: '☔', anim: 'shake' }, counter: { to: 11872, unit: 'MM / SAAL', at: 4.5, dur: 1.4, y: 650, until: 's2', col: KB.Y },
       labels: [{ text: 'WMO RECORD', at: 4.4, until: 's2' }],
       proof: { key: 'space', at: 0.3, len: 3.9, label: 'MAWSYNRAM · AASMAAN SE (NASA)', credit: 'NASA/METI/AIST · public domain', focus: [0.57, 0.37], zoom: 1.8,
                notes: [{ x: 0.57, y: 0.37, r: 0.09, at: 'w:रिकॉर्ड', text: 'YEH RAHA GAANV!', tx: 0.6, ty: 0.84 }, { x: 0.57, y: 0.37, r: 0.2, shape: 'box', at: 'w:औसत', text: 'WMO: 1941-1979 AUSAT', tx: 0.42, ty: 0.08 }] },
       hero2: { emoji: '🏢', at: 's2', anim: 'bob' },
       chips: [{ text: '= LAGBHAG 12 METER!', at: 'w:मिलीमीटर', until: 's2', y: 790, rot: 0.04 }, { text: 'AGAR PAANI NA BAHE...', at: 'w:पानी', until: 'w:चार', y: 640 }],
       stamp: { text: '4 MANZIL DOOB JAAYE!', at: 'w:चार', y: 560, size: 70 },
       fx: (c, u, t, sh, v) => flood(c, u, v.T.bahe, v.T.doob + 0.3, sh.dur),
       T: { bahe: 'w:बहे', doob: 'w:डूब' } },
  3: { bg: 'sea', hero: { emoji: ['🌊', '💨', '⛰️'], anim: 'bob' }, labels: [{ text: 'BAY OF BENGAL KI NAM HAWA', at: 0.2, until: 's2', size: 46 }],
       proof: [{ key: 'monsoon', at: 0.3, len: 4.2, label: 'NASA · MONSOON KE BAADAL', credit: 'NASA GPM · public domain', focus: [0.45, 0.42], zoom: 1.45,
                 notes: [{ x: 0.43, y: 0.48, r: 0.08, at: 'w:खाड़ी', text: 'BAY OF BENGAL', tx: 0.25, ty: 0.9 }, { x: 0.44, y: 0.42, r: 0.05, at: 'w:नम', text: 'NAM HAWA', tx: 0.72, ty: 0.72 }, { x: 0.47, y: 0.36, r: 0.04, at: 'w:खासी', text: 'KHASI HILLS', tx: 0.7, ty: 0.12 }] },
              { key: 'hills', at: 4.5, len: 'end', label: 'ASLI PHOTO · KHASI HILLS', credit: 'Rajesh Dutta · Wikimedia · CC BY 2.0', focus: [0.6, 0.45], zoom: 1.5,
                notes: [{ x: 0.25, y: 0.55, r: 0.1, at: 'w:टकराती', text: 'PAHAAD SE TAKKAR', tx: 0.24, ty: 0.76 }, { x: 0.62, y: 0.55, r: 0.14, at: 'w:उठती', text: 'BAADAL UPAR UTHE', tx: 0.68, ty: 0.92 }, { x: 0.55, y: 0.22, r: 0.24, shape: 'box', at: 'w:बरस', text: 'YAHIN BARAS JAATE!', tx: 0.5, ty: 0.06 }] }] },
  4: { bg: 'night', hero: { emoji: '⛈️', anim: 'shake' }, labels: [{ text: '17 JUNE 2022', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { to: 1003, unit: 'MM · 24 GHANTE', at: 0.9, dur: 1.3, until: 's2', col: KB.Y },
       proof: { key: 'storm', at: 's2', len: 's3', label: 'BHAARI BAARISH · NASA (MILTA-JULTA)', credit: 'NASA · public domain', focus: [0.5, 0.35], zoom: 1.3,
                notes: [{ x: 0.5, y: 0.42, r: 0.22, shape: 'box', at: 0.6, text: 'BAARISH KI DEEWAAR', tx: 0.5, ty: 0.18 }, { x: 0.3, y: 0.5, r: 0.1, at: 'w:बारिश#1', text: 'BAARISH HI BAARISH', tx: 0.3, ty: 0.64 }] },
       chips: [{ text: 'SIRF 24 GHANTE ⏱️', at: 'w:घंटे', until: 'w:मीटर', y: 1010, rot: 0.03 }, { text: '1 METER SE ZYADA!', at: 'w:मीटर', until: 's3', y: 1010, fill: KB.RED, ink: KB.W, size: 60 }],
       kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🛡️', at: 'w:नुप', anim: 'bob' }, labels: [{ text: 'CHHAATA? NAHI!', at: 'w:छाता', until: 'w:नुप', fill: KB.Y }],
       fx: (c, u, t, sh, v) => noUmbrella(c, u, t, 0.15, v.T.nahi, v.T.knup + 0.2),
       T: { nahi: 'w:नहीं', knup: 'w:नुप' },
       proof: [{ key: 'knup', at: 'w:नुप', len: 'w:हाथ', label: 'ASLI · KNUP, SOHRA', credit: 'Wann Majaw · Wikimedia · CC0', focus: [0.55, 0.55], zoom: 1.4,
                 notes: [{ x: 0.554, y: 0.45, r: 0.1, at: 'w:बाँस', text: 'BAANS!', tx: 0.3, ty: 0.12 }, { x: 0.554, y: 0.56, r: 0.16, shape: 'box', at: 'w:पीठ', text: 'PEETH DHAK LI!', tx: 0.7, ty: 0.92 }] },
               { key: 'paddy', at: 'w:हाथ', len: 3.65, label: 'MONSOON MEIN KHET · NASA (MILTA-JULTA)', credit: 'NASA · public domain', focus: [0.5, 0.7], zoom: 1.3,
                 notes: [{ x: 0.5, y: 0.75, r: 0.3, shape: 'box', at: 'w:खेत', text: 'KHET KA KAAM CHAALU!', tx: 0.5, ty: 0.12 }] }],
       chips: [{ text: 'KNUP = BAANS KA KAVACH', at: 'w:कवच', until: 'w:हाथ', y: 1010, size: 46 }, { text: 'HAATH KHAALI! 🙌', at: 'w:खाली', until: 'end', y: 1010, fill: KB.RED, ink: KB.W }] },
  6: { bg: 'sky', hero: { emoji: '🏆', anim: 'pulse' }, labels: [{ text: 'CHERRAPUNJI BHI DAAVEDAAR', at: 0.2, until: 's2' }],
       proof: [{ key: 'forest', at: 0.3, len: 's2', label: 'CHERRAPUNJI KE JUNGLE', credit: 'Ashwin Kumar · Wikimedia · CC BY-SA 2.0', focus: [0.45, 0.4], zoom: 1.35,
                 notes: [{ x: 0.42, y: 0.34, r: 0.14, at: 'w:चेरापूंजी', text: 'JADON KA PUL!', tx: 0.3, ty: 0.85 }, { x: 0.5, y: 0.5, r: 0.42, shape: 'box', at: 'w:ख़िताब', text: 'KHITAAB KA DAAVEDAAR!', tx: 0.5, ty: 0.06 }, { x: 0.55, y: 0.85, r: 0.1, at: 'w:दावेदार', text: 'SOHRA = CHERRAPUNJI', tx: 0.32, ty: 0.66 }] },
               { key: 'falls', at: 's2', len: 3.6, label: 'KHASI HILLS · BAARISH KA PAANI', credit: 'Vikas Talwar · Wikimedia · CC BY-SA 4.0', focus: [0.79, 0.65], zoom: 1.5,
                 notes: [{ x: 0.79, y: 0.68, r: 0.08, at: 'w:बारिश', text: 'PAHAAD SE GIRTA PAANI', tx: 0.42, ty: 0.92 }, { x: 0.6, y: 0.42, r: 0.25, shape: 'box', at: 'w:याद', text: 'KHASI HILLS', tx: 0.35, ty: 0.08 }] }],
       chips: [{ text: '12 METER HAR SAAL!', at: 'w:बारह', until: 'w:झेलते', y: 1010, rot: -0.04 }, { text: 'JHELTE HAIN! 😅', at: 'w:झेलते', y: 1010, rot: 0.04 }],
       hero2: { emoji: '🌧️', at: 's2', anim: 'shake' }, stamp: { text: 'MAWSYNRAM WAALE...', at: 'w:मॉसिनराम+0.3', y: 640, size: 72 } },
  7: { cta: true },
};
for (const v of Object.values(VIS)) if (v.chips || v.fx) v.ui = (c, u, t, sh) => { if (v.fx) v.fx(c, u, t, sh, v); for (const ch of v.chips || []) chip(c, { ...ch, until: typeof ch.until === 'string' ? kbT(ch.until, sh, 1e9) : ch.until }, u); };
const SHOTS = kbAuto(VIS);
// end card: raindrops sweep down the sides and the button gets a ring pulse on "follow karo"
{ const _end = SHOTS[7];
  SHOTS[7] = function (ctx, u, p, sh, t, post) {
    _end(ctx, u, p, sh, t, post); const ui = post.ui, fol = wordU(7, 'w:फ़ॉलो'), karo = wordU(7, 'w:करो!');
    post.ui = c => { if (ui) ui(c);
      [0.5, 1.3, fol - 0.1, karo, karo + 0.8].forEach((a, j) => { const d = u - a; if (d < 0 || d > 1.0) return; const x = j % 2 ? 860 : 210, y = lerp(-120, 2040, easeIn(d / 1.0));
        kbSticker(c, '💧', x + Math.sin(d * 6) * 20, y, 90, 1, Math.sin(d * 5) * 0.2); });
      for (const a of [fol, karo]) { const d = u - a; if (d < 0 || d > 0.7) continue; const k = easeOut(d / 0.7);
        c.save(); c.globalAlpha = 1 - k; c.strokeStyle = KB.RED; c.lineWidth = 22 * (1 - k) + 4; c.beginPath(); c.roundRect(540 - 240 - 160 * k, 1145 - 62 - 90 * k, 480 + 320 * k, 124 + 180 * k, 62 + 90 * k); c.stroke(); c.restore();
        kbBurst(c, 540, 1145, u, a, 14, 380, [KB.RED, KB.INK, KB.W], 3); }
    };
  };
}
