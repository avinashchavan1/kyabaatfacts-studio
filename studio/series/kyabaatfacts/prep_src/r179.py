import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R179", title="Chand har saal 3.8 cm door ja raha hai", category="Antriksh",
 shots=[
  {"en": "The Moon moves about 3.8 cm farther from us every year! That's roughly how fast our fingernails grow.",
   "units": ["[excited] चाँद हर साल, हमसे करीब तीन पॉइंट आठ सेंटीमीटर दूर जा रहा है!", "[amazed] यानी लगभग उतना, जितना हमारे नाख़ून बढ़ते हैं!"],
   "card": [["CHAAND HAR SAAL", None], ["3.8 CM DOOR!", "#FF4B3E"]]},
  {"en": "How do we know? In 1969, the Apollo 11 astronauts left a special mirror-like reflector on the Moon. Apollo 14, 15 and two Soviet rovers left more.",
   "units": ["[curious] ये पता कैसे चला? उन्नीस सौ उनहत्तर में, अपोलो इलेवन के एस्ट्रोनॉट्स, चाँद पर एक ख़ास शीशे जैसा रिफ़्लेक्टर छोड़ आए.", "[excited] बाद में अपोलो चौदह, पंद्रह, और रूस के दो रोवर्स ने भी, ऐसे रिफ़्लेक्टर लगाए."],
   "cite": "Wikipedia · NASA JPL"},
  {"en": "Scientists on Earth fire lasers at them, and the light comes back in about 2.5 seconds! The distance is measured down to millimetres.",
   "units": ["[excited] धरती से वैज्ञानिक, उन पर लेज़र मारते हैं, और रोशनी, करीब ढाई सेकंड में, वापस आ जाती है!", "[impressed] इससे दूरी, मिलीमीटर तक नापी जाती है!"],
   "cite": "Wikipedia · NASA"},
  {"en": "Years of these measurements gave the answer: the Moon is drifting away by about 3.8 cm every year! Kya baat hai!",
   "units": ["[curious] सालों की नाप से, जवाब मिला:", "[amazed] चाँद हर साल, करीब तीन पॉइंट आठ सेंटीमीटर, दूर खिसक रहा है!", "क्या बात है!"],
   "cite": "Wikipedia · NASA JPL", "reveal": True},
  {"en": "The reason: tides. Earth's tidal bulge pulls the Moon forward, pushing it into a higher orbit. In return, Earth spins slower: the day gets about 2 milliseconds longer every 100 years.",
   "units": ["[curious] वजह है, ज्वार. धरती पर उठे ज्वार, चाँद को आगे खींचते हैं, और चाँद, धीरे-धीरे ऊँचे रास्ते पर चला जाता है.", "[surprised] बदले में, धरती का घूमना धीमा होता है: सौ साल में, दिन करीब दो मिलीसेकंड लंबा!"],
   "cite": "Wikipedia (Tidal acceleration) · Discover · NBC News"},
  {"en": "And India's Chandrayaan-3 Vikram lander carries a tiny NASA reflector too. A NASA orbiter has already pinged it with a laser!",
   "units": ["[excited] और भारत के चंद्रयान-तीन के विक्रम लैंडर पर भी, नासा का एक छोटा रिफ़्लेक्टर है!", "[amazed] चाँद के चक्कर लगाते, नासा के एक ऑर्बिटर ने, उसे लेज़र से छू भी लिया!"],
   "cite": "NASA · ISRO · Wikipedia"},
  {"en": "So next time you look at the Moon, remember... it's 3.8 cm farther away than last year!",
   "units": ["[playfully] तो अगली बार चाँद देखो, तो याद रखना...", "[excited] वो पिछले साल से, तीन पॉइंट आठ सेंटीमीटर दूर है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Lunar laser ranging shows the Moon is receding from Earth at about 3.8 cm per year (roughly the rate fingernails grow)", "ref": "Wikipedia (Lunar Laser Ranging); NASA JPL; EarthSky", "sources": ["https://en.wikipedia.org/wiki/Lunar_Laser_Ranging_experiment", "https://www.jpl.nasa.gov/news/apollo-11-experiment-continues-to-return-valuable-data/", "https://earthsky.org/tonight/wayward-moon-receding-from-earth/"]},
  {"claim": "Retroreflectors were placed by Apollo 11 (21 July 1969), Apollo 14 and 15, and the Soviet Lunokhod 1 and 2", "ref": "Wikipedia (Lunar Laser Ranging); NASA JPL", "sources": ["https://en.wikipedia.org/wiki/Lunar_Laser_Ranging_experiment", "https://www.jpl.nasa.gov/news/the-apollo-experiment-that-keeps-on-giving/"]},
  {"claim": "Laser round trip takes about 2.5 seconds; distance measured with millimetre precision", "ref": "Wikipedia (Lunar Laser Ranging); NASA Goddard eclipse site", "sources": ["https://en.wikipedia.org/wiki/Lunar_Laser_Ranging_experiment", "https://eclipse.gsfc.nasa.gov/help/ApolloLaser.html"]},
  {"claim": "Tidal bulge carried ahead by Earth's rotation boosts the Moon to a higher orbit and slows Earth's rotation; the day lengthens by roughly 1.7-2 ms per century", "ref": "Wikipedia (Tidal acceleration); Discover; NBC News; Scientific American", "sources": ["https://en.wikipedia.org/wiki/Tidal_acceleration", "https://www.discovermagazine.com/the-moons-gradual-retreat-is-lengthening-earth-days-37502", "https://www.nbcnews.com/mach/science/days-earth-are-getting-longer-don-t-get-too-excited-ncna886476"]},
  {"claim": "Chandrayaan-3's Vikram lander carries NASA's Laser Retroreflector Array; NASA's LRO laser altimeter detected its reflection on 12 Dec 2023", "ref": "NASA Science; ISRO; Wikipedia", "sources": ["https://science.nasa.gov/missions/lro/laser-instrument-on-nasas-lro-successfully-pings-indian-moon-lander/", "https://www.isro.gov.in/Chandrayaan-3_lander_Instrument.html", "https://en.wikipedia.org/wiki/Lunar_Laser_Ranging_experiment"]}],
 research="""# R179 · Chand har saal 3.8 cm door ja raha hai (Antriksh)

Researched 4 Dec 2026. Network note: only Wikipedia was readable by curl from this session; NASA/JPL/ISRO/Discover/NBC pages are "snippet only" (search-result text).

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Moon recedes ~3.8 cm/yr (about fingernail growth) | Wikipedia "Lunar Laser Ranging experiments" (Results: "spiraling away ... 3.8 cm/year") ; NASA JPL ; EarthSky (fingernails) | Wikipedia page read; JPL/EarthSky snippet only |
| C2 | Reflectors: Apollo 11 (21 Jul 1969), 14, 15; Lunokhod 1 & 2 | Wikipedia (History) ; NASA JPL | Wikipedia page read; JPL snippet only |
| C3 | Round trip ~2.5 s; millimetre precision | Wikipedia (Principle; Results) ; NASA Goddard eclipse page | Wikipedia page read; NASA snippet only |
| C4 | Tidal bulge boosts Moon, slows Earth; day longer ~1.7-2 ms per century | Wikipedia "Tidal acceleration" ("a little under 2 milliseconds every 100 years") ; Discover (2 ms/100 yr) ; NBC News (1.8 ms) ; Scientific American (1.7 ms) | Wikipedia page read; others snippet only |
| C5 | Chandrayaan-3 Vikram carries NASA LRA; LRO pinged it 12 Dec 2023 | NASA Science ; ISRO lander instruments page ; Wikipedia (lists Chandrayaan-3 reflector) | Wikipedia page read; NASA/ISRO snippet only |

Narration says "about 2 ms" (sources range 1.7-2). Careful wording on Chandrayaan-3: it is pinged by a NASA orbiter (LRO), not from Earth.
Skipped: "the Moon will escape" (it won't, per tidal theory the process stalls), "anomalously high" rate debate, exact average distance.
## Proof photos: NASA as14-67-09386 (shot 2: Apollo 14 laser retroreflector on the Moon), NASA GSFC_20171208_Archive_e000868 (shot 7: full Moon from LRO data).
""",
 vis_js="""const VIS = {
  1: { bg: 'space', hero: { emoji: '🌕', anim: 'bob' }, hero2: { emoji: '💅', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'space', proof: { key: 'lrrr', at: 's2', len: 4.2, label: 'ASLI · CHAAND PAR REFLECTOR (APOLLO 14)', credit: 'NASA · public domain', focus: [0.52, 0.69], zoom: 1.6, notes: [{ x: 0.52, y: 0.7, r: 0.12, at: 1.2, text: 'YE HAI REFLECTOR!', tx: 0.5, ty: 0.32 }] },
       hero: { emoji: '🚀', anim: 'fly' }, labels: [{ text: '1969 · APOLLO 11', at: 0.2, until: 's2', fill: KB.Y }] },
  3: { bg: 'space', hero: ['🌍', '🔦', '🌕'], labels: [{ text: 'LASER JAATA HAI...', at: 0.2, until: 1.6, fill: KB.Y }],
       big: { text: '~2.5 SEC MEIN WAAPAS!', at: 1.6, until: 's2', y: 560, size: 70, col: KB.W }, stamp: { text: 'MILLIMETRE TAK SAHI!', at: 's2+0.3', y: 560, size: 74 } },
  4: { bg: 'space', hero: { emoji: '🌕', anim: 'bob' }, labels: [{ text: 'SAALON KI NAAP...', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '+3.8 CM / SAAL', at: 's2+0.3', y: 560, size: 96, col: KB.W }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🌊', anim: 'bob' }, hero2: { emoji: '🌍', at: 's2', anim: 'spin' }, labels: [{ text: 'JWAAR CHAAND KO KHEENCHTE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '100 SAAL = ~2 MS LAMBA DIN', at: 's2+0.3', y: 560, size: 60 } },
  6: { bg: 'space', hero: { emoji: '🇮🇳', anim: 'pulse' }, hero2: { emoji: '🛰️', at: 's2', anim: 'fly' }, labels: [{ text: 'CHANDRAYAAN-3 · VIKRAM', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NASA ORBITER NE PING KIYA!', at: 's2+0.3', y: 560, size: 60 } },
  7: { bg: 'space', proof: { key: 'moon', at: 0.3, len: 4.2, label: 'ASLI · HAMAARA CHAAND (NASA)', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.25, notes: [] },
       hero: { emoji: '🌕', anim: 'bob' }, stamp: { text: '3.8 CM AUR DOOR!', at: 'end-1.4', y: 560, size: 88 } },
  8: { cta: true },
};""",
 photos={"lrrr": "proof_lrrr.jpg", "moon": "proof_moon.jpg"},
 avoid=["'the Moon will fly away'", "precise current distance", "Vikram reflector pinged from Earth (it was LRO)"],
 verify_note="3.8 cm/yr recession from lunar laser ranging, Apollo 11/14/15 + Lunokhod reflectors, ~2.5 s round trip, mm precision, tides lengthen the day ~1.7-2 ms/century, Chandrayaan-3 NASA LRA pinged by LRO (Wikipedia, NASA JPL, NASA Science, ISRO, Discover, NBC).",
 caption="Chaand har saal humse kareeb 3.8 cm door ja raha hai! Lagbhag utna, jitna humaare naakhoon badhte hain 🌕\n\n1969 mein Apollo 11 ke astronauts chaand par ek khaas reflector chhod aaye. Dharti se laser maaro, roshni kareeb 2.5 second mein waapas, aur doori millimetre tak naap lo! Wajah hai jwaar: woh chaand ko aage kheenchte hain, aur dharti ka ghoomna dheema hota hai (100 saal mein din kareeb 2 millisecond lamba). Chandrayaan-3 ke Vikram lander par bhi NASA ka chhota reflector hai!\n\nSources: Wikipedia, NASA JPL, NASA Science, ISRO, Discover, NBC News.\nPhotos: NASA (public domain).\n\nComment karo: yeh fact pehle pata tha? 👇",
 yt_title="Chaand Har Saal 3.8 cm Door Ja Raha Hai! 🌕 | Kya Baat Facts #Shorts",
 comment="Yeh pehle pata tha? 👇",
 tags=["#KyaBaatFacts", "#Antriksh", "#Moon", "#Apollo11", "#Chandrayaan3", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "CHAAND HAR SAAL", "stamp": "3.8 CM DOOR!", "line": "Measured with lasers", "badge": "ANTRIKSH", "art_shift": 0},
 score_prompt="Airy space wonder underscore: slow shimmering synth pads and a soft ticking pulse like a laser ping under the setup, rising strings as the lasers bounce back, a warm cinematic wonder swell at the '3.8 cm every year' reveal around 25 seconds, then a light bouncy cosmic groove for the loop ending. No vocals.",
 hooks=[{"hi": "[excited] चाँद हर साल, हमसे करीब तीन पॉइंट आठ सेंटीमीटर दूर जा रहा है!", "en": "The Moon drifts 3.8 cm away every year!", "card": ["CHAAND HAR SAAL", "3.8 CM DOOR!"]},
        {"hi": "[curious] चाँद पर एक शीशा है, जिस पर धरती से लेज़र मारते हैं, पता है क्यों?", "en": "There's a mirror on the Moon. Why?", "card": ["CHAAND PAR SHEESHA?", "LASER KE LIYE!"]}])
