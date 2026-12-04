import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R156", title="Agar tum Mars par jao toh tumhara wazan kitna hoga?", category="Agar Aisa Ho Toh?",
 shots=[
  {"en": "If you went to Mars, the scale would show only about 38 percent of your weight!",
   "units": ["[excited] अगर तुम मंगल ग्रह पर जाओ, तो वज़न की मशीन...", "[amazed] तुम्हारा सिर्फ़ अड़तीस परसेंट वज़न दिखाएगी!"],
   "card": [["MARS PAR WAZAN?", None], ["SIRF 38%!", "#FF4B3E"]]},
  {"en": "Mars is much smaller than Earth: about half as wide, with only about 11 percent of Earth's mass. So its pull is weaker.",
   "units": ["[curious] मंगल, धरती से काफ़ी छोटा है: चौड़ाई में लगभग आधा, और भार में, धरती का सिर्फ़ ग्यारह परसेंट.", "[curious] इसलिए उसका खिंचाव, कमज़ोर है."],
   "cite": "Wikipedia (Mars) · NASA"},
  {"en": "Your weight is really how hard a planet pulls you down. On Mars, gravity is about 38 percent of Earth's.",
   "units": ["[curious] असल में वज़न, ये है कि ग्रह तुम्हें कितनी ज़ोर से नीचे खींचता है.", "[excited] और मंगल पर गुरुत्वाकर्षण, धरती का लगभग अड़तीस परसेंट है!"],
   "cite": "NASA JPL · Wikipedia (Gravity of Mars)"},
  {"en": "So if your Earth scale says 60 kilos, a scale on Mars would show only about 23! Kya baat hai!",
   "units": ["[curious] तो अगर धरती पर, मशीन साठ किलो दिखाती है...", "[amazed] तो मंगल पर, सिर्फ़ लगभग तेईस किलो दिखाएगी!", "क्या बात है!"],
   "cite": "NASA JPL · Caltech IPAC Cool Cosmos", "reveal": True},
  {"en": "But your body hasn't changed! Your mass stays exactly the same. Only the pull is weaker.",
   "units": ["[laughs] पर तुम्हारा शरीर, ज़रा भी नहीं बदला!", "[serious] तुम्हारा मास, बिल्कुल वही रहता है. बस खिंचाव कम है."],
   "cite": "Wikipedia (Mass versus weight) · NASA Glenn"},
  {"en": "And the Moon? Its gravity is about one-sixth of Earth's, roughly half of Mars. So Mars is the middle ground!",
   "units": ["[curious] और चाँद पर?", "[excited] वहाँ गुरुत्वाकर्षण, धरती का लगभग छठा हिस्सा है, यानी मंगल का भी लगभग आधा!"],
   "cite": "Wikipedia (Moon) · NASA"},
  {"en": "So want to lose weight fast? Go to Mars... but your belly comes along too!",
   "units": ["[playfully] तो वज़न जल्दी कम करना है? मंगल चले जाओ...", "[laughs] पर पेट, साथ ही जाएगा!"]},
  {"cta": True}],
 claims=[
  {"claim": "Mars has about half Earth's diameter and about 11% of Earth's mass", "ref": "Wikipedia (Mars); NASA Mars Fact Sheet", "sources": ["https://en.wikipedia.org/wiki/Mars", "https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html"]},
  {"claim": "Mars surface gravity is about 38% of Earth's (3.72 m/s^2)", "ref": "NASA JPL; Wikipedia (Gravity of Mars)", "sources": ["https://www.jpl.nasa.gov/news/press_kits/insight/launch/facts/mars-at-a-glance", "https://en.wikipedia.org/wiki/Gravity_of_Mars"]},
  {"claim": "A person weighing 100 on Earth would weigh about 38 on Mars (so 60 kg-weight reads about 23)", "ref": "NASA JPL; Caltech IPAC Cool Cosmos", "sources": ["https://www.jpl.nasa.gov/news/press_kits/insight/launch/facts/mars-at-a-glance", "https://coolcosmos.ipac.caltech.edu/ask/73-how-strong-is-the-gravity-on-mars"]},
  {"claim": "Weight is less on Mars but mass stays the same", "ref": "Wikipedia (Mass versus weight); NASA Glenn", "sources": ["https://en.wikipedia.org/wiki/Mass_versus_weight", "https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/mars"]},
  {"claim": "The Moon's surface gravity is about one-sixth of Earth's and about half that of Mars", "ref": "Wikipedia (Moon); NASA", "sources": ["https://en.wikipedia.org/wiki/Moon", "https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html"]}],
 research="""# R156 · Agar tum Mars par jao toh tumhara wazan kitna hoga? (Agar Aisa Ho Toh?)

Researched 4 Dec 2026. Network here reaches only Wikipedia/Commons/NASA images/Nature: NASA JPL, NSSDC, Cool Cosmos, NASA Glenn are "snippet only" (web search result text).

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Mars ~half Earth's diameter, ~11% of Earth's mass | https://en.wikipedia.org/wiki/Mars ; NASA Mars Fact Sheet (NSSDC) | Wikipedia page read ("about 15% of Earth's volume and 11% of Earth's mass"; diameter "about half the Earth's"); NSSDC snippet only |
| C2 | Surface gravity ~38% of Earth's, 3.72 m/s^2 | NASA JPL "Mars at a glance" ; https://en.wikipedia.org/wiki/Gravity_of_Mars | JPL snippet only ("only 38 percent as strong as Earth's"); Wikipedia page read (3.721 m/s^2, about 38%) |
| C3 | 100 on Earth = ~38 on Mars | JPL ; Cool Cosmos (IPAC/Caltech) | snippet only; 60 x 0.38 = 22.8, said as "lagbhag 23 kilo" |
| C4 | Mass unchanged, weight lower on Mars | https://en.wikipedia.org/wiki/Mass_versus_weight ; NASA Glenn Beginner's Guide | Wikipedia page read ("weight is less on Mars... but it always has the same mass"); Glenn snippet only |
| C5 | Moon ~1/6 of Earth's gravity, ~half of Mars | https://en.wikipedia.org/wiki/Moon ; NSSDC | Wikipedia page read ("about half of the surface gravity of Mars and about a sixth of Earth's") |

Note: "kilo on the scale" is everyday language for weight; shot 5 states clearly that the mass (body) stays the same.
Skipped: how high you could jump (no direct source read), health effects of low gravity.
## Proof photos: NASA (public domain), see script.json → media.
""",
 vis_js="""const VIS = {
  1: { bg: 'space', hero: { emoji: '⚖️', anim: 'pulse' }, hero2: { emoji: '🔴', at: 's2', anim: 'spin' }, card: true },
  2: { bg: 'space', proof: { key: 'globe', at: 0.3, len: 4.0, label: 'ASLI · MANGAL GRAH (NASA)', credit: 'NASA · public domain', focus: [0.5, 0.6], zoom: 1.3, notes: [{ x: 0.52, y: 0.62, r: 0.14, at: 1.2, text: 'VALLES MARINERIS GHAATI', tx: 0.5, ty: 0.9 }] },
       hero: { emoji: ['🌍', '🔴'], anim: 'bob' }, compare: { a: ['DHARTI · BHAAR', 100], b: ['MANGAL · BHAAR', 11], at: 4.4, unit: '%' } },
  3: { bg: 'space', hero: { emoji: '🧲', anim: 'shake' }, labels: [{ text: 'WAZAN = KHINCHAAV', at: 0.2, until: 's2', fill: KB.W }],
       counter: { from: 100, to: 38, unit: '% GRAVITY', at: 's2+0.3', dur: 1.6, y: 640, col: KB.Y } },
  4: { bg: 'space', hero: { emoji: '⚖️', anim: 'pulse' }, labels: [{ text: 'DHARTI PAR: 60 KG', at: 0.2, until: 's2', fill: KB.W }],
       counter: { from: 60, to: 23, unit: 'KG (MANGAL)', at: 's2', dur: 1.6, y: 640, col: KB.Y }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🧍', anim: 'bob' }, labels: [{ text: 'SHAREER WAHI!', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'MASS SAME · KHINCHAAV KAM', at: 's2+0.3', y: 560, size: 62 } },
  6: { bg: 'space', proof: { key: 'surface', at: 0.3, len: 4.0, label: 'ASLI · MANGAL KI ZAMEEN (NASA)', credit: 'NASA · public domain', focus: [0.5, 0.6], zoom: 1.3, notes: [{ x: 0.45, y: 0.7, r: 0.12, at: 1.0, text: 'YAHAN 38% GRAVITY', tx: 0.5, ty: 0.3 }] },
       hero: { emoji: '🌕', anim: 'bob', y: 1130, size: 150 }, list: { items: ['DHARTI · 100%', 'MANGAL · ~38%', 'CHAAND · ~17%'], at: 4.4, gap: 0.6, y: 520 } },
  7: { bg: 'space', hero: { emoji: ['🚀', '😄'], anim: 'bob' }, labels: [{ text: 'WAZAN KAM KARNA HAI?', at: 0.2, until: 's2' }],
       stamp: { text: 'MANGAL CHALO... PET SAATH!', at: 's2+0.3', size: 66 } },
  8: { cta: true },
};""",
 media=[{"file": "src/proof_globe.jpg", "what": "Valles Marineris hemisphere of Mars (Viking Orbiter mosaic)", "source": "https://images.nasa.gov/details/PIA00003", "license": "public domain", "credit": "NASA / NASA", "shot": 2}, {"file": "src/proof_surface.jpg", "what": "Rocky ground and mesas on lower Mount Sharp, Mars (Curiosity rover) (cropped)", "source": "https://images.nasa.gov/details/PIA20842", "license": "public domain", "credit": "NASA / NASA", "shot": 6}],
 photos={"globe": "proof_globe.jpg", "surface": "proof_surface.jpg"},
 avoid=["'you lose weight' as body change (mass is the same)", "jump-height numbers"],
 verify_note="Mars ~half Earth's width, ~11% mass; gravity ~38% (3.72 m/s^2); 60 kg-weight reads ~23 on Mars; mass unchanged; Moon ~1/6 of Earth, ~half of Mars (Wikipedia, NASA JPL, NSSDC, Cool Cosmos, NASA Glenn).",
 caption="Agar tum Mangal grah par jao, toh wazan ki machine tumhaara sirf 38% wazan dikhaayegi! 🔴\n\nMangal dharti se kaafi chhota hai: chaudaai mein lagbhag aadha aur bhaar mein sirf 11%. Isliye uska khinchaav kamzor hai, gravity dharti ka lagbhag 38%. Toh dharti par machine 60 kilo dikhaati hai, toh Mangal par sirf lagbhag 23! Par shareer zara bhi nahi badla: mass wahi rehta hai, bas khinchaav kam hai. Aur chaand par gravity dharti ka lagbhag chhatha hissa hai.\n\nSources: NASA JPL, NASA Mars Fact Sheet, Caltech IPAC Cool Cosmos, Wikipedia (Mars, Gravity of Mars, Moon, Mass versus weight).\nPhotos: NASA (public domain).\n\nComment karo: tumhaara Mangal waala wazan kitna hoga? 👇",
 yt_title="Mars Par Tumhaara Wazan Kitna Hoga? 🔴 | Kya Baat Facts #Shorts",
 comment="Tumhaara Mars waala wazan kitna? 👇",
 tags=["#KyaBaatFacts", "#AgarAisaHoToh", "#Mars", "#Space", "#Gravity", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "MARS PAR WAZAN?", "stamp": "SIRF 38%!", "line": "60 kg becomes ~23", "badge": "AGAR AISA HO TOH?", "art_shift": 0},
 score_prompt="Airy space underscore: floaty synth pads, soft pulsing arpeggios and light weightless chimes with a curious tension under the setup, a bright cosmic swell with a comic 'boing' accent at the '60 kilos becomes 23' reveal around 25 seconds, a gentle wonder moment for the Moon comparison, then a bouncy upbeat groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] अगर तुम मंगल ग्रह पर जाओ, तो मशीन, तुम्हारा सिर्फ़ अड़तीस परसेंट वज़न दिखाएगी!", "en": "On Mars the scale shows just 38%!", "card": ["MARS PAR WAZAN?", "SIRF 38%!"]},
        {"hi": "[curious] साठ किलो का इंसान, मंगल पर, सिर्फ़ तेईस किलो!", "en": "60 kg on Earth, about 23 on Mars!", "card": ["60 KG", "MARS PAR ~23!"]}])
