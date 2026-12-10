// ===== R196 · Agar tum black hole mein gir jao toh? (spaghettification) (Agar Aisa Ho Toh?) — data-driven (kbAuto in series/art) =====
const KB_SAFE = true;                                   // safe-zone layout (v2)
const KB_MOTION = true;                                 // motion kit: living camera, whip cuts, progress bar, beat sparkles
const SUB_STYLE = { maxW: 640, bottom: 1400 };
const CAT = { label: "AGAR AISA HO TOH?", col: '#E65100' };
const PHOTOS = {  };
function buildScenes() { return kbAutoScenes(); }
const VIS = {
  1: { bg: 'space', hero: { emoji: '🕳️', anim: 'spin' }, hero2: { emoji: '🍜', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'space', hero: { emoji: '🧑‍🚀', anim: 'fly' }, labels: [{ text: 'PHYSICISTS + NASA KEHTE HAIN', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['PAIR: ZYAADA KHINCHAAV', 'SIR: KAM KHINCHAAV'], times: ['s2+1.2', 's2+2.4'], y: 470 } },
  3: { bg: 'space', hero: { emoji: '🍝', anim: 'pulse' }, labels: [{ text: 'TIDAL FORCE', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['UPAR-NEECHE: LAMBA', 'SIDE SE: PATLA'], times: ['s2+0.4', 's2+1.8'], y: 470 } },
  4: { bg: 'space', hero: { emoji: '⚫', anim: 'pulse' }, hero2: { emoji: '🌌', at: 's2', anim: 'spin' }, labels: [{ text: 'CHHOTA: KINAARE SE PEHLE!', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'VISHAAL: PATA BHI NAHI CHALEGA!', at: 's2+1.2', y: 560, size: 58 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '💻', anim: 'bob' }, labels: [{ text: 'NASA 2024 · 43 LAAKH SURAJ', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '~12.8 SEC!', at: 's2+2.2', y: 560, size: 120, col: KB.Y } },
  6: { bg: 'space', hero: { emoji: '🔭', anim: 'bob' }, labels: [{ text: 'DOOR SE DOST DEKHE...', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['DHEEMA', 'LAAL', 'KINAARA? KABHI NAHI'], times: ['s2+0.6', 's2+1.4', 's2+2.4'], y: 470 } },
  7: { bg: 'space', hero: { emoji: '🍜', anim: 'bob' }, labels: [{ text: 'DOOR SE HI DEKHO...', at: 0.2, until: 's2' }],
       stamp: { text: 'VARNA NOODLE!', at: 's2+0.3', size: 96 } },
  8: { cta: true },
};
const SHOTS = kbAuto(VIS);
