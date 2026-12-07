import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R184", title="Majuli: duniya ke sabse bade river islands mein se ek", category="Desh Ke Ajoobe",
 shots=[
  {"en": "In India, there's an island in the middle of a river so big that a whole district lives on it! It's Majuli in Assam.",
   "units": ["[excited] भारत में, एक नदी के बीच, इतना बड़ा द्वीप है, कि उस पर पूरा एक ज़िला बसा है!", "[amazed] नाम है, असम का माजुली!"],
   "card": [["NADI KE BEECH", None], ["POORA EK ZILA!", "#FF4B3E"]]},
  {"en": "Majuli sits in the Brahmaputra: the Brahmaputra on one side, the Subansiri river on the other. In 2016, it became India's first island to be made a district!",
   "units": ["[curious] माजुली, ब्रह्मपुत्र नदी में है: एक तरफ़ ब्रह्मपुत्र, दूसरी तरफ़ सुबनसिरी नदी.", "[excited] दो हज़ार सोलह में, ये भारत का पहला द्वीप बना, जिसे ज़िला बनाया गया!"],
   "cite": "Wikipedia · Down To Earth"},
  {"en": "In the 1500s, the saint Srimanta Sankardev came here, and monasteries called satras grew on the island. They're famous for dance and music, and Majuli has been on UNESCO's tentative list since 2004.",
   "units": ["[curious] पंद्रह सौ के दशक में, संत श्रीमंत शंकरदेव यहाँ आए, और यहाँ सत्र नाम के मठ बने.", "[impressed] ये सत्र, नाच और संगीत के लिए मशहूर हैं, और माजुली, दो हज़ार चार से, यूनेस्को की टेंटेटिव लिस्ट में है!"],
   "cite": "Wikipedia · UNESCO"},
  {"en": "Guinness World Records calls it the world's largest river island... but Britannica gives that title to Bananal Island in Brazil! So, fairly said: it's one of the world's biggest river islands! Kya baat hai!",
   "units": ["[curious] गिनीज़ वर्ल्ड रिकॉर्ड्स इसे, दुनिया का सबसे बड़ा नदी द्वीप मानता है...", "[thoughtfully] पर ब्रिटैनिका, ये ख़िताब, ब्राज़ील के बनानाल द्वीप को देता है! तो सही कहें तो, ये दुनिया के सबसे बड़े नदी द्वीपों में से एक है!", "क्या बात है!"],
   "cite": "Guinness World Records · Britannica (via Wikipedia)", "reveal": True},
  {"en": "But the island is shrinking. In the 1790s it was about 1,300 square km; floods and erosion have eaten away a big part of it.",
   "units": ["[sadly] पर ये द्वीप, सिकुड़ रहा है.", "[serious] सत्रह सौ नब्बे के दशक में, ये करीब तेरह सौ वर्ग किलोमीटर था; बाढ़ और कटाव ने, इसका बड़ा हिस्सा खा लिया है."],
   "cite": "Wikipedia · Down To Earth · Al Jazeera"},
  {"en": "So when you hear 'island', don't just think of the sea... think of Majuli, in the middle of a river!",
   "units": ["[playfully] तो द्वीप सुनो, तो सिर्फ़ समुंदर मत सोचो...", "[excited] नदी के बीच वाला माजुली भी, याद रखना!"]},
  {"cta": True}],
 claims=[
  {"claim": "Majuli is a river island in the Brahmaputra in Assam, bordered by the Brahmaputra and the Subansiri; in 2016 it became India's first island district", "ref": "Wikipedia (Majuli); Down To Earth", "sources": ["https://en.wikipedia.org/wiki/Majuli", "https://www.downtoearth.org.in/news/environment/disappearing-majuli-india-s-first-river-island-district-54610"]},
  {"claim": "Majuli became a neo-Vaishnavite centre after Srimanta Sankardev's visit in the 16th century, with satras known for dance and music; on UNESCO's Tentative List since 2 March 2004", "ref": "Wikipedia; UNESCO Tentative List", "sources": ["https://en.wikipedia.org/wiki/Majuli", "https://whc.unesco.org/en/tentativelists/1870"]},
  {"claim": "Guinness World Records lists Majuli as the world's largest (inland) river island, but Encyclopaedia Britannica names Bananal Island (Brazil) as the largest river island", "ref": "Guinness World Records; Wikipedia (citing Britannica)", "sources": ["https://www.guinnessworldrecords.com/world-records/largest-river-island-/", "https://en.wikipedia.org/wiki/Majuli"]},
  {"claim": "Majuli covered about 1,300 km2 in the 1790s and has lost much of its area to floods and erosion (current figures vary by source)", "ref": "Wikipedia; Down To Earth; Al Jazeera", "sources": ["https://en.wikipedia.org/wiki/Majuli", "https://www.downtoearth.org.in/news/environment/disappearing-majuli-india-s-first-river-island-district-54610", "https://www.aljazeera.com/amp/features/2013/8/19/the-slow-death-of-indias-majuli-island"]}],
 research="""# R184 · Majuli: duniya ke sabse bade river islands mein se ek (Desh Ke Ajoobe)

Researched 6 Dec 2026. Network note: only Wikipedia was readable by curl here; Guinness, UNESCO, Down To Earth, Al Jazeera are "snippet only".

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | In the Brahmaputra; Brahmaputra + Subansiri; first island district (2016) | Wikipedia "Majuli" ; Down To Earth | Wikipedia page read; DTE snippet only |
| C2 | Sankardev (16th c.), satras, dance/music; UNESCO Tentative List 2 Mar 2004 | Wikipedia ; UNESCO tentative list 1870 | Wikipedia page read; UNESCO snippet only |
| C3 | Guinness: largest river island; Britannica: Bananal Island | Guinness World Records ; Wikipedia (cites Britannica) | Wikipedia page read; Guinness snippet only |
| C4 | ~1,300 km2 in 1790s; big losses to erosion | Wikipedia (History) ; Down To Earth (1,256 → 515 km2) ; Al Jazeera | Wikipedia page read; others snippet only |

Reframed per title: "one of the biggest river islands" (record disputed: Guinness vs Britannica). Current area NOT stated: sources disagree widely (Guinness/Wikipedia 880 km2, others 352-515 km2).
Skipped: population (single source), mask-making (not in pages read), satra counts (sources differ 22/23 of 65).
## Proof photos: see script.json → media (Khekutia river nets, Doriya wetlands; no identifiable people). Kamalabari Satra photo (CC0, Sumantbarooah) could not be downloaded (Commons rate limit) — drawn art in shot 3.
""",
 vis_js="""const VIS = {
  1: { bg: 'sea', hero: { emoji: '🏝️', anim: 'bob' }, hero2: { emoji: '🗺️', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sea', proof: { key: 'river', at: 0.3, len: 's2', label: 'ASLI · MAJULI: KHEKUTIA NADI', credit: 'Udit Kapoor · Wikimedia · CC BY-SA 4.0', focus: [0.35, 0.6], zoom: 1.3, notes: [{ x: 0.35, y: 0.62, r: 0.14, at: 1.3, text: 'MACHHLI KE JAAL', tx: 0.6, ty: 0.75 }] },
       hero: { emoji: '🌊', anim: 'bob' }, stamp: { text: '2016: PEHLA DWEEP ZILA!', at: 's2+0.2', y: 560, size: 72 } },
  3: { bg: 'sea', labels: [{ text: '1500s · SANKARDEV · SATRA', at: 0.2, until: 's2', fill: KB.Y }],
       hero: { emoji: '🛕', anim: 'bob' }, hero2: { emoji: '🥁', at: 's2', anim: 'shake' }, stamp: { text: 'UNESCO TENTATIVE LIST · 2004', at: 's2+1.2', y: 560, size: 56 } },
  4: { bg: 'sea', hero: { emoji: '🏆', anim: 'pulse' }, hero2: { emoji: '🇧🇷', at: 's2', anim: 'bob' }, labels: [{ text: 'GUINNESS: SABSE BADA!', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SABSE BADON MEIN SE EK!', at: 's2+1.2', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'sea', proof: { key: 'wet', at: 0.3, len: 's2', label: 'ASLI · MAJULI KE PAANI WAALE MAIDAAN', credit: 'Dhrubazaan Photography · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.4], zoom: 1.3, notes: [{ x: 0.3, y: 0.3, r: 0.14, at: 1.3, text: 'NADI AUR ZAMEEN', tx: 0.6, ty: 0.8 }] },
       hero: { emoji: '🌧️', anim: 'shake' }, hero2: { emoji: '🏝️', at: 's2', anim: 'pulse' }, labels: [{ text: '1790s: ~1,300 SQ KM', at: 's2', until: 'end-1.8', fill: KB.Y }],
       stamp: { text: 'KATAAV SE SIKUDTA!', at: 'end-1.8', y: 560, size: 80 } },
  6: { bg: 'sea', hero: { emoji: '🏝️', anim: 'bob' }, labels: [{ text: 'DWEEP = SIRF SAMUNDAR? NAHI!', at: 0.2, until: 's2' }],
       stamp: { text: 'NADI KE BEECH MAJULI!', at: 's2+0.3', size: 76 } },
  7: { cta: true },
};""",
 photos={"river": "proof_river.jpg", "wet": "proof_wet.jpg"},
 avoid=["stating one current area figure", "'world's largest' without the Bananal caveat", "close-ups of people"],
 verify_note="River island in the Brahmaputra (Subansiri other side), first island district 2016, Sankardev's satras, UNESCO tentative 2004, Guinness vs Britannica (Bananal) on 'largest', ~1,300 km2 in 1790s and shrinking (Wikipedia, Down To Earth, UNESCO, Guinness, Al Jazeera).",
 caption="Bhaarat mein ek nadi ke beech itna bada dweep hai ki us par poora ek zila basa hai: Assam ka Majuli! 🏝️\n\nMajuli Brahmaputra mein hai, doosri taraf Subansiri nadi. 2016 mein yeh Bhaarat ka pehla dweep bana jise zila banaaya gaya. 1500s mein Srimanta Sankardev yahaan aaye aur satra (math) bane, jo naach aur sangeet ke liye mashhoor hain; 2004 se UNESCO ki tentative list mein. Guinness ise duniya ka sabse bada river island maanta hai, par Britannica Brazil ke Bananal ko; toh sahi kahein toh yeh duniya ke sabse bade nadi dweepon mein se ek hai! Afsos, baadh aur kataav se yeh sikud raha hai.\n\nSources: Wikipedia, Down To Earth, UNESCO, Guinness World Records, Al Jazeera.\nPhotos: Wikimedia Commons (credits on screen).\n\nComment karo: Majuli jaana chahoge? 👇",
 yt_title="Nadi Ke Beech Poora Zila! Majuli, Assam 🏝️ | Kya Baat Facts #Shorts",
 comment="Majuli jaana chahoge? 👇",
 tags=["#KyaBaatFacts", "#DeshKeAjoobe", "#Majuli", "#Assam", "#Brahmaputra", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "NADI KE BEECH", "stamp": "POORA EK ZILA!", "line": "Majuli, Assam", "badge": "DESH KE AJOOBE", "art_shift": 0},
 score_prompt="Flowing river-island underscore: soft Assamese-flavoured flute and khol-style hand drums over gentle water textures, curious calm under the setup, a warm proud swell at the 'one of the world's biggest river islands' reveal around 30 seconds, a brief tender minor turn for the erosion line, then a bright lilting groove for the loop ending. No vocals.",
 hooks=[{"hi": "[excited] भारत में, एक नदी के बीच, इतना बड़ा द्वीप है, कि उस पर पूरा एक ज़िला बसा है!", "en": "A river island so big it's a whole district!", "card": ["NADI KE BEECH", "POORA EK ZILA!"]},
        {"hi": "[curious] दुनिया का सबसे बड़ा नदी द्वीप, भारत में? गिनीज़ कहता है हाँ!", "en": "World's biggest river island in India?", "card": ["SABSE BADA NADI DWEEP?", "ASSAM MEIN!"]}])
