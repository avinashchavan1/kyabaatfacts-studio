import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R097", title="Hawai jahaz zyaadatar safed kyun hote hain?", category="Aisa Kyun?",
 shots=[
  {"en": "Ever noticed most planes are white? It's not about style... there are some very smart reasons!",
   "units": ["[excited] कभी ग़ौर किया, ज़्यादातर हवाई जहाज़ सफ़ेद क्यों होते हैं?", "[curious] ये स्टाइल नहीं... इसके पीछे बड़े स्मार्ट कारण हैं!"],
   "card": [["HAWAI JAHAZ SAFED KYUN?", None], ["SMART REASONS!", "#FF4B3E"]]},
  {"en": "Reason one: white reflects sunlight. MIT professor John Hansman says it keeps the plane from heating up and protects it from sun damage.",
   "units": ["[curious] पहला कारण: सफ़ेद रंग, धूप को लौटा देता है.", "[serious] MIT के प्रोफ़ेसर जॉन हैन्समैन कहते हैं, इससे जहाज़ गरम नहीं होता, और धूप से नुक़सान नहीं होता."],
   "cite": "Business Insider (via Yahoo News) · Flying Magazine"},
  {"en": "Parts made of plastic, fibreglass and carbon fibre, like the nose cone, are especially sensitive to heat, so they're almost always white.",
   "units": ["[curious] प्लास्टिक, फ़ाइबरग्लास और कार्बन फ़ाइबर वाले हिस्से, जैसे जहाज़ की नाक...", "[playfully] गर्मी से सबसे ज़्यादा डरते हैं, इसलिए लगभग हमेशा सफ़ेद!"],
   "cite": "Flightradar24 · Flying Magazine"},
  {"en": "Reason two: on white paint, cracks, dents and oil leaks are much easier to spot during inspections! Kya baat hai!",
   "units": ["[curious] दूसरा कारण: सफ़ेद रंग पे दरारें, डेंट और तेल का रिसाव...", "[amazed] जाँच के वक़्त, तुरंत दिख जाते हैं!", "क्या बात है!"],
   "cite": "Flightradar24 · The Points Guy", "reveal": True},
  {"en": "And white paint fades less than colours, so planes need repainting less often. That saves money!",
   "units": ["[curious] और सफ़ेद रंग, बाक़ी रंगों से कम फीका पड़ता है...", "[excited] तो बार-बार पेंट नहीं करना पड़ता. पैसे बचते हैं!"],
   "cite": "Flightradar24 · Slashgear"},
  {"en": "So next time you see a white plane... it's staying cool, safe and cheap!",
   "units": ["[playfully] तो अगली बार सफ़ेद जहाज़ दिखे...", "[excited] वो ठंडा, सुरक्षित, और सस्ता भी है!"]},
  {"cta": True}],
 claims=[
  {"claim": "White reflects sunlight, minimising heating and solar damage (MIT Prof. R. John Hansman to Business Insider)", "ref": "Business Insider via Yahoo; Flying Magazine", "sources": ["https://ca.news.yahoo.com/why-planes-nearly-always-painted-123118842.html", "https://www.flyingmag.com/why-are-so-many-airplanes-painted-white/"]},
  {"claim": "Plastic, fibreglass and carbon-fibre parts (e.g. nose cone) need the most heat protection, so they are usually white", "ref": "Flightradar24; Flying Magazine", "sources": ["https://www.flightradar24.com/blog/aviation-explainer-series/why-are-aircraft-white/", "https://www.flyingmag.com/why-are-so-many-airplanes-painted-white/"]},
  {"claim": "Cracks, damage and oil leaks are easier to spot on white", "ref": "Flightradar24; The Points Guy", "sources": ["https://www.flightradar24.com/blog/aviation-explainer-series/why-are-aircraft-white/", "https://thepointsguy.com/airline/why-are-most-aircraft-painted-predominantly-white/"]},
  {"claim": "Coloured liveries fade and need more frequent repainting; white is cheaper to maintain", "ref": "Flightradar24; Slashgear", "sources": ["https://www.flightradar24.com/blog/aviation-explainer-series/why-are-aircraft-white/", "https://www.slashgear.com/1648334/commercial-airplanes-painted-white-reason"]}],
 research="""# R097 · Hawai jahaz zyaadatar safed kyun hote hain? (Aisa Kyun?)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Reflects sunlight, less heating/solar damage (Hansman, MIT) | Yahoo/Business Insider ; https://www.flyingmag.com/why-are-so-many-airplanes-painted-white/ |
| C2 | Composite parts (nose cone) white | https://www.flightradar24.com/blog/aviation-explainer-series/why-are-aircraft-white/ ; Flying |
| C3 | Damage/leaks easier to spot | Flightradar24 ; The Points Guy |
| C4 | Less fading → less repainting, cheaper | Flightradar24 ; Slashgear |

Skipped: paint-weight numbers and resale-value claims (not verified).
No photos (airliners carry airline logos).
""",
 vis_js="""const VIS = {
  1: { bg: 'sky', hero: { emoji: '✈️', anim: 'fly' }, card: true },
  2: { bg: 'sky', hero: { emoji: '☀️', anim: 'pulse' }, labels: [{ text: 'KAARAN 1: DHOOP LAUTAAO', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'JAHAZ THANDA RAHE!', at: 's2+0.3', y: 560, size: 80 } },
  3: { bg: 'sky', hero: { emoji: '🛩️', anim: 'fly' }, list: { items: ['PLASTIC', 'FIBERGLASS', 'CARBON FIBER'], at: 0.4, gap: 0.8, y: 380 },
       stamp: { text: 'GARMI SE DARTE!', at: 's2+0.3', y: 760, size: 64 } },
  4: { bg: 'sky', hero: { emoji: '🔍', anim: 'pulse' }, labels: [{ text: 'KAARAN 2: SAAF DIKHE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DARAAR, DENT, TEL: TURANT!', at: 's2+0.3', y: 560, size: 64 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🎨', anim: 'bob' }, labels: [{ text: 'KAM FEEKA PADTA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PAISE BACHTE!', at: 's2+0.3', y: 560, size: 90 } },
  6: { bg: 'sky', hero: { emoji: '✈️', anim: 'fly' }, labels: [{ text: 'SAFED JAHAZ =', at: 0.2, until: 's2' }],
       stamp: { text: 'THANDA · SURAKSHIT · SASTA!', at: 's2+0.3', size: 60 } },
  7: { cta: true },
};""",
 avoid=["airline logos", "unverified paint-weight numbers"],
 verify_note="Sun reflection (Hansman/BI, Flying); composite parts white (Flightradar24); damage visibility (Flightradar24, TPG); fading/cost (Flightradar24, Slashgear).",
 caption="Kabhi gaur kiya, zyaadatar hawai jahaz safed kyun hote hain? Style nahi, smart reasons! ✈️\n\nSafed rang dhoop lauta deta hai: jahaz garam nahi hota aur dhoop se nuksaan nahi hota (MIT ke Prof. John Hansman). Plastic, fiberglass, carbon fiber waale hisse (jaise jahaz ki naak) garmi se sabse zyaada darte hain. Safed pe daraarein, dent aur tel ka risaav turant dikh jaata hai! Aur safed kam pheeka padta hai, toh paise bachte hain.\n\nSources: Business Insider, Flying Magazine, Flightradar24, The Points Guy, Slashgear.\n\nComment karo: tumne pehli baar hawai jahaz mein kab safar kiya? 👇",
 yt_title="Hawai Jahaz Safed Kyun Hote Hain? ✈️ | Kya Baat Facts #Shorts",
 comment="Pehli flight kab li? 👇",
 tags=["#KyaBaatFacts", "#AisaKyun", "#Aviation", "#Airplane", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "HAWAI JAHAZ SAFED KYUN?", "stamp": "SMART REASONS!", "line": "Why most planes are white", "badge": "AISA KYUN?", "art_shift": 0},
 score_prompt="Breezy, uplifting aviation underscore: airy synth pads, a gentle jet-whoosh swell and light propulsive percussion, a clean bright lift at the 'cracks and leaks are easy to spot' reveal around 30 seconds, soaring for the loop. No vocals.",
 hooks=[{"hi": "[excited] ज़्यादातर हवाई जहाज़ सफ़ेद क्यों होते हैं?", "en": "Why are most planes white?", "card": ["HAWAI JAHAZ SAFED KYUN?", "SMART REASONS!"]},
        {"hi": "[curious] हवाई जहाज़ का सफ़ेद रंग, उसे ठंडा भी रखता है और सुरक्षित भी!", "en": "A plane's white paint keeps it cool and safe!", "card": ["SAFED RANG =", "THANDA + SAFE!"]}])
