// ===== R023 · Pyaaz kaatne pe aansu kyun aate hain? (Aisa Kyun?) — Kya Baat look, data-driven (kbAuto in series/art/brand.js) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AISA KYUN?", col: '#00897B' };
const PHOTOS = { onion: 'proof_onion.jpg', cells: 'proof_cells.jpg', knife: 'proof_knife.jpg', gas: 'proof_gas.jpg', goggles: 'proof_goggles.jpg', tear: 'proof_tear.jpg' };
const CLIPS = { cellsclip: { dir: 'clip_cellsclip', n: 72, fps: 12 } };
function buildScenes() { return kbAutoScenes(); }
// motion upgrade (Dec 2026): every pop / tag / ring below lands on a SPOKEN WORD (timeline words from build_voice.py; times are
// seconds into the shot). Drawn after the photos (v.ui), so they stay on top of a dimmed proof shot. Facts only from script.json.
function fx(list) {
  return (c, u, t) => { for (const e of list) {
    if (u < e.at || (e.until !== undefined && u > e.until)) continue;
    if (e.emoji) { const q = kbPop(u, e.at, 0.4), R = e.R ?? 80; kbSticker(c, e.emoji, e.x, e.y + Math.sin(t * 2.6 + e.at) * 10, R, q, kbWiggle(t + e.at, 0.14, 4)); kbBurst(c, e.x, e.y, u, e.at, 8, R * 2.2, undefined, e.at * 3); }
    if (e.tag) { kbStamp(c, e.tag, 540, e.y ?? 375, u, e.at, e.col ?? KB.RED, e.size ?? 62, e.rot ?? -0.05); kbBurst(c, 540, e.y ?? 375, u, e.at + 0.05, 10, 280, undefined, e.at * 5); }
    if (e.burst) kbBurst(c, e.burst[0], e.burst[1], u, e.at, 12, e.R ?? 300, undefined, e.at * 7);
  } };
}
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🧅', anim: 'bob' }, hero2: { emoji: '😭', at: 's2-0.6', anim: 'shake' }, card: true,
       ui: fx([{ at: 0.97, emoji: '💧', x: 170, y: 900, R: 66 }, { at: 1.59, emoji: '💧', x: 905, y: 860, R: 66 },   // "aansu?" / "asal mein"
               { at: 2.33, burst: [540, 1020], R: 340 },                                                          // "pyaaz"
               { at: 2.99, tag: '💨 CHEMICAL GAS!', y: 650, size: 58, until: 4.6 },                                 // "chemical gas"
               { at: 5.09, burst: [540, 1020], R: 320 }, { at: 6.11, emoji: '❓', x: 905, y: 860, R: 66 }]) },        // "suno" / "hota kaise"
  2: { bg: 'sky', hero: { emoji: '🧅', anim: 'pulse' }, labels: [{ text: 'KOSHIKAON MEIN SULFUR', at: 0.2, until: 's2' }],
       hero2: { emoji: '🔪', at: 's2', anim: 'shake' }, stamp: { text: 'KOSHIKAYEIN PHATI!', at: 's2+0.4', y: 560, size: 70 },
       proof: [{ key: 'cellsclip', at: 0.4, len: 3.85, label: 'ASLI KOSHIKAYEIN · MICROSCOPE SE', credit: 'Gabe Classon · Wikimedia · CC0', focus: [0.45, 0.5], zoom: 1.3,
                 notes: [{ x: 0.42, y: 0.42, r: 0.11, at: 1.2, text: 'EK KOSHIKA', tx: 0.45, ty: 0.92 }] },
              { key: 'knife', at: 4.27, len: 5.3, label: 'CHAAKU CHALA!', credit: 'HungryHuy · Wikimedia · CC BY 2.0', focus: [0.62, 0.42], zoom: 1.3,
                notes: [{ x: 0.78, y: 0.38, r: 0.12, at: 0.5, shape: 'box', text: 'CHAAKU', tx: 0.3, ty: 0.08 },               // "chaaku"
                        { x: 0.66, y: 0.58, r: 0.1, at: 1.97, text: 'YAHAN KOSHIKAYEIN PHATI', tx: 0.42, ty: 0.9 }] }],      // "phatti"
       ui: fx([{ at: 1.67, tag: 'SULFUR WALE KEMIKAL', col: '#00897B', size: 56, until: 4.2 },                     // "sulfur"
               { at: 6.24, emoji: '💥', x: 200, y: 760, R: 75 },                                                           // "phatti"
               { at: 7.37, tag: 'ENZYME KAAM PE!', size: 58, until: 9.6 },                                         // "enzyme"
               { at: 8.19, emoji: '✂️', x: 880, y: 760, R: 70 }]) },                                                        // "todne"
  3: { bg: 'night', hero: { emoji: '💨', anim: 'fly' }, labels: [{ text: 'DOOSRA ENZYME → GAS', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: 'PROPANETHIAL S-OXIDE', at: 's2+0.2', y: 600, size: 64, col: KB.Y },
       proof: { key: 'gas', at: 0.6, len: 3.8, label: 'YEH HAI WOH GAS (3D MODEL)', credit: 'Ben Mills · Wikimedia · public domain', focus: [0.7, 0.55], zoom: 1.2, notes: [{ x: 0.82, y: 0.59, r: 0.08, at: 1.2, text: 'SULFUR = JALAN', tx: 0.45, ty: 0.92 }] } },
  4: { bg: 'sky', hero: { emoji: '👀', anim: 'shake' }, hero2: { emoji: '😭', at: 's2', anim: 'pulse' },
       labels: [{ text: 'GAS → AANKHEIN', at: 0.2, until: 's2' }], stamp: { text: 'AANSU = SAFAAI!', at: 6.37, y: 560, size: 70 }, kya: 's3',   // stamp on "aansu"
       proof: { key: 'tear', at: 2.4, len: 3.6, label: 'ASLI AANSU (PAAS SE)', credit: 'NessaLand · Wikimedia · CC BY 2.0', focus: [0.3, 0.55], zoom: 1.3,
                notes: [{ x: 0.5, y: 0.36, r: 0.17, at: 0.15, text: 'AANKH', tx: 0.8, ty: 0.08 },                                // "aankhon"
                        { x: 0.12, y: 0.72, r: 0.1, at: 2.43, shape: 'box', text: 'AANSU BAHE!', tx: 0.5, ty: 0.94 }] },         // "jalan"
       ui: fx([{ at: 3.03, emoji: '💨', x: 880, y: 760, R: 70, until: 6.0 }, { at: 4.83, emoji: '🔥', x: 200, y: 760, R: 70, until: 6.0 },   // "pahunchti" / "jalan"
               { at: 6.81, emoji: '💧', x: 170, y: 1000, R: 66 }]) },                                                       // "baha"
  5: { bg: 'yellow', hero: { emoji: '🔬', anim: 'bob' }, labels: [{ text: 'JAPAN KE SCIENTISTS NE KHOJA', at: 0.2, fill: KB.Y }],
       proof: [{ key: 'cells', at: 0.3, len: 3.9, label: 'PYAAZ KI KOSHIKAYEIN · PAAS SE', credit: 'loganrickert · Wikimedia · CC BY 2.0', focus: [0.5, 0.5], zoom: 1.4,
                 notes: [{ x: 0.53, y: 0.3, r: 0.13, at: 0.95, text: 'EK KOSHIKA', tx: 0.5, ty: 0.9 }] },                  // "enzyme?"
               { key: 'onion', at: 4.4, len: 3.8, label: 'ASLI PYAAZ', credit: 'Daniel Paullll · Wikimedia · CC BY-SA 4.0', focus: [0.45, 0.6], zoom: 1.3,
                 notes: [{ x: 0.47, y: 0.62, r: 0.16, at: 1.3, text: 'ENZYME? PATA HI NAHI THA', tx: 0.5, ty: 0.1 }] }],     // "uska"
       ui: fx([{ at: 2.11, emoji: '🇯🇵', x: 200, y: 760, R: 72 },                                                         // "Japan"
               { at: 2.75, emoji: '🔬', x: 880, y: 760, R: 72 },                                                           // "vaigyanikon"
               { at: 3.39, tag: 'JAPAN NE KHOJA!', size: 60, until: 4.4 },                                         // "khoja"
               { at: 6.21, emoji: '❓', x: 200, y: 760, R: 72 }, { at: 6.63, emoji: '❓', x: 880, y: 760, R: 72 },       // "kisi" / "pata"
               { at: 7.09, tag: 'KISI KO PATA NAHI THA!', size: 56 }]) },                                         // "nahi"
  6: { bg: 'yellow', hero: { emoji: ['🔪', '🥽'], anim: 'bob' }, labels: [{ text: 'TEZ CHAAKU · CHASHMA', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🧅', at: 's2', anim: 'shake' }, stamp: { text: '"PYAAZ KA KEMIKAL HAMLA!"', at: 9.47 },
       proof: [{ key: 'knife', at: 1.2, len: 3.6, label: 'TEZ CHAAKU', credit: 'HungryHuy · Wikimedia · CC BY 2.0', focus: [0.6, 0.5], zoom: 1.25,
                 notes: [{ x: 0.85, y: 0.45, r: 0.11, at: 0.25, shape: 'box', text: 'TEZ DHAAR', tx: 0.35, ty: 0.08 },        // "tez chaaku"
                         { x: 0.45, y: 0.62, r: 0.14, at: 1.45, text: 'KAM KOSHIKAYEIN PHATENGI', tx: 0.5, ty: 0.92 }] },      // "kam koshikayein"
               { key: 'goggles', at: 4.55, len: 3.6, label: 'CHASHMA = NO AANSU', credit: 'Jacek Halicki · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.55], zoom: 1.15,
                 notes: [{ x: 0.5, y: 0.6, r: 0.16, at: 0.9, text: 'GAS ROKE!', tx: 0.5, ty: 0.95 }] }],                     // "pehan lo"
       ui: fx([{ at: 2.05, emoji: '✅', x: 880, y: 760, R: 70, until: 4.6 },                                               // "lo"
               { at: 3.5, emoji: '💥', x: 200, y: 760, R: 70, until: 4.6 },                                                // "phatengi"
               { at: 5.53, emoji: '✅', x: 880, y: 760, R: 70, until: 8.2 },                                               // "lo!"
               { at: 7.01, emoji: '💧', x: 200, y: 760, R: 70, until: 8.2 },                                               // "aansu aayen"
               { at: 8.71, emoji: '😭', x: 200, y: 680, R: 72 },                                                           // "ye"
               { at: 9.95, burst: [540, 1020], R: 360 }, { at: 9.95, emoji: '💥', x: 880, y: 680, R: 72 },              // "hamla"
               { at: 10.4, emoji: '💨', x: 540, y: 700, R: 70 }]) },
  7: { cta: true },
};
const SHOTS = kbAuto(VIS);
// end card: keep it alive after the FOLLOW button lands (sparkles on "follow", a bell, the onion waves bye)
{ const S7 = SHOTS[7]; SHOTS[7] = function (ctx, u, p, sh, t, post) { S7(ctx, u, p, sh, t, post); const ui = post.ui;
    post.ui = c => { if (ui) ui(c); fx([{ at: 2.2, burst: [540, 1140], R: 380 }, { at: 2.6, emoji: '🔔', x: 860, y: 340, R: 62 },
      { at: 3.3, emoji: '🧅', x: 220, y: 340, R: 62 }, { at: 3.9, burst: [540, 1140], R: 340 }])(c, u, t); }; } }
