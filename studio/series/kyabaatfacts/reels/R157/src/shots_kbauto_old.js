// ===== R157 · 'I'm not a robot' tick se computer kaise pehchanta hai? (Tech Ka Jaadu) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "TECH KA JAADU", col: '#00838F' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'tech', hero: { emoji: '🤖', anim: 'shake' }, hero2: { emoji: '☑️', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'tech', hero: { emoji: '🧑‍💻', anim: 'bob' }, labels: [{ text: 'C.A.P.T.C.H.A.', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: 'INSAAN YA COMPUTER?', at: 0.8, until: 's2', y: 690, size: 70, col: KB.Y, stroke: 12 },
       stamp: { text: 'NAAM · 2003', at: 's2+0.2', y: 600, size: 96 } },
  3: { bg: 'tech', hero: { emoji: '🔤', anim: 'shake' }, hero2: { emoji: '☑️', at: 's2', anim: 'pulse' },
       labels: [{ text: 'PEHLE: TEDHE-MEDHE AKSHAR', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '2014 · BAS EK TICK!', at: 's2+0.4', y: 560, size: 84 } },
  4: { bg: 'tech', hero: { emoji: '🌐', anim: 'spin', y: 1080, size: 120 }, list: { items: ['COOKIES', 'PAGE KAISE BANTA HAI', 'SHAK? TOH PAHELI'], times: [0.6, 1.6, 2.6], y: 620 },
       stamp: { text: 'TEST = TUMHARA BROWSER!', at: 's2+0.2', y: 450, size: 64 }, kya: 's3' },
  5: { bg: 'tech', hero: ['🚦', '🦓', '🚌'], hero2: { emoji: '👻', at: 's2', anim: 'pulse' }, labels: [{ text: 'SHAK? TASVEER WALI PAHELI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NAYA: KOI BOX HI NAHI!', at: 's2+0.4', y: 560, size: 70 } },
  6: { bg: 'tech', hero: { emoji: '🖱️', anim: 'fly' }, hero2: { emoji: '🤫', at: 's3', anim: 'pulse' },
       labels: [{ text: 'MOUSE KI CHAAL?', at: 0.2, until: 's2', fill: KB.W }],
       stamp: [{ text: '2016 STUDY: KHAAS ASAR NAHI', at: 's2+0.3', until: 's3', y: 560, size: 58 }, { text: 'RECIPE SECRET!', at: 's3+0.2', y: 560, size: 90 }] },
  7: { bg: 'tech', hero: ['📚', '📰'], labels: [{ text: 'BONUS', at: 0.2, fill: KB.Y }],
       stamp: { text: 'KITAABEN PADHNE MEIN MADAD!', at: 1.6, y: 640, size: 60 } },
  8: { bg: 'tech', hero: { emoji: '☑️', anim: 'pulse' }, labels: [{ text: 'AGLI BAAR TICK...', at: 0.2, until: 's2' }],
       stamp: { text: 'TEST PEHLE HI HO CHUKA!', at: 's2+0.3', size: 70 } },
  9: { cta: true },
};
const SHOTS = kbAuto(VIS);
