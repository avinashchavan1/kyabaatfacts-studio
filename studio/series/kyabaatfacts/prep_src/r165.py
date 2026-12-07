import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R165", title="Garam paani thande se jaldi jamta hai? (Mpemba)", category="Myth or Fact?", kind="M",
 shots=[
  {"en": "Does hot water freeze faster than cold? Even scientists still can't agree!",
   "units": ["[excited] गरम पानी, ठंडे से जल्दी जमता है?", "[playfully] इस पर, साइंटिस्ट्स भी, अब तक एक राय नहीं हैं!"],
   "card": [["GARAM PAANI JALDI JAME?", None], ["SCIENTISTS MEIN BAHAS!", "#FF4B3E"]]},
  {"en": "The idea is ancient. Aristotle wrote that water warmed first freezes faster. Francis Bacon and René Descartes said similar things.",
   "units": ["[curious] ये बात, बहुत पुरानी है. अरस्तू ने लिखा था, कि पहले गरम किया पानी, जल्दी जमता है.", "[curious] फ़्रांसिस बेकन और देकार्त ने भी, ऐसा ही कहा."],
   "cite": "Wikipedia (Mpemba effect)"},
  {"en": "In 1963 in Tanzania, a student named Erasto Mpemba noticed in cookery class that a hot ice-cream mix froze before a cold one. He asked visiting physicist Denis Osborne why.",
   "units": ["[curious] उन्नीस सौ तिरसठ, तंज़ानिया. एक स्टूडेंट, इरास्तो एम्पेम्बा ने, कुकरी क्लास में देखा, कि गरम आइसक्रीम मिक्स, ठंडे से पहले जम गया!", "[curious] उसने एक आए हुए फ़िज़िक्स प्रोफ़ेसर, डेनिस ऑस्बोर्न से पूछा: ऐसा क्यों?"],
   "cite": "Wikipedia (Mpemba effect, Erasto B. Mpemba)"},
  {"en": "Osborne first thought he was wrong, but tested it. In their tests, water starting near 90 degrees began freezing much sooner than water at 25! It became the 'Mpemba effect'. Kya baat hai!",
   "units": ["[curious] प्रोफ़ेसर को पहले लगा, लड़का ग़लत है. पर उन्होंने टेस्ट किया...", "[amazed] और उनके टेस्ट में, करीब नब्बे डिग्री वाला पानी, पच्चीस डिग्री वाले से, काफ़ी पहले जमने लगा! नाम पड़ा, एम्पेम्बा इफ़ेक्ट!", "क्या बात है!"],
   "cite": "Wikipedia (Mpemba effect: Mpemba & Osborne)", "reveal": True},
  {"en": "But here's the catch: in 2016, researchers Burridge and Linden reviewed the evidence and found big early results weren't repeated. They said there's no evidence of a meaningful Mpemba effect.",
   "units": ["[serious] पर यहाँ पेंच है: दो हज़ार सोलह में, बरिज और लिंडन ने, सबूत जाँचे. पुराने बड़े नतीजे, दोबारा नहीं मिले.", "[serious] उन्होंने कहा, इसका कोई ठोस सबूत नहीं है."],
   "cite": "Burridge & Linden, Scientific Reports 2016 · Wikipedia"},
  {"en": "Yet some careful experiments, like a 2024 study of small drops, did see hot drops freeze faster. Supercooling, dissolved gas, even the container can change the result.",
   "units": ["[thoughtfully] फिर भी कुछ सावधान एक्सपेरिमेंट, जैसे दो हज़ार चौबीस की, छोटी बूँदों वाली स्टडी में, गरम बूँदें जल्दी जमीं.", "[curious] सुपरकूलिंग, पानी में घुली गैस, यहाँ तक कि बर्तन भी, नतीजा बदल सकते हैं."],
   "cite": "Wikipedia (Mpemba effect: Ortega et al. 2024, Brownridge)"},
  {"en": "So does hot water freeze faster? Sometimes, maybe... but not for sure! The scientists' debate is still going on!",
   "units": ["[playfully] तो गरम पानी, जल्दी जमता है? कभी-कभी, शायद...", "[excited] पर पक्का नहीं! साइंटिस्ट्स की बहस, अब भी जारी है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Aristotle wrote that previously warmed water freezes quickly; Francis Bacon and Descartes made similar remarks", "ref": "Wikipedia (Mpemba effect); Jeng 2006, American Journal of Physics", "sources": ["https://en.wikipedia.org/wiki/Mpemba_effect", "https://arxiv.org/abs/physics/0512262"]},
  {"claim": "In 1963 Tanzanian student Erasto Mpemba noticed a hot ice-cream mix froze before a cold one and asked physicist Denis Osborne, who tested it", "ref": "Wikipedia (Mpemba effect); Wikipedia (Erasto B. Mpemba)", "sources": ["https://en.wikipedia.org/wiki/Mpemba_effect", "https://en.wikipedia.org/wiki/Erasto_B._Mpemba"]},
  {"claim": "Mpemba and Osborne found time for freezing to start was longest at 25 C initial temperature and much less around 90 C", "ref": "Wikipedia (Mpemba effect); Mpemba & Osborne 1969, Physics Education", "sources": ["https://en.wikipedia.org/wiki/Mpemba_effect", "https://iopscience.iop.org/article/10.1088/0031-9120/4/3/312"]},
  {"claim": "Burridge and Linden (2016) found early large effects were not replicated and concluded there is no evidence to support meaningful observations of the Mpemba effect", "ref": "Burridge & Linden, Scientific Reports 2016; Wikipedia (Mpemba effect)", "sources": ["https://www.nature.com/articles/srep37665", "https://en.wikipedia.org/wiki/Mpemba_effect"]},
  {"claim": "Some careful experiments (e.g. Ortega et al. 2024 drops) observed hot samples freezing faster; supercooling, dissolved gases and containers affect results; physicists remain divided", "ref": "Wikipedia (Mpemba effect)", "sources": ["https://en.wikipedia.org/wiki/Mpemba_effect", "https://www.nature.com/articles/srep37665"]}],
 research="""# R165 · Garam paani thande se jaldi jamta hai? (Mpemba) (Myth or Fact?)

Researched 7 Dec 2026. Wikipedia "Mpemba effect" read through its API (history, Mpemba & Osborne, modern studies, Burridge & Linden,
Ortega 2024, explanations). Scientific Reports (nature.com), IOP Physics Education and arXiv (Jeng) were not readable from this
environment: "snippet only" / cited via Wikipedia.

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Aristotle, Bacon, Descartes on warmed water freezing faster | https://en.wikipedia.org/wiki/Mpemba_effect ; Jeng 2006 (arXiv physics/0512262) | page read (Wikipedia; Aristotle line is tagged "citation needed" for the explanation only); Jeng not fetched |
| C2 | 1963 Erasto Mpemba, ice-cream mix, asked Denis Osborne | Wikipedia (Mpemba effect) ; Wikipedia (Erasto B. Mpemba) | page read (Mpemba effect) |
| C3 | Their results: start-of-freezing time longest at 25 C, much less around 90 C | Wikipedia ; Mpemba & Osborne 1969 (Physics Education) | page read (Wikipedia); paper not fetched |
| C4 | Burridge & Linden 2016: early big effects not replicated; "no evidence to support meaningful observations" | Scientific Reports 6, 37665 ; Wikipedia | page read (Wikipedia quote); journal snippet only |
| C5 | Some careful studies see it (Ortega 2024 drops); supercooling, dissolved gas, container matter; physicists divided | Wikipedia | page read |

PLAN note "disputed - say what studies show": framed as an open debate (hook, catch, twist, verdict "kabhi-kabhi, shaayad... par pakka nahi").
Skipped: quantum/colloid "strong Mpemba effect" (different systems, would confuse), hydrogen-bond theory details.
## Proof photo: Commons "Bottles of water and a tray of ice cubes inside a fridge freezer.jpg" (Philsacor, CC0), shot 3 (Mpemba and Osborne used a domestic fridge icebox). No photo of Mpemba himself (identifiable people rule).
""",
 vis_js="""const VIS = {
  1: { bg: 'sea', hero: ['♨️', '🧊'], card: true },
  2: { bg: 'sea', hero: { emoji: '📜', anim: 'bob', y: 1080, size: 140 }, list: { items: ['ARASTU (ARISTOTLE)', 'FRANCIS BACON', 'DESCARTES'], times: [0.8, 's2', 's2+1.2'], y: 560 } },
  3: { bg: 'sea', proof: { key: 'freezer', at: 0.3, len: 's2', label: 'ASLI · GHAR KA FREEZER', credit: 'Philsacor · Wikimedia · CC0', focus: [0.45, 0.45], zoom: 1.35, notes: [{ x: 0.4, y: 0.5, r: 0.2, at: 1.2, text: 'MPEMBA NE BHI FRIDGE USE KIYA', tx: 0.5, ty: 0.85 }] },
       hero: { emoji: '🍦', anim: 'bob' }, labels: [{ text: '1963 · TANZANIA', at: 's2', fill: KB.Y }], stamp: { text: 'AISA KYUN?', at: 's2+1.2', y: 680, size: 100 } },
  4: { bg: 'sea', hero: { emoji: '🧪', anim: 'shake', y: 1080, size: 140 }, list: { items: ['25°C PAANI: DER SE', '~90°C PAANI: PEHLE!'], times: ['s2+0.6', 's2+2.2'], y: 600 },
       stamp: { text: 'MPEMBA EFFECT!', at: 's3-0.6', y: 450, size: 90 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🔍', anim: 'bob' }, labels: [{ text: '2016 · BURRIDGE & LINDEN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'THOS SABOOT NAHI!', at: 's2+0.3', y: 560, size: 90 } },
  6: { bg: 'sea', hero: { emoji: '💧', anim: 'pulse', y: 1080, size: 140 }, labels: [{ text: '2024 · CHHOTI BOONDEN', at: 0.2, until: 's2', fill: KB.Y }], list: { items: ['SUPERCOOLING', 'GHULI GAS', 'BARTAN'], times: ['s2', 's2+0.8', 's2+1.6'], y: 560 } },
  7: { bg: 'sea', hero: { emoji: '🤷', anim: 'bob' }, labels: [{ text: 'KABHI-KABHI, SHAAYAD...', at: 0.2, until: 's2' }],
       stamp: { text: 'PAKKA NAHI! BAHAS JAARI!', at: 's2+0.3', size: 70 } },
  8: { cta: true },
};""",
 photos={"freezer": "proof_freezer.jpg"},
 media=[{"file": "src/proof_freezer.jpg", "what": "Water bottles and an ice-cube tray in a home fridge freezer", "source": "https://commons.wikimedia.org/w/index.php?curid=189716444", "license": "CC0", "credit": "Philsacor / Wikimedia Commons", "shot": 3}],
 avoid=["'hot water always freezes faster'", "'it's a total myth'", "quantum Mpemba claims"],
 verify_note="Aristotle/Bacon/Descartes, 1963 Mpemba + Osborne, 25 C vs ~90 C start-of-freezing, Burridge & Linden 2016 no meaningful evidence, Ortega 2024 drops, divided physicists (Wikipedia read; Sci Rep, IOP snippets).",
 caption="Garam paani thande se jaldi jamta hai? Is par scientists bhi ab tak ek raay nahi hain! 🧊♨️\n\nAristotle, Bacon aur Descartes ne bhi aisa likha tha. 1963 mein Tanzania ke student Erasto Mpemba ne dekha ki garam ice-cream mix thande se pehle jam gaya. Prof. Denis Osborne ke saath test mein ~90°C wala paani 25°C wale se kaafi pehle jamne laga: naam pada Mpemba effect! Par 2016 mein Burridge aur Linden ne kaha: koi thos saboot nahi. Phir bhi kuch saavdhaan experiments (2024) mein garam boondein jaldi jameen. Supercooling, ghuli gas aur bartan bhi nateeja badalte hain. Verdict: kabhi-kabhi, shaayad... par pakka nahi!\n\nSources: Wikipedia (Mpemba effect), Burridge & Linden (Scientific Reports 2016), Mpemba & Osborne (Physics Education 1969).\nPhoto: Wikimedia Commons (credit on screen).\n\nComment karo: tumne kabhi yeh try kiya hai? 👇",
 yt_title="Garam Paani Jaldi Jamta Hai? 🧊 Mpemba Effect | Kya Baat Facts #Shorts",
 comment="Kabhi try kiya hai? 👇",
 tags=["#KyaBaatFacts", "#MythOrFact", "#MpembaEffect", "#Science", "#Physics", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "GARAM PAANI JALDI JAME?", "stamp": "SCIENTISTS MEIN BAHAS!", "line": "The Mpemba effect", "badge": "MYTH OR FACT?", "art_shift": 0},
 score_prompt="Playful mystery underscore: icy glassy synth plinks and a ticking clock with a quizzical bassline under the setup, a bright surprised orchestral lift at the 'Mpemba effect' reveal around 30 seconds, a sudden comic stop-and-doubt sting for the 2016 catch, then a bouncy undecided back-and-forth groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] गरम पानी, ठंडे से जल्दी जमता है?", "en": "Does hot water freeze faster?", "card": ["GARAM PAANI JALDI JAME?", "SCIENTISTS MEIN BAHAS!"]},
        {"hi": "[curious] एक स्कूल स्टूडेंट के सवाल पर, साइंटिस्ट्स साठ साल से बहस कर रहे हैं!", "en": "A student's question scientists still argue about!", "card": ["EK STUDENT KA SAWAAL,", "60 SAAL SE BAHAS!"]}])
