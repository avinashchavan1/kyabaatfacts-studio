import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R127", title="Shivaji Maharaj ne samundar ke beech kila kaise banaya? (Sindhudurg)", category="Itihaas Ke Raaz",
 shots=[
  {"en": "Over 350 years ago, Shivaji Maharaj built a fort right in the middle of the sea! How?",
   "units": ["[excited] साढ़े तीन सौ साल से भी पहले, शिवाजी महाराज ने, समुंदर के बीच एक क़िला बनवाया!", "[curious] पर कैसे?"],
   "card": [["SAMUNDAR KE BEECH", None], ["SHIVAJI KA KILA!", "#FF4B3E"]]},
  {"en": "It's Sindhudurg, on Kurte island off Malvan in Maharashtra. The foundation stone was laid on 25 November 1664.",
   "units": ["[curious] ये है, सिंधुदुर्ग, महाराष्ट्र के मालवण के पास, कुरटे द्वीप पर.", "[curious] नींव का पत्थर रखा गया, पच्चीस नवंबर, सोलह सौ चौंसठ को."],
   "cite": "Wikipedia · Maharashtra Tourism"},
  {"en": "Why in the sea? To guard the Konkan coast and keep foreign powers in check.",
   "units": ["[serious] समुंदर में क्यों? कोंकण के तट की रक्षा के लिए...", "[serious] और विदेशी ताक़तों को रोकने के लिए."],
   "cite": "Wikipedia · Outlook Traveller"},
  {"en": "The builders set huge stones in slots and poured in molten lead to lock them, so the waves couldn't break them apart! Kya baat hai!",
   "units": ["[curious] कारीगरों ने, बड़े-बड़े पत्थर खाँचों में रखे, और उनमें पिघला सीसा डाला...", "[amazed] ताकि लहरें उन्हें तोड़ न सकें!", "क्या बात है!"],
   "cite": "Wikipedia · Durgbharari", "reveal": True},
  {"en": "It was finished in 1667, led by chief architect Hiroji Indulkar. Above the entrance, there are imprints said to be Shivaji Maharaj's hand and foot.",
   "units": ["[curious] सोलह सौ सड़सठ में, मुख्य वास्तुकार हिरोजी इंदुलकर की देखरेख में, ये पूरा हुआ.", "[excited] और दरवाज़े के ऊपर, शिवाजी महाराज के हाथ-पैर के निशान माने जाते हैं!"],
   "cite": "Wikipedia · Outlook Traveller"},
  {"en": "And in 2025, Sindhudurg became part of a UNESCO World Heritage Site: the Maratha Military Landscapes of India!",
   "units": ["[excited] और दो हज़ार पच्चीस में, सिंधुदुर्ग यूनेस्को वर्ल्ड हेरिटेज बना...", "[amazed] 'मराठा मिलिट्री लैंडस्केप्स ऑफ़ इंडिया' का हिस्सा!"],
   "cite": "UNESCO · Scroll"},
  {"cta": True}],
 claims=[
  {"claim": "Sindhudurg Fort stands on Kurte island off Malvan, Maharashtra; foundation laid 25 November 1664; completed 1667", "ref": "Wikipedia; Maharashtra Tourism", "sources": ["https://en.wikipedia.org/wiki/Sindhudurg_Fort", "https://maharashtratourism.gov.in/fort/sindhudurg/"]},
  {"claim": "Built to defend the Konkan coast against foreign powers", "ref": "Wikipedia; Outlook Traveller", "sources": ["https://en.wikipedia.org/wiki/Sindhudurg_Fort", "https://www.outlooktraveller.com/explore-maharashtra/maharashtras-sea-forts-where-history-meets-the-coastline"]},
  {"claim": "Foundation stones were set in slots with molten lead poured in to fix them (quantity disputed)", "ref": "Wikipedia; Durgbharari", "sources": ["https://en.wikipedia.org/wiki/Sindhudurg_Fort", "https://durgbharari.in/sindhudurg/"]},
  {"claim": "Chief architect Hiroji Indulkar; imprints of Shivaji's hand and feet above the entrance", "ref": "Wikipedia; Outlook Traveller", "sources": ["https://en.wikipedia.org/wiki/Sindhudurg_Fort", "https://www.outlooktraveller.com/explore/features/maharashtra-malvan-maratha-heritage"]},
  {"claim": "Part of the 'Maratha Military Landscapes of India' UNESCO World Heritage Site, inscribed July 2025 (12 forts)", "ref": "UNESCO; Scroll", "sources": ["https://whc.unesco.org/en/decisions/?id_decision=8950", "https://scroll.in/latest/1084447/12-maratha-forts-added-to-unesco-world-heritage-list"]}],
 research="""# R127 · Shivaji Maharaj ne samundar ke beech kila kaise banaya? (Sindhudurg) (Itihaas Ke Raaz)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Kurte island, Malvan; 25 Nov 1664 – 1667 | https://en.wikipedia.org/wiki/Sindhudurg_Fort ; Maharashtra Tourism |
| C2 | Defend Konkan coast | Wikipedia ; Outlook Traveller |
| C3 | Molten lead in stone slots | Wikipedia ; Durgbharari |
| C4 | Hiroji Indulkar; hand/foot imprints | Wikipedia ; Outlook Traveller |
| C5 | UNESCO July 2025, Maratha Military Landscapes (12 forts) | UNESCO decision 8950 ; Scroll |

Skipped: lead/iron quantities (4,000 lb vs 40,000 lb vs "khandis"), 48 acres, 52 bastions, Siddi details (unverified or conflicting). Imprints framed "said to be".
## Proof photo: TODO `fort` (shot 2): Sindhudurg fort walls from the sea (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'ocean', hero: { emoji: '🌊', anim: 'shake' }, card: true },
  2: { bg: 'ocean', proof: { key: 'fort', at: 0.3, len: 's2+1', label: 'ASLI · SINDHUDURG', credit: '', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🏝️', anim: 'bob' }, stamp: { text: '25 NOV 1664', at: 's2+1', y: 560, size: 96 } },
  3: { bg: 'ocean', hero: { emoji: '⚓', anim: 'shake' }, labels: [{ text: 'KONKAN KI RAKSHA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'VIDESHI TAAKATON KO ROKO!', at: 's2+0.3', y: 560, size: 62 } },
  4: { bg: 'ocean', hero: { emoji: '🔥', anim: 'pulse' }, labels: [{ text: 'PATTHAR + PIGHLA SEESA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'LEHREIN BHI NA TODEIN!', at: 's2+0.3', y: 560, size: 68 }, kya: 's3' },
  5: { bg: 'ocean', hero: { emoji: '✋', anim: 'bob' }, labels: [{ text: 'HIROJI INDULKAR · 1667', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'HAATH-PAIR KE NISHAAN', at: 's2+0.3', y: 560, size: 70 } },
  6: { bg: 'ocean', hero: { emoji: '🌊', anim: 'bob' }, labels: [{ text: 'UNESCO · 2025', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'MARATHA MILITARY LANDSCAPES!', at: 's2+0.3', size: 56 } },
  7: { cta: true },
};""",
 photos={"fort": "proof_fort.jpg"},
 avoid=["lead/iron quantities", "'52 bastions', '48 acres' (unverified)"],
 verify_note="Kurte island, 1664–1667, coastal defence, molten-lead foundation, Hiroji Indulkar, imprints, UNESCO 2025 (Wikipedia, Maharashtra Tourism, Outlook Traveller, Durgbharari, UNESCO, Scroll).",
 caption="Saadhe teen sau saal se bhi pehle, Shivaji Maharaj ne samundar ke beech ek kila banwaaya! Par kaise? 🏰\n\nSindhudurg, Malvan ke paas Kurte dweep par. Neev 25 November 1664 ko rakhi gayi. Kaarigaron ne bade patthar khaanchon mein rakhe aur unmein pighla seesa daala, taaki lehrein unhe tod na sakein! 1667 mein Hiroji Indulkar ki dekh-rekh mein poora hua. 2025 mein yeh UNESCO World Heritage (Maratha Military Landscapes) ka hissa bana!\n\nSources: Wikipedia, Maharashtra Tourism, Outlook Traveller, UNESCO, Scroll.\n\nComment karo: tum Sindhudurg gaye ho? 👇",
 yt_title="Samundar Ke Beech Shivaji Ka Kila! 🏰 Sindhudurg | Kya Baat Facts #Shorts",
 comment="Sindhudurg gaye ho? 👇",
 tags=["#KyaBaatFacts", "#ItihaasKeRaaz", "#Sindhudurg", "#ShivajiMaharaj", "#Maharashtra", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SAMUNDAR KE BEECH", "stamp": "SHIVAJI KA KILA!", "line": "Sindhudurg, Malvan", "badge": "ITIHAAS KE RAAZ", "art_shift": 0},
 score_prompt="Heroic Maratha sea underscore: crashing wave textures, powerful dhol-tasha rhythms and a bold shehnai motif, building determination under the construction story, a triumphant lift at the 'molten lead so waves can't break it' reveal around 28 seconds, proud and grand for the UNESCO ending. No vocals.",
 hooks=[{"hi": "[excited] साढ़े तीन सौ साल पहले, शिवाजी महाराज ने, समुंदर के बीच क़िला बनवाया!", "en": "Shivaji Maharaj built a fort in the sea!", "card": ["SAMUNDAR KE BEECH", "SHIVAJI KA KILA!"]},
        {"hi": "[curious] इस क़िले की नींव में, पत्थरों के बीच पिघला सीसा डाला गया!", "en": "Molten lead in the fort's foundation!", "card": ["NEEV MEIN", "PIGHLA SEESA!"]}])
