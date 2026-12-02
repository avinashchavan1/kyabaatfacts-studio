import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R067", title="Jalebi ka safar: Persia se Bharat", category="Khaane Ka Itihaas",
 shots=[
  {"en": "Our favourite jalebi... originally came from West Asia!",
   "units": ["[excited] हमारी फ़ेवरेट जलेबी...", "[amazed] असल में पश्चिम एशिया से आई है!"],
   "card": [["JALEBI KAHAN SE AAYI?", None], ["PASHCHIM ASIA SE!", "#FF4B3E"]]},
  {"en": "Its name comes from the Arabic word 'zulabiya', or the Persian 'zolbiya'.",
   "units": ["[curious] इसका नाम आया है अरबी शब्द 'ज़ुलाबिया'...", "[playfully] या फ़ारसी 'ज़ोलबिया' से!"],
   "cite": "Hobson-Jobson (1903) · K.T. Achaya"},
  {"en": "A recipe for zalabiya appears in an Arabic cookbook from the 10th century, the 'Kitab al-Tabikh'!",
   "units": ["[curious] ज़लाबिया की रेसिपी, दसवीं सदी की एक अरबी कुकबुक में मिलती है...", "[excited] 'किताब अल-तबीख़'!"],
   "cite": "Kitab al-Tabikh (Ibn Sayyar al-Warraq) via The Better India"},
  {"en": "And in India, around 1450, a Jain text describes jalebi being served at a rich merchant's feast! Kya baat hai!",
   "units": ["[curious] और भारत में, करीब चौदह सौ पचास में, एक जैन ग्रंथ में...", "[amazed] एक अमीर व्यापारी की दावत में जलेबी परोसी गई!", "क्या बात है!"],
   "cite": "Priyamkarnrpakatha (Jinasura) via Live History India · P.K. Gode", "reveal": True},
  {"en": "Over 500 years it became completely Indian: from street stalls to festivals, crispy and full of syrup!",
   "units": ["[playfully] पाँच सौ साल में, ये पूरी तरह भारतीय बन गई...", "[excited] गली की दुकान से त्योहारों तक, कुरकुरी और चाशनी से भरी!"],
   "cite": "Live History India"},
  {"en": "So next time you eat a hot jalebi... remember, it travelled a thousand years to reach you!",
   "units": ["[playfully] तो अगली बार गरम जलेबी खाओ...", "[excited] याद रखना, वो हज़ार साल का सफ़र करके आई है!"]},
  {"cta": True}],
 claims=[
  {"claim": "'Jalebi' derives from Arabic zulabiya / Persian zolbiya (Hobson-Jobson; K.T. Achaya)", "ref": "Hobson-Jobson; K.T. Achaya (via Live History India)", "sources": ["https://www.livehistoryindia.com/story/history-in-a-dish/jalebi-the-swirls-of-history/", "https://en.wikipedia.org/wiki/Jalebi"]},
  {"claim": "The earliest known zalabiya recipe is in the 10th-century Arabic cookbook Kitab al-Tabikh by Ibn Sayyar al-Warraq", "ref": "The Better India; Wikipedia", "sources": ["https://thebetterindia.com/229721/jalebi-food-history-origin-persia-indian-desserts-recipe-say143", "https://en.wikipedia.org/wiki/Jalebi"]},
  {"claim": "The Jain text Priyamkarnrpakatha by Jinasura (c. 1450 CE) mentions jalebi at a rich merchant's dinner (identified by P.K. Gode)", "ref": "Live History India (P.K. Gode)", "sources": ["https://www.livehistoryindia.com/story/history-in-a-dish/jalebi-the-swirls-of-history/"]}],
 research="""# R067 · Jalebi ka safar: Persia se Bharat (Khaane Ka Itihaas)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | jalebi < Arabic zulabiya / Persian zolbiya | Hobson-Jobson ; K.T. Achaya ; https://www.livehistoryindia.com/story/history-in-a-dish/jalebi-the-swirls-of-history/ |
| C2 | Earliest recipe: 10th-c. Kitab al-Tabikh (Ibn Sayyar al-Warraq) | https://thebetterindia.com/229721/jalebi-food-history-origin-persia-indian-desserts-recipe-say143 ; Wikipedia |
| C3 | c. 1450 Jinasura's Priyamkarnrpakatha: jalebi at a merchant's feast (P.K. Gode) | Live History India |

Title "Persia se" kept from the plan; narration says "pashchim Asia" (Arabic + Persian roots) to stay accurate.
Skipped: "kundalika/jalavallika" names (weak sourcing); al-Baghdadi 13th-c. claim (10th-c. recipe is earlier).

## Proof photo: TODO `jalebi` (shot 5): fresh jalebis (no people/shop signs).
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🍥', anim: 'pulse' }, hero2: { emoji: '🗺️', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '📖', anim: 'bob' }, list: { items: ["ARABI: 'ZULABIYA'", "FAARSI: 'ZOLBIYA'"], at: 0.6, gap: 1.6, y: 420 } },
  3: { bg: 'yellow', hero: { emoji: '📜', anim: 'bob' }, big: { text: '10VIN SADI', at: 0.4, until: 's2', y: 520, size: 104, col: KB.RED },
       stamp: { text: "'KITAB AL-TABIKH'", at: 's2+0.1', y: 560, size: 78 } },
  4: { bg: 'yellow', hero: { emoji: '🪔', anim: 'pulse' }, big: { text: '~1450 · BHARAT', at: 0.4, until: 's2', y: 520, size: 96, col: KB.RED },
       stamp: { text: 'DAAWAT MEIN JALEBI!', at: 's2+0.3', y: 560, size: 78 }, kya: 's3' },
  5: { bg: 'yellow', proof: { key: 'jalebi', at: 0.4, len: 's2+1', label: 'ASLI · GARMA-GARAM JALEBI', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🎉', anim: 'pulse' }, stamp: { text: 'POORI DESI!', at: 's2+1', y: 560, size: 90 } },
  6: { bg: 'yellow', hero: { emoji: '🍥', anim: 'pulse' }, labels: [{ text: 'AGLI BAAR JALEBI KHAAO...', at: 0.2, until: 's2' }],
       stamp: { text: '1000 SAAL KA SAFAR!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"jalebi": "proof_jalebi.jpg"},
 avoid=["'jalebi is not Indian' framing (it's Indian now)", "unsourced old Sanskrit names"],
 verify_note="Name from Arabic/Persian (Hobson-Jobson, Achaya); 10th-c. Kitab al-Tabikh recipe (The Better India); c.1450 Jain text mention (Live History India / P.K. Gode).",
 caption="Hamari favourite jalebi asal mein Pashchim Asia se aayi hai! 🍥\n\nNaam aaya Arabi 'zulabiya' ya Faarsi 'zolbiya' se. Iski recipe 10vi sadi ki ek Arabi cookbook 'Kitab al-Tabikh' mein milti hai! Aur Bharat mein ~1450 ke ek Jain granth mein ek ameer vyaapaari ki daawat mein jalebi parosi gayi. 500 saal mein yeh poori desi ban gayi!\n\nSources: Live History India (P.K. Gode, K.T. Achaya), The Better India, Hobson-Jobson.\n\nComment karo: jalebi ke saath kya: rabdi, dahi ya fafda? 👇",
 yt_title="Jalebi Ka 1000 Saal Ka Safar! 🍥 | Kya Baat Facts #Shorts",
 comment="Jalebi ke saath kya? 👇",
 tags=["#KyaBaatFacts", "#KhaaneKaItihaas", "#Jalebi", "#FoodHistory", "#IndianFood", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "JALEBI KAHAN SE AAYI?", "stamp": "PASHCHIM ASIA SE!", "line": "The thousand-year journey of jalebi", "badge": "KHAANE KA ITIHAAS", "art_shift": 0},
 score_prompt="Sweet, festive journey underscore: oud and santoor trading phrases like a Silk Road caravan, swirling melodic runs, a joyful dhol lift at the '1450 merchant's feast' reveal around 30 seconds, celebratory for the loop. No vocals.",
 hooks=[{"hi": "[excited] हमारी फ़ेवरेट जलेबी, असल में पश्चिम एशिया से आई है!", "en": "Jalebi came from West Asia!", "card": ["JALEBI KAHAN SE AAYI?", "PASHCHIM ASIA SE!"]},
        {"hi": "[amazed] जलेबी की रेसिपी, हज़ार साल से भी पुरानी है!", "en": "The jalebi recipe is over 1,000 years old!", "card": ["JALEBI KI RECIPE", "1000 SAAL PURAANI!"]}])
