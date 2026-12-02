import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R090", title="King Cobra: duniya ka akela saanp jo ghonsla banata hai", category="Jaanwaron Ki Duniya",
 shots=[
  {"en": "Snakes don't build nests... except one! The King Cobra!",
   "units": ["[excited] साँप घोंसला नहीं बनाते...", "[amazed] सिर्फ़ एक को छोड़कर... किंग कोबरा!"],
   "card": [["SAANP KA GHONSLA?", None], ["SIRF KING COBRA!", "#FF4B3E"]]},
  {"en": "The king cobra is the world's longest venomous snake: up to 5.6 metres, though most stay under about 3.6.",
   "units": ["[curious] किंग कोबरा, दुनिया का सबसे लंबा ज़हरीला साँप है...", "[amazed] साढ़े पाँच मीटर तक! हालाँकि ज़्यादातर, करीब साढ़े तीन मीटर से छोटे रहते हैं."],
   "cite": "Britannica · Wikipedia (King cobra)"},
  {"en": "Its scientific name, Ophiophagus, means 'snake eater', because it mostly eats other snakes!",
   "units": ["[curious] इसका वैज्ञानिक नाम, 'ओफ़ियोफ़ैगस', यानी 'साँप खाने वाला'...", "[excited] क्योंकि ये ज़्यादातर, दूसरे साँप ही खाता है!"],
   "cite": "Britannica"},
  {"en": "Before laying eggs, the female gathers dry leaves into a mound-shaped nest... and lays 15 to 50 eggs inside! Kya baat hai!",
   "units": ["[curious] अंडे देने से पहले, मादा सूखे पत्ते इकट्ठे करके, एक टीले जैसा घोंसला बनाती है...", "[amazed] और उसमें पंद्रह से पचास अंडे देती है!", "क्या बात है!"],
   "cite": "BBC Wildlife · Wikipedia", "reveal": True},
  {"en": "And she fiercely guards the nest. Scientists studying nests in Mizoram, India found them up to about 1.5 metres wide!",
   "units": ["[serious] और वो घोंसले की ज़बरदस्त रखवाली करती है.", "[excited] मिज़ोरम में घोंसलों की स्टडी में, कुछ घोंसले करीब डेढ़ मीटर चौड़े मिले!"],
   "cite": "BBC Wildlife · Nesting ecology study, Mizoram"},
  {"en": "So the longest venomous snake in the world... is also the only snake that builds a home for its babies!",
   "units": ["[playfully] तो दुनिया का सबसे लंबा ज़हरीला साँप...", "[excited] अपने बच्चों के लिए घर बनाने वाला अकेला साँप भी है!"]},
  {"cta": True}],
 claims=[
  {"claim": "The king cobra (Ophiophagus hannah) is the world's longest venomous snake; maximum confirmed ~5.6 m, most under ~3.6 m", "ref": "Britannica; Wikipedia", "sources": ["https://www.britannica.com/animal/king-cobra", "https://en.wikipedia.org/wiki/King_cobra"]},
  {"claim": "Ophiophagus means 'snake eater'; it preys mainly on other snakes", "ref": "Britannica", "sources": ["https://www.britannica.com/animal/king-cobra"]},
  {"claim": "It is the only snake known to build a nest, from dry leaf litter; females lay ~15-50 eggs", "ref": "BBC Wildlife; Wikipedia", "sources": ["https://www.discoverwildlife.com/animal-facts/reptiles/king-cobra-nest-size", "https://en.wikipedia.org/wiki/King_cobra"]},
  {"claim": "Females guard the nest; studied nests in Mizoram measured up to ~1.5 m wide", "ref": "BBC Wildlife; nesting ecology study (Mizoram)", "sources": ["https://www.discoverwildlife.com/animal-facts/reptiles/king-cobra-nest-size", "https://www.researchgate.net/profile/Samuel_Lalronunga2/publication/263008786_Nesting_ecology_of_the_King_Cobra_Ophiophagus_hannah_Reptilia_Squamata_Elapidae_in_Aizawl_District_Mizoram_India/links/0f3175398708745259000000.pdf"]}],
 research="""# R090 · King Cobra: duniya ka akela saanp jo ghonsla banata hai (Jaanwaron Ki Duniya)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Longest venomous snake; 5.6 m max, mostly <3.6 m | https://www.britannica.com/animal/king-cobra ; Wikipedia |
| C2 | Ophiophagus = snake-eater | Britannica |
| C3 | Only nest-building snake (leaf litter); 15–50 eggs | https://www.discoverwildlife.com/animal-facts/reptiles/king-cobra-nest-size ; Wikipedia |
| C4 | Female guards; Mizoram nests up to ~1.5 m wide | BBC Wildlife ; Lalronunga et al. (Mizoram nesting ecology) |

Skipped: male co-guarding (less settled).
## Proof photo: TODO `cobra` (shot 2): a king cobra (no handlers/people).
""",
 vis_js="""const VIS = {
  1: { bg: 'sea', hero: { emoji: '🪺', anim: 'bob' }, hero2: { emoji: '🐍', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'sea', proof: { key: 'cobra', at: 0.3, len: 's2', label: 'ASLI · KING COBRA', credit: '', focus: [0.5, 0.45], zoom: 1.3 },
       hero: { emoji: '📏', anim: 'pulse' }, big: { text: '5.6 METER TAK!', at: 's2', y: 520, size: 96, col: KB.Y, stroke: 10 } },
  3: { bg: 'sea', hero: { emoji: '🐍', anim: 'shake' }, labels: [{ text: "'OPHIOPHAGUS'", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '= SAANP KHAANE WALA!', at: 's2+0.2', y: 560, size: 80 } },
  4: { bg: 'sea', hero: { emoji: '🍂', anim: 'bob' }, labels: [{ text: 'SOOKHE PATTON KA GHONSLA', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🥚', at: 's2', anim: 'pulse' }, stamp: { text: '15-50 ANDE!', at: 's2+0.3', y: 560, size: 96 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🛡️', anim: 'pulse' }, labels: [{ text: 'ZABARDAST RAKHWAALI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'MIZORAM: ~1.5 M CHAUDA GHONSLA!', at: 's2+0.3', y: 560, size: 56 } },
  6: { bg: 'sea', hero: { emoji: '🐍', anim: 'bob' }, labels: [{ text: 'SABSE LAMBA ZEHREELA SAANP...', at: 0.2, until: 's2' }],
       stamp: { text: 'BACHCHON KA GHAR BANAATA!', at: 's2+0.3', size: 62 } },
  7: { cta: true },
};""",
 photos={"cobra": "proof_cobra.jpg"},
 avoid=["snake-handling photos", "'deadliest snake' (it's the longest venomous, not the most toxic)"],
 verify_note="Longest venomous, 5.6 m max, snake-eater (Britannica); only nest-builder, 15–50 eggs, guarding, Mizoram nest size (BBC Wildlife, Wikipedia, Mizoram study).",
 caption="Saanp ghonsla nahi banaate... sirf ek ko chhod ke: King Cobra! 🐍🪺\n\nYeh duniya ka sabse lamba zehreela saanp hai (5.6 m tak), aur iska naam 'Ophiophagus' matlab 'saanp khaane wala', kyunki yeh zyaadatar doosre saanp khaata hai! Ande dene se pehle maada sookhe patton ka teele jaisa ghonsla banaati hai, usmein 15-50 ande deti hai aur zabardast rakhwaali karti hai. Mizoram mein ~1.5 m chaude ghonsle mile!\n\nSources: Britannica, BBC Wildlife, nesting study (Mizoram).\n\nComment karo: tumne kabhi saanp dekha hai? 👇",
 yt_title="Duniya Ka Akela Saanp Jo Ghonsla Banata Hai! 🐍 | Kya Baat Facts #Shorts",
 comment="Kabhi saanp dekha? 👇",
 tags=["#KyaBaatFacts", "#JaanwaronKiDuniya", "#KingCobra", "#Snakes", "#Wildlife", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SAANP KA GHONSLA?", "stamp": "SIRF KING COBRA!", "line": "The only snake that builds a nest", "badge": "JAANWARON KI DUNIYA", "art_shift": 0},
 score_prompt="Suspenseful jungle underscore: low pungi-like drone, rustling percussion and a slithering bass line, tense build, a surprising tender lift at the 'builds a nest for 15-50 eggs' reveal around 30 seconds, mysterious for the loop. No vocals.",
 hooks=[{"hi": "[excited] साँप घोंसला नहीं बनाते... सिर्फ़ किंग कोबरा!", "en": "Only one snake builds a nest: the King Cobra!", "card": ["SAANP KA GHONSLA?", "SIRF KING COBRA!"]},
        {"hi": "[amazed] एक साँप, जो दूसरे साँपों को खाता है!", "en": "A snake that eats other snakes!", "card": ["SAANP KHAANE WALA", "SAANP!"]}])
