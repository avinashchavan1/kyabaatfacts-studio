import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R189", title="Bungalow ka matlab: 'Bengal waala ghar'", category="Shabdon Ki Kahani",
 shots=[
  {"en": "The word 'bungalow' literally means 'a house from Bengal'! Yes, our Bengal.",
   "units": ["[excited] बंगला, यानी bungalow, का मतलब है, बंगाल वाला घर!", "[playfully] हाँ, अपना बंगाल!"],
   "card": [["BUNGALOW KA MATLAB:", None], ["BENGAL WAALA GHAR!", "#FF4B3E"]]},
  {"en": "It comes from the Hindi word 'bangla', meaning 'of Bengal': a house built in the Bengal style.",
   "units": ["[curious] ये शब्द आया है, हिंदी के बांग्ला से, मतलब, बंगाल का.", "[curious] यानी, बंगाल के स्टाइल में बना घर."],
   "cite": "Wikipedia · Merriam-Webster"},
  {"en": "The model was the village house of Bengal: one storey, a sloping roof, once made of straw that kept it cool in summer. In Bangladesh it's still called 'Bangla ghar'.",
   "units": ["[curious] मॉडल था, बंगाल के गाँव का घर: एक मंज़िल, ढलान वाली छत...", "[curious] पहले घास-फूस की, जो गर्मी में घर को ठंडा रखती थी.", "[excited] बांग्लादेश में, इसे आज भी बांग्ला घर कहते हैं!"],
   "cite": "Wikipedia: Bungalow · Dictionary.com"},
  {"en": "The British in India liked this style: one floor, wide verandas all around. And by the late 1600s, the word had entered English.",
   "units": ["[curious] भारत में अंग्रेज़ों को, ये स्टाइल पसंद आया: एक मंज़िल, चारों तरफ़ चौड़ा बरामदा.", "[curious] और सोलह सौ के आख़िर तक, ये शब्द, इंग्लिश में आ गया."],
   "cite": "Merriam-Webster (first use 1676) · Dictionary.com"},
  {"en": "Then the word travelled the world! England got its first bungalows around 1869, and later America and Australia built them by the thousands. Kya baat hai!",
   "units": ["[excited] फिर ये शब्द, दुनिया घूमा!", "[amazed] इंग्लैंड में पहले bungalow, लगभग अठारह सौ उनहत्तर में बने, और बाद में अमेरिका, ऑस्ट्रेलिया में, हज़ारों!", "क्या बात है!"],
   "cite": "Wikipedia: Bungalow", "reveal": True},
  {"en": "Today in India, any big stand-alone house is called a bungalow.",
   "units": ["[playfully] और आज भारत में, कोई भी बड़ा, अलग खड़ा घर, बंगला कहलाता है."],
   "cite": "Wikipedia: Bungalow"},
  {"en": "So next time someone says 'my bungalow'... they mean 'my house from Bengal'!",
   "units": ["[playfully] तो अगली बार कोई कहे, मेरा बंगला...", "[excited] मतलब, मेरा बंगाल वाला घर!"]},
  {"cta": True}],
 claims=[
  {"claim": "'Bungalow' derives from Hindi 'bangla', 'of Bengal', meaning a house in the Bengal style", "ref": "Wikipedia: Bungalow; Merriam-Webster", "sources": ["https://en.wikipedia.org/wiki/Bungalow", "https://www.merriam-webster.com/dictionary/bungalow"]},
  {"claim": "In rural Bangladesh the house type is called 'Bangla ghar'; straw roofs kept houses cool in summer; bungalows are one storey and may have wide verandas", "ref": "Wikipedia: Bungalow; Dictionary.com", "sources": ["https://en.wikipedia.org/wiki/Bungalow", "https://www.dictionary.com/browse/bungalow"]},
  {"claim": "The word entered English in the late 17th century (Merriam-Webster first known use 1676; Dictionary.com 1670-80) during British presence in India", "ref": "Merriam-Webster; Dictionary.com", "sources": ["https://www.merriam-webster.com/dictionary/bungalow", "https://www.dictionary.com/browse/bungalow"]},
  {"claim": "The first bungalows in England were built at Westgate-on-Sea in 1869 or 1870; the style spread widely in the US (1900-1918) and Australia", "ref": "Wikipedia: Bungalow", "sources": ["https://en.wikipedia.org/wiki/Bungalow"]},
  {"claim": "In India 'bungalow' refers to any single-family stand-alone house", "ref": "Wikipedia: Bungalow", "sources": ["https://en.wikipedia.org/wiki/Bungalow"]}],
 research="""# R189 · Bungalow ka matlab: 'Bengal waala ghar' (Shabdon Ki Kahani)

Researched 4 Dec 2026. Network note: only Wikipedia/Wikimedia pages could be opened with curl in this session; dictionaries were checked through web-search result text ("snippet only").

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | From Hindi "bangla" = "of Bengal", "a house in the Bengal style" | https://en.wikipedia.org/wiki/Bungalow ; Merriam-Webster ("(house) in the style of Bengal") | Wikipedia page read; M-W snippet only |
| C2 | "Bangla ghar" in rural Bangladesh; straw roofs kept houses cool; one storey, wide verandas | Wikipedia Bungalow ; Dictionary.com | Wikipedia page read; Dictionary.com snippet only |
| C3 | Entered English late 1600s (M-W 1676; Dictionary.com 1670-80) | Merriam-Webster ; Dictionary.com | snippet only |
| C4 | First English bungalows Westgate-on-Sea 1869/1870; US 1900-1918; Australia from 1891 | Wikipedia Bungalow | page read (single source; well-known, says "around 1869") |
| C5 | In India, any stand-alone single-family house | Wikipedia Bungalow | page read |

Framing: first-use year said as "late 1600s" because dictionaries differ (1676 vs a 1696 claim). Skipped: "veranda" etymology (Portuguese/Hindi, disputed), the Bengal hut "overturned boat" roof shape, Chicago's 80,000 bungalows (single source).
## Proof photos: `bangla` (shot 3, on the 'Bangla ghar' line) a bungalow in Sylhet, Bangladesh (Wikipedia's Bungalow article captions it 'a very traditional bungalow in Sylhet'; a village mud-house photo was wanted but Wikimedia downloads were throttled); `colonial` (shot 4) colonial-style bungalow, Allahabad (Prayagraj). Wikimedia Commons.
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🏡', anim: 'bob' }, hero2: { emoji: '🛖', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '📖', anim: 'bob' }, labels: [{ text: 'BANGLA = "OF BENGAL"', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'BENGAL STYLE GHAR!', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'jungle', proof: { key: 'bangla', at: 's3', len: 4.2, label: 'ASLI · BUNGALOW, SYLHET (BANGLADESH)', credit: 'Ejajerasul · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.55], zoom: 1.35, notes: [{ x: 0.5, y: 0.6, r: 0.16, at: 1.2, text: 'CHAUDA BARAAMDA', tx: 0.5, ty: 0.88 }] },
       hero: { emoji: '🛖', anim: 'bob' }, labels: [{ text: 'EK MANZIL · DHALAAN WAALI CHHAT', at: 0.2, until: 's2', fill: KB.Y }, { text: 'GHAAS-PHOOS = THANDA GHAR', at: 's2', until: 's3', fill: KB.W }] },
  4: { bg: 'sunset', proof: { key: 'colonial', at: 0.3, len: 4.4, label: 'ASLI · COLONIAL BUNGALOW, PRAYAGRAJ', credit: 'Adam Jones · Wikimedia · CC BY-SA 2.0', focus: [0.3, 0.55], zoom: 1.35, notes: [{ x: 0.15, y: 0.62, r: 0.13, at: 1.4, text: 'BARAAMDA', tx: 0.42, ty: 0.88 }] },
       hero: { emoji: '🏠', anim: 'bob' }, big: { text: '1600s', at: 's2', y: 560, size: 140, col: KB.W }, stamp: { text: 'ENGLISH MEIN AAYA!', at: 's2+0.8', y: 720, size: 80 } },
  5: { bg: 'sky', hero: { emoji: '🌍', anim: 'spin' }, list: { items: ['ENGLAND · ~1869', 'AMERICA', 'AUSTRALIA'], times: ['s2', 's2+1.2', 's2+2.2'], y: 430 },
       stamp: { text: 'BENGAL SE DUNIYA TAK!', at: 'end-2.3', y: 820, size: 70 }, kya: 's3' },
  6: { bg: 'yellow', hero: { emoji: '🏘️', anim: 'bob' }, stamp: { text: 'ALAG GHAR = BANGLA', at: 0.8, y: 560, size: 86 } },
  7: { bg: 'yellow', hero: { emoji: '🏡', anim: 'bob' }, labels: [{ text: '"MERA BANGLA"...', at: 0.2, until: 's2' }],
       stamp: { text: 'BENGAL WAALA GHAR!', at: 's2+0.3', size: 84 } },
  8: { cta: true },
};""",
 media=[{"file": "src/proof_colonial.jpg", "what": "Colonial-style bungalow on Hastings Road, Allahabad (Prayagraj) (cropped)", "source": "https://commons.wikimedia.org/w/index.php?curid=64176631", "license": "CC BY-SA 2.0", "credit": "Adam Jones / Wikimedia Commons", "shot": 4}, {"file": "src/proof_bangla.jpg", "what": "A traditional Bengal-style bungalow in Sylhet, Bangladesh", "source": "https://commons.wikimedia.org/w/index.php?curid=3697760", "license": "CC BY-SA 3.0", "credit": "Ejajerasul / Wikimedia Commons", "shot": 3}],
 photos={"bangla": "proof_bangla.jpg", "colonial": "proof_colonial.jpg"},
 avoid=["a single exact first-use year", "veranda etymology", "'bungalow is a Bengali word' (via Hindi/Gujarati 'bangla')"],
 verify_note="'Bungalow' from Hindi 'bangla' (of Bengal), Bangla ghar in Bangladesh, entered English late 1600s, first English bungalows 1869/70, spread to US/Australia, Indian usage (Wikipedia Bungalow, Merriam-Webster, Dictionary.com).",
 caption="Bungalow ka matlab hai: Bengal waala ghar! 🏡 Haan, apna Bengal.\n\nYeh shabd Hindi ke \"bangla\" se aaya, matlab \"Bengal ka\", yaani Bengal style mein bana ghar: ek manzil, dhalaan waali chhat (pehle ghaas-phoos ki, jo garmi mein thanda rakhti thi). Bangladesh mein ise aaj bhi \"Bangla ghar\" kehte hain. Angrezon ko yeh style pasand aaya, aur 1600s ke aakhir tak shabd English mein aa gaya. England mein pehle bungalow ~1869 mein bane, phir America aur Australia mein hazaaron!\n\nSources: Wikipedia (Bungalow), Merriam-Webster, Dictionary.com.\nPhotos: Wikimedia Commons (credits on screen).\n\nComment karo: tumhara sapno ka ghar bungalow hai ya flat? 👇",
 yt_title="Bungalow Ka Matlab: Bengal Waala Ghar! 🏡 | Kya Baat Facts #Shorts",
 comment="Bungalow ya flat? 👇",
 tags=["#KyaBaatFacts", "#ShabdonKiKahani", "#Bungalow", "#Bengal", "#Etymology", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "BUNGALOW KA MATLAB:", "stamp": "BENGAL WAALA GHAR!", "line": "Hindi 'bangla' se English tak", "badge": "SHABDON KI KAHANI", "art_shift": 0},
 score_prompt="Warm storytelling underscore with a Bengal flavour: soft ektara-style plucks, flute and gentle tabla under the setup, a curious build as the village house appears, a bright joyful lift with light strings at the 'the word travelled the world' reveal around 30 seconds, then a bouncy cheerful groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] बंगला, यानी bungalow, का मतलब है, बंगाल वाला घर!", "en": "'Bungalow' means a house from Bengal!", "card": ["BUNGALOW KA MATLAB:", "BENGAL WAALA GHAR!"]},
        {"hi": "[curious] अमेरिका के bungalow का नाम, बंगाल से आया है!", "en": "America's bungalows are named after Bengal!", "card": ["AMERICA KA BUNGALOW", "BENGAL SE AAYA!"]}])
