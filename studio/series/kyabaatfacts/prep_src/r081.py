import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R081", title="Duniya ka pehla paper money: China", category="Kisne Banaya?",
 shots=[
  {"en": "The notes in your wallet... the idea was born in China, about 1,000 years ago!",
   "units": ["[excited] तुम्हारे बटुए के नोट...", "[amazed] इनका आइडिया, करीब हज़ार साल पहले चीन में पैदा हुआ!"],
   "card": [["PEHLA KAAGAZ KA NOTE?", None], ["CHINA · 1000 SAAL PEHLE!", "#FF4B3E"]]},
  {"en": "In Sichuan, people used heavy iron coins. Carrying them for big trades was a real headache!",
   "units": ["[curious] चीन के सिचुआन इलाक़े में, लोहे के भारी सिक्के चलते थे.", "[playfully] बड़े सौदों के लिए उन्हें ढोना, सिरदर्द था!"],
   "cite": "World History Encyclopedia"},
  {"en": "So merchants there began issuing paper notes called 'jiaozi', promises that could be swapped for coins.",
   "units": ["[curious] तो वहाँ के व्यापारियों ने, काग़ज़ के नोट चलाए...", "[excited] नाम था 'जियाओज़ी'... यानी सिक्कों का वादा!"],
   "cite": "World History Encyclopedia · Wikipedia (Jiaozi)"},
  {"en": "Then in 1024, the Song government took over and opened an official jiaozi office in Chengdu: the world's first government paper money! Kya baat hai!",
   "units": ["[curious] फिर दस सौ चौबीस में, सॉन्ग सरकार ने इसे अपने हाथ में लिया, और चेंगदू में सरकारी जियाओज़ी दफ़्तर खोला...", "[amazed] दुनिया का पहला सरकारी काग़ज़ी पैसा!", "क्या बात है!"],
   "cite": "World History Encyclopedia · The Standard (HK)", "reveal": True},
  {"en": "Centuries later, Marco Polo's account of China's paper money amazed Europe, where coins still ruled.",
   "units": ["[curious] सदियों बाद, मार्को पोलो ने चीन के काग़ज़ी पैसे के बारे में लिखा...", "[playfully] और यूरोप, जहाँ अभी भी सिक्के चलते थे, हैरान रह गया!"],
   "cite": "Wikipedia (Paper money) · Guinness"},
  {"en": "So next time you take out a note... remember, the idea came from China!",
   "units": ["[playfully] तो अगली बार नोट निकालो...", "[excited] याद रखना, ये आइडिया चीन से आया था!"]},
  {"cta": True}],
 claims=[
  {"claim": "Sichuan used heavy iron coinage, inconvenient for large transactions", "ref": "World History Encyclopedia", "sources": ["https://www.worldhistory.org/article/3002/paper-money-in-song-china/"]},
  {"claim": "Merchants in Sichuan first issued promissory notes called jiaozi (c. 997-1022)", "ref": "World History Encyclopedia; Wikipedia", "sources": ["https://www.worldhistory.org/article/3002/paper-money-in-song-china/", "https://en.wikipedia.org/wiki/Jiaozi_(currency)"]},
  {"claim": "On 12 January 1024 the Northern Song government set up the Yizhou Jiaozi Office in Chengdu; jiaozi is generally regarded as the first government-issued paper money", "ref": "World History Encyclopedia; The Standard (HK)", "sources": ["https://www.worldhistory.org/article/3002/paper-money-in-song-china/", "https://www.thestandard.com.hk/section-news/section/21/259501/China-celebrates-paper-currency-anniversary"]},
  {"claim": "Marco Polo's account of Yuan paper currency made Europeans aware of it", "ref": "Wikipedia (Paper money); Guinness", "sources": ["https://en.wikipedia.org/wiki/Paper_money", "https://www.guinnessworldrecords.com/world-records/first-paper-money/"]}],
 research="""# R081 · Duniya ka pehla paper money: China (Kisne Banaya?)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Heavy iron coins in Sichuan | https://www.worldhistory.org/article/3002/paper-money-in-song-china/ |
| C2 | Merchant jiaozi (997–1022) | WHE ; https://en.wikipedia.org/wiki/Jiaozi_(currency) |
| C3 | 12 Jan 1024: Song government Jiaozi Office, Chengdu → first government paper money | WHE ; The Standard (HK) |
| C4 | Marco Polo's account of Yuan paper money | Wikipedia ; Guinness |

Nuance: Tang "flying money" (7th c.) was a remittance draft, not circulating currency (Guinness) → narration says "pehla sarkari kaagazi paisa".
## Proof photo: TODO `note` (shot 4): an early Chinese banknote or printing plate (museum, public domain).
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '👛', anim: 'bob' }, hero2: { emoji: '🇨🇳', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '🪙', anim: 'shake' }, labels: [{ text: 'LOHE KE BHAARI SIKKE', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '😩', at: 's2', anim: 'shake' }, stamp: { text: 'DHONA = SIRDARD!', at: 's2+0.2', y: 560, size: 80 } },
  3: { bg: 'yellow', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: "VYAAPAARIYON KE NOTE: 'JIAOZI'", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SIKKON KA VAADA!', at: 's2+0.3', y: 560, size: 80 } },
  4: { bg: 'yellow', proof: { key: 'note', at: 's2', len: 4.0, label: 'ASLI · PURAANA CHINI NOTE', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🏛️', anim: 'pulse' }, big: { text: '1024 · CHENGDU', at: 0.4, until: 's2', y: 520, size: 96, col: KB.RED }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🧭', anim: 'bob' }, labels: [{ text: 'MARCO POLO', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'YUROP HAIRAAN!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'yellow', hero: { emoji: '💴', anim: 'pulse' }, labels: [{ text: 'AGLI BAAR NOTE NIKAALO...', at: 0.2, until: 's2' }],
       stamp: { text: 'IDEA CHINA SE!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"note": "proof_note.jpg"},
 avoid=["calling Tang 'flying money' circulating currency", "dollar emojis"],
 verify_note="Iron coins, merchant jiaozi, 1024 Chengdu office = first government paper money (WHE, The Standard); Marco Polo (Wikipedia, Guinness).",
 caption="Tumhare batue ke note ka idea ~1000 saal pehle China mein paida hua! 💴🇨🇳\n\nSichuan mein lohe ke bhaari sikke chalte the, bade saudon mein unhe dhona sirdard tha. Toh vyaapaariyon ne kaagaz ke note chalaaye: 'jiaozi'. Phir 1024 mein Song sarkaar ne Chengdu mein sarkaari jiaozi daftar khola: duniya ka pehla sarkaari kaagazi paisa! Sadiyon baad Marco Polo ke likhne pe Europe hairaan reh gaya.\n\nSources: World History Encyclopedia, The Standard (HK), Guinness.\n\nComment karo: cash ya UPI? 👇",
 yt_title="Duniya Ka Pehla Kaagaz Ka Note: China, 1024! 💴 | Kya Baat Facts #Shorts",
 comment="Cash ya UPI? 👇",
 tags=["#KyaBaatFacts", "#KisneBanaya", "#PaperMoney", "#China", "#History", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "PEHLA KAAGAZ KA NOTE?", "stamp": "CHINA · 1000 SAAL PEHLE!", "line": "The world's first paper money", "badge": "KISNE BANAYA?", "art_shift": 0},
 score_prompt="Lively Silk Road storytelling underscore: guzheng plucks and wood blocks, a jingling coin motif turning into rustling paper, a bright imperial gong-and-strings lift at the '1024 first government paper money' reveal around 30 seconds, upbeat for the loop. No vocals.",
 hooks=[{"hi": "[excited] तुम्हारे बटुए के नोट का आइडिया, हज़ार साल पहले चीन में पैदा हुआ!", "en": "Paper money was born in China 1,000 years ago!", "card": ["PEHLA KAAGAZ KA NOTE?", "CHINA · 1000 SAAL PEHLE!"]},
        {"hi": "[curious] काग़ज़ के नोट क्यों बने? क्योंकि लोहे के सिक्के बहुत भारी थे!", "en": "Paper money exists because iron coins were too heavy!", "card": ["NOTE KYUN BANE?", "SIKKE BHAARI THE!"]}])
