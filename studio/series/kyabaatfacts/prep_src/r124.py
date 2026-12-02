import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R124", title="Jantar Mantar: pathar ki ghadi jo 2 second tak sahi time batati hai", category="Desh Ke Ajoobe",
 shots=[
  {"en": "In Jaipur, there's a giant clock made of stone. No battery, no gears, and it's said to tell time to within 2 seconds!",
   "units": ["[excited] जयपुर में, पत्थर की एक विशाल घड़ी है!", "[amazed] ना बैटरी, ना पुर्ज़े, और कहते हैं, ये दो सेकंड तक सही टाइम बताती है!"],
   "card": [["PATTHAR KI GHADI", None], ["2 SECOND TAK SAHI!", "#FF4B3E"]]},
  {"en": "It's the Samrat Yantra, at Jantar Mantar in Jaipur, built for Maharaja Sawai Jai Singh II in the 1700s.",
   "units": ["[curious] ये है, सम्राट यंत्र, जयपुर के जंतर मंतर में.", "[curious] अठारहवीं सदी में, महाराजा सवाई जय सिंह द्वितीय ने बनवाया."],
   "cite": "UNESCO · Wikipedia"},
  {"en": "It's a huge sundial. A giant triangular wall casts a shadow on curved stone scales on both sides.",
   "units": ["[curious] ये एक बहुत बड़ी धूप-घड़ी है.", "[excited] एक विशाल तिकोनी दीवार की परछाईं, दोनों तरफ़ की घुमावदार पत्थर की पट्टियों पर पड़ती है!"],
   "cite": "Jantar Mantar (jantarmantar.org)"},
  {"en": "Because it's so big, the shadow moves fast enough to read very small steps, so it can give time to about 2 seconds! Kya baat hai!",
   "units": ["[curious] इतनी बड़ी होने से, परछाईं इतनी चलती है, कि छोटे-छोटे निशान पढ़े जा सकें...", "[amazed] तो ये, लगभग दो सेकंड तक का समय बता सकती है!", "क्या बात है!"],
   "cite": "jantarmantar.org · Sky at Night", "reveal": True},
  {"en": "To be honest, the sun's shadow edge is a bit blurry, so reading it that precisely isn't easy. But it's still amazing. And since 2010, it's a UNESCO World Heritage Site.",
   "units": ["[serious] सच कहें तो, परछाईं का किनारा थोड़ा धुँधला होता है, तो इतना सटीक पढ़ना आसान नहीं.", "[excited] फिर भी कमाल है! और दो हज़ार दस से, ये यूनेस्को वर्ल्ड हेरिटेज साइट है."],
   "cite": "Wikipedia · UNESCO"},
  {"en": "So a 300-year-old stone clock in Jaipur... still tells time with the sun!",
   "units": ["[playfully] तो जयपुर की, लगभग तीन सौ साल पुरानी पत्थर की घड़ी...", "[excited] आज भी सूरज से टाइम बताती है!"]},
  {"cta": True}],
 claims=[
  {"claim": "The Samrat Yantra at Jantar Mantar, Jaipur, built under Maharaja Sawai Jai Singh II in the 18th century", "ref": "UNESCO; Wikipedia", "sources": ["https://whc.unesco.org/en/list/1338", "https://en.wikipedia.org/wiki/Jantar_Mantar,_Jaipur"]},
  {"claim": "It is a giant sundial: a triangular gnomon casts its shadow on curved quadrant scales", "ref": "jantarmantar.org", "sources": ["https://jantarmantar.org/learn/observatories/instruments/samrat/index.html"]},
  {"claim": "It can give the time to an accuracy of about two seconds", "ref": "jantarmantar.org; Sky at Night", "sources": ["https://jantarmantar.org/learn/observatories/instruments/samrat/index.html", "https://www.skyatnightmagazine.com/space-science/jantar-mantar-jaipur"]},
  {"claim": "The sun's penumbra can be up to ~30 mm wide, limiting practical precision", "ref": "Wikipedia", "sources": ["https://en.wikipedia.org/wiki/Jantar_Mantar,_Jaipur"]},
  {"claim": "Inscribed as a UNESCO World Heritage Site in 2010", "ref": "UNESCO", "sources": ["https://whc.unesco.org/en/decisions/3996", "https://whc.unesco.org/en/list/1338"]}],
 research="""# R124 · Jantar Mantar: pathar ki ghadi jo 2 second tak sahi time batati hai (Desh Ke Ajoobe)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Samrat Yantra, Jai Singh II, 18th c. | UNESCO 1338 ; Wikipedia |
| C2 | Giant sundial, gnomon + quadrants | jantarmantar.org |
| C3 | ~2-second accuracy | jantarmantar.org ; Sky at Night |
| C4 | Penumbra up to 30 mm limits practical reading | Wikipedia |
| C5 | UNESCO 2010 | whc.unesco.org decision 3996 |

Skipped: exact height (27 m vs 73 ft in different sources), "world's largest sundial" (disputed), exact build years (sources differ: 1724–1738).
## Proof photo: TODO `samrat` (shot 3): the Samrat Yantra (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'sunset', hero: { emoji: '⏱️', anim: 'shake' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: 'SAMRAT YANTRA · JAIPUR', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SAWAI JAI SINGH II', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'sunset', proof: { key: 'samrat', at: 0.3, len: 's2+1.5', label: 'ASLI · SAMRAT YANTRA', credit: '', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '☀️', anim: 'pulse' }, stamp: { text: 'DHOOP-GHADI!', at: 's2+1.5', y: 560, size: 96 } },
  4: { bg: 'sunset', hero: { emoji: '📏', anim: 'shake' }, labels: [{ text: 'PARCHHAAIN TEZ CHALTI', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '~2 SECOND!', at: 's2+0.3', y: 560, size: 120, col: KB.RED, stroke: 10 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🌫️', anim: 'bob' }, labels: [{ text: 'KINAARA THODA DHUNDHLA', at: 0.2, until: 's2' }],
       stamp: { text: 'UNESCO · 2010', at: 's2+0.3', y: 560, size: 96 } },
  6: { bg: 'sunset', hero: { emoji: '⏱️', anim: 'bob' }, labels: [{ text: '~300 SAAL PURAANI...', at: 0.2, until: 's2' }],
       stamp: { text: 'SURAJ SE TIME!', at: 's2+0.3', size: 90 } },
  7: { cta: true },
};""",
 photos={"samrat": "proof_samrat.jpg"},
 avoid=["'world's largest sundial' as fact", "exact height", "exact construction years"],
 verify_note="Samrat Yantra, Jai Singh II, sundial design, ~2 s accuracy with penumbra caveat, UNESCO 2010 (UNESCO, jantarmantar.org, Sky at Night, Wikipedia).",
 caption="Jaipur mein patthar ki ek vishaal ghadi hai! Na battery, na purze, aur kehte hain yeh 2 second tak sahi time bataati hai ⏱️\n\nYeh hai Samrat Yantra, Jantar Mantar mein, Maharaja Sawai Jai Singh II ne 1700s mein banwaaya. Ek vishaal tikoni deewaar ki parchhaain ghumaavdaar patthar ki pattiyon par padti hai. Itni badi hone se lagbhag 2 second tak ka samay padha ja sakta hai! (Sach: parchhaain ka kinaara thoda dhundhla hota hai.) 2010 se UNESCO World Heritage Site.\n\nSources: UNESCO, jantarmantar.org, Sky at Night, Wikipedia.\n\nComment karo: tum Jantar Mantar gaye ho? 👇",
 yt_title="Patthar Ki Ghadi Jo 2 Second Tak Sahi! ⏱️ Jantar Mantar | Kya Baat Facts #Shorts",
 comment="Jantar Mantar gaye ho? 👇",
 tags=["#KyaBaatFacts", "#DeshKeAjoobe", "#JantarMantar", "#Jaipur", "#Rajasthan", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "PATTHAR KI GHADI", "stamp": "2 SECOND TAK SAHI!", "line": "Jantar Mantar, Jaipur", "badge": "DESH KE AJOOBE", "art_shift": 0},
 score_prompt="Royal Rajasthani underscore: ticking clock percussion blended with dholak and a sarangi melody, regal and curious under the setup, a bright sunlit lift at the '2 seconds' reveal around 27 seconds, a thoughtful honest beat, then proud and rhythmic for the loop. No vocals.",
 hooks=[{"hi": "[excited] जयपुर में, पत्थर की एक विशाल घड़ी है, जो दो सेकंड तक सही टाइम बताती है!", "en": "A stone clock accurate to 2 seconds!", "card": ["PATTHAR KI GHADI", "2 SECOND TAK SAHI!"]},
        {"hi": "[curious] तीन सौ साल पुरानी घड़ी, ना बैटरी, ना पुर्ज़े, फिर भी चलती है!", "en": "A 300-year-old clock with no battery!", "card": ["300 SAAL PURAANI", "GHADI!"]}])
