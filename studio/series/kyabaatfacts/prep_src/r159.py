import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R159", title="Saturn paani mein tair sakta hai!", category="Antriksh",
 shots=[
  {"en": "Saturn could float in water! Well... at least in theory!",
   "units": ["[excited] शनि ग्रह, पानी में तैर सकता है!", "[playfully] कम से कम, थ्योरी में!"],
   "card": [["SATURN PAANI MEIN", None], ["TAIR SAKTA HAI!", "#FF4B3E"]]},
  {"en": "And Saturn is huge! About 9 times wider than Earth, 95 times heavier, and around 764 Earths could fit inside it.",
   "units": ["[curious] और शनि, बहुत बड़ा है! पृथ्वी से लगभग नौ गुना चौड़ा, पचानवे गुना भारी.", "[amazed] इसके अंदर, करीब सात सौ चौंसठ पृथ्वियाँ समा जाएँ!"],
   "cite": "Wikipedia (Saturn) · NASA"},
  {"en": "But it's made mostly of hydrogen and helium, the lightest stuff there is. Its average density is about 0.69 grams per cubic centimetre. Water's is 1. And Earth is about eight times denser than Saturn!",
   "units": ["[curious] पर ये बना है, ज़्यादातर हाइड्रोजन और हीलियम से, सबसे हल्की चीज़ें.", "[excited] इसका औसत घनत्व, लगभग ज़ीरो पॉइंट छह नौ ग्राम, प्रति क्यूबिक सेंटीमीटर. और पानी का? एक!", "[surprised] और हमारी पृथ्वी? शनि से, करीब आठ गुना ज़्यादा घनी!"],
   "cite": "Wikipedia (Saturn) · NASA"},
  {"en": "So Saturn is about 30 percent less dense than water, the only planet in our solar system like that! NASA says in a big enough bathtub, it would float! Kya baat hai!",
   "units": ["[excited] यानी शनि, पानी से करीब तीस परसेंट हल्का है! सौरमंडल का अकेला ऐसा ग्रह!", "[amazed] नासा कहता है, इतना बड़ा बाथटब हो, तो ये तैर जाएगा!", "क्या बात है!"],
   "cite": "Wikipedia (Saturn) · NASA Saturn facts", "reveal": True},
  {"en": "But it's only a thought experiment. No tub is that big, and Saturn has no solid surface. Scientists say its gas would spread over the water, and its heavy core would sink.",
   "units": ["[thoughtfully] पर ये बस एक सोचने वाला खेल है. इतना बड़ा टब कहीं नहीं, और शनि की कोई ठोस ज़मीन भी नहीं.", "[serious] वैज्ञानिक कहते हैं, इसकी गैस पानी के ऊपर फैल जाएगी, और भारी कोर नीचे डूब जाएगा."],
   "cite": "IFLScience · BBC Sky at Night Magazine"},
  {"en": "So Saturn won't really float... but it really is lighter than water!",
   "units": ["[playfully] तो शनि सच में तैरेगा नहीं...", "[excited] पर पानी से हल्का, ज़रूर है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Saturn's radius is about 9 times Earth's, its mass about 95 times Earth's, and its volume about 764 Earths", "ref": "Wikipedia (Saturn); NASA Saturn facts", "sources": ["https://en.wikipedia.org/wiki/Saturn", "https://science.nasa.gov/saturn/facts/"]},
  {"claim": "Saturn is mostly hydrogen and helium; mean density about 0.687 g/cm3 (water 1 g/cm3), about an eighth of Earth's average density", "ref": "Wikipedia (Saturn); NASA Saturn facts", "sources": ["https://en.wikipedia.org/wiki/Saturn", "https://science.nasa.gov/saturn/facts/"]},
  {"claim": "Saturn is the only planet less dense than water (about 30% less); NASA: it could float in a big enough bathtub", "ref": "Wikipedia (Saturn); NASA Saturn facts; Sky at Night", "sources": ["https://en.wikipedia.org/wiki/Saturn", "https://science.nasa.gov/saturn/facts/", "https://www.skyatnightmagazine.com/space-science/saturn-could-float-on-water"]},
  {"claim": "In reality it is a thought experiment: Saturn has no definite surface; the light gases would spread on top and the denser core would sink", "ref": "IFLScience; Sky at Night; Wikipedia (Saturn)", "sources": ["https://www.iflscience.com/is-nasas-claim-that-saturn-could-float-on-water-really-true-80053", "https://www.skyatnightmagazine.com/space-science/saturn-could-float-on-water", "https://en.wikipedia.org/wiki/Saturn"]}],
 research="""# R159 · Saturn paani mein tair sakta hai! (Antriksh)

Researched 4 Dec 2026. Wikipedia read through its API; NASA science pages, IFLScience and Sky at Night are refused by this
environment's network proxy, so they are "snippet only" (search result text, several outlets agree).

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | ~9x Earth's radius, ~95x mass, volume ~763.6 Earths | https://en.wikipedia.org/wiki/Saturn (infobox + lead) ; NASA Saturn facts | page read (Wikipedia); NASA snippet only |
| C2 | Mostly H + He; mean density 0.687 g/cm3 vs water 1; an eighth of Earth's density | Wikipedia (infobox 0.6871 g/cm3; "only planet less dense than water, about 30% less") ; NASA | page read (Wikipedia); NASA snippet only |
| C3 | Only planet less dense than water; NASA's "would float in a big enough bathtub" | Wikipedia ; NASA Saturn facts (quoted in search results) ; Sky at Night | page read (Wikipedia); NASA/Sky at Night snippet only |
| C4 | Thought experiment only: no solid surface; gas spreads on top, dense core sinks | Wikipedia ("lacks a definite surface", dense core) ; IFLScience ; Sky at Night | page read (Wikipedia); IFLScience snippet only |

Framed "in theory" (PLAN note). Dropped: exact bathtub width (~120,000 km) and diameter (NASA 116,460 km vs Wikipedia equatorial
120,536 km: different definitions); "Saturn would be torn apart" (single outlet). Narration says "lagbhag" for numbers.
## Proof photos: NASA/JPL Cassini images (public domain): PIA06193 full Saturn portrait (shot 2), PIA20503 Saturn's clouds (shot 3).
""",
 vis_js="""const VIS = {
  1: { bg: 'space', hero: { emoji: '🪐', anim: 'fly' }, hero2: { emoji: '🛁', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'space', proof: { key: 'saturn', at: 0.3, len: 4.4, label: 'ASLI · SATURN (CASSINI, NASA)', credit: 'NASA · NASA · public domain', focus: [0.5, 0.58], zoom: 1.3, notes: [{ x: 0.49, y: 0.6, r: 0.2, at: 1.4, text: '~764 EARTH ANDAR!', tx: 0.5, ty: 0.24 }] },
       hero: ['🪐', '🌍'], stamp: { text: '95 GUNA BHAARI!', at: 4.8, y: 560, size: 96 } },
  3: { bg: 'space', proof: { key: 'clouds', at: 0.3, len: 's2', label: 'ASLI · SATURN KE BAADAL (NASA)', credit: 'NASA · NASA · public domain', focus: [0.5, 0.45], zoom: 1.5, notes: [{ x: 0.5, y: 0.45, r: 0.15, at: 1.4, text: 'HYDROGEN + HELIUM', tx: 0.5, ty: 0.8 }] },
       hero: { emoji: '⚖️', anim: 'pulse' }, compare: { a: ['PAANI', 1], b: ['SATURN', 0.69], at: 's2+0.3', unit: 'g/cm³', y: 520 } },
  4: { bg: 'space', hero: { emoji: '🪐', anim: 'fly' }, hero2: { emoji: '🛁', at: 's2', anim: 'bob' },
       big: { text: '~30% HALKA!', at: 0.8, until: 's2', y: 620, size: 110, col: KB.Y, stroke: 14 },
       stamp: { text: 'BADE TUB MEIN TAIREGA!', at: 's2+0.3', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🤔', anim: 'bob' }, hero2: { emoji: '🌊', at: 's2', anim: 'bob' },
       labels: [{ text: 'BAS THOUGHT EXPERIMENT', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GAS UPAR · CORE NEECHE', at: 's2+0.3', y: 560, size: 68 } },
  6: { bg: 'space', hero: { emoji: '🪐', anim: 'fly' }, labels: [{ text: 'TAIREGA NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'PAANI SE HALKA ZAROOR!', at: 's2+0.3', size: 74 } },
  7: { cta: true },
};""",
 photos={"saturn": "proof_saturn.jpg", "clouds": "proof_clouds.jpg"},
 media=[{"file": "src/proof_saturn.jpg", "what": "Saturn full-disc portrait by Cassini (2004)", "source": "https://images.nasa.gov/details/PIA06193", "license": "public domain", "credit": "NASA / NASA", "shot": 2}, {"file": "src/proof_clouds.jpg", "what": "Saturn's cloud bands seen by Cassini", "source": "https://images.nasa.gov/details/PIA20503", "license": "public domain", "credit": "NASA / NASA", "shot": 3}],
 avoid=["'Saturn would really float'", "exact bathtub size", "Saturn torn apart claim"],
 verify_note="~9x radius, ~95x mass, ~764 Earths volume, density 0.687 g/cm3, only planet less dense than water, NASA bathtub line, thought-experiment caveats (Wikipedia read; NASA, IFLScience, Sky at Night snippets).",
 caption="Shani grah paani mein tair sakta hai! Kam se kam, theory mein 🪐\n\nSaturn Prithvi se lagbhag 9 guna chauda aur 95 guna bhaari hai, andar kareeb 764 Prithviyaan sama jaayein. Par yeh zyaadatar hydrogen aur helium se bana hai: aust ghanatva sirf ~0.69 g/cm³, paani ka 1. Yaani paani se ~30% halka, saurmandal ka akela aisa grah! NASA kehta hai, itna bada bathtub ho toh tair jaayega. Par asal mein iski koi thos zameen nahi: gas upar phail jaayegi aur bhaari core doob jaayega.\n\nSources: Wikipedia (Saturn), NASA Saturn facts, IFLScience, BBC Sky at Night Magazine.\nPhotos: NASA/JPL Cassini (public domain).\n\nComment karo: kaunsa grah tumhara favourite hai? 👇",
 yt_title="Saturn Paani Mein Tair Sakta Hai?! 🪐 | Kya Baat Facts #Shorts",
 comment="Tumhara favourite grah kaunsa? 👇",
 tags=["#KyaBaatFacts", "#Antriksh", "#Saturn", "#Space", "#NASA", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SATURN PAANI MEIN", "stamp": "TAIR SAKTA HAI!", "line": "Lighter than water?", "badge": "ANTRIKSH", "art_shift": 0},
 score_prompt="Airy cosmic underscore: floating pads, soft twinkling bells and a slow pulsing bass with gentle suspense under the setup, a warm wondrous swell with a playful water-drop synth at the 'it would float in a bathtub' reveal around 25 seconds, a thoughtful dip for the caveat, then bright bouncy space-pop energy for the loop. No vocals.",
 hooks=[{"hi": "[excited] शनि ग्रह, पानी में तैर सकता है!", "en": "Saturn could float in water!", "card": ["SATURN PAANI MEIN", "TAIR SAKTA HAI!"]},
        {"hi": "[curious] सात सौ चौंसठ पृथ्वी जितना बड़ा ग्रह, फिर भी पानी से हल्का?", "en": "A giant planet lighter than water?", "card": ["ITNA BADA GRAH", "PAANI SE HALKA!"]}])
