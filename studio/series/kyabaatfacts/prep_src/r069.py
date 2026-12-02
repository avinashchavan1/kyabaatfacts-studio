import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R069", title="Duniya ka sabse bada jharna samundar ke andar hai!", category="Samundar Ke Raaz",
 shots=[
  {"en": "The world's biggest waterfall isn't on land... it's hidden under the ocean!",
   "units": ["[excited] दुनिया का सबसे बड़ा झरना, ज़मीन पे नहीं...", "[amazed] समुंदर के अंदर छुपा है!"],
   "card": [["SABSE BADA JHARNA", None], ["SAMUNDAR KE ANDAR!", "#FF4B3E"]]},
  {"en": "It's in the Denmark Strait, between Greenland and Iceland. It's called the Denmark Strait cataract.",
   "units": ["[curious] ये है ग्रीनलैंड और आइसलैंड के बीच, डेनमार्क स्ट्रेट में.", "[playfully] नाम है, डेनमार्क स्ट्रेट कैटरैक्ट!"],
   "cite": "NOAA Ocean Service"},
  {"en": "How can there be a waterfall in water? Ice-cold, heavy water from the north sinks under the warmer, lighter water... and pours down to the deep.",
   "units": ["[curious] पानी के अंदर झरना कैसे? उत्तर का बर्फ़ीला, भारी पानी...", "[amazed] हल्के, गरम पानी के नीचे फिसलकर, गहराई में गिरता है!"],
   "cite": "NOAA · Live Science"},
  {"en": "It falls about 3,500 metres! Angel Falls, the tallest on land, is just 979 metres. More than three times taller! Kya baat hai!",
   "units": ["[curious] ये गिरता है करीब साढ़े तीन हज़ार मीटर! ज़मीन का सबसे ऊँचा झरना, एंजल फ़ॉल्स, बस नौ सौ उनासी मीटर.", "[amazed] यानी तीन गुना से भी ऊँचा!", "क्या बात है!"],
   "cite": "NOAA Ocean Service", "reveal": True},
  {"en": "And it carries millions of cubic metres of water every second. Guinness calls it the largest waterfall on Earth!",
   "units": ["[curious] और हर सेकंड, लाखों-करोड़ों लीटर... करीब पचास लाख घन मीटर पानी!", "[excited] गिनीज़ इसे धरती का सबसे बड़ा झरना मानता है!"],
   "cite": "Guinness World Records"},
  {"en": "So the biggest waterfall on Earth... is one no one has ever seen!",
   "units": ["[playfully] तो धरती का सबसे बड़ा झरना...", "[excited] वो है, जिसे किसी ने देखा ही नहीं!"]},
  {"cta": True}],
 claims=[
  {"claim": "The world's largest waterfall is in the ocean beneath the Denmark Strait (between Greenland and Iceland)", "ref": "NOAA Ocean Service", "sources": ["https://oceanservice.noaa.gov/facts/largest-waterfall.html"]},
  {"claim": "It forms where cold, dense water from the north flows under warmer, lighter water and sinks down the slope", "ref": "NOAA; Live Science", "sources": ["https://oceanservice.noaa.gov/facts/largest-waterfall.html", "https://www.livescience.com/planet-earth/rivers-oceans/denmark-strait-cataract-the-worlds-largest-waterfall-hidden-underwater-and-unlike-any-other-on-land"]},
  {"claim": "It drops about 11,500 ft (~3,505 m); Angel Falls drops 3,212 ft (979 m)", "ref": "NOAA Ocean Service", "sources": ["https://oceanservice.noaa.gov/facts/largest-waterfall.html"]},
  {"claim": "It carries around 5 million m³ of water per second; Guinness lists it as the largest waterfall", "ref": "Guinness World Records", "sources": ["https://www.guinnessworldrecords.com/world-records/116231-largest-waterfall-current"]}],
 research="""# R069 · Duniya ka sabse bada jharna samundar ke andar hai! (Samundar Ke Raaz)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Denmark Strait, ocean floor; largest waterfall | https://oceanservice.noaa.gov/facts/largest-waterfall.html |
| C2 | Cold dense water sinks under warmer water | NOAA ; Live Science |
| C3 | ~11,500 ft (3,505 m) vs Angel Falls 3,212 ft (979 m) → 3.6× ("teen guna se bhi ooncha") | NOAA |
| C4 | ~5 million m³/s (Guinness); NOAA figure ~3.5 million → narration says "karib pachaas laakh" citing Guinness | https://www.guinnessworldrecords.com/world-records/116231-largest-waterfall-current |

No photos (it is invisible underwater).
""",
 vis_js="""const VIS = {
  1: { bg: 'sea', hero: { emoji: '🌊', anim: 'bob' }, hero2: { emoji: '🤿', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sea', hero: { emoji: '🗺️', anim: 'bob' }, labels: [{ text: 'GREENLAND ↔ ICELAND', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DENMARK STRAIT CATARACT', at: 's2+0.2', y: 560, size: 62 } },
  3: { bg: 'sea', hero: { emoji: '🧊', anim: 'bob' }, labels: [{ text: 'THANDA = BHAARI', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '⬇️', at: 's2', anim: 'shake' }, stamp: { text: 'GEHRAAI MEIN GIRTA HAI!', at: 's2+0.6', y: 560, size: 64 } },
  4: { bg: 'sea', hero: { emoji: '📏', anim: 'pulse' },
       compare: { a: ['DENMARK STRAIT', 3505], b: ['ANGEL FALLS', 979], unit: 'm', at: 0.8, y: 430 }, stamp: { text: '3 GUNA SE ZYAADA!', at: 's2+0.3', y: 640, size: 72 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🏆', anim: 'pulse' }, counter: { to: 5000000, unit: 'M³ / SECOND', at: 0.5, dur: 1.6, y: 470, col: KB.Y },
       stamp: { text: 'GUINNESS: SABSE BADA!', at: 's2+0.3', y: 600, size: 70 } },
  6: { bg: 'sea', hero: { emoji: '👀', anim: 'shake' }, labels: [{ text: 'DHARTI KA SABSE BADA JHARNA...', at: 0.2, until: 's2' }],
       stamp: { text: 'KISI NE DEKHA HI NAHI!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};""",
 avoid=["claiming it looks like a land waterfall", "unsourced 3.2 million figure"],
 verify_note="Denmark Strait cataract, ~3,505 m drop vs Angel Falls 979 m, cold dense water sinking (NOAA, Live Science); ~5 million m³/s and 'largest waterfall' (Guinness).",
 caption="Duniya ka sabse bada jharna zameen pe nahi, samundar ke andar hai! 🌊\n\nGreenland aur Iceland ke beech, Denmark Strait mein, uttar ka barfeela bhaari paani halke garam paani ke neeche phisalkar gehraai mein girta hai. Yeh ~3,500 m girta hai, jabki zameen ka sabse ooncha jharna Angel Falls bas 979 m! Aur har second ~50 laakh ghan meter paani!\n\nSources: NOAA Ocean Service, Live Science, Guinness World Records.\n\nComment karo: tumne sabse bada jharna kaun sa dekha hai? 👇",
 yt_title="Duniya Ka Sabse Bada Jharna Samundar Ke Andar Hai! 🌊 | Kya Baat Facts #Shorts",
 comment="Sabse bada jharna kaun sa dekha? 👇",
 tags=["#KyaBaatFacts", "#SamundarKeRaaz", "#Ocean", "#Waterfall", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SABSE BADA JHARNA", "stamp": "SAMUNDAR KE ANDAR!", "line": "The waterfall hidden under the sea", "badge": "SAMUNDAR KE RAAZ", "art_shift": 0},
 score_prompt="Deep, cinematic ocean underscore: low rumbling cellos and sub-bass like heavy water falling, slow sonar pings, building mystery, a huge awe-filled swell at the 'three times taller than Angel Falls' reveal around 30 seconds, wondrous for the loop. No vocals.",
 hooks=[{"hi": "[excited] दुनिया का सबसे बड़ा झरना, समुंदर के अंदर छुपा है!", "en": "The world's biggest waterfall is under the sea!", "card": ["SABSE BADA JHARNA", "SAMUNDAR KE ANDAR!"]},
        {"hi": "[amazed] एक झरना, जो एंजल फ़ॉल्स से तीन गुना ऊँचा है... और किसी ने देखा नहीं!", "en": "A waterfall 3× Angel Falls that no one has seen!", "card": ["ANGEL FALLS SE", "3 GUNA UNCHA!"]}])
