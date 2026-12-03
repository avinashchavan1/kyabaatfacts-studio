// ===== L01 · 10 Wonders of India Nobody Told You About (16:9 pilot) — data-driven (kbAuto, wide mapping in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (the wide frame maps this column into 16:9)
const KB_MOTION = true;                                 // motion kit
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: 'DESH KE AJOOBE', col: '#E8743B' };
const PHOTOS = { barren: 'proof_barren.jpg', vav: 'proof_vav.jpg', samrat: 'proof_samrat.jpg', pillar: 'proof_pillar.jpg', kailasa: 'proof_kailasa_top.jpg', scarp: 'proof_kailasa_scarp.jpg', loktak: 'proof_loktak.jpg', lonar: 'proof_lonar.jpg', bridge: 'proof_bridge.jpg', baori: 'proof_baori.jpg', tunga: 'proof_tunga.jpg' };
function buildScenes() { return kbAutoScenes(); }
// big countdown number sticker (drawn, top of the hero area)
function l01Num(n) { return (c, u, t) => { const q = kbPop(u, 0.05, 0.45); if (q <= 0) return; c.save(); c.translate(330, 960); c.rotate(-0.08 + Math.sin(t * 2) * 0.03); c.scale(q * 0.72, q * 0.72);
  c.fillStyle = KB.INK; c.beginPath(); c.arc(14, 18, 150, 0, Math.PI * 2); c.fill(); c.fillStyle = KB.RED; c.strokeStyle = KB.INK; c.lineWidth = 12; c.beginPath(); c.arc(0, 0, 150, 0, Math.PI * 2); c.fill(); c.stroke();
  text(c, '#' + n, 0, 62, { size: 170, weight: 900, color: KB.W, shadow: 0 }); c.restore(); }; }
const NUM = (n, extra) => ({ ...extra, draw: l01Num(n), hero: { ...(extra.hero || {}), x: 660, y: 1020, size: 170 } });
const VIS = {
  1: { bg: 'yellow', hero: { emoji: ['🗣️', '🏝️', '🛕'], anim: 'bob', y: 1040 }, card: true },
  2: { bg: 'yellow', hero: { emoji: '📚', anim: 'shake' }, labels: [{ text: 'SCHOOL BOOKS MEIN NAHI!', at: 0.2, until: 's2' }], big: { text: '10 → 1', at: 's2+0.2', y: 600, size: 150, col: KB.RED, stroke: 10 } },
  // #10 Mattur
  3: NUM(10, { bg: 'yellow', hero: { emoji: '🏡', anim: 'bob' }, card: true, proof: { key: 'tunga', at: 1.6, len: 4.2, label: 'ASLI · TUNGA NADI, SHIVAMOGGA', credit: 'Ashwatham · Wikimedia · public domain', focus: [0.5, 0.6], zoom: 1.15 } }),
  4: { bg: 'yellow', hero: { emoji: '🗣️', anim: 'pulse' }, labels: [{ text: 'GHAR KI BHASHA: SANKETHI', at: 0.2, until: 's2', fill: KB.W }], stamp: { text: '1980s: SANSKRIT SHURU!', at: 's2+0.2', y: 520, size: 80 } },
  5: { bg: 'yellow', hero: { emoji: ['🏡', '🌊', '🏡'], anim: 'bob' }, labels: [{ text: 'HOSAHALLI · NADI KE PAAR', at: 0.2, until: 's2', fill: KB.W }], stamp: { text: 'GAMAKA: GAAKAR KAHAANI', at: 's2+0.2', y: 520, size: 70 } },
  6: { bg: 'yellow', hero: { emoji: '📜', anim: 'bob' }, hero2: { emoji: '🤔', at: 's2', anim: 'shake' }, big: { text: '30+ PROFESSORS!', at: 0.4, until: 's2', y: 560, size: 100, col: KB.RED, stroke: 10 },
       stamp: { text: '"SAB BOLTE HAIN" = HAWA', at: 's2+0.2', until: 's3', y: 520, size: 70 }, kya: 's4' },
  // #9 Barren Island
  7: NUM(9, { bg: 'night', hero: { emoji: '🌋', anim: 'shake' }, card: true }),
  8: { bg: 'night', hero: { emoji: '🌋', anim: 'shake' }, labels: [{ text: 'PEHLA RECORD: 1787', at: 0.2, until: 's2', fill: KB.Y }], big: { text: '1991: ~6 MAHINE!', at: 's2+0.1', until: 's3', y: 560, size: 96, col: KB.Y, stroke: 10 },
       proof: { key: 'barren', at: 's3', len: 'end', label: 'ASLI · BARREN ISLAND', credit: 'NASA · public domain', focus: [0.45, 0.22], zoom: 1.5, notes: [{ x: 0.45, y: 0.14, r: 0.12, at: 0.6, text: 'RAAKH UTH RAHI!', tx: 0.5, ty: -0.12 }] } },
  // #8 Loktak
  9: NUM(8, { bg: 'sea', hero: { emoji: '🏝️', anim: 'bob' }, card: true }),
  10: { bg: 'sea', hero: { emoji: '🌿', anim: 'bob' }, hero2: { emoji: '🦌', at: 's2', anim: 'fly' }, proof: { key: 'loktak', at: 0.3, len: 's2', label: 'ASLI · LOKTAK, AASMAAN SE', credit: 'NASA/METI/AIST · public domain', focus: [0.42, 0.6], zoom: 1.35, notes: [{ x: 0.42, y: 0.6, r: 0.16, at: 0.5, text: 'TAIRTE PHUMDI', tx: 0.72, ty: 0.9 }] },
        big: { text: '"DANCING DEER"', at: 's2+0.4', y: 560, size: 90, col: KB.Y, stroke: 10 } },
  11: { bg: 'sea', hero: { emoji: '🦌', anim: 'bob' }, counter: { from: 0, to: 6, unit: 'HIRAN (1953)', at: 's1+0.6', dur: 1.2, until: 's2', y: 560, col: KB.Y }, stamp: { text: 'AAJ BHI BAHUT KAM', at: 's2', y: 520, size: 70 }, kya: 's3' },
  12: { bg: 'sea', hero: { emoji: '⚠️', anim: 'pulse' }, labels: [{ text: 'PAANI SAAL BHAR OONCHA', at: 0.2, until: 's2', fill: KB.Y }], stamp: { text: 'KHATRE WAALI LIST', at: 's2+0.1', y: 520, size: 76 } },
  // #7 Rani ki Vav
  13: NUM(7, { bg: 'yellow', hero: { emoji: '🪜', anim: 'bob' }, card: true }),
  14: { bg: 'yellow', hero: { emoji: '🌊', anim: 'shake' }, labels: [{ text: 'BAADH MEIN DAB GAYI', at: 0.2, until: 's2', fill: KB.W }], stamp: { text: '1940s KHUDAI', at: 's2', until: 's3', y: 520, size: 80 },
        proof: { key: 'vav', at: 's3', len: 'end', label: 'ASLI · RANI KI VAV', credit: 'Bernard Gagnon · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.45], zoom: 1.3, notes: [{ x: 0.5, y: 0.42, r: 0.2, at: 0.7, text: '500+ MOORTIYAN', tx: 0.5, ty: -0.12, shape: 'box' }] } },
  15: { bg: 'yellow', hero: { emoji: '👖', anim: 'shake' }, big: { text: '100 RUPAYE KA NOTE!', at: 's2', y: 560, size: 90, col: KB.RED, stroke: 10 }, kya: 's3' },
  // #6 Samrat Yantra
  16: NUM(6, { bg: 'yellow', hero: { emoji: '☀️', anim: 'spin' }, card: true }),
  17: { bg: 'yellow', hero: { emoji: '⏱️', anim: 'pulse' }, proof: { key: 'samrat', at: 0.3, len: 's2', label: 'ASLI · SAMRAT YANTRA', credit: 'Sujay25 · Wikimedia · CC BY-SA 3.0', focus: [0.4, 0.4], zoom: 1.25 },
        big: { text: '~2 SECOND!', at: 's2+0.2', until: 's3', y: 560, size: 120, col: KB.RED, stroke: 10 }, stamp: { text: 'KINAARA DHUNDHLA', at: 's3', y: 520, size: 76 }, kya: 's4' },
  // #5 Lonar
  18: NUM(5, { bg: 'space', hero: { emoji: '☄️', anim: 'fly' }, card: true }),
  19: { bg: 'space', hero: { emoji: '🕳️', anim: 'pulse' }, proof: { key: 'lonar', at: 0.3, len: 's2', label: 'ASLI · LONAR, UPAR SE', credit: 'NASA · public domain', focus: [0.36, 0.44], zoom: 1.7, notes: [{ x: 0.36, y: 0.44, r: 0.07, at: 0.45, text: '~1.8 KM GADDHA!', tx: 0.66, ty: 0.72 }] }, big: { text: '50,000? 5,70,000?', at: 's2+0.3', y: 560, size: 84, col: KB.Y, stroke: 10 } },
  20: { bg: 'yellow', hero: { emoji: '🦠', anim: 'bob' }, big: { text: 'JHEEL GULABI!', at: 0.6, until: 's2', y: 560, size: 110, col: '#E8508A', stroke: 10 }, labels: [{ text: 'NANHE JEEV!', at: 's2', fill: KB.W }], kya: 's3' },
  // #4 Root bridges
  21: NUM(4, { bg: 'sea', hero: { emoji: '🌳', anim: 'bob' }, card: true }),
  22: { bg: 'sea', hero: { emoji: '🌉', anim: 'bob' }, counter: { from: 0, to: 30, unit: 'SAAL TAK', at: 0.5, dur: 1.4, until: 's2', y: 560, col: KB.Y }, stamp: { text: 'JITNA PURAANA, UTNA MAZBOOT', at: 's2', until: 's3', y: 520, size: 62 },
        proof: { key: 'bridge', at: 's3', len: 's4', label: 'ASLI · DO MANZILA PUL', credit: 'Vinayak Hegde · Wikimedia · CC BY 2.0', focus: [0.55, 0.4], zoom: 1.25, notes: [{ x: 0.55, y: 0.3, r: 0.1, at: 0.4, text: 'UPAR WALA PUL', tx: 0.8, ty: 0.1 }, { x: 0.6, y: 0.53, r: 0.1, at: 0.65, text: 'NEECHE WALA', tx: 0.3, ty: 0.85 }] }, kya: 's4' },
  23: { bg: 'sea', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: '1844 · HENRY YULE', at: 0.2, until: 's2', fill: KB.Y }], stamp: { text: '100+ PUL · UNESCO LIST', at: 's2+0.2', y: 520, size: 70 } },
  // #3 Chand Baori
  24: NUM(3, { bg: 'yellow', hero: { emoji: '🪜', anim: 'pulse' }, card: true }),
  25: { bg: 'yellow', hero: { emoji: '💧', anim: 'bob' }, labels: [{ text: '8TH–9TH SADI', at: 0.2, until: 's2', fill: KB.W }], proof: { key: 'baori', at: 's2', len: 's3', label: 'ASLI · CHAND BAORI', credit: 'Gerd Eichmann · Wikimedia · CC BY 4.0', focus: [0.5, 0.45], zoom: 1.2, notes: [{ x: 0.5, y: 0.33, r: 0.14, at: 0.45, text: 'YE HISSA BAAD MEIN!', tx: 0.5, ty: 0.82, shape: 'box' }] },
        big: { text: 'NEECHE THANDAK!', at: 's3', y: 560, size: 96, col: KB.RED, stroke: 10 }, kya: 's4' },
  // #2 Iron pillar
  26: NUM(2, { bg: 'sky', hero: { emoji: '🗼', anim: 'bob' }, card: true }),
  27: { bg: 'sky', hero: { emoji: '🧪', anim: 'pulse' }, labels: [{ text: 'RAJA "CHANDRA"', at: 0.2, until: 's2', fill: KB.Y }], stamp: { text: 'PHOSPHORUS KI PARAT', at: 's2+0.2', until: 's3', y: 520, size: 72 },
        proof: { key: 'pillar', at: 's3', len: 's4', label: 'ASLI · IRON PILLAR', credit: '03Ani03 · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.45], zoom: 1.2 }, big: { text: 'ZANG? BAHUT DHEERE!', at: 's4', y: 560, size: 84, col: KB.Y, stroke: 10 }, kya: 's5' },
  // #1 Kailasa
  28: NUM(1, { bg: 'sunset', hero: { emoji: '🛕', anim: 'pulse' }, card: true }),
  29: { bg: 'yellow', hero: { emoji: '⛏️', anim: 'shake' }, proof: { key: 'kailasa', at: 0.3, len: 's2', label: 'ASLI · KAILASA, ELLORA', credit: 'Arian Zwegers · Flickr · CC BY 2.0', focus: [0.5, 0.5], zoom: 1.25 },
        labels: [{ text: 'KRISHNA I · 8TH SADI', at: 's2', until: 's3', fill: KB.W }], big: { text: '34 GUFAAON MEIN SABSE BADA', at: 's3', y: 560, size: 70, col: KB.RED, stroke: 10 }, kya: 's4' },
  30: { bg: 'yellow', hero: { emoji: ['🔟', '🤯', '💬'], anim: 'bob' }, labels: [{ text: 'KAUNSA NUMBER?', at: 's2', fill: KB.W }] },
  31: { cta: true },
};
const SHOTS = kbAuto(VIS);
