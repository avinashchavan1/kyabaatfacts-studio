import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R133", title="Rajendra Chola: the Indian king whose navy crossed the sea", category="Itihaas Ke Raaz",
 shots=[
  {"en": "About 1,000 years ago, an Indian king sent his navy across the sea, all the way to Southeast Asia!",
   "units": ["[excited] लगभग हज़ार साल पहले, एक भारतीय राजा ने, अपनी नौसेना समुंदर पार भेजी...", "[amazed] दक्षिण-पूर्व एशिया तक!"],
   "card": [["1,000 SAAL PEHLE", None], ["SAMUNDAR PAAR NAUSENA!", "#FF4B3E"]]},
  {"en": "He was Rajendra Chola the First, ruler of the Chola Empire in South India.",
   "units": ["[curious] वो थे, राजेंद्र चोल प्रथम, दक्षिण भारत के चोल साम्राज्य के शासक."],
   "cite": "Wikipedia (Rajendra I)"},
  {"en": "In 1025, his fleet attacked the ports of Srivijaya, a powerful sea kingdom, around Sumatra and the Malay Peninsula.",
   "units": ["[curious] दस सौ पच्चीस में, उनके जहाज़ों ने श्रीविजय के बंदरगाहों पर हमला किया...", "[excited] सुमात्रा और मलय प्रायद्वीप के आसपास का, एक ताक़तवर समुद्री राज्य!"],
   "cite": "Wikipedia (Chola invasion of Srivijaya) · Cambridge"},
  {"en": "Historians aren't fully sure why. One popular view: Srivijaya was controlling the sea trade route between India and China! Kya baat hai!",
   "units": ["[curious] इतिहासकार पूरी तरह पक्के नहीं, कि क्यों.", "[amazed] एक बड़ा अंदाज़ा: श्रीविजय, भारत और चीन के बीच के समुद्री व्यापार रास्ते पर, क़ब्ज़ा जमाए था!", "क्या बात है!"],
   "cite": "Wikipedia · Cambridge (Nagapattinam to Suvarnadwipa)", "reveal": True},
  {"en": "Earlier, his army had marched north to the Ganga. He took the title 'Gangaikonda' and built a new capital: Gangaikonda Cholapuram.",
   "units": ["[curious] इससे पहले, उनकी सेना उत्तर में गंगा तक गई थी.", "[excited] उन्होंने 'गंगैकोंड' उपाधि ली, और नई राजधानी बनाई: गंगैकोंड चोलपुरम!"],
   "cite": "Wikipedia · The News Minute"},
  {"en": "Its grand temple is part of the UNESCO-listed Great Living Chola Temples. A king who ruled both land and sea!",
   "units": ["[curious] वहाँ का भव्य मंदिर, यूनेस्को के 'ग्रेट लिविंग चोल टेम्पल्स' का हिस्सा है.", "[excited] ज़मीन और समुंदर, दोनों का राजा!"],
   "cite": "UNESCO · Wikipedia"},
  {"cta": True}],
 claims=[
  {"claim": "Rajendra Chola I ruled the Chola Empire of South India", "ref": "Wikipedia", "sources": ["https://en.wikipedia.org/wiki/Rajendra_I"]},
  {"claim": "In 1025 a Chola naval expedition attacked Srivijaya's ports (Sumatra, Malay Peninsula)", "ref": "Wikipedia; Cambridge University Press", "sources": ["https://en.wikipedia.org/wiki/Chola_invasion_of_Srivijaya", "https://www.cambridge.org/core/product/identifier/CBO9789812309389A012/type/BOOK_PART"]},
  {"claim": "Motives are uncertain; one view links it to Srivijaya's control of India-China sea trade", "ref": "Wikipedia; Cambridge (Nagapattinam to Suvarnadwipa)", "sources": ["https://en.wikipedia.org/wiki/Chola_invasion_of_Srivijaya", "https://resolve.cambridge.org/core/books/nagapattinam-to-suvarnadwipa/naval-expeditions-of-the-cholas-in-the-context-of-asian-history/0D28FFD296A5575E375ACB928E294977"]},
  {"claim": "After the Ganges campaign he took the title Gangaikonda and built the new capital Gangaikonda Cholapuram", "ref": "Wikipedia; The News Minute", "sources": ["https://en.wikipedia.org/wiki/Gangaikondacholapuram", "https://www.thenewsminute.com/tamil-nadu/gangaikondacholapuram-city-chola-who-conquered-ganga-35138"]},
  {"claim": "The Gangaikonda Cholapuram temple was added to the UNESCO 'Great Living Chola Temples' in 2004", "ref": "UNESCO; Wikipedia", "sources": ["https://whc.unesco.org/en/list/250", "https://en.wikipedia.org/wiki/Great_Living_Chola_Temples"]}],
 research="""# R133 · Rajendra Chola: the Indian king whose navy crossed the sea (Itihaas Ke Raaz)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Rajendra Chola I, Chola ruler | Wikipedia |
| C2 | 1025 naval expedition vs Srivijaya | https://en.wikipedia.org/wiki/Chola_invasion_of_Srivijaya ; Cambridge |
| C3 | Motive uncertain; trade-route view | Wikipedia ; Cambridge |
| C4 | Gangaikonda title, new capital | Wikipedia ; The News Minute |
| C5 | UNESCO extension 2004 | UNESCO ; Wikipedia |

Skipped: exact Ganges campaign year (1021/1022 differ), fleet sizes. Note: 2025 marked the 1,000th anniversary of the expedition.
## Proof photo: TODO `temple` (shot 6): the Gangaikonda Cholapuram temple vimana (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'ocean', hero: { emoji: '🌊', anim: 'shake' }, card: true },
  2: { bg: 'ocean', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: 'RAJENDRA CHOLA I', at: 0.2, fill: KB.Y }] },
  3: { bg: 'ocean', hero: { emoji: '🗺️', anim: 'bob' }, labels: [{ text: '1025 · SRIVIJAYA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SUMATRA · MALAYA', at: 's2+0.3', y: 560, size: 90 } },
  4: { bg: 'ocean', hero: { emoji: '🧭', anim: 'shake' }, labels: [{ text: 'KYUN? PAKKA NAHI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'INDIA ⇄ CHINA VYAPAAR!', at: 's2+0.3', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'ocean', hero: { emoji: '🏞️', anim: 'bob' }, labels: [{ text: 'GANGA TAK SENA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GANGAIKONDA CHOLAPURAM', at: 's2+0.3', y: 560, size: 64 } },
  6: { bg: 'ocean', proof: { key: 'temple', at: 0.3, len: 's2+1', label: 'ASLI · GANGAIKONDA CHOLAPURAM', credit: '', focus: [0.5, 0.45], zoom: 1.2 },
       hero: { emoji: '🛕', anim: 'bob' }, stamp: { text: 'ZAMEEN + SAMUNDAR KA RAJA!', at: 's2+1', y: 560, size: 62 } },
  7: { cta: true },
};""",
 photos={"temple": "proof_temple.jpg"},
 avoid=["a single certain motive", "fleet sizes", "exact Ganges campaign year"],
 verify_note="Rajendra I, 1025 Srivijaya expedition, uncertain motive, Gangaikonda title + capital, UNESCO 2004 (Wikipedia, Cambridge, The News Minute, UNESCO).",
 caption="Lagbhag 1,000 saal pehle ek Bhaarateey raja ne apni nausena samundar paar Dakshin-Poorv Asia tak bheji! ⛵\n\nRajendra Chola I ke jahaazon ne 1025 mein Srivijaya (Sumatra, Malaya) ke bandargaahon par hamla kiya. Kyun? Itihaaskaar pakke nahi; ek bada andaaza: Srivijaya India-China ke samudri vyaapaar raaste par kabza jamaaye tha! Ganga tak sena bhejne ke baad unhone nayi raajdhaani Gangaikonda Cholapuram banaayi, jiska mandir aaj UNESCO ke Great Living Chola Temples ka hissa hai.\n\nSources: Wikipedia, Cambridge University Press, The News Minute, UNESCO.\n\nComment karo: tumne Chola mandir dekhe hain? 👇",
 yt_title="Samundar Paar Nausena Bhejne Wala Raja! ⛵ Rajendra Chola | Kya Baat Facts #Shorts",
 comment="Chola mandir dekhe hain? 👇",
 tags=["#KyaBaatFacts", "#ItihaasKeRaaz", "#RajendraChola", "#Cholas", "#TamilNadu", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "1,000 SAAL PEHLE", "stamp": "SAMUNDAR PAAR NAUSENA!", "line": "Rajendra Chola I", "badge": "ITIHAAS KE RAAZ", "art_shift": 0},
 score_prompt="Epic South Indian maritime underscore: thundering thavil and mridangam, rolling ocean swells, a heroic nadaswaram theme, adventurous tension as the fleet sails, a grand triumphant lift at the 'controlling the sea trade' reveal around 28 seconds, majestic and proud for the temple ending. No vocals.",
 hooks=[{"hi": "[excited] हज़ार साल पहले, एक भारतीय राजा ने, नौसेना समुंदर पार भेजी!", "en": "An Indian king's navy crossed the sea 1,000 years ago!", "card": ["1,000 SAAL PEHLE", "SAMUNDAR PAAR NAUSENA!"]},
        {"hi": "[curious] एक चोल राजा, जिसके जहाज़ सुमात्रा तक पहुँचे!", "en": "A Chola king whose ships reached Sumatra!", "card": ["CHOLA JAHAAZ", "SUMATRA TAK!"]}])
