import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R092", title="Oont kubad mein paani bharta hai? Myth!", category="Myth or Fact?", kind="M",
 shots=[
  {"en": "A camel stores water in its hump? Wrong! The hump is full of fat!",
   "units": ["[excited] ऊँट अपने कूबड़ में पानी भरता है? ग़लत!", "[amazed] कूबड़ में तो चर्बी भरी होती है!"],
   "card": [["KUBAD MEIN PAANI?", None], ["MYTH! CHARBI HAI!", "#FF4B3E"]]},
  {"en": "The hump is a food store. When food is scarce, the camel uses that fat for energy.",
   "units": ["[curious] कूबड़, खाने का भंडार है.", "[playfully] जब खाना ना मिले, तो ऊँट उसी चर्बी से ताक़त लेता है."],
   "cite": "Britannica"},
  {"en": "And when that fat is used up, a little water is even released as a by-product!",
   "units": ["[curious] और जब वो चर्बी इस्तेमाल होती है...", "[excited] तो साथ में थोड़ा पानी भी बनता है!"],
   "cite": "Britannica · University of Waikato"},
  {"en": "The real superpower is in its blood: camel red blood cells are oval, not round, so they keep flowing even when the blood thickens from thirst! Kya baat hai!",
   "units": ["[curious] असली सुपरपावर, उसके ख़ून में है: ऊँट के लाल रक्त कण, गोल नहीं, अंडाकार होते हैं...", "[amazed] तो प्यास से ख़ून गाढ़ा हो, तब भी वो बहते रहते हैं!", "क्या बात है!"],
   "cite": "University of Waikato · McGraw-Hill (biology text)", "reveal": True},
  {"en": "And when it finally finds water, a thirsty camel can drink around 100 litres in one go!",
   "units": ["[curious] और जब आख़िर में पानी मिले...", "[excited] तो एक प्यासा ऊँट, एक बार में करीब सौ लीटर पानी पी सकता है!"],
   "cite": "Britannica · EarthSky"},
  {"en": "So the hump isn't a water tank... it's a lunch box!",
   "units": ["[playfully] तो कूबड़ पानी की टंकी नहीं...", "[excited] टिफ़िन बॉक्स है!"]},
  {"cta": True}],
 claims=[
  {"claim": "A camel's hump stores fat, not water; it is a food reserve", "ref": "Britannica", "sources": ["https://www.britannica.com/story/do-camels-store-water-in-their-humps"]},
  {"claim": "Metabolising the fat releases some water as a by-product", "ref": "Britannica; University of Waikato", "sources": ["https://www.britannica.com/story/do-camels-store-water-in-their-humps", "https://blog.waikato.ac.nz/bioblog/?p=857"]},
  {"claim": "Camel red blood cells are oval, letting blood keep flowing when it thickens during dehydration", "ref": "University of Waikato; McGraw-Hill", "sources": ["https://blog.waikato.ac.nz/bioblog/?p=857", "https://highered.mheducation.com/sites/dl/free/0072988894/19177/onehumpeddromedary.pdf"]},
  {"claim": "A thirsty camel can drink about 30 gallons (~113 L) in one session", "ref": "Britannica; EarthSky", "sources": ["https://www.britannica.com/story/do-camels-store-water-in-their-humps", "https://earthsky.org/earth/do-camels-store-water-in-there-humps"]}],
 research="""# R092 · Oont kubad mein paani bharta hai? Myth! (Myth or Fact?)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Hump = fat (food reserve) | https://www.britannica.com/story/do-camels-store-water-in-their-humps |
| C2 | Fat metabolism releases some water | Britannica ; https://blog.waikato.ac.nz/bioblog/?p=857 |
| C3 | Oval RBCs keep flowing when blood thickens | Waikato ; McGraw-Hill |
| C4 | ~30 gallons (113 L) in one go → "karib sau litre" | Britannica ; EarthSky |

Skipped: exact drinking time (sources disagree: 10 vs 13 min).
## Proof photo: TODO `camel` (shot 2): a dromedary camel with its hump (no people/riders).
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🐪', anim: 'bob' }, hero2: { emoji: '🧈', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'yellow', proof: { key: 'camel', at: 0.3, len: 's2+0.4', label: 'ASLI · OONT KA KUBAD', credit: '', focus: [0.5, 0.4], zoom: 1.3 },
       hero: { emoji: '🍱', anim: 'bob' }, stamp: { text: 'KHAANE KA BHANDAAR!', at: 's2+0.5', y: 560, size: 76 } },
  3: { bg: 'yellow', hero: { emoji: '💧', anim: 'pulse' }, labels: [{ text: 'CHARBI JALI...', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'THODA PAANI BHI BANA!', at: 's2+0.3', y: 560, size: 74 } },
  4: { bg: 'yellow', hero: { emoji: '🩸', anim: 'pulse' }, labels: [{ text: 'LAAL RAKT KAN: ANDAAKAAR', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GAADHA KHOON BHI BAHE!', at: 's2+0.3', y: 560, size: 72 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🚰', anim: 'shake' }, counter: { to: 100, unit: 'LITRE EK BAAR MEIN!', at: 's2', dur: 1.2, y: 470, col: KB.RED } },
  6: { bg: 'yellow', hero: { emoji: '🐪', anim: 'bob' }, labels: [{ text: 'KUBAD = PAANI KI TANKI?', at: 0.2, until: 's2' }],
       stamp: { text: 'NAHI, TIFFIN BOX!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"camel": "proof_camel.jpg"},
 avoid=["exact drinking time (sources differ)"],
 verify_note="Hump = fat, metabolic water (Britannica, Waikato); oval RBCs (Waikato, McGraw-Hill); ~30 gal (113 L) drink (Britannica, EarthSky).",
 caption="Oont kubad mein paani bharta hai? Galat! Kubad mein charbi hoti hai! 🐪\n\nKubad khaane ka bhandaar hai: khaana na mile toh oont usi charbi se taakat leta hai, aur saath mein thoda paani bhi banta hai. Asli superpower khoon mein hai: oont ke laal rakt kan gol nahi, andaakaar hote hain, toh pyaas se gaadha khoon bhi behta rehta hai! Aur paani mile toh ek baar mein ~100 litre!\n\nSources: Britannica, University of Waikato, McGraw-Hill, EarthSky.\n\nComment karo: kabhi oont ki sawaari ki hai? 👇",
 yt_title="Oont Kubad Mein Paani Bharta Hai? MYTH! 🐪 | Kya Baat Facts #Shorts",
 comment="Oont ki sawaari ki hai? 👇",
 tags=["#KyaBaatFacts", "#MythOrFact", "#Camel", "#Animals", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "KUBAD MEIN PAANI?", "stamp": "MYTH! CHARBI HAI!", "line": "A camel's hump is fat, not water", "badge": "MYTH OR FACT?", "art_shift": 0},
 score_prompt="Warm desert myth-busting underscore: Rajasthani-flavoured kamaicha and dholak, a swaying camel-gait rhythm, a cheeky 'busted' lift at the 'oval blood cells' reveal around 30 seconds, playful for the loop. No vocals.",
 hooks=[{"hi": "[excited] ऊँट कूबड़ में पानी भरता है? ग़लत!", "en": "Camels store water in their humps? Wrong!", "card": ["KUBAD MEIN PAANI?", "MYTH! CHARBI HAI!"]},
        {"hi": "[amazed] प्यासा ऊँट, एक बार में सौ लीटर पानी पी सकता है!", "en": "A thirsty camel can drink 100 litres at once!", "card": ["EK BAAR MEIN", "100 LITRE PAANI!"]}])
