import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R162", title="Pehli vaccine: Edward Jenner aur gaay ki chechak (1796)", category="Kisne Banaya?",
 shots=[
  {"en": "The world's first vaccine came from a cow's disease! Even the word 'vaccine' comes from 'cow'!",
   "units": ["[excited] दुनिया की पहली वैक्सीन, एक गाय की बीमारी से आई थी!", "[amazed] और 'वैक्सीन' शब्द भी, 'गाय' से ही बना है!"],
   "card": [["PEHLI VACCINE", None], ["GAAY SE AAYI!", "#FF4B3E"]]},
  {"en": "The enemy was smallpox. About 30 percent of patients died, and it may have killed up to 300 million people in the 20th century alone.",
   "units": ["[serious] दुश्मन था, चेचक. इसमें करीब तीस परसेंट मरीज़ों की जान चली जाती थी.", "[serious] अकेले बीसवीं सदी में, इसने शायद तीस करोड़ तक लोगों की जान ली."],
   "cite": "Wikipedia (Smallpox)"},
  {"en": "People had noticed that those who caught cowpox, a mild cow disease, didn't get smallpox.",
   "units": ["[curious] लोगों ने देखा था, कि जिन्हें गाय वाली हल्की चेचक, यानी काऊपॉक्स हो जाए...", "[curious] उन्हें असली चेचक, नहीं होती."],
   "cite": "Wikipedia (Edward Jenner)"},
  {"en": "On 14 May 1796, English doctor Edward Jenner took cowpox material from milkmaid Sarah Nelmes's hand and put it into 8-year-old James Phipps. Weeks later he exposed him to smallpox material... and he didn't get sick! Kya baat hai!",
   "units": ["[curious] चौदह मई, सत्रह सौ छियानवे. अंग्रेज़ डॉक्टर एडवर्ड जेनर ने, ग्वालिन सारा नेल्म्स के हाथ के, काऊपॉक्स छालों से थोड़ा मवाद लिया...", "[curious] और आठ साल के जेम्स फिप्स को लगा दिया. कुछ हफ़्ते बाद, उसे चेचक वाला मटीरियल दिया...", "[amazed] और उसे, बीमारी हुई ही नहीं!", "क्या बात है!"],
   "cite": "Wikipedia (Edward Jenner)", "reveal": True},
  {"en": "Sarah got cowpox from a cow named Blossom! Jenner called it 'Variolae vaccinae', cow's smallpox, from Latin 'vacca', cow. And that's how we got the word 'vaccine'.",
   "units": ["[playfully] और सारा को काऊपॉक्स, ब्लॉसम नाम की गाय से लगा था!", "[excited] जेनर ने इसे नाम दिया, वैरियोली वैक्सिनी, यानी गाय की चेचक. लैटिन में, 'वक्का' मतलब गाय. वहीं से बना, 'वैक्सीन'!"],
   "cite": "Wikipedia (Edward Jenner, Vaccine)"},
  {"en": "Honest twist: farmer Benjamin Jesty tried cowpox on his family back in 1774. But Jenner's work made the method known worldwide, and in 1980 smallpox was declared eradicated.",
   "units": ["[thoughtfully] सच्चा ट्विस्ट: किसान बेंजामिन जेस्टी ने, सत्रह सौ चौहत्तर में ही, अपने परिवार पर काऊपॉक्स आज़माया था.", "[excited] पर जेनर के काम से, ये तरीका दुनिया भर में फैला. और उन्नीस सौ अस्सी में, चेचक को ख़त्म घोषित कर दिया गया!"],
   "cite": "Wikipedia (Edward Jenner, Smallpox)"},
  {"en": "So next time you get a vaccine... say a little thank you to a cow named Blossom!",
   "units": ["[playfully] तो अगली बार वैक्सीन लगवाओ...", "[laughs] तो ब्लॉसम नाम की गाय को, थैंक यू ज़रूर बोलना!"]},
  {"cta": True}],
 claims=[
  {"claim": "Smallpox killed about 30% of patients and is estimated to have killed up to 300 million people in the 20th century", "ref": "Wikipedia (Smallpox); WHO", "sources": ["https://en.wikipedia.org/wiki/Smallpox", "https://www.who.int/health-topics/smallpox"]},
  {"claim": "Prior cowpox infection was known to protect against smallpox (e.g. John Fewster by 1768)", "ref": "Wikipedia (Edward Jenner); Riedel 2005 (PMC)", "sources": ["https://en.wikipedia.org/wiki/Edward_Jenner", "https://pmc.ncbi.nlm.nih.gov/articles/PMC1200696/"]},
  {"claim": "On 14 May 1796 Jenner inoculated 8-year-old James Phipps with cowpox material from milkmaid Sarah Nelmes's hand; on 1 July 1796 variolous material caused no disease", "ref": "Wikipedia (Edward Jenner); Riedel 2005 (PMC)", "sources": ["https://en.wikipedia.org/wiki/Edward_Jenner", "https://pmc.ncbi.nlm.nih.gov/articles/PMC1200696/"]},
  {"claim": "Sarah Nelmes caught cowpox from a cow called Blossom; 'vaccine' derives from Variolae vaccinae (Latin vacca, cow), Jenner's 1798 term; Pasteur extended it in 1881", "ref": "Wikipedia (Edward Jenner); Wikipedia (Vaccine)", "sources": ["https://en.wikipedia.org/wiki/Edward_Jenner", "https://en.wikipedia.org/wiki/Vaccine"]},
  {"claim": "Benjamin Jesty vaccinated his family with cowpox in 1774; Jenner's work made the procedure widely understood; WHO declared smallpox eradicated in 1980", "ref": "Wikipedia (Edward Jenner); Wikipedia (Smallpox)", "sources": ["https://en.wikipedia.org/wiki/Edward_Jenner", "https://en.wikipedia.org/wiki/Smallpox", "https://en.wikipedia.org/wiki/Benjamin_Jesty"]}],
 research="""# R162 · Pehli vaccine: Edward Jenner aur gaay ki chechak (1796) (Kisne Banaya?)

Researched 6 Dec 2026. Wikipedia pages read through the API (Edward Jenner, Smallpox, Vaccine). WHO and PubMed Central
(Riedel 2005, "Edward Jenner and the history of smallpox and vaccination") are refused by this environment's network proxy: "snippet only".

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | ~30% death risk; up to 300 million deaths in the 20th century | https://en.wikipedia.org/wiki/Smallpox ; WHO smallpox topic | page read (Wikipedia); WHO snippet only |
| C2 | Cowpox protection already noticed (Fewster 1768, others) | Wikipedia (Edward Jenner) ; Riedel 2005 (PMC1200696) | page read (Wikipedia); PMC snippet only |
| C3 | 14 May 1796: Phipps (8), pus from Sarah Nelmes's cowpox blisters; 1 July 1796 variolous material, no disease | Wikipedia (Edward Jenner) ; Riedel 2005 | page read (Wikipedia); PMC snippet only |
| C4 | Cow called Blossom; "vaccine" from Variolae vaccinae (vacca = cow), Jenner's 1798 title; Pasteur 1881 | Wikipedia (Edward Jenner) ; Wikipedia (Vaccine) | page read |
| C5 | Benjamin Jesty 1774; Jenner made it widely understood; WHO eradication 1980 | Wikipedia (Edward Jenner) ; Wikipedia (Smallpox) | page read |

Angle notes: the popular "Jenner saw milkmaids' clear skin" story is called a likely myth by Wikipedia, so narration says
"people had noticed" instead. Honest twist added (Jesty 1774, earlier testers) so "first vaccine" = the first one that became known and
spread, as Wikipedia frames it. Variolation (older practice from Asia) not used to keep it short. Avoided judging the child experiment.
## Proof photos: none for now (drawn art). Planned: Commons "Dr Jenner's House - geograph.org.uk - 5827301.jpg" (Philip Halling, CC BY-SA 2.0) but Wikimedia was rate-limiting (HTTP 429) all session. No portraits (identifiable people rule).
""",
 vis_js="""const VIS = {
  1: { bg: 'sunset', hero: { emoji: '💉', anim: 'shake' }, hero2: { emoji: '🐄', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '🦠', anim: 'pulse' }, labels: [{ text: 'CHECHAK (SMALLPOX)', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '~30% MAUT', at: 1.2, until: 's2', y: 690, size: 96, col: KB.W, stroke: 14 },
       counter: { from: 0, to: 30, unit: 'CRORE TAK (1900s)', at: 's2+0.3', y: 620, size: 84, col: KB.Y } },
  3: { bg: 'sunset', hero: ['🐄', '🛡️'], labels: [{ text: 'KAUPOX = HALKI BEEMAARI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'CHECHAK NAHI HOTI?!', at: 's2+0.3', y: 560, size: 80 } },
  4: { bg: 'sunset', hero: { emoji: '🖐️', anim: 'bob' }, hero2: { emoji: '💉', at: 's2', anim: 'pulse' }, labels: [{ text: '14 MAY 1796', at: 0.2, until: 's2', fill: KB.Y }, { text: 'JAMES PHIPPS · 8 SAAL', at: 's2', until: 's3', fill: KB.Y }],
       stamp: { text: 'BEEMAARI HUI HI NAHI!', at: 's3', y: 560, size: 76 }, kya: 's4' },
  5: { bg: 'sunset', hero: { emoji: '🐄', anim: 'bob' }, labels: [{ text: 'GAAY KA NAAM: BLOSSOM', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: 'VACCA = GAAY', at: 's2+0.6', y: 620, size: 96, col: KB.W, stroke: 14 }, stamp: { text: 'VACCA → VACCINE!', at: 'end-2', y: 450, size: 80 } },
  6: { bg: 'sunset', hero: { emoji: '👨‍🌾', anim: 'bob' }, hero2: { emoji: '🌍', at: 's2', anim: 'spin' },
       labels: [{ text: '1774 · BENJAMIN JESTY', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1980: CHECHAK KHATAM!', at: 's2+1.5', y: 560, size: 80 } },
  7: { bg: 'sunset', hero: { emoji: '💉', anim: 'bob' }, hero2: { emoji: '🐄', at: 's2', anim: 'shake' }, labels: [{ text: 'AGLI BAAR VACCINE...', at: 0.2, until: 's2' }],
       stamp: { text: 'THANK YOU, BLOSSOM!', at: 's2+0.3', size: 84 } },
  8: { cta: true },
};""",
 photos={},
 avoid=["milkmaid clear-skin legend as fact", "'Jenner was the very first to try cowpox'", "judging the Phipps experiment"],
 verify_note="Smallpox ~30% fatality and up to 300M deaths in 1900s, cowpox protection known, 14 May 1796 Phipps/Nelmes/Blossom, Variolae vaccinae/vacca, Jesty 1774, 1980 eradication (Wikipedia read; WHO, PMC snippets).",
 caption="Duniya ki pehli vaccine ek gaay ki beemaari se aayi thi! Aur 'vaccine' shabd bhi 'gaay' se bana hai 🐄💉\n\nChechak mein kareeb 30% mareezon ki jaan jaati thi. Log dekh chuke the ki jinhe gaay waali halki chechak (cowpox) ho, unhe chechak nahi hoti. 14 May 1796 ko Dr Edward Jenner ne gwaalin Sarah Nelmes ke haath ke cowpox chhaalon se 8 saal ke James Phipps ko teeka lagaaya. Baad mein chechak ka material diya: beemaari hui hi nahi! Sarah ko cowpox Blossom naam ki gaay se laga tha. Latin 'vacca' = gaay, wahin se 'vaccine'. Sachcha twist: kisaan Benjamin Jesty ne 1774 mein hi apne parivaar par cowpox aazmaaya tha. 1980 mein chechak khatam ghoshit hui.\n\nSources: Wikipedia (Edward Jenner, Smallpox, Vaccine), WHO, Riedel 2005 (PubMed Central).\n\nComment karo: tumhe kaunsi vaccine yaad hai? 👇",
 yt_title="Pehli Vaccine Gaay Se Aayi! 🐄 Edward Jenner 1796 | Kya Baat Facts #Shorts",
 comment="Tumhe kaunsi vaccine yaad hai? 👇",
 tags=["#KyaBaatFacts", "#KisneBanaya", "#Vaccine", "#EdwardJenner", "#History", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "PEHLI VACCINE", "stamp": "GAAY SE AAYI!", "line": "Edward Jenner, 1796", "badge": "KISNE BANAYA?", "art_shift": 0},
 score_prompt="18th-century English countryside underscore: harpsichord and gentle strings with a soft pastoral flute, a serious low cello tension for the smallpox setup, a warm hopeful orchestral lift at the 'he didn't get sick' reveal around 30 seconds, a light playful pizzicato for the cow-named-Blossom line, then a cheerful bouncy finish for the loop. No vocals.",
 hooks=[{"hi": "[excited] दुनिया की पहली वैक्सीन, एक गाय की बीमारी से आई थी!", "en": "The first vaccine came from a cow!", "card": ["PEHLI VACCINE", "GAAY SE AAYI!"]},
        {"hi": "[curious] 'वैक्सीन' शब्द का मतलब पता है? गाय!", "en": "'Vaccine' literally means cow!", "card": ["VACCINE KA MATLAB?", "GAAY!"]}])
