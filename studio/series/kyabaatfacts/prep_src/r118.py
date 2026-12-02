import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R118", title="Hampi: kabhi duniya ke sabse bade shehron mein se ek", category="Itihaas Ke Raaz",
 shots=[
  {"en": "Around the year 1500, one of the biggest cities in the world was in India. Today it's mostly ruins!",
   "units": ["[excited] लगभग पंद्रह सौ ईसवी में, दुनिया के सबसे बड़े शहरों में से एक, भारत में था!", "[curious] और आज, वो ज़्यादातर खंडहर है!"],
   "card": [["1500 MEIN DUNIYA KA", None], ["SABSE BADA SHEHAR?", "#FF4B3E"]]},
  {"en": "It's Vijayanagara, the capital of the Vijayanagara Empire, around today's Hampi in Karnataka.",
   "units": ["[curious] ये है, विजयनगर, विजयनगर साम्राज्य की राजधानी.", "[curious] आज के कर्नाटक के हम्पी के आसपास."],
   "cite": "Britannica · Wikipedia"},
  {"en": "Many historians say that around 1500 it was the world's second-largest city, after Beijing!",
   "units": ["[excited] कई इतिहासकार कहते हैं, पंद्रह सौ के आसपास, ये बीजिंग के बाद, दुनिया का दूसरा सबसे बड़ा शहर था!"],
   "cite": "Wikipedia (Hampi, Vijayanagara)"},
  {"en": "Foreign visitors estimated about 500,000 people lived there. That's half a million people, 500 years ago! Kya baat hai!",
   "units": ["[curious] विदेशी यात्रियों के अंदाज़े से, यहाँ लगभग पाँच लाख लोग रहते थे.", "[amazed] आज से पाँच सौ साल पहले, पाँच लाख!", "क्या बात है!"],
   "cite": "Wikipedia (estimates vary)", "reveal": True},
  {"en": "But in 1565, the empire's army lost the Battle of Talikota. The city was looted and largely destroyed, and never recovered.",
   "units": ["[serious] पर पंद्रह सौ पैंसठ में, तालीकोटा की लड़ाई में साम्राज्य की सेना हार गई.", "[serious] शहर लूटा गया, बहुत कुछ तबाह हुआ, और वो फिर कभी नहीं उठ पाया."],
   "cite": "Britannica"},
  {"en": "Today, the Group of Monuments at Hampi is a UNESCO World Heritage Site, since 1986. A giant city... in stone!",
   "units": ["[curious] आज, हम्पी के स्मारक, उन्नीस सौ छियासी से, यूनेस्को वर्ल्ड हेरिटेज साइट हैं.", "[excited] एक विशाल शहर, पत्थरों में!"],
   "cite": "UNESCO via Wikipedia"},
  {"cta": True}],
 claims=[
  {"claim": "Vijayanagara (around present-day Hampi, Karnataka) was the capital of the Vijayanagara Empire", "ref": "Britannica; Wikipedia", "sources": ["https://www.britannica.com/place/Vijayanagar", "https://en.wikipedia.org/wiki/Hampi"]},
  {"claim": "Around 1500 it is described by historians as the world's second-largest city after Beijing", "ref": "Wikipedia (Hampi; Vijayanagara)", "sources": ["https://en.wikipedia.org/wiki/Hampi", "https://en.wikipedia.org/wiki/Vijayanagara"]},
  {"claim": "Foreign memoirs estimated its population at about 500,000 (estimates vary)", "ref": "Wikipedia", "sources": ["https://en.wikipedia.org/wiki/Vijayanagara"]},
  {"claim": "In 1565 the empire was defeated at Talikota by Bijapur, Ahmadnagar and Golconda; the city was sacked", "ref": "Britannica", "sources": ["https://www.britannica.com/place/Vijayanagar"]},
  {"claim": "Group of Monuments at Hampi: UNESCO World Heritage Site since 1986", "ref": "Wikipedia; UNESCO", "sources": ["https://en.wikipedia.org/wiki/Hampi", "https://whc.unesco.org/en/list/241/"]}],
 research="""# R118 · Hampi: kabhi duniya ke sabse bade shehron mein se ek (Itihaas Ke Raaz)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Capital of Vijayanagara Empire, Hampi | https://www.britannica.com/place/Vijayanagar ; Wikipedia |
| C2 | ~1500: 2nd largest after Beijing (scholars) | Wikipedia (Hampi, Vijayanagara) |
| C3 | ~500,000 (foreign memoirs; estimates vary) | Wikipedia |
| C4 | Talikota 1565, sacked | Britannica |
| C5 | UNESCO 1986 | Wikipedia ; UNESCO |

Framed as historians' estimates. Skipped: musical pillars, diamond markets (not sourced in this search).
## Proof photo: TODO `chariot` (shot 6): the stone chariot / Vittala temple at Hampi (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🛕', anim: 'shake' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: 'VIJAYANAGARA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'HAMPI, KARNATAKA', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'sunset', hero: { emoji: '🌍', anim: 'shake' }, labels: [{ text: '~1500', at: 0.2, until: 1.6, fill: KB.Y }],
       stamp: { text: 'NO. 2 · BEIJING KE BAAD!', at: 1.8, y: 560, size: 70 } },
  4: { bg: 'sunset', hero: { emoji: '👥', anim: 'pulse' }, labels: [{ text: 'VIDESHI YAATRIYON KA ANDAAZA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '~5 LAAKH LOG!', at: 's2+0.3', y: 560, size: 96 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '⚔️', anim: 'shake' }, labels: [{ text: 'TALIKOTA · 1565', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SHEHAR TABAAH', at: 's2+0.3', y: 560, size: 90 } },
  6: { bg: 'sunset', proof: { key: 'chariot', at: 0.3, len: 's2+1', label: 'ASLI · HAMPI', credit: '', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🪨', anim: 'bob' }, stamp: { text: 'UNESCO · 1986', at: 's2+1', y: 560, size: 90 } },
  7: { cta: true },
};""",
 photos={"chariot": "proof_chariot.jpg"},
 avoid=["'the largest city in the world' as fact", "exact population as fact"],
 verify_note="Capital, ~1500 second-largest (scholars), ~500k estimate, Talikota 1565, UNESCO 1986 (Britannica, Wikipedia, UNESCO).",
 caption="Lagbhag 1500 AD mein duniya ke sabse bade shehron mein se ek Bharat mein tha! Aaj woh zyaadatar khandahar hai 🏙️\n\nVijayanagara, Vijayanagara saamraajya ki raajdhaani (aaj ka Hampi, Karnataka). Kai itihaaskaar kehte hain 1500 ke aaspaas yeh Beijing ke baad duniya ka doosra sabse bada shehar tha, videshi yaatriyon ke andaaze se ~5 laakh log! Par 1565 mein Talikota ki ladaai haarne ke baad shehar loota gaya. Aaj Hampi UNESCO World Heritage Site hai (1986).\n\nSources: Britannica, Wikipedia, UNESCO.\n\nComment karo: tum Hampi gaye ho? 👇",
 yt_title="Hampi: Kabhi Duniya Ka No. 2 Shehar! 🏙️ | Kya Baat Facts #Shorts",
 comment="Hampi gaye ho? 👇",
 tags=["#KyaBaatFacts", "#ItihaasKeRaaz", "#Hampi", "#Vijayanagara", "#Karnataka", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "1500 MEIN DUNIYA KA", "stamp": "SABSE BADA SHEHAR?", "line": "Hampi, Karnataka", "badge": "ITIHAAS KE RAAZ", "art_shift": 0},
 score_prompt="Grand South Indian historical underscore: veena and nadaswaram melody over mridangam, majestic and bustling under the city's glory, a soaring lift at the 'half a million people' reveal around 25 seconds, a sombre dip for Talikota, then a proud, hopeful lift for the loop. No vocals.",
 hooks=[{"hi": "[excited] लगभग पंद्रह सौ ईसवी में, दुनिया के सबसे बड़े शहरों में से एक, भारत में था!", "en": "In 1500, one of the world's biggest cities was in India!", "card": ["1500 MEIN DUNIYA KA", "SABSE BADA SHEHAR?"]},
        {"hi": "[curious] पाँच सौ साल पहले, पाँच लाख लोगों का शहर, आज खंडहर क्यों है?", "en": "A city of half a million, now in ruins. Why?", "card": ["5 LAAKH KA SHEHAR", "AAJ KHANDAHAR?"]}])
