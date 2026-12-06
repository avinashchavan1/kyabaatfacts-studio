import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R174", title="Idli: kya ye Indonesia se aayi?", category="Khaane Ka Itihaas",
 shots=[
  {"en": "Our idli may have come from Indonesia! At least, that's what one theory says!",
   "units": ["[excited] हमारी इडली, शायद Indonesia से आई हो!", "[curious] कम से कम, एक theory तो यही कहती है!"],
   "card": [["IDLI INDONESIA SE?", None], ["EK THEORY!", "#FF4B3E"]]},
  {"en": "Something like idli is mentioned in a Kannada book from 920 CE, called 'iddalige'. But it was made only from urad dal, without rice!",
   "units": ["[curious] इडली जैसी चीज़ का ज़िक्र, नौ सौ बीस में, एक कन्नड़ किताब में मिलता है, नाम था, इड्डलिगे.", "[surprised] पर वो सिर्फ़ उड़द दाल से बनती थी, चावल के बिना!"],
   "cite": "Wikipedia (Idli) · K. T. Achaya"},
  {"en": "Today's idli has three key things: rice, long fermentation, and steaming. In Indian texts, all three show up only after 1250 CE!",
   "units": ["[curious] आज की इडली की, तीन ख़ास बातें: चावल, लंबा fermentation, और भाप में पकाना.", "[intense] ये तीनों, भारतीय किताबों में, बारह सौ पचास के बाद ही दिखती हैं!"],
   "cite": "Wikipedia (Idli)"},
  {"en": "Food historian K. T. Achaya guessed that cooks of Hindu kings in Indonesia created the steamed idli, and brought the recipe to India between 800 and 1200 CE! Kya baat hai!",
   "units": ["[curious] Food historian के टी अचाया का अंदाज़ा था, कि Indonesia के हिंदू राजाओं के रसोइयों ने, भाप वाली इडली बनाई...", "[amazed] और आठ सौ से बारह सौ के बीच, ये recipe, भारत ले आए!", "क्या बात है!"],
   "cite": "Wikipedia (Idli) · Live History India", "reveal": True},
  {"en": "But wait! No recipe has ever been found for 'kedli', the Indonesian dish Achaya named. And another historian says fermenting could easily have been discovered in India itself.",
   "units": ["[serious] पर रुको! अचाया ने जिस Indonesian dish, केडली का नाम लिया, उसकी कोई recipe, आज तक नहीं मिली.", "[curious] और एक दूसरी food historian कहती हैं, fermentation तो, भारत में ख़ुद भी खोजा जा सकता था."],
   "cite": "Wikipedia (Idli) · Live History India"},
  {"en": "So did idli come from Indonesia? Maybe! But for now, it's just a theory!",
   "units": ["[playfully] तो इडली, Indonesia से आई?", "[excited] शायद! पर अभी, ये सिर्फ़ एक theory है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Vaddaradhane (920 CE, Kannada, Shivakotiacharya) mentions 'iddalige', made only from black gram (urad) batter", "ref": "Wikipedia (Idli); K. T. Achaya", "sources": ["https://en.wikipedia.org/wiki/Idli", "https://livehistoryindia.com/story/history-in-a-dish/where-did-the-idli-come-from"]},
  {"claim": "Early Indian references lack rice, long fermentation and steaming; references to the modern recipe appear only after 1250 CE", "ref": "Wikipedia (Idli); Live History India", "sources": ["https://en.wikipedia.org/wiki/Idli", "https://livehistoryindia.com/story/history-in-a-dish/where-did-the-idli-come-from"]},
  {"claim": "K. T. Achaya speculated the modern idli may have originated in present-day Indonesia, invented by cooks of Hindu kings and brought to India 800-1200 CE; he named a dish 'kedli'", "ref": "Wikipedia (Idli); Live History India", "sources": ["https://en.wikipedia.org/wiki/Idli", "https://livehistoryindia.com/story/history-in-a-dish/where-did-the-idli-come-from"]},
  {"claim": "Janaki Lenin could not find any recipe for an Indonesian dish called kedli; Colleen Taylor Sen says idli fermentation was likely discovered independently in India", "ref": "Wikipedia (Idli); Slurrp", "sources": ["https://en.wikipedia.org/wiki/Idli", "https://www.slurrp.com/article/wait-what-our-dear-idli-has-an-indonesian-connect-1672748194241"]}],
 research="""# R174 · Idli: kya ye Indonesia se aayi? (Khaane Ka Itihaas · theory)

Researched 6 Dec 2026. Wikipedia "Idli" read in full (raw wikitext, History section). Live History India, Slurrp, Homegrown and others
are blocked by this session's network ("snippet only").

| # | Claim | Sources | Checked |
|---|---|---|---|
| C1 | 920 CE Vaddaradhane: "iddalige", black gram only | https://en.wikipedia.org/wiki/Idli ; Live History India | page read ; snippet only |
| C2 | Rice + long fermentation + steaming absent; modern recipe only after 1250 CE | Wikipedia Idli (citing Achaya 1994) ; Live History India | page read ; snippet only |
| C3 | Achaya: maybe from Indonesia, cooks of Hindu kings, 800-1200 CE, "kedli" | Wikipedia Idli ; Live History India ; Homegrown | page read ; snippet only |
| C4 | No kedli recipe found (Janaki Lenin); fermentation likely independent (Colleen Taylor Sen) | Wikipedia Idli ; Slurrp | page read ; snippet only |

Framing: theory, said honestly ("shaayad", "andaaza", "sirf ek theory"). Skipped: Arab-traders theory (Collingham; also unproven) and
Dorian Fuller's Neolithic steaming claim, for length. Karnataka vs Tamil Nadu claim fights avoided.
## Proof photo: Commons "Idli and Chutney.jpg" (Shalem Pravas Valaparla, CC BY-SA 4.0), shot 3: today's idli.
""",
 vis_js="""const VIS = {
  1: { bg: 'kitchen', hero: { emoji: '🍚', anim: 'bob' }, hero2: { emoji: '🏝️', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'kitchen', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: '920 CE · KANNADA KITAAB', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: '"IDDALIGE"', at: 1.0, until: 's2', y: 690, size: 90, col: KB.Y, stroke: 12 },
       stamp: { text: 'SIRF URAD DAAL, CHAAWAL NAHI!', at: 's2+0.3', y: 560, size: 58 } },
  3: { bg: 'kitchen', proof: { key: 'idli', at: 0.3, len: 's2', label: 'ASLI · AAJ KI IDLI', credit: 'Shalem Pravas Valaparla · Wikimedia · CC BY-SA 4.0', focus: [0.56, 0.55], zoom: 1.4, notes: [{ x: 0.56, y: 0.53, r: 0.17, at: 1.2, text: 'CHAAWAL + KHAMEER + BHAAP', tx: 0.42, ty: 0.88 }] },
       list: { items: ['CHAAWAL', 'LAMBA FERMENTATION', 'BHAAP MEIN PAKAANA'], at: 's2', gap: 0.5, y: 560 },
       stamp: { text: '1250 KE BAAD HI!', at: 's2+1.9', y: 1000, size: 90 } },
  4: { bg: 'sunset', hero: { emoji: '👨‍🍳', anim: 'bob' }, hero2: { emoji: '⛵', at: 's2', anim: 'fly' }, labels: [{ text: 'K. T. ACHAYA KA ANDAAZA', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '800-1200 CE · INDONESIA SE?', at: 's2+0.3', y: 560, size: 62 }, kya: 's3' },
  5: { bg: 'kitchen', hero: { emoji: '🔍', anim: 'shake' }, hero2: { emoji: '🫙', at: 's2', anim: 'bob' }, labels: [{ text: '"KEDLI" KI RECIPE?', at: 0.2, until: 's2', fill: KB.W }],
       stamp: [{ text: 'AAJ TAK NAHI MILI!', at: 1.4, until: 's2', y: 650, size: 74 }, { text: 'BHAARAT MEIN BHI MUMKIN!', at: 's2+0.3', y: 560, size: 68 }] },
  6: { bg: 'kitchen', hero: { emoji: '🍚', anim: 'bob' }, labels: [{ text: 'IDLI INDONESIA SE...?', at: 0.2, until: 's2' }],
       stamp: { text: 'SHAAYAD! SIRF THEORY', at: 's2+0.3', size: 80 } },
  7: { cta: true },
};""",
 photos={"idli": "proof_idli.jpg"},
 media=[{"file": "src/proof_idli.jpg", "what": "Idli with chutney (today's steamed rice-and-urad idli)", "source": "https://commons.wikimedia.org/w/index.php?curid=40955317", "license": "CC BY-SA 4.0", "credit": "Shalem Pravas Valaparla / Wikimedia Commons", "shot": 3}],
 avoid=["stating idli definitely came from Indonesia", "Karnataka vs Tamil Nadu ownership fights", "Arab-traders theory as fact"],
 verify_note="920 CE iddalige (urad only); modern recipe features only after 1250 CE; Achaya's Indonesia theory (800-1200 CE, 'kedli'); no kedli recipe found; fermentation may be independent (Wikipedia Idli, Live History India, Slurrp).",
 caption="Hamaari idli shaayad Indonesia se aayi ho! Kam se kam ek theory toh yahi kehti hai 🍚\n\n920 CE ki ek Kannada kitaab mein 'iddalige' milti hai, par woh sirf urad daal se banti thi. Aaj ki idli ki teen baatein (chaawal, lamba fermentation, bhaap) 1250 ke baad hi dikhti hain. Food historian K. T. Achaya ka andaaza tha ki Indonesia ke Hindu raajaon ke rasoiyon ne bhaap waali idli banaayi. Par 'kedli' ki koi recipe aaj tak nahi mili, toh yeh sirf ek theory hai!\n\nSources: Wikipedia (Idli), K. T. Achaya, Live History India, Slurrp.\nPhoto: Shalem Pravas Valaparla, CC BY-SA 4.0, Wikimedia Commons.\n\nComment karo: idli ke saath tumhe kya pasand hai? 👇",
 yt_title="Idli Indonesia Se Aayi? 🍚 Ek Theory | Kya Baat Facts #Shorts",
 comment="Idli ke saath kya pasand hai? 👇",
 tags=["#KyaBaatFacts", "#KhaaneKaItihaas", "#Idli", "#SouthIndianFood", "#FoodHistory", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "IDLI INDONESIA SE?", "stamp": "EK THEORY!", "line": "The story of the idli", "badge": "KHAANE KA ITIHAAS", "art_shift": 0},
 score_prompt="Food-mystery underscore: gentle South Indian veena and mridangam with a curious, sneaky feel under the setup, a light Indonesian gamelan colour creeping in as the theory sails across the sea, a warm bright lift at the 'brought the recipe to India' reveal around 30 seconds, a thoughtful pause for the doubts, then a cheerful breakfast-time groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] हमारी इडली, शायद Indonesia से आई हो!", "en": "Our idli may have come from Indonesia!", "card": ["IDLI INDONESIA SE?", "EK THEORY!"]},
        {"hi": "[curious] पहली इडली में, चावल था ही नहीं!", "en": "The first idli had no rice!", "card": ["PEHLI IDLI MEIN", "CHAAWAL NAHI THA!"]}])
