import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R064", title="Space station pe din mein 16 baar suraj ugta hai", category="Antriksh",
 shots=[
  {"en": "On the space station, the Sun doesn't rise once a day... it rises about 16 times!",
   "units": ["[excited] स्पेस स्टेशन पे, सूरज दिन में एक बार नहीं...", "[amazed] करीब सोलह बार उगता है!"],
   "card": [["DIN MEIN 16 BAAR", None], ["SURAJ UGTA HAI!", "#FF4B3E"]]},
  {"en": "The International Space Station flies about 400 km above us, at about 28,000 km per hour!",
   "units": ["[curious] इंटरनेशनल स्पेस स्टेशन, हमसे करीब चार सौ किलोमीटर ऊपर घूमता है...", "[amazed] अट्ठाईस हज़ार किलोमीटर प्रति घंटे की रफ़्तार से!"],
   "cite": "NASA"},
  {"en": "So fast that it goes around the whole Earth in about 90 minutes... 15 to 16 times a day!",
   "units": ["[curious] इतना तेज़, कि पूरी धरती का एक चक्कर, बस करीब नब्बे मिनट में...", "[excited] दिन में पंद्रह-सोलह चक्कर!"],
   "cite": "NASA JSC (orbit tutorial)"},
  {"en": "Every lap brings one sunrise and one sunset. So roughly every 45 minutes, day... then night! Kya baat hai!",
   "units": ["[curious] हर चक्कर में, एक सूर्योदय और एक सूर्यास्त.", "[amazed] यानी लगभग हर पैंतालीस मिनट में दिन... फिर रात!", "क्या बात है!"],
   "cite": "NASA Earth Observatory", "reveal": True},
  {"en": "Astronaut Sunita Williams spent about nine months up there in 2024-25... that's thousands of sunrises!",
   "units": ["[curious] एस्ट्रोनॉट सुनीता विलियम्स, दो हज़ार चौबीस-पच्चीस में, करीब नौ महीने वहाँ रहीं...", "[excited] यानी हज़ारों सूर्योदय!"],
   "cite": "NASA · Business Today"},
  {"en": "So when you see one sunrise... up there, they've already seen several!",
   "units": ["[playfully] तो जब तुम एक सूर्योदय देखते हो...", "[excited] वहाँ ऊपर, कई बार हो चुका होता है!"]},
  {"cta": True}],
 claims=[
  {"claim": "The ISS orbits roughly 400 km up at about 28,000 km/h (17,500 mph)", "ref": "NASA", "sources": ["https://www.nasa.gov/international-space-station/space-station-facts-and-figures/", "https://svs.gsfc.nasa.gov/cgi-bin/details.cgi?aid=10766"]},
  {"claim": "Each orbit takes about 90-93 minutes; 15.5-15.9 orbits a day", "ref": "NASA JSC (orbit tutorial)", "sources": ["https://eol.jsc.nasa.gov/Tools/orbitTutorial.htm"]},
  {"claim": "The crew sees 15 or 16 sunrises and sunsets every day", "ref": "NASA Earth Observatory", "sources": ["https://science.nasa.gov/earth/earth-observatory/sunrise-to-sunset-aboard-the-space-station-44425"]},
  {"claim": "Sunita Williams stayed on the ISS for about nine months in 2024-25", "ref": "NASA; Business Today", "sources": ["https://www.businesstoday.in/visualstories/money/a-full-orbit-every-90-minutes-sunita-williams-is-seeing-16-sunrises-and-sunsets-each-day-at-the-iss-184549-06-11-2024"]}],
 research="""# R064 · Space station pe din mein 16 baar suraj ugta hai (Antriksh)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | ~400 km, ~28,000 km/h (17,500 mph) | https://www.nasa.gov/international-space-station/space-station-facts-and-figures/ ; NASA SVS |
| C2 | 90–93 min/orbit; 15.5–15.9 orbits/day → "pandrah-solah" | https://eol.jsc.nasa.gov/Tools/orbitTutorial.htm |
| C3 | 15 or 16 sunrises/sunsets a day → "karib solah" | https://science.nasa.gov/earth/earth-observatory/sunrise-to-sunset-aboard-the-space-station-44425 |
| C4 | Sunita Williams ~9 months on ISS (Jun 2024 – Mar 2025): ~270 days × ~15.5 ≈ 4,000+ sunrises ("hazaaron") | Business Today ; NASA |

## Proof photos (NASA, public domain)
- `station` (shot 2): the ISS photographed by the Expedition 56 crew, iss056e201248.
- `sunrise` (shot 4): an orbital sunrise above Namibia, iss072e487315.
""",
 vis_js="""const VIS = {
  1: { bg: 'space', hero: { emoji: '🌅', anim: 'pulse' }, card: true },
  2: { bg: 'space', proof: { key: 'station', at: 0.4, len: 4.2, label: 'ASLI · SPACE STATION', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🛰️', anim: 'fly' }, counter: { to: 28000, unit: 'KM/GHANTA!', at: 's2+0.2', dur: 1.4, y: 470, col: KB.Y } },
  3: { bg: 'space', hero: { emoji: '🌍', anim: 'pulse' }, counter: { to: 90, unit: 'MINUTE = 1 CHAKKAR', at: 0.5, dur: 1.2, y: 470, until: 's2', col: KB.Y },
       stamp: { text: 'DIN MEIN 15-16 CHAKKAR!', at: 's2+0.2', y: 560, size: 66 } },
  4: { bg: 'space', proof: { key: 'sunrise', at: 0.3, len: 's2+1.2', label: 'ASLI · SPACE SE SUNRISE', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🌗', anim: 'pulse' }, stamp: { text: 'HAR ~45 MIN: DIN → RAAT!', at: 's2+1.3', y: 560, size: 64 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '👩‍🚀', anim: 'bob' }, labels: [{ text: 'SUNITA WILLIAMS · 2024-25', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'HAZAARON SUNRISE!', at: 's2+0.2', y: 560, size: 80 } },
  6: { bg: 'space', hero: { emoji: '🌄', anim: 'pulse' }, labels: [{ text: 'TUMHARA 1 SUNRISE...', at: 0.2, until: 's2' }],
       stamp: { text: 'WAHAN KAI BAAR!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"station": "proof_station.jpg", "sunrise": "proof_sunrise.jpg"},
 avoid=["an exact '16' as fixed (it's 15–16)", "unverified sleep-schedule details"],
 verify_note="~400 km, ~28,000 km/h (NASA); 90–93 min, 15.5–15.9 orbits/day (NASA JSC); 15–16 sunrises (NASA Earth Observatory); Sunita Williams ~9 months 2024–25 (Business Today).",
 caption="Space station pe suraj din mein ek nahi, karib 16 baar ugta hai! 🌅🛰️\n\nISS ~400 km upar ~28,000 km/ghanta ki raftaar se ghoomta hai, aur dharti ka ek chakkar bas ~90 minute mein! Din mein 15-16 chakkar, har chakkar mein ek sunrise aur ek sunset. Sunita Williams 2024-25 mein ~9 mahine wahan rahin, yaani hazaaron sunrise!\n\nSources: NASA, NASA JSC, NASA Earth Observatory, Business Today.\nPhotos: NASA (public domain).\n\nComment karo: tumne aakhri sunrise kab dekha tha? 👇",
 yt_title="Space Station Pe Din Mein 16 Baar Suraj Ugta Hai! 🌅 | Kya Baat Facts #Shorts",
 comment="Aakhri sunrise kab dekha? 👇",
 tags=["#KyaBaatFacts", "#Antriksh", "#ISS", "#Space", "#NASA", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "DIN MEIN 16 BAAR", "stamp": "SURAJ UGTA HAI!", "line": "16 sunrises a day on the ISS", "badge": "ANTRIKSH", "art_shift": 0},
 score_prompt="Fast, shimmering orbital underscore: a quick looping synth arpeggio like spinning around the planet, airy pads that brighten and dim like day and night, a radiant sunrise swell at the 'every 45 minutes day then night' reveal around 30 seconds, uplifting for the loop. No vocals.",
 hooks=[{"hi": "[excited] स्पेस स्टेशन पे, सूरज दिन में करीब सोलह बार उगता है!", "en": "The Sun rises ~16 times a day on the ISS!", "card": ["DIN MEIN 16 BAAR", "SURAJ UGTA HAI!"]},
        {"hi": "[amazed] वहाँ हर पैंतालीस मिनट में, दिन से रात हो जाती है!", "en": "Day turns to night every 45 minutes up there!", "card": ["HAR 45 MINUTE", "DIN → RAAT!"]}])
