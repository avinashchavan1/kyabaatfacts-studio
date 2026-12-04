import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R158", title="Duniya ke sabse lambe railway platforms mein: Hubballi, 1,507 m", category="Duniya Ke Record",
 shots=[
  {"en": "The world's longest railway platform is in India! It's about one and a half kilometres long!",
   "units": ["[excited] दुनिया का सबसे लंबा रेलवे प्लेटफ़ॉर्म, भारत में है!", "[amazed] पूरा, लगभग डेढ़ किलोमीटर लंबा!"],
   "card": [["DUNIYA KA SABSE LAMBA", None], ["PLATFORM: 1,507 M!", "#FF4B3E"]]},
  {"en": "It's at Shree Siddharoodha Swamiji Hubballi Junction in Karnataka. Its platform is 1,507 metres long.",
   "units": ["[curious] ये है, कर्नाटक का, श्री सिद्धारूढ़ स्वामीजी हुबली जंक्शन.", "[excited] इसका प्लेटफ़ॉर्म, पूरे एक हज़ार पाँच सौ सात मीटर का है!"],
   "cite": "Wikipedia · Business Today"},
  {"en": "In March 2023, Guinness World Records recognised it as the world's longest railway platform.",
   "units": ["[excited] मार्च दो हज़ार तेईस में, गिनीज़ वर्ल्ड रिकॉर्ड्स ने इसे, दुनिया का सबसे लंबा रेलवे प्लेटफ़ॉर्म माना!"],
   "cite": "Business Today · The Federal"},
  {"en": "How long is that? Nearly four laps of a 400-metre running track! Walking end to end at a normal pace takes about 18 minutes! Kya baat hai!",
   "units": ["[curious] कितना लंबा? चार सौ मीटर वाले रनिंग ट्रैक के, लगभग चार चक्कर!", "[amazed] आराम से चलो, तो एक सिरे से दूसरे तक, करीब अठारह मिनट!", "क्या बात है!"],
   "cite": "1,507 m ÷ 400 m ≈ 3.8 laps · at ~5 km/h", "reveal": True},
  {"en": "Fun part: platform 1 and platform 8 are on the same long platform, split into two parts. So two trains can stand on it at the same time.",
   "units": ["[playfully] मज़ेदार बात: प्लेटफ़ॉर्म नंबर एक, और नंबर आठ, एक ही लंबे प्लेटफ़ॉर्म के, दो हिस्से हैं.", "[excited] यानी एक साथ, दो ट्रेनें खड़ी हो सकती हैं!"],
   "cite": "Wikipedia · The Federal"},
  {"en": "The old record holder was also Indian: Gorakhpur, about 1,366 metres, since 2013. Now it's number two!",
   "units": ["[curious] पुराना रिकॉर्ड भी, भारत का ही था: गोरखपुर, लगभग एक हज़ार तीन सौ छियासठ मीटर, दो हज़ार तेरह से.", "[playfully] अब वो, नंबर दो पर है!"],
   "cite": "Wikipedia (Gorakhpur Junction)"},
  {"en": "So next time you're about to miss a train... just hope it's not leaving from the end of Hubballi's platform!",
   "units": ["[playfully] तो अगली बार ट्रेन छूटने वाली हो...", "[laughs] बस दुआ करो, कि वो हुबली के प्लेटफ़ॉर्म के, आख़िरी सिरे पर न खड़ी हो!"]},
  {"cta": True}],
 claims=[
  {"claim": "Shree Siddharoodha Swamiji Hubballi Junction (Karnataka) has a 1,507 m platform, the longest railway platform in the world (as of March 2023)", "ref": "Wikipedia (Hubballi Junction); Business Today", "sources": ["https://en.wikipedia.org/wiki/Hubballi_Junction_railway_station", "https://businesstoday.in/visualstories/trending/hubballi-railway-station-in-karnataka-sets-guinness-record-for-worlds-longest-railway-platform-26376-15-03-2023"]},
  {"claim": "Guinness World Records recognised it in March 2023; dedicated to the nation on 12 March 2023", "ref": "Business Today; The Federal", "sources": ["https://businesstoday.in/visualstories/trending/hubballi-railway-station-in-karnataka-sets-guinness-record-for-worlds-longest-railway-platform-26376-15-03-2023", "https://thefederal.com/news/hubballi-in-karnataka-gets-worlds-longest-railway-platform"]},
  {"claim": "Platform no. 1 and no. 8 are two parts of the same long platform; two trains can use it at once", "ref": "Wikipedia (Hubballi Junction); The Federal", "sources": ["https://en.wikipedia.org/wiki/Hubballi_Junction_railway_station", "https://thefederal.com/news/hubballi-in-karnataka-gets-worlds-longest-railway-platform"]},
  {"claim": "Gorakhpur Junction's 1,366.33 m platform (remodelled yard opened 6 Oct 2013) is now the world's second longest", "ref": "Wikipedia (Gorakhpur Junction); India.com", "sources": ["https://en.wikipedia.org/wiki/Gorakhpur_Junction_railway_station", "https://www.india.com/news/india/sss-hubballi-junction-indian-railways-irctc-world-longest-railway-platform-russia-china-united-station-gorakhpur-junction-uttar-pradesh-karnataka-7863436/"]}],
 research="""# R158 · Duniya ke sabse lambe railway platforms mein: Hubballi, 1,507 m (Duniya Ke Record)

Researched 4 Dec 2026. Wikipedia pages read through the Wikipedia API; news sites (Business Today, The Federal, India.com,
Construction World) are refused by this environment's network proxy, so they are "snippet only" (search result text).

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | SSS Hubballi Junction, platform 1,507 m, world's longest as of March 2023 | https://en.wikipedia.org/wiki/Hubballi_Junction_railway_station ; Business Today | page read (Wikipedia); news snippet only |
| C2 | Guinness recognition early March 2023; dedicated 12 March 2023 | Business Today ; The Federal ; Construction World | snippet only (several outlets agree) |
| C3 | Platforms 1 and 8 are the same long platform split in two; two trains at once | Wikipedia (Hubballi) ; The Federal ("two trains can be flagged off simultaneously") | page read (Wikipedia); Federal snippet only |
| C4 | Gorakhpur 1,366.33 m (with ramp) since 6 Oct 2013, now second longest | https://en.wikipedia.org/wiki/Gorakhpur_Junction_railway_station ; India.com | page read (Wikipedia); snippet only |
| M1 | ~3.8 laps of a 400 m track; ~18 min at ~5 km/h | arithmetic: 1507/400 = 3.77; 1.507 km ÷ 5 km/h = 18 min | own maths |

Notes: sources differ on whether it is "platform 1" or "platform 8" (Wikipedia explains both are the same platform). Gorakhpur is
also quoted as 1,336 m in some news (likely a typo); used Wikipedia's 1,366.33 m. Narration says "lagbhag" for both. Skipped the
"Rs 20 crore" cost (news snippets only) and "6 of the top 7 are Indian" (listicles).
## Proof photo: Commons \"Main Platform of Hubli Railway Station from the overbridge - panoramio.jpg\" (Deepak Patil, CC BY-SA 3.0), shot 2, cropped to drop a shop sign; older photo (before the 2023 extension), labelled PURANI PHOTO; people are small and not identifiable.
""",
 vis_js="""const VIS = {
  1: { bg: 'sky', hero: ['🚆', '💨'], card: true },
  2: { bg: 'sky', proof: { key: 'station', at: 0.3, len: 's2+0.4', label: 'ASLI · HUBBALLI (PURANI PHOTO)', credit: 'Deepak Patil · Wikimedia · CC BY-SA 3.0', focus: [0.4, 0.35], zoom: 1.4, notes: [{ x: 0.4, y: 0.42, r: 0.12, at: 1.2, text: 'PLATFORM AAGE TAK...', tx: 0.6, ty: 0.75 }] },
       hero: { emoji: '🚉', anim: 'bob' }, counter: { from: 0, to: 1507, unit: 'METRE', at: 's2+0.4', y: 640, size: 110 } },
  3: { bg: 'sky', hero: { emoji: '🏆', anim: 'pulse' }, labels: [{ text: 'MARCH 2023', at: 0.2, fill: KB.Y }],
       stamp: { text: 'GUINNESS RECORD!', at: 1.4, y: 600, size: 96 } },
  4: { bg: 'sky', hero: { emoji: '🏃', anim: 'fly' }, hero2: { emoji: '⏱️', at: 's2', anim: 'pulse' },
       big: { text: '400 M TRACK × ~4', at: 0.8, until: 's2', y: 600, size: 84, col: KB.W, stroke: 14 },
       stamp: { text: '~18 MINUTE PAIDAL!', at: 's2+0.4', y: 600, size: 84 }, kya: 's3' },
  5: { bg: 'sky', hero: ['🚆', '🚆'], labels: [{ text: 'PLATFORM 1 + 8 = EK HI!', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DO TRAINS EK SAATH!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'sky', hero: { emoji: '🥈', anim: 'bob' }, compare: { a: ['HUBBALLI', 1507], b: ['GORAKHPUR', 1366], at: 0.6, until: 's2', unit: 'M', y: 560 },
       stamp: { text: 'AB NUMBER 2!', at: 's2+0.3', y: 560, size: 100 } },
  7: { bg: 'sky', hero: { emoji: '😅', anim: 'shake' }, labels: [{ text: 'TRAIN CHHOOTNE WAALI HO...', at: 0.2, until: 's2' }],
       stamp: { text: 'AAKHRI SIRA NAHI!', at: 's2+0.3', size: 84 } },
  8: { cta: true },
};""",
 photos={"station": "proof_station.jpg"},
 media=[{"file": "src/proof_station.jpg", "what": "Main platform of Hubballi (Hubli) railway station seen from the overbridge (older photo, before the 2023 extension) (cropped)", "source": "https://commons.wikimedia.org/w/index.php?curid=56919256", "license": "CC BY-SA 3.0", "credit": "Deepak Patil / Wikimedia Commons", "shot": 2}],
 avoid=["exact cost", "'6 of top 7 platforms are Indian' (listicles)", "calling it 'platform 8' alone"],
 verify_note="Hubballi 1,507 m longest (Guinness, March 2023), platforms 1 and 8 one platform, Gorakhpur 1,366 m second (Wikipedia read; Business Today, The Federal, India.com snippets).",
 caption="Duniya ka sabse lamba railway platform Bhaarat mein hai! Poora 1,507 metre, lagbhag dedh kilometre 🚆\n\nShree Siddharoodha Swamiji Hubballi Junction (Karnataka) ko March 2023 mein Guinness World Records ne duniya ka sabse lamba platform maana. 400 m wale track ke lagbhag 4 chakkar! Aaraam se chalo toh ek sire se doosre tak kareeb 18 minute. Platform 1 aur 8 ek hi lambe platform ke do hisse hain. Purana record bhi Bhaarat ka tha: Gorakhpur, lagbhag 1,366 m.\n\nSources: Wikipedia (Hubballi Junction, Gorakhpur Junction), Business Today, The Federal, India.com.\nPhoto credit on screen (Wikimedia Commons).\n\nComment karo: tumne sabse lamba platform kaunsa dekha hai? 👇",
 yt_title="Duniya Ka Sabse Lamba Platform: Hubballi 1,507 m 🚆 | Kya Baat Facts #Shorts",
 comment="Sabse lamba platform kaunsa dekha? 👇",
 tags=["#KyaBaatFacts", "#DuniyaKeRecord", "#Hubballi", "#IndianRailways", "#GuinnessWorldRecords", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "DUNIYA KA SABSE LAMBA", "stamp": "PLATFORM: 1,507 M!", "line": "Hubballi, Karnataka", "badge": "DUNIYA KE RECORD", "art_shift": 0},
 score_prompt="Train-journey underscore: rhythmic chugging percussion and a light tabla groove with a rising tension under the setup, a big brass-and-strings triumphant lift at the 'nearly four laps of a running track' reveal around 22 seconds, then a playful upbeat rail-rhythm groove with a whistle-like synth for the loop. No vocals.",
 hooks=[{"hi": "[excited] दुनिया का सबसे लंबा रेलवे प्लेटफ़ॉर्म, भारत में है!", "en": "The world's longest platform is in India!", "card": ["DUNIYA KA SABSE LAMBA", "PLATFORM: 1,507 M!"]},
        {"hi": "[curious] एक प्लेटफ़ॉर्म, जिसे पैदल पार करने में, अठारह मिनट लगें?", "en": "A platform that takes 18 minutes to walk?", "card": ["18 MINUTE KA", "PLATFORM!"]}])
