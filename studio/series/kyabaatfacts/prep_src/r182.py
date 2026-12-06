import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R182", title="Radio ki kahani mein J.C. Bose ka hissa", category="Kisne Banaya?",
 shots=[
  {"en": "An Indian scientist has a big part in the story of radio! His name: Jagadish Chandra Bose.",
   "units": ["[excited] रेडियो की कहानी में, एक भारतीय वैज्ञानिक का भी, बड़ा हिस्सा है!", "[curious] नाम है, जगदीश चंद्र बोस!"],
   "card": [["RADIO KI KAHAANI MEIN", None], ["EK BHAARATIYA!", "#FF4B3E"]]},
  {"en": "In 1895, at Kolkata's Town Hall, Bose gave an amazing demo. Invisible waves travelled about 23 metres through two walls, rang a bell in another room and lit gunpowder!",
   "units": ["[curious] अठारह सौ पचानवे में, कोलकाता के टाउन हॉल में, बोस ने एक कमाल का डेमो दिया.", "[amazed] दिखाई न देने वाली तरंगें, दो दीवारों के पार, करीब तेईस मीटर गईं, और दूसरे कमरे में घंटी बजाई, और बारूद जला दिया!"],
   "cite": "Wikipedia · IEEE (ETHW)"},
  {"en": "His waves were tiny, down to about 5 millimetres, like today's microwaves. For them he built horn antennas and crystal detectors.",
   "units": ["[excited] उनकी तरंगें, बहुत छोटी थीं, करीब पाँच मिलीमीटर तक, यानी आज की माइक्रोवेव जैसी!", "[impressed] इनके लिए बोस ने, हॉर्न एंटीना, और क्रिस्टल डिटेक्टर जैसी चीज़ें बनाईं."],
   "cite": "Wikipedia · IEEE Milestone"},
  {"en": "In 2012, the engineering body IEEE honoured this as the first millimetre-wave communication experiments! Kya baat hai!",
   "units": ["[curious] और दो हज़ार बारह में, इंजीनियरों की बड़ी संस्था, आई-ट्रिपल-ई ने...", "[amazed] इन्हें, मिलीमीटर-वेव कम्युनिकेशन के, पहले प्रयोग का सम्मान दिया!", "क्या बात है!"],
   "cite": "IEEE Milestone (ETHW) · Wikipedia", "reveal": True},
  {"en": "Now the debate: in 1901, Marconi received the first radio signal across the Atlantic. Some historians say its detector came from Bose's design, but that credit is still debated.",
   "units": ["[serious] अब बहस वाली बात: उन्नीस सौ एक में, मार्कोनी ने, अटलांटिक के पार, पहला रेडियो सिग्नल पकड़ा.", "[thoughtfully] कुछ इतिहासकार कहते हैं, उसका डिटेक्टर, बोस के डिज़ाइन से आया था, पर इस क्रेडिट पर, आज भी बहस है."],
   "cite": "Wikipedia · Proceedings of the IEEE (1998)"},
  {"en": "And Bose wasn't keen on patents. His aim was to understand the waves, and he openly shared how his detector worked.",
   "units": ["[warmly] और बोस को, पेटेंट में ज़्यादा दिलचस्पी नहीं थी.", "[warmly] उनका मक़सद था, तरंगों को समझना, और उन्होंने अपने डिटेक्टर का राज़, खुलकर सबको बताया."],
   "cite": "Wikipedia · IEEE (ETHW)"},
  {"en": "So in the story of radio, along with Marconi... remember Jagadish Chandra Bose too!",
   "units": ["[playfully] तो रेडियो की कहानी में, मार्कोनी के साथ...", "[excited] जगदीश चंद्र बोस का नाम भी, याद रखना!"]},
  {"cta": True}],
 claims=[
  {"claim": "In November 1895 at Kolkata Town Hall, Bose sent millimetre-range microwaves about 23 m through two walls to ring a bell and ignite gunpowder", "ref": "Wikipedia (Jagadish Chandra Bose); IEEE ETHW", "sources": ["https://en.wikipedia.org/wiki/Jagadish_Chandra_Bose", "https://ethw.org/Jagadish_Chandra_Bose"]},
  {"claim": "Bose worked at wavelengths down to about 5 mm and built horn antennas, waveguides and galena crystal detectors", "ref": "Wikipedia; IEEE Milestone (ETHW)", "sources": ["https://en.wikipedia.org/wiki/Jagadish_Chandra_Bose", "https://ethw.org/Milestones:First_Millimeter-wave_Communication_Experiments_by_J.C._Bose,_1894-96"]},
  {"claim": "IEEE Milestone 'First Millimeter-wave Communication Experiments by J.C. Bose, 1894-96', dedicated in Kolkata on 15 Sep 2012", "ref": "IEEE Milestone (ETHW); Wikipedia", "sources": ["https://ethw.org/Milestones:First_Millimeter-wave_Communication_Experiments_by_J.C._Bose,_1894-96", "https://en.wikipedia.org/wiki/Jagadish_Chandra_Bose"]},
  {"claim": "Marconi's 12 Dec 1901 transatlantic reception used a mercury coherer that some historians (Bondyopadhyay, Proc. IEEE 1998) trace to Bose's 1899 design; attribution is disputed (Italian Navy Coherer controversy)", "ref": "Wikipedia; Proceedings of the IEEE (1998) via NRAO/IITM copies", "sources": ["https://en.wikipedia.org/wiki/Jagadish_Chandra_Bose", "https://www.cse.iitm.ac.in/~murthy/sirjcbose.pdf"]},
  {"claim": "Bose was not interested in patenting, openly revealed how his detector worked; his radio work aimed at studying the phenomenon, not commercial telegraphy", "ref": "Wikipedia; IEEE ETHW", "sources": ["https://en.wikipedia.org/wiki/Jagadish_Chandra_Bose", "https://ethw.org/Jagadish_Chandra_Bose"]}],
 research="""# R182 · Radio ki kahani mein J.C. Bose ka hissa (Kisne Banaya?)

Researched 6 Dec 2026. Network note: only Wikipedia was readable by curl here; ETHW (IEEE), IITM/NRAO PDFs are "snippet only".

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Nov 1895 Town Hall demo: through two walls, ~23 m, bell + gunpowder | Wikipedia "Jagadish Chandra Bose" ; IEEE ETHW biography | Wikipedia page read; ETHW snippet only |
| C2 | Down to ~5 mm (2.5 cm-5 mm); horn antenna, waveguide, galena detector | Wikipedia ; IEEE Milestone page (ETHW) | Wikipedia page read; ETHW snippet only |
| C3 | IEEE Milestone, dedicated 15 Sep 2012, Kolkata | IEEE Milestone (ETHW) ; Wikipedia | ETHW snippet only; Wikipedia read (milestone mentioned in search) |
| C4 | Marconi 1901 transatlantic detector traced by some to Bose's 1899 mercury coherer; disputed | Wikipedia ("Development of the Mercury Coherer Detector", Italian Navy Coherer controversy) ; Bondyopadhyay, Proc. IEEE 1998 (IITM copy) | Wikipedia page read; Proc. IEEE snippet only |
| C5 | Not keen on patents; shared detector openly; aim was science not telegraphy | Wikipedia ("Place in radio development") ; ETHW | Wikipedia page read; ETHW snippet only |

Credit debate framed honestly per PLAN note: "kuchh itihaaskaar kehte hain ... aaj bhi bahas hai". Did NOT claim Bose "invented radio": Wikipedia notes his work studied the waves and was not aimed at communication; Marconi, Popov, Lodge and others worked in the same period.
Skipped: US patent 755840 details, "60 years ahead" quote (Mott), plant research.
## Proof photos: museum objects/places only, no portraits (see script.json → media).
""",
 vis_js="""const VIS = {
  1: { bg: 'tech', hero: { emoji: '📻', anim: 'shake' }, hero2: { emoji: '🇮🇳', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'night', hero: { emoji: '🏛️', anim: 'bob' }, hero2: { emoji: '🔔', at: 's2', anim: 'shake' }, labels: [{ text: '1895 · KOLKATA TOWN HALL', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '2 DEEWAAR PAAR · ~23 M!', at: 's2+0.4', y: 560, size: 66 } },
  3: { bg: 'tech', proof: { key: 'apparatus', at: 0.3, len: 4.4, label: 'ASLI · BOSE KA MICROWAVE APPARATUS', credit: 'Biswarup Ganguly · Wikimedia · CC BY-SA 3.0', focus: [0.4, 0.3], zoom: 1.35, notes: [{ x: 0.33, y: 0.2, r: 0.12, at: 1.3, text: 'BOSE KA ASLI YANTRA', tx: 0.45, ty: 0.85 }] },
       hero: { emoji: '📡', anim: 'pulse' }, big: { text: '~5 MM TARANGEIN', at: 4.8, y: 560, size: 90, col: KB.W } },
  4: { bg: 'tech', hero: { emoji: '🏅', anim: 'pulse' }, labels: [{ text: '2012 · IEEE MILESTONE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PEHLA MILLIMETRE-WAVE PRAYOG!', at: 's2+0.3', y: 560, size: 56 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🌊', anim: 'bob' }, hero2: { emoji: '⚖️', at: 's2', anim: 'pulse' }, labels: [{ text: '1901 · MARCONI · ATLANTIC PAAR', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'CREDIT PAR BAHAS!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'tech', proof: { key: 'house', at: 's2', len: 4.2, label: 'ASLI · ACHARYA BHAVAN, KOLKATA', credit: 'Biswarup Ganguly · Wikimedia · CC BY 3.0', focus: [0.5, 0.45], zoom: 1.25, notes: [{ x: 0.5, y: 0.4, r: 0.3, at: 1.3, text: 'BOSE KA GHAR, AB MUSEUM', tx: 0.5, ty: 0.85 }] },
       hero: { emoji: '🤝', anim: 'bob' }, labels: [{ text: 'PATENT? ZYAADA DILCHASPI NAHI', at: 0.2, until: 's2', fill: KB.Y }] },
  7: { bg: 'tech', hero: { emoji: '📻', anim: 'bob' }, labels: [{ text: 'MARCONI KE SAATH...', at: 0.2, until: 's2' }],
       stamp: { text: 'J.C. BOSE BHI!', at: 's2+0.3', size: 96 } },
  8: { cta: true },
};""",
 photos={"apparatus": "proof_apparatus.jpg", "house": "proof_house.jpg"},
 avoid=["'Bose invented radio'", "'Marconi stole it'", "portraits of Bose or Marconi"],
 verify_note="1895 Town Hall demo (23 m, two walls, bell, gunpowder), ~5 mm waves, horn antenna/crystal detector, IEEE Milestone 2012, 1901 detector credit debated, not keen on patents (Wikipedia, IEEE ETHW, Proc. IEEE 1998).",
 caption="Radio ki kahaani mein ek Bhaarateeya vaigyaanik ka bhi bada hissa hai: Jagadish Chandra Bose! 📻\n\n1895 mein Kolkata Town Hall mein Bose ki tarangein do deewaaron ke paar kareeb 23 metre gayin, doosre kamre mein ghanti bajaayi aur baarood jalaaya! Unki tarangein kareeb 5 mm tak chhoti thin, aaj ki microwave jaisi. 2012 mein IEEE ne inhe millimetre-wave communication ke pehle prayog ka samman diya. Bahas: 1901 mein Marconi ke Atlantic paar signal ka detector kuchh itihaaskaar Bose ke design se jodte hain, par yeh credit aaj bhi vivaad mein hai. Bose ko patent mein zyaada dilchaspi nahi thi.\n\nSources: Wikipedia, IEEE (ETHW), Proceedings of the IEEE (1998).\nPhotos: Wikimedia Commons (credits on screen).\n\nComment karo: J.C. Bose ke baare mein yeh pata tha? 👇",
 yt_title="Radio Ki Kahaani Mein J.C. Bose Ka Hissa! 📻 | Kya Baat Facts #Shorts",
 comment="Yeh pata tha? 👇",
 tags=["#KyaBaatFacts", "#KisneBanaya", "#JCBose", "#Radio", "#IndianScientist", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "RADIO KI KAHAANI MEIN", "stamp": "EK BHAARATIYA!", "line": "Jagadish Chandra Bose", "badge": "KISNE BANAYA?", "art_shift": 0},
 score_prompt="Vintage science-discovery underscore: crackling old-radio static textures, a ticking telegraph rhythm and sitar-tinged strings over warm pads, curious tension under the setup, a proud bright orchestral lift at the 'IEEE honour' reveal around 30 seconds, a thoughtful hush for the debate, then an uplifting energetic groove for the loop ending. No vocals.",
 hooks=[{"hi": "[excited] रेडियो की कहानी में, एक भारतीय वैज्ञानिक का भी, बड़ा हिस्सा है!", "en": "An Indian scientist in the story of radio!", "card": ["RADIO KI KAHAANI MEIN", "EK BHAARATIYA!"]},
        {"hi": "[curious] अठारह सौ पचानवे में, कोलकाता में, बिना तार के घंटी बजी!", "en": "1895, Kolkata: a bell rang with no wires!", "card": ["1895, KOLKATA", "BINA TAAR GHANTI!"]}])
