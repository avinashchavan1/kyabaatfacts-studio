import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R111", title="Samundar khaara kyun hai, nadiyaan meethi kyun?", category="Aisa Kyun?",
 shots=[
  {"en": "Rivers flow into the sea all day long. So why is the sea salty, but rivers aren't?",
   "units": ["[excited] नदियाँ दिन-रात समुंदर में गिरती हैं.", "[curious] तो समुंदर खारा क्यों, और नदियाँ मीठी क्यों?"],
   "card": [["SAMUNDAR KHAARA", None], ["NADI MEETHI. KYUN?", "#FF4B3E"]]},
  {"en": "It starts with rain. Rainwater is slightly acidic, and as it flows over rocks and soil, it dissolves tiny amounts of minerals.",
   "units": ["[curious] शुरुआत बारिश से होती है. बारिश का पानी हल्का सा अम्लीय होता है...", "[curious] और चट्टानों-मिट्टी पर बहते हुए, थोड़े-थोड़े खनिज घोल लेता है."],
   "cite": "USGS · WHOI"},
  {"en": "Rivers carry these salts to the sea, but in very small amounts. And river water keeps getting refreshed by new rain, so it tastes fresh.",
   "units": ["[curious] नदियाँ ये नमक समुंदर तक ले जाती हैं, पर बहुत कम मात्रा में.", "[playfully] और नदी में नई बारिश का पानी आता रहता है, तो वो मीठी लगती है!"],
   "cite": "USGS"},
  {"en": "But in the sea, the sun evaporates the water, and the salt stays behind. For millions of years! Kya baat hai!",
   "units": ["[curious] पर समुंदर में, सूरज पानी को भाप बना देता है, और नमक वहीं रह जाता है.", "[amazed] करोड़ों सालों से!", "क्या बात है!"],
   "cite": "USGS · WHOI", "reveal": True},
  {"en": "Hot vents on the sea floor add minerals too. Today, about 3.5 percent of seawater's weight is salt.",
   "units": ["[curious] समुंदर के तल पर गर्म झरने भी, खनिज जोड़ते हैं.", "[excited] आज समुंदर के पानी का लगभग साढ़े तीन प्रतिशत, नमक है!"],
   "cite": "WHOI · USGS"},
  {"en": "So rivers bring the salt... and the sea keeps it! That's why the sea is salty.",
   "units": ["[playfully] तो नदियाँ नमक लाती हैं...", "[excited] और समुंदर उसे रख लेता है! इसीलिए समुंदर खारा है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Slightly acidic rainwater dissolves minerals from rocks and soil (weathering); rivers carry the ions to the sea", "ref": "USGS Water Science School; WHOI", "sources": ["https://www.usgs.gov/water-science-school/science/why-ocean-salty", "https://www.whoi.edu/ocean-learning-hub/ocean-facts/what-makes-the-ocean-salty/"]},
  {"claim": "River water contains only small amounts of salt and is continually replenished, so it tastes fresh", "ref": "USGS Water Science School", "sources": ["https://www.usgs.gov/water-science-school/science/why-ocean-salty"]},
  {"claim": "Evaporation removes water but leaves the salts, which accumulated over geological time", "ref": "USGS; WHOI", "sources": ["https://www.usgs.gov/water-science-school/science/why-ocean-salty", "https://www.whoi.edu/ocean-learning-hub/ocean-facts/what-makes-the-ocean-salty/"]},
  {"claim": "Hydrothermal vents add minerals; seawater salinity is about 35 parts per thousand (~3.5%)", "ref": "WHOI; USGS", "sources": ["https://www.whoi.edu/ocean-learning-hub/ocean-facts/what-makes-the-ocean-salty/", "https://www.usgs.gov/water-science-school/science/why-ocean-salty"]}],
 research="""# R111 · Samundar khaara kyun hai, nadiyaan meethi kyun? (Aisa Kyun?)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Acidic rain weathers rocks; rivers carry ions | https://www.usgs.gov/water-science-school/science/why-ocean-salty ; https://www.whoi.edu/ocean-learning-hub/ocean-facts/what-makes-the-ocean-salty/ |
| C2 | Rivers low in salt, replenished | USGS |
| C3 | Evaporation leaves salt; accumulates over time | USGS ; WHOI |
| C4 | Vents add minerals; ~35 ppt | WHOI ; USGS |

Skipped: "salt layer 500 ft thick on land" (not verified here).
## Proof photo: TODO `delta` (shot 3): a river meeting the sea, e.g. a NASA image of a river mouth.
""",
 vis_js="""const VIS = {
  1: { bg: 'ocean', hero: { emoji: '🌊', anim: 'shake' }, card: true },
  2: { bg: 'ocean', hero: { emoji: '🌧️', anim: 'bob' }, labels: [{ text: 'BAARISH + CHATTAAN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KHANIJ GHUL GAYE!', at: 's2+0.3', y: 560, size: 80 } },
  3: { bg: 'ocean', proof: { key: 'delta', at: 0.3, len: 's2+1', label: 'ASLI · NADI SAMUNDAR SE MILTI', credit: '', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🏞️', anim: 'bob' }, stamp: { text: 'NAYA PAANI = MEETHI', at: 's2+1', y: 560, size: 72 } },
  4: { bg: 'ocean', hero: { emoji: '☀️', anim: 'pulse' }, labels: [{ text: 'PAANI UDA, NAMAK RAHA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KARODON SAAL!', at: 's2+0.3', y: 560, size: 90 }, kya: 's3' },
  5: { bg: 'ocean', hero: { emoji: '🌋', anim: 'bob' }, labels: [{ text: 'GARAM JHARNE', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '~3.5% NAMAK', at: 's2+0.3', y: 560, size: 120, col: KB.RED, stroke: 10 } },
  6: { bg: 'ocean', hero: { emoji: '🧂', anim: 'shake' }, labels: [{ text: 'NADI LAATI HAI...', at: 0.2, until: 's2' }],
       stamp: { text: 'SAMUNDAR RAKHTA HAI!', at: 's2+0.3', size: 76 } },
  7: { cta: true },
};""",
 photos={"delta": "proof_delta.jpg"},
 avoid=["saying rivers have zero salt"],
 verify_note="Weathering, rivers carry ions, evaporation concentrates, vents, ~35 ppt (USGS, WHOI).",
 caption="Nadiyaan din-raat samundar mein girti hain. Toh samundar khaara kyun, aur nadiyaan meethi kyun? 🌊\n\nBaarish ka paani chattaanon se thode khanij ghol leta hai, aur nadiyaan unhe samundar tak le jaati hain. Nadi mein naya paani aata rehta hai, toh woh meethi lagti hai. Par samundar mein suraj paani udaa deta hai aur namak wahin reh jaata hai, karodon saalon se! Aaj samundar ka ~3.5% namak hai.\n\nSources: USGS Water Science School, WHOI.\n\nComment karo: tumne kabhi samundar ka paani chakha hai? 👇",
 yt_title="Samundar Khaara Kyun, Nadi Meethi Kyun? 🌊 | Kya Baat Facts #Shorts",
 comment="Samundar ka paani chakha hai? 👇",
 tags=["#KyaBaatFacts", "#AisaKyun", "#Ocean", "#Science", "#Earth", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SAMUNDAR KHAARA", "stamp": "NADI MEETHI. KYUN?", "line": "Why the sea is salty", "badge": "AISA KYUN?", "art_shift": 0},
 score_prompt="Flowing water underscore: gentle rippling marimba and harp, soft rain textures, curious build as the river journeys, a bright sunny lift at the 'salt stays behind for millions of years' reveal around 27 seconds, breezy and upbeat for the loop. No vocals.",
 hooks=[{"hi": "[excited] नदियाँ दिन-रात समुंदर में गिरती हैं. तो समुंदर खारा क्यों?", "en": "Why is the sea salty if rivers are fresh?", "card": ["SAMUNDAR KHAARA", "NADI MEETHI. KYUN?"]},
        {"hi": "[curious] समुंदर का नमक, असल में चट्टानों से आता है!", "en": "The sea's salt comes from rocks!", "card": ["SAMUNDAR KA NAMAK", "CHATTAANON SE!"]}])
