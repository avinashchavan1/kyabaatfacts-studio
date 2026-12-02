import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R079", title="Mariana Trench mein Everest daal do, phir bhi upar 2 km paani!", category="Duniya Ke Record",
 shots=[
  {"en": "Drop Mount Everest into the deepest part of the ocean... and there'd still be over 2 km of water above its peak!",
   "units": ["[excited] माउंट एवरेस्ट को, समुंदर की सबसे गहरी जगह में डाल दो...", "[amazed] फिर भी उसकी चोटी के ऊपर, दो किलोमीटर से ज़्यादा पानी होगा!"],
   "card": [["EVEREST SAMUNDAR MEIN?", None], ["UPAR 2 KM PAANI!", "#FF4B3E"]]},
  {"en": "The deepest point on Earth is the Challenger Deep, in the Mariana Trench of the Pacific Ocean.",
   "units": ["[curious] धरती की सबसे गहरी जगह है, चैलेंजर डीप...", "[playfully] प्रशांत महासागर की मारियाना ट्रेंच में."],
   "cite": "NOAA NCEI · Live Science"},
  {"en": "It's about 10,935 metres deep. Mount Everest is 8,849 metres tall.",
   "units": ["[curious] ये करीब दस हज़ार नौ सौ पैंतीस मीटर गहरी है.", "[serious] और माउंट एवरेस्ट, आठ हज़ार आठ सौ उनचास मीटर ऊँचा."],
   "cite": "NOAA NCEI · Britannica"},
  {"en": "So even with Everest inside, about 2 km of water would remain above! And the pressure down there is about 1,000 times what we feel! Kya baat hai!",
   "units": ["[curious] तो एवरेस्ट अंदर डालने के बाद भी, ऊपर करीब दो किलोमीटर पानी बचेगा!", "[amazed] और वहाँ का दबाव, हमारे ऊपर के दबाव से करीब हज़ार गुना!", "क्या बात है!"],
   "cite": "Calculation · UCL", "reveal": True},
  {"en": "Yet humans have been there! In 1960, Jacques Piccard and Don Walsh reached the bottom in the submersible Trieste.",
   "units": ["[curious] फिर भी, इंसान वहाँ पहुँच चुका है!", "[excited] उन्नीस सौ साठ में, जैक पिकार्ड और डॉन वॉल्श, ट्रिएस्ट नाम की पनडुब्बी में, तल तक गए!"],
   "cite": "US Navy History · Earth Magazine"},
  {"en": "So the ocean's deepest spot is deeper than the world's tallest mountain is tall!",
   "units": ["[playfully] तो समुंदर का सबसे गहरा कोना...", "[excited] दुनिया के सबसे ऊँचे पहाड़ से भी गहरा है!"]},
  {"cta": True}],
 claims=[
  {"claim": "The Challenger Deep in the Mariana Trench (western Pacific) is the deepest known point on Earth, about 10,935 m (surveys range ~10,900-11,000 m)", "ref": "NOAA NCEI; Live Science", "sources": ["https://www.ncei.noaa.gov/node/239", "https://www.livescience.com/how-deep-is-the-mariana-trench"]},
  {"claim": "Mount Everest is 8,849 m tall (2020 survey)", "ref": "Britannica", "sources": ["https://www.britannica.com/place/Mount-Everest"]},
  {"claim": "10,935 − 8,849 ≈ 2,086 m of water would remain above Everest's peak", "ref": "Calculation", "sources": []},
  {"claim": "Pressure at the bottom is about 1,000 times sea-level pressure (>8 tons per square inch)", "ref": "UCL", "sources": ["https://www.ucl.ac.uk/culture-online/case-studies/2021/apr/how-much-pressure-builds-deepest-point-ocean"]},
  {"claim": "On 23 January 1960, Jacques Piccard and Don Walsh reached the bottom in the bathyscaphe Trieste", "ref": "US Navy History; Earth Magazine", "sources": ["https://history.navy.mil/about-us/leadership/director/directors-corner/h-grams/h-gram-041/h-041-6.html", "https://www.earthmagazine.org/article/benchmarks-january-23-1960-humans-reach-deepest-point-earth/"]}],
 research="""# R079 · Mariana Trench mein Everest daal do (Duniya Ke Record)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Challenger Deep ≈ 10,935 m (NOAA 2010 sonar gave 10,994 m; surveys vary) | https://www.ncei.noaa.gov/node/239 ; Live Science |
| C2 | Everest 8,849 m | Britannica |
| C3 | 10,935 − 8,849 = 2,086 m → "2 km se zyada" (holds for any survey ≥ 10,850 m) | calculation |
| C4 | ~1,000× sea-level pressure | https://www.ucl.ac.uk/culture-online/case-studies/2021/apr/how-much-pressure-builds-deepest-point-ocean |
| C5 | Trieste, Piccard & Walsh, 23 Jan 1960 | US Navy History ; Earth Magazine |

## Proof photo: TODO `trieste` (shot 5): the bathyscaphe Trieste (US Navy, public domain; no identifiable people).
""",
 vis_js="""const VIS = {
  1: { bg: 'sea', hero: { emoji: '🏔️', anim: 'bob' }, hero2: { emoji: '🌊', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sea', hero: { emoji: '🗺️', anim: 'bob' }, labels: [{ text: 'CHALLENGER DEEP', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'MARIANA TRENCH · PACIFIC', at: 's2+0.2', y: 560, size: 66 } },
  3: { bg: 'sea', hero: { emoji: '📏', anim: 'pulse' },
       compare: { a: ['TRENCH KI GEHRAAI', 10935], b: ['EVEREST KI UNCHAAI', 8849], unit: 'm', at: 0.6, y: 430 } },
  4: { bg: 'sea', hero: { emoji: '🌊', anim: 'bob' }, counter: { to: 2086, unit: 'M PAANI UPAR!', at: 0.4, dur: 1.2, y: 470, until: 's2', col: KB.Y },
       stamp: { text: '1000 GUNA DABAAV!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sea', proof: { key: 'trieste', at: 's2', len: 4.0, label: 'ASLI · TRIESTE PANDUBBI', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🧑‍🚀', anim: 'bob' }, big: { text: '23 JAN 1960', at: 0.4, until: 's2', y: 520, size: 96, col: KB.Y, stroke: 10 } },
  6: { bg: 'sea', hero: { emoji: '🏔️', anim: 'bob' }, labels: [{ text: 'SAMUNDAR KA SABSE GEHRA KONA...', at: 0.2, until: 's2' }],
       stamp: { text: 'EVEREST SE BHI GEHRA!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};""",
 photos={"trieste": "proof_trieste.jpg"},
 avoid=["a single 'exact' depth (surveys vary)", "photos with identifiable crew"],
 verify_note="Challenger Deep ~10,935 m (NOAA NCEI, Live Science); Everest 8,849 m (Britannica); ~2,086 m remainder (calc); ~1,000× pressure (UCL); Trieste 1960 (US Navy, Earth Magazine).",
 caption="Mount Everest ko samundar ki sabse gehri jagah mein daal do, phir bhi chhoti ke upar 2 km se zyada paani hoga! 🏔️🌊\n\nChallenger Deep (Mariana Trench, Prashant Mahasaagar) ~10,935 m gehri hai, aur Everest 8,849 m ooncha: toh ~2,086 m paani bachega! Wahaan dabaav hamaare upar ke dabaav se ~1,000 guna hai. Phir bhi 1960 mein Jacques Piccard aur Don Walsh Trieste pandubbi mein tal tak gaye!\n\nSources: NOAA NCEI, Live Science, Britannica, UCL, US Navy History.\n\nComment karo: tum samundar ki gehraai mein jaana chahoge? 👇",
 yt_title="Everest Ko Samundar Mein Daalo, Phir Bhi 2 KM Paani Upar! 🌊 | Kya Baat Facts #Shorts",
 comment="Samundar ki gehraai mein jaoge? 👇",
 tags=["#KyaBaatFacts", "#DuniyaKeRecord", "#MarianaTrench", "#Ocean", "#Everest", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "EVEREST SAMUNDAR MEIN?", "stamp": "UPAR 2 KM PAANI!", "line": "Deeper than Everest is tall", "badge": "DUNIYA KE RECORD", "art_shift": 0},
 score_prompt="Deep, descending ocean underscore: a slow sinking bass line, sonar pings and creaking hull textures, rising tension as the depths stack up, a massive awe-filled swell at the '2 km of water above Everest' reveal around 30 seconds, adventurous for the loop. No vocals.",
 hooks=[{"hi": "[excited] एवरेस्ट को समुंदर में डाल दो, फिर भी ऊपर दो किलोमीटर पानी!", "en": "Drop Everest in the ocean: still 2 km of water above!", "card": ["EVEREST SAMUNDAR MEIN?", "UPAR 2 KM PAANI!"]},
        {"hi": "[amazed] समुंदर का एक कोना, एवरेस्ट की ऊँचाई से भी ज़्यादा गहरा है!", "en": "One ocean spot is deeper than Everest is tall!", "card": ["EVEREST SE", "ZYAADA GEHRA!"]}])
