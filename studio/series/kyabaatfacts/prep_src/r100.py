import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R100", title="Duniya ka sabse chhota desh: Vatican City", category="Ajeeb Duniya",
 shots=[
  {"en": "There's a whole country that's smaller than the grounds of India's Rashtrapati Bhavan!",
   "units": ["[excited] एक पूरा देश है, जो हमारे राष्ट्रपति भवन के परिसर से भी छोटा है!", "[amazed] नाम है, वैटिकन सिटी!"],
   "card": [["RASHTRAPATI BHAVAN SE CHHOTA", None], ["EK POORA DESH!", "#FF4B3E"]]},
  {"en": "Vatican City is the world's smallest independent country: just about 44 hectares, or 0.44 square kilometres.",
   "units": ["[curious] वैटिकन सिटी, दुनिया का सबसे छोटा आज़ाद देश है...", "[playfully] सिर्फ़ करीब चवालीस हेक्टेयर... यानी शून्य दशमलव चार चार वर्ग किलोमीटर!"],
   "cite": "Guinness World Records · Britannica"},
  {"en": "The Rashtrapati Bhavan estate in Delhi covers about 130 hectares or more. That's roughly three times bigger than the whole Vatican!",
   "units": ["[curious] दिल्ली का राष्ट्रपति भवन परिसर, करीब एक सौ तीस हेक्टेयर या उससे ज़्यादा है.", "[amazed] यानी पूरे वैटिकन से, लगभग तीन गुना बड़ा!"],
   "cite": "Britannica · Wikipedia (Rashtrapati Bhavan) · calculation"},
  {"en": "And only around 800 people live there! It's a country entirely surrounded by the city of Rome, in Italy! Kya baat hai!",
   "units": ["[curious] और वहाँ रहते हैं, बस करीब आठ सौ लोग!", "[amazed] ये देश, पूरी तरह इटली के शहर रोम से घिरा हुआ है!", "क्या बात है!"],
   "cite": "Vatican City State · Wikipedia", "reveal": True},
  {"en": "It became an independent state through the Lateran Treaty with Italy, on 11 February 1929.",
   "units": ["[curious] ये आज़ाद देश बना, इटली के साथ लैटरन संधि से...", "[serious] ग्यारह फ़रवरी उन्नीस सौ उनतीस को."],
   "cite": "Vatican City State · Guinness World Records"},
  {"en": "So the world's smallest country... could fit inside the Rashtrapati Bhavan estate three times!",
   "units": ["[playfully] तो दुनिया का सबसे छोटा देश...", "[excited] राष्ट्रपति भवन परिसर में, तीन बार समा जाए!"]},
  {"cta": True}],
 claims=[
  {"claim": "Vatican City is the smallest independent state by area, about 0.44 km² (44 ha)", "ref": "Guinness World Records; Britannica", "sources": ["https://www.guinnessworldrecords.com/world-records/smallest-country", "https://www.britannica.com/summary/Vatican-City"]},
  {"claim": "The Rashtrapati Bhavan estate covers about 320-380 acres (130-154 ha), roughly three times the Vatican's area", "ref": "Britannica; Wikipedia; calculation", "sources": ["https://britannica.com/topic/Rashtrapati-Bhavan", "https://en.wikipedia.org/wiki/Rashtrapati_Bhavan"]},
  {"claim": "Population around 800 (764 in 2023, ~882 in 2024); enclaved within Rome, Italy", "ref": "Vatican City State; Wikipedia", "sources": ["https://vaticanstate.va/en/state-and-government/history/vatican-city-today.html", "https://en.wikipedia.org/wiki/Vatican_City"]},
  {"claim": "It arose from the Lateran Treaty between the Holy See and Italy, 11 February 1929", "ref": "Vatican City State; Guinness", "sources": ["https://vaticanstate.va/en/state-and-government/history/vatican-city-today.html", "https://www.guinnessworldrecords.com/world-records/smallest-country"]}],
 research="""# R100 · Duniya ka sabse chhota desh: Vatican City (Ajeeb Duniya)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | ~0.44 km² / 44 ha (some sources 0.49) | Guinness ; Britannica |
| C2 | Rashtrapati Bhavan estate 320–380 acres (130–154 ha) → ~3× Vatican | Britannica ; Wikipedia ; calculation (130/44 = 2.95) |
| C3 | ~800 people (764 in 2023, 882 in 2024); enclaved in Rome | https://vaticanstate.va/en/state-and-government/history/vatican-city-today.html ; Wikipedia |
| C4 | Lateran Treaty, 11 Feb 1929 | Vatican State ; Guinness |

Note: by population alone, Pitcairn Islands (a territory) is smaller; we say "sabse chhota aazaad desh" by area.
## Proof photo: TODO `vatican` (shot 2): aerial / St Peter's Square view (no crowds close-up).
""",
 vis_js="""const VIS = {
  1: { bg: 'sky', hero: { emoji: '🏛️', anim: 'pulse' }, hero2: { emoji: '🇻🇦', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sky', proof: { key: 'vatican', at: 0.3, len: 's2+0.4', label: 'ASLI · VATICAN CITY', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '📏', anim: 'pulse' }, big: { text: '0.44 KM²', at: 's2+0.5', y: 540, size: 110, col: KB.RED } },
  3: { bg: 'sky', hero: { emoji: '🇮🇳', anim: 'pulse' },
       compare: { a: ['RASHTRAPATI BHAVAN PARISAR', 130], b: ['POORA VATICAN', 44], unit: 'ha', at: 0.6, y: 430, until: 's2' },
       stamp: { text: 'LAGBHAG 3 GUNA!', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'sky', hero: { emoji: '👥', anim: 'bob' }, counter: { to: 800, unit: 'LOG (KARIB)', at: 0.4, dur: 1.2, y: 470, until: 's2', col: KB.RED },
       stamp: { text: 'ROM SE GHIRA DESH!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '📜', anim: 'bob' }, big: { text: '11 FEB 1929', at: 0.4, until: 's2+1', y: 520, size: 100, col: KB.RED },
       stamp: { text: 'LATERAN SANDHI', at: 's2+0.3', y: 640, size: 70 } },
  6: { bg: 'sky', hero: { emoji: '🇻🇦', anim: 'pulse' }, labels: [{ text: 'SABSE CHHOTA DESH...', at: 0.2, until: 's2' }],
       stamp: { text: '3 BAAR SAMA JAAYE!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"vatican": "proof_vatican.jpg"},
 avoid=["religious commentary", "a single 'exact' area (sources give 0.44-0.49)"],
 verify_note="0.44 km² (Guinness, Britannica); Rashtrapati Bhavan 130+ ha (Britannica, Wikipedia) → ~3×; ~800 people, enclave in Rome, Lateran Treaty 1929 (Vatican State).",
 caption="Ek poora desh, jo hamaare Rashtrapati Bhavan parisar se bhi chhota hai: Vatican City! 🇻🇦\n\nYeh duniya ka sabse chhota aazaad desh hai, bas ~44 hectare (0.44 km²). Delhi ka Rashtrapati Bhavan parisar ~130 hectare ya usse zyaada hai, yaani ~3 guna bada! Wahaan rehte hain bas ~800 log, aur yeh desh poori tarah Rome shehar se ghira hai. Lateran sandhi se 11 Feb 1929 ko aazaad bana.\n\nSources: Guinness World Records, Britannica, Vatican City State, Wikipedia.\n\nComment karo: tum kaun sa chhota desh ghoomna chahoge? 👇",
 yt_title="Ek Desh Jo Rashtrapati Bhavan Se Bhi Chhota Hai! 🇻🇦 | Kya Baat Facts #Shorts",
 comment="Kaun sa chhota desh ghoomoge? 👇",
 tags=["#KyaBaatFacts", "#AjeebDuniya", "#VaticanCity", "#SmallestCountry", "#Facts", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "RASHTRAPATI BHAVAN SE CHHOTA", "stamp": "EK POORA DESH!", "line": "The world's smallest country", "badge": "AJEEB DUNIYA", "art_shift": 0},
 score_prompt="Light, elegant European-flavoured underscore: plucked mandolin and soft strings, a stately but playful march, a charming lift at the 'only about 800 people, surrounded by Rome' reveal around 30 seconds, whimsical for the loop. No vocals.",
 hooks=[{"hi": "[excited] एक पूरा देश, जो राष्ट्रपति भवन के परिसर से भी छोटा है!", "en": "A country smaller than Rashtrapati Bhavan's grounds!", "card": ["EK DESH, RASHTRAPATI BHAVAN SE CHHOTA!", "VATICAN CITY!"]},
        {"hi": "[amazed] दुनिया का सबसे छोटा देश, जिसमें बस आठ सौ लोग रहते हैं!", "en": "The smallest country, home to just ~800 people!", "card": ["SIRF ~800 LOG", "EK POORA DESH!"]}])
