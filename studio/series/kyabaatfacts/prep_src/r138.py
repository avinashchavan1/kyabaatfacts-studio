import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R138", title="Insaan ke sirf 5 senses hain?", category="Myth or Fact?", kind="M",
 shots=[
  {"en": "Humans have only 5 senses? Nope! Scientists count far more. Some say up to 33!",
   "units": ["[excited] इंसान की सिर्फ़ पाँच इंद्रियाँ हैं? नहीं!", "[amazed] वैज्ञानिक कहीं ज़्यादा गिनते हैं, कुछ तो तैंतीस तक!"],
   "card": [["SIRF 5 SENSES?", None], ["NAHI! 33 TAK!", "#FF4B3E"]]},
  {"en": "Sight, hearing, smell, taste and touch are the famous five. But close your eyes and touch your nose. How did you find it?",
   "units": ["[curious] देखना, सुनना, सूँघना, चखना, छूना, ये मशहूर पाँच हैं.", "[playfully] पर आँखें बंद करके, अपनी नाक छुओ. नाक मिली कैसे?"],
   "cite": "Science News Explores"},
  {"en": "That's proprioception: the sense of where your body parts are, without looking. And your inner ear has a sense of balance too.",
   "units": ["[excited] वो है, प्रोप्रियोसेप्शन: बिना देखे, ये जानना कि शरीर के हिस्से कहाँ हैं!", "[curious] और कान के अंदर, संतुलन की भी एक इंद्रिय है."],
   "cite": "Science News Explores · Johns Hopkins Press"},
  {"en": "Even 'touch' is really several senses: pressure, temperature, pain and itch! Kya baat hai!",
   "units": ["[curious] और 'छूना' भी, असल में कई इंद्रियाँ हैं...", "[amazed] दबाव, तापमान, दर्द, और खुजली!", "क्या बात है!"],
   "cite": "The Conversation via Vice · Johns Hopkins Press", "reveal": True},
  {"en": "There's even interoception: sensing hunger, a full stomach, or your heartbeat. Scientists disagree on the count, from about 9 to 33, depending on how you define a sense.",
   "units": ["[curious] इंटरोसेप्शन भी है: भूख, भरा पेट, या दिल की धड़कन महसूस करना.", "[serious] गिनती पर वैज्ञानिक एकमत नहीं: नौ से तैंतीस तक, इस पर निर्भर कि 'इंद्रिय' किसे कहें."],
   "cite": "Science News Explores · Johns Hopkins Press · Vice"},
  {"en": "So you don't have just 5 senses... you have a whole team!",
   "units": ["[playfully] तो तुम्हारी सिर्फ़ पाँच इंद्रियाँ नहीं...", "[excited] पूरी एक टीम है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Scientists count many more than five senses; estimates range from about 9 to 22-33 depending on definitions", "ref": "Johns Hopkins University Press; Vice (The Conversation, Charles Spence)", "sources": ["https://press.jhu.edu/newsroom/how-many-senses-do-we-have", "https://www.vice.com/en/article/humans-dont-have-5-senses-they-have-as-many-as-33/"]},
  {"claim": "Proprioception senses limb position without looking; the vestibular system (inner ear) handles balance", "ref": "Science News Explores; Johns Hopkins Press", "sources": ["https://www.snexplores.org/article/explainer-human-senses-brain-body", "https://press.jhu.edu/newsroom/how-many-senses-do-we-have"]},
  {"claim": "Touch includes separate senses of pressure, temperature, pain and itch", "ref": "Vice (The Conversation); Johns Hopkins Press", "sources": ["https://www.vice.com/en/article/humans-dont-have-5-senses-they-have-as-many-as-33/", "https://press.jhu.edu/newsroom/how-many-senses-do-we-have"]},
  {"claim": "Interoception tracks internal signals like hunger, fullness and heartbeat", "ref": "Science News Explores", "sources": ["https://www.snexplores.org/article/explainer-human-senses-brain-body"]}],
 research="""# R138 · Insaan ke sirf 5 senses hain? (Myth or Fact?)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | ~9 to 33 senses depending on definition | https://press.jhu.edu/newsroom/how-many-senses-do-we-have ; Vice (Conversation/Spence) |
| C2 | Proprioception; vestibular balance | Science News Explores ; JHU Press |
| C3 | Touch = pressure, temperature, pain, itch | Vice ; JHU Press |
| C4 | Interoception | Science News Explores |

## Proof photo: none; drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'tech', hero: { emoji: '🖐️', anim: 'shake' }, card: true },
  2: { bg: 'tech', hero: { emoji: '👃', anim: 'bob' }, labels: [{ text: 'MASHHOOR 5', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'AANKH BAND, NAAK CHHUO!', at: 's2+0.3', y: 560, size: 68 } },
  3: { bg: 'tech', hero: { emoji: '🤸', anim: 'shake' }, labels: [{ text: 'PROPRIOCEPTION', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '+ SANTULAN (KAAN)', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'tech', hero: { emoji: '🌡️', anim: 'pulse' }, labels: [{ text: '"CHHOONA" = KAI SENSES', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['DABAAV · TAAPMAAN', 'DARD', 'KHUJLI'], at: 's2+0.2', y: 400 }, kya: 's3' },
  5: { bg: 'tech', hero: { emoji: '💓', anim: 'pulse' }, labels: [{ text: 'INTEROCEPTION: BHOOKH, DHADKAN', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '9 SE 33 TAK', at: 's2+0.3', y: 560, size: 110, col: KB.RED, stroke: 10 } },
  6: { bg: 'tech', hero: { emoji: '🧠', anim: 'bob' }, labels: [{ text: 'SIRF 5? NAHI', at: 0.2, until: 's2' }],
       stamp: { text: 'POORI TEAM!', at: 's2+0.3', size: 100 } },
  7: { cta: true },
};""",
 photos={}, avoid=["one exact number of senses"],
 verify_note="9–33 depending on definition, proprioception, balance, touch subdivisions, interoception (JHU Press, Vice/Conversation, Science News Explores).",
 caption="Insaan ki sirf 5 indriyaan hain? Nahi! Vaigyanik kahin zyaada ginte hain, kuch toh 33 tak 🖐️\n\nAankhein band karke apni naak chhuo: naak mili kaise? Yeh hai proprioception! Kaan ke andar santulan ki bhi indriya hai. \"Chhoona\" bhi asal mein kai indriyaan hain: dabaav, taapmaan, dard aur khujli. Aur interoception: bhookh aur dil ki dhadkan mahsoos karna. Ginti 9 se 33 tak, is par nirbhar ki indriya kise kahein.\n\nSources: Johns Hopkins University Press, Vice (The Conversation), Science News Explores.\n\nComment karo: tumhe kitne senses lagte the? 👇",
 yt_title="Insaan Ke Sirf 5 Senses? Nahi, 33 Tak! 🖐️ | Kya Baat Facts #Shorts",
 comment="Kitne lagte the? 👇",
 tags=["#KyaBaatFacts", "#MythOrFact", "#Senses", "#HumanBody", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SIRF 5 SENSES?", "stamp": "NAHI! 33 TAK!", "line": "Your hidden senses", "badge": "MYTH OR FACT?", "art_shift": 0},
 score_prompt="Curious sensory underscore: layered textures that build one by one (a chime, a breath, a pulse, a shimmer), playful and intriguing under the 'touch your nose' test, a dazzling lift at the 'touch is really several senses' reveal around 27 seconds, rich and upbeat for the loop. No vocals.",
 hooks=[{"hi": "[excited] इंसान की सिर्फ़ पाँच इंद्रियाँ हैं? नहीं! तैंतीस तक!", "en": "Humans have way more than 5 senses!", "card": ["SIRF 5 SENSES?", "NAHI! 33 TAK!"]},
        {"hi": "[curious] आँखें बंद करके नाक छुओ. ये कौन सी इंद्रिय है?", "en": "Close your eyes, touch your nose. Which sense is that?", "card": ["AANKH BAND", "NAAK CHHUO!"]}])
