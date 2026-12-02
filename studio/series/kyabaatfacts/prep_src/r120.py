import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R120", title="Bijli pehle dikhti hai, garaj baad mein - kyun?", category="Aisa Kyun?",
 shots=[
  {"en": "Lightning and thunder happen at the same moment. So why do we see the flash first, and hear the boom later?",
   "units": ["[excited] बिजली और गरज, एक ही पल में होती हैं!", "[curious] तो चमक पहले क्यों दिखती है, और धमाका बाद में क्यों सुनाई देता है?"],
   "card": [["BIJLI PEHLE,", None], ["GARAJ BAAD MEIN. KYUN?", "#FF4B3E"]]},
  {"en": "Thunder is the sound of air exploding outward. Lightning heats the air so fast that it expands with a bang.",
   "units": ["[curious] गरज असल में, हवा के फटने की आवाज़ है.", "[excited] बिजली हवा को इतनी तेज़ी से गरम करती है, कि वो धमाके से फैलती है!"],
   "cite": "National Weather Service"},
  {"en": "Light travels about 300,000 kilometres every second. But sound covers only about 1 kilometre in 3 seconds.",
   "units": ["[curious] रोशनी, हर सेकंड लगभग तीन लाख किलोमीटर चलती है.", "[playfully] पर आवाज़? तीन सेकंड में, बस लगभग एक किलोमीटर!"],
   "cite": "NOAA · Live Science"},
  {"en": "So the flash reaches you almost instantly, while the thunder is still on its way! Kya baat hai!",
   "units": ["[curious] तो चमक, लगभग उसी पल तुम तक पहुँच जाती है...", "[amazed] और गरज, अभी रास्ते में होती है!", "क्या बात है!"],
   "cite": "NOAA", "reveal": True},
  {"en": "Here's a trick: count the seconds between flash and thunder, and divide by 3. That's roughly how many kilometres away the lightning is.",
   "units": ["[excited] एक तरकीब: चमक और गरज के बीच के सेकंड गिनो, और तीन से भाग दो.", "[curious] उतने किलोमीटर दूर गिरी है बिजली, लगभग!"],
   "cite": "NOAA · National Weather Service"},
  {"en": "And if it's 30 seconds or less, go indoors! The flash comes first... but the storm is close.",
   "units": ["[serious] और अगर तीस सेकंड या कम हो, तो अंदर चले जाओ!", "[playfully] चमक पहले आती है... पर तूफ़ान पास है!"],
   "cite": "National Weather Service"},
  {"cta": True}],
 claims=[
  {"claim": "Thunder is caused by lightning rapidly heating air, which expands explosively", "ref": "National Weather Service", "sources": ["https://www.weather.gov/safety/lightning-science-thunder"]},
  {"claim": "Sound travels about 1 km in 3 seconds (1 mile in 5); light arrives almost instantly", "ref": "NOAA; Live Science", "sources": ["https://www.noaa.gov/jetstream/lightning-safety", "https://livescience.com/37734-how-far-away-is-lightning-distance.html"]},
  {"claim": "Flash-to-bang: count seconds, divide by 3 for kilometres", "ref": "NOAA; NWS", "sources": ["https://www.noaa.gov/jetstream/lightning-safety", "https://www.weather.gov/safety/lightning-science-thunder"]},
  {"claim": "NWS advises taking cover if the gap is 30 seconds or less", "ref": "National Weather Service", "sources": ["https://www.weather.gov/fgz/lightning"]}],
 research="""# R120 · Bijli pehle dikhti hai, garaj baad mein - kyun? (Aisa Kyun?)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Thunder = rapid heating/expansion of air | https://www.weather.gov/safety/lightning-science-thunder |
| C2 | Sound ~1 km / 3 s; light ~instant (300,000 km/s) | NOAA JetStream ; Live Science |
| C3 | Divide seconds by 3 → km | NOAA ; NWS |
| C4 | Shelter if ≤30 s | NWS Flagstaff |

Different from R001 (lightning facts): this reel is about light vs sound speed and the counting trick.
## Proof photo: TODO `bolt` (shot 4): a lightning bolt over a landscape (public domain, e.g. NOAA).
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '⚡', anim: 'shake' }, card: true },
  2: { bg: 'night', hero: { emoji: '💥', anim: 'pulse' }, labels: [{ text: 'GARAJ = HAWA KA DHAMAKA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'HAWA TEZI SE PHAILI!', at: 's2+0.3', y: 560, size: 76 } },
  3: { bg: 'night', hero: { emoji: '💡', anim: 'pulse' }, hero2: { emoji: '🔊', anim: 'shake', at: 's2' },
       labels: [{ text: 'ROSHNI: ~3 LAAKH KM / SEC', at: 0.3, until: 's2', fill: KB.Y }, { text: 'AAWAAZ: ~1 KM / 3 SEC', at: 's2+0.2', fill: KB.W }] },
  4: { bg: 'night', proof: { key: 'bolt', at: 0.3, len: 's2+1', label: 'ASLI · BIJLI', credit: '', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '⚡', anim: 'shake' }, stamp: { text: 'GARAJ ABHI RAASTE MEIN!', at: 's2+1', y: 560, size: 66 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '⏱️', anim: 'shake' }, labels: [{ text: 'SECOND GINO', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '÷ 3 = KM', at: 's2+0.3', y: 560, size: 130, col: KB.Y, stroke: 10 } },
  6: { bg: 'night', hero: { emoji: '🏠', anim: 'bob' }, labels: [{ text: '30 SEC YA KAM?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ANDAR JAAO!', at: 's2+0.3', size: 100 } },
  7: { cta: true },
};""",
 photos={"bolt": "proof_bolt.jpg"},
 avoid=["exact speed of sound (varies with temperature)"],
 verify_note="Thunder from heated air, 1 km per 3 s, light ~instant, divide by 3, 30-second rule (NWS, NOAA, Live Science).",
 caption="Bijli aur garaj ek hi pal mein hoti hain! Toh chamak pehle kyun dikhti hai aur dhamaaka baad mein kyun? ⚡\n\nGaraj asal mein hawa ke phatne ki aawaaz hai. Roshni har second ~3 laakh km chalti hai, par aawaaz 3 second mein bas ~1 km! Tarkeeb: chamak aur garaj ke beech ke second gino, 3 se bhaag do = kitne km door bijli giri. Aur 30 second ya kam ho toh andar jaao!\n\nSources: National Weather Service, NOAA, Live Science.\n\nComment karo: agli baarish mein tum bhi ginoge? 👇",
 yt_title="Bijli Pehle, Garaj Baad Mein - Kyun? ⚡ | Kya Baat Facts #Shorts",
 comment="Agli baarish mein ginoge? 👇",
 tags=["#KyaBaatFacts", "#AisaKyun", "#Lightning", "#Thunder", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "BIJLI PEHLE,", "stamp": "GARAJ BAAD MEIN. KYUN?", "line": "Light vs sound", "badge": "AISA KYUN?", "art_shift": 0},
 score_prompt="Stormy, electric underscore: crackling synth hits, rolling timpani like distant thunder, rain textures, tense suspense under the setup, a bright electric lift at the 'thunder is still on its way' reveal around 25 seconds, a ticking counting motif, then urgent and energetic for the loop. No vocals.",
 hooks=[{"hi": "[excited] बिजली और गरज, एक ही पल में होती हैं! तो चमक पहले क्यों?", "en": "Why do we see lightning before thunder?", "card": ["BIJLI PEHLE,", "GARAJ BAAD MEIN. KYUN?"]},
        {"hi": "[curious] सेकंड गिनो, और जानो बिजली कितनी दूर गिरी!", "en": "Count seconds to know how far lightning struck!", "card": ["SECOND GINO", "DOORI JAANO!"]}])
