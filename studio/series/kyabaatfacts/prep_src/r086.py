import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R086", title="Blue whale: duniya ka sabse bada jaanwar, kabhi ka bhi", category="Samundar Ke Raaz",
 shots=[
  {"en": "The biggest animal that has ever lived isn't a dinosaur... it's alive right now, in the ocean!",
   "units": ["[excited] अब तक का सबसे बड़ा जानवर, कोई डायनासोर नहीं...", "[amazed] वो आज भी ज़िंदा है, समुंदर में!"],
   "card": [["SABSE BADA JAANWAR?", None], ["DINO NAHI, BLUE WHALE!", "#FF4B3E"]]},
  {"en": "The blue whale can grow over 30 metres long. That's longer than two buses parked end to end!",
   "units": ["[curious] ब्लू व्हेल, तीस मीटर से भी लंबी हो सकती है.", "[excited] यानी दो बसें आगे-पीछे खड़ी करो, उससे भी लंबी!"],
   "cite": "Britannica · Natural History Museum, London"},
  {"en": "And it can weigh up to about 190 tonnes, as much as dozens of elephants put together!",
   "units": ["[curious] और इसका वज़न, करीब एक सौ नब्बे टन तक हो सकता है...", "[amazed] दर्जनों हाथियों को मिलाकर, उतना!"],
   "cite": "Guinness World Records · WWF"},
  {"en": "The longest one ever measured, in 1909, was over 33 metres long! No dinosaur we know of was as heavy. Kya baat hai!",
   "units": ["[curious] अब तक मापी गई सबसे लंबी, उन्नीस सौ नौ में, तैंतीस मीटर से भी ज़्यादा थी!", "[amazed] हमारी जानकारी में, कोई डायनासोर इतना भारी नहीं था!", "क्या बात है!"],
   "cite": "Natural History Museum, London · WWF", "reveal": True},
  {"en": "And this giant eats tiny shrimp-like animals called krill, gulping huge mouthfuls of water and filtering them out.",
   "units": ["[curious] और ये विशालकाय, खाता है छोटे-छोटे झींगे जैसे जीव, क्रिल...", "[playfully] मुँह भर-भर के पानी लेता है, और उन्हें छान लेता है!"],
   "cite": "Britannica · Natural History Museum"},
  {"en": "So the biggest animal in Earth's history... is swimming in our oceans right now!",
   "units": ["[playfully] तो धरती के इतिहास का सबसे बड़ा जानवर...", "[excited] अभी हमारे समुंदर में तैर रहा है!"]},
  {"cta": True}],
 claims=[
  {"claim": "The blue whale is the largest animal known to have ever existed", "ref": "Britannica; WWF; Guinness World Records", "sources": ["https://www.britannica.com/animal/blue-whale", "https://www.worldwildlife.org/resources/facts/whats-the-biggest-animal-that-has-ever-lived-and-other-blue-whale-facts/", "https://guinnessworldrecords.com/world-records/115537-largest-animal"]},
  {"claim": "Blue whales can exceed 30 m in length", "ref": "Britannica; Natural History Museum", "sources": ["https://www.britannica.com/animal/blue-whale", "https://nhm.ac.uk/bluewhale/ocean/record-breaker"]},
  {"claim": "They can weigh up to roughly 190-199 tonnes", "ref": "Guinness World Records; WWF", "sources": ["https://guinnessworldrecords.com/world-records/115537-largest-animal"]},
  {"claim": "A female measured in 1909 was 110 ft 1.6 in (~33.6 m)", "ref": "Natural History Museum; WWF", "sources": ["https://nhm.ac.uk/bluewhale/ocean/record-breaker"]},
  {"claim": "Blue whales feed on krill, filtering them from large gulps of water", "ref": "Britannica; Natural History Museum", "sources": ["https://www.britannica.com/animal/blue-whale"]}],
 research="""# R086 · Blue whale: duniya ka sabse bada jaanwar, kabhi ka bhi (Samundar Ke Raaz)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Largest animal known to have existed | Britannica ; WWF ; Guinness |
| C2 | >30 m ("do bus se lambi": a city bus ≈ 12 m) | Britannica ; https://nhm.ac.uk/bluewhale/ocean/record-breaker |
| C3 | Up to ~190–199 t ("dozens of elephants": a large elephant ≈ 6 t → ~30) | Guinness ; WWF |
| C4 | 1909 female 110 ft 1.6 in (33.6 m) | NHM |
| C5 | Krill filter feeder | Britannica ; NHM |

"No dinosaur as heavy, as far as we know" (Perucetus heavier claim was revised down in 2024). Skipped: "heart the size of a car" (exaggerated).
## Proof photo: TODO `whale` (shot 2): blue whale (NOAA, public domain).
""",
 vis_js="""const VIS = {
  1: { bg: 'sea', hero: { emoji: '🦕', anim: 'shake' }, hero2: { emoji: '🐋', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sea', proof: { key: 'whale', at: 's2', len: 4.0, label: 'ASLI · BLUE WHALE', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🚌', anim: 'fly' }, counter: { to: 30, unit: 'METER+', at: 0.4, dur: 1.0, y: 470, until: 's2', col: KB.Y } },
  3: { bg: 'sea', hero: { emoji: '🐘', anim: 'bob' }, counter: { to: 190, unit: 'TON TAK!', at: 0.4, dur: 1.2, y: 470, col: KB.Y },
       stamp: { text: 'DARJANON HAATHI!', at: 's2+0.3', y: 580, size: 80 } },
  4: { bg: 'sea', hero: { emoji: '📏', anim: 'pulse' }, big: { text: '1909 · 33+ METER', at: 0.4, until: 's2', y: 520, size: 92, col: KB.Y, stroke: 10 },
       stamp: { text: 'KOI DINO ITNA BHAARI NAHI!', at: 's2+0.3', y: 560, size: 62 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🦐', anim: 'bob' }, labels: [{ text: 'KHAANA: CHHOTE KRILL', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'MUNH BHAR-BHAR KE CHHAANNA!', at: 's2+0.3', y: 560, size: 58 } },
  6: { bg: 'sea', hero: { emoji: '🐋', anim: 'bob' }, labels: [{ text: 'ITIHAAS KA SABSE BADA JAANWAR...', at: 0.2, until: 's2' }],
       stamp: { text: 'ABHI SAMUNDAR MEIN!', at: 's2+0.3', size: 70 } },
  7: { cta: true },
};""",
 photos={"whale": "proof_whale.jpg"},
 avoid=["'heart the size of a car'", "absolute claim vs every dinosaur (say 'as far as we know')"],
 verify_note="Largest animal ever (Britannica, WWF, Guinness); >30 m, 1909 33.6 m (NHM); ~190–199 t (Guinness); krill filter feeder (Britannica).",
 caption="Ab tak ka sabse bada jaanwar koi dinosaur nahi, woh aaj bhi zinda hai: Blue Whale! 🐋\n\nYeh 30 meter se lambi ho sakti hai (do bus se bhi lambi!) aur ~190 ton tak bhaari. 1909 mein naapi gayi sabse lambi 33 meter se zyada thi! Hamaari jaankaari mein koi dinosaur itna bhaari nahi tha. Aur yeh vishaalkaay khaata hai chhote-chhote krill, munh bhar-bhar ke paani chhaan ke!\n\nSources: Britannica, Natural History Museum (London), WWF, Guinness World Records.\n\nComment karo: tumne kabhi whale dekhi hai? 👇",
 yt_title="Duniya Ka Sabse Bada Jaanwar Abhi Zinda Hai! Blue Whale 🐋 | Kya Baat Facts #Shorts",
 comment="Kabhi whale dekhi hai? 👇",
 tags=["#KyaBaatFacts", "#SamundarKeRaaz", "#BlueWhale", "#Ocean", "#Animals", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SABSE BADA JAANWAR?", "stamp": "BLUE WHALE!", "line": "The biggest animal ever lived", "badge": "SAMUNDAR KE RAAZ", "art_shift": 0},
 score_prompt="Majestic, oceanic underscore: deep whale-song-like synth swells, slow powerful orchestral pulses and shimmering water textures, growing grandeur as the sizes stack up, a huge awe-filled lift at the 'no dinosaur as heavy' reveal around 30 seconds, serene for the loop. No vocals.",
 hooks=[{"hi": "[excited] अब तक का सबसे बड़ा जानवर, आज भी ज़िंदा है!", "en": "The biggest animal ever is alive today!", "card": ["SABSE BADA JAANWAR?", "DINO NAHI, BLUE WHALE!"]},
        {"hi": "[amazed] एक जानवर, जो दो बसों से भी लंबा है... और समुंदर में तैरता है!", "en": "An animal longer than two buses swims in the sea!", "card": ["2 BUS SE LAMBA", "JAANWAR!"]}])
