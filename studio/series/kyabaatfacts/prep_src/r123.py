import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R123", title="Cockroach bina sar ke hafte bhar zinda!", category="Jaanwaron Ki Duniya",
 shots=[
  {"en": "A cockroach can live for about a week without its head!",
   "units": ["[excited] कॉकरोच, बिना सिर के, लगभग एक हफ़्ता ज़िंदा रह सकता है!"],
   "card": [["BINA SIR KE", None], ["1 HAFTA ZINDA!", "#FF4B3E"]]},
  {"en": "How? First, it doesn't breathe through its mouth or nose. Air enters through tiny holes along its body, called spiracles.",
   "units": ["[curious] कैसे? पहली बात, वो मुँह या नाक से साँस नहीं लेता.", "[excited] हवा, उसके शरीर पर छोटे-छोटे छेदों से जाती है, जिन्हें स्पाइरेकल्स कहते हैं!"],
   "cite": "Science Focus · ScienceABC"},
  {"en": "Second, its blood isn't under high pressure like ours. So a cut neck doesn't bleed much, and it seals up.",
   "units": ["[curious] दूसरी बात, उसका ख़ून हमारी तरह तेज़ दबाव में नहीं बहता.", "[playfully] तो कटी गर्दन से, ज़्यादा ख़ून नहीं निकलता, और वो बंद हो जाती है."],
   "cite": "Science Focus · Discover Wildlife"},
  {"en": "And it doesn't need its head to breathe or move, because its nervous system is spread through its body! Kya baat hai!",
   "units": ["[curious] और साँस लेने या चलने के लिए, उसे सिर की ज़रूरत नहीं...", "[amazed] क्योंकि उसका नर्वस सिस्टम, पूरे शरीर में फैला होता है!", "क्या बात है!"],
   "cite": "ScienceABC · Science Focus", "reveal": True},
  {"en": "So what finally kills it? Thirst! Without a mouth, it can't drink water.",
   "units": ["[serious] तो आख़िर में उसे मारता क्या है?", "[playfully] प्यास! बिना मुँह के, वो पानी पी ही नहीं सकता!"],
   "cite": "Science Focus · Today I Found Out"},
  {"en": "So a headless cockroach doesn't die from the injury... it dies of thirst!",
   "units": ["[playfully] तो बिना सिर का कॉकरोच, चोट से नहीं मरता...", "[excited] प्यास से मरता है!"]},
  {"cta": True}],
 claims=[
  {"claim": "A cockroach can survive about a week without its head", "ref": "Science Focus; Discover Wildlife; Today I Found Out", "sources": ["https://www.sciencefocus.com/nature/can-a-cockroach-really-live-without-its-head", "https://www.discoverwildlife.com/animal-facts/insects-invertebrates/how-long-can-a-cockroach-live-without-its-head", "https://www.todayifoundout.com/index.php/2011/01/a-cockroach-can-live-without-its-head/"]},
  {"claim": "It breathes through spiracles along the body, which don't need the brain", "ref": "Science Focus; ScienceABC", "sources": ["https://www.sciencefocus.com/nature/can-a-cockroach-really-live-without-its-head", "https://www.scienceabc.com/nature/animals/how-can-a-cockroach-survive-without-its-head.html"]},
  {"claim": "Open circulatory system at low pressure: little bleeding, the wound clots", "ref": "Science Focus; Discover Wildlife", "sources": ["https://www.sciencefocus.com/nature/can-a-cockroach-really-live-without-its-head", "https://www.discoverwildlife.com/animal-facts/insects-invertebrates/how-long-can-a-cockroach-live-without-its-head"]},
  {"claim": "Nerve centres (ganglia) are spread through the body, so basic functions continue", "ref": "ScienceABC; Science Focus", "sources": ["https://www.scienceabc.com/nature/animals/how-can-a-cockroach-survive-without-its-head.html"]},
  {"claim": "It eventually dies of dehydration because it can't drink", "ref": "Science Focus; Today I Found Out", "sources": ["https://www.sciencefocus.com/nature/can-a-cockroach-really-live-without-its-head", "https://www.todayifoundout.com/index.php/2011/01/a-cockroach-can-live-without-its-head/"]}],
 research="""# R123 · Cockroach bina sar ke hafte bhar zinda! (Jaanwaron Ki Duniya)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | ~1 week headless | Science Focus ; Discover Wildlife ; TIFO |
| C2 | Spiracles | Science Focus ; ScienceABC |
| C3 | Open, low-pressure circulation; little bleeding | Science Focus ; Discover Wildlife |
| C4 | Distributed ganglia | ScienceABC |
| C5 | Dies of thirst | Science Focus ; TIFO |

## Proof photo: TODO `roach` (shot 2): a cockroach close-up showing its body (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '🪳', anim: 'shake' }, card: true },
  2: { bg: 'night', proof: { key: 'roach', at: 's2', len: 's2+3', label: 'ASLI · COCKROACH', credit: '', focus: [0.5, 0.5], zoom: 1.25 },
       hero: { emoji: '👃', anim: 'bob' }, labels: [{ text: 'MUNH-NAAK SE SAANS? NAHI', at: 0.2, until: 's2', fill: KB.Y }], stamp: { text: 'SPIRACLES!', at: 's2+0.3', y: 560, size: 100 } },
  3: { bg: 'night', hero: { emoji: '🩸', anim: 'bob' }, labels: [{ text: 'KHOON KA DABAAV KAM', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GHAAV BAND!', at: 's2+0.3', y: 560, size: 96 } },
  4: { bg: 'night', hero: { emoji: '🧠', anim: 'shake' }, labels: [{ text: 'NERVOUS SYSTEM POORE SHAREER MEIN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SIR KI ZAROORAT NAHI!', at: 's2+0.3', y: 560, size: 72 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '💧', anim: 'pulse' }, labels: [{ text: 'AAKHIR MEIN?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PYAAS!', at: 's2+0.2', y: 560, size: 130 } },
  6: { bg: 'night', hero: { emoji: '🪳', anim: 'bob' }, labels: [{ text: 'CHOT SE NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'PYAAS SE!', at: 's2+0.3', size: 110 } },
  7: { cta: true },
};""",
 photos={"roach": "proof_roach.jpg"},
 avoid=["exact day counts beyond 'about a week'"],
 verify_note="~1 week headless, spiracles, low-pressure open circulation, distributed ganglia, dies of thirst (Science Focus, ScienceABC, Discover Wildlife, TIFO).",
 caption="Cockroach bina sir ke lagbhag ek hafta zinda reh sakta hai! 🪳\n\nWoh munh ya naak se saans nahi leta: hawa shareer ke chhote chhedon (spiracles) se jaati hai. Uska khoon tez dabaav mein nahi behta, toh kati gardan se zyaada khoon nahi nikalta. Aur uska nervous system poore shareer mein phaila hai! Aakhir mein use maarta hai... pyaas, kyunki bina munh ke woh paani nahi pee sakta.\n\nSources: BBC Science Focus, ScienceABC, Discover Wildlife, Today I Found Out.\n\nComment karo: cockroach se darr lagta hai? 👇",
 yt_title="Cockroach Bina Sir Ke 1 Hafta Zinda! 🪳 | Kya Baat Facts #Shorts",
 comment="Cockroach se darr lagta hai? 👇",
 tags=["#KyaBaatFacts", "#JaanwaronKiDuniya", "#Cockroach", "#Insects", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "BINA SIR KE", "stamp": "1 HAFTA ZINDA!", "line": "The headless cockroach", "badge": "JAANWARON KI DUNIYA", "art_shift": 0},
 score_prompt="Creepy-comic underscore: skittering pizzicato strings, ticking clicks and a sneaky bassoon line, eerie playful tension under the setup, a quirky triumphant lift at the 'nervous system spread through its body' reveal around 25 seconds, mischievous and bouncy for the loop. No vocals.",
 hooks=[{"hi": "[excited] कॉकरोच, बिना सिर के, लगभग एक हफ़्ता ज़िंदा रह सकता है!", "en": "A cockroach can live a week without its head!", "card": ["BINA SIR KE", "1 HAFTA ZINDA!"]},
        {"hi": "[curious] बिना सिर का कॉकरोच, आख़िर में प्यास से मरता है!", "en": "A headless cockroach dies of thirst!", "card": ["BINA SIR KA COCKROACH", "PYAAS SE MARTA HAI!"]}])
