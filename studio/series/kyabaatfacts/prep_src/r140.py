import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R140", title="Konark ke pahiye: kya ye ghadi hain?", category="Desh Ke Ajoobe", kind="M",
 shots=[
  {"en": "The stone wheels of the Konark Sun Temple are said to tell the time! Is it true?",
   "units": ["[excited] कोणार्क सूर्य मंदिर के पत्थर के पहिये, टाइम बताते हैं, ऐसा कहा जाता है!", "[curious] क्या ये सच है?"],
   "card": [["KONARK KE PAHIYE", None], ["GHADI HAIN?", "#FF4B3E"]]},
  {"en": "The Konark Sun Temple in Odisha was built in the 13th century by King Narasimhadeva the First. The whole temple is designed as the Sun God's giant chariot.",
   "units": ["[curious] ओडिशा का कोणार्क सूर्य मंदिर, तेरहवीं सदी में, राजा नरसिंहदेव प्रथम ने बनवाया.", "[excited] पूरा मंदिर, सूर्य देव के विशाल रथ जैसा बना है!"],
   "cite": "Incredible India · World History Encyclopedia"},
  {"en": "Around its base are 24 carved stone wheels, in 12 pairs, each with 8 thick and 8 thin spokes.",
   "units": ["[curious] इसके नीचे, चौबीस नक़्क़ाशीदार पत्थर के पहिये हैं, बारह जोड़ों में.", "[excited] हर पहिये में, आठ मोटी और आठ पतली तीलियाँ!"],
   "cite": "Drishti IAS · Google Arts & Culture"},
  {"en": "Guides show how the shadow of the axle on the spokes can be read like a sundial, to tell the time of day! Kya baat hai!",
   "units": ["[curious] गाइड दिखाते हैं, कि तीलियों पर धुरी की परछाईं को...", "[amazed] धूप-घड़ी की तरह पढ़कर, दिन का समय बताया जा सकता है!", "क्या बात है!"],
   "cite": "Google Arts & Culture · Incredible India", "reveal": True},
  {"en": "But honestly: sources disagree on how many wheels work this way, and we don't have records proving the builders designed them as clocks.",
   "units": ["[serious] पर सच कहें तो: कितने पहिये ऐसे काम करते हैं, इस पर स्रोत अलग-अलग बातें कहते हैं.", "[serious] और ऐसा कोई रिकॉर्ड नहीं, जो साबित करे कि इन्हें घड़ी के लिए ही बनाया गया था."],
   "cite": "Google Arts & Culture · Drishti IAS"},
  {"en": "Since 1984, Konark is a UNESCO World Heritage Site. Clock or not... these wheels are a masterpiece in stone!",
   "units": ["[curious] उन्नीस सौ चौरासी से, कोणार्क यूनेस्को वर्ल्ड हेरिटेज साइट है.", "[excited] घड़ी हो या नहीं, ये पहिये पत्थर में एक कमाल हैं!"],
   "cite": "UNESCO · The National"},
  {"cta": True}],
 claims=[
  {"claim": "Konark Sun Temple (Odisha), 13th century, built by Narasimhadeva I, designed as the Sun God's chariot", "ref": "Incredible India; World History Encyclopedia", "sources": ["https://www.incredibleindia.gov.in/en/odisha/puri/konark-temple", "https://worldhistory.org/image/5270"]},
  {"claim": "24 carved wheels in 12 pairs, each with 8 thick and 8 thin spokes", "ref": "Drishti IAS; Google Arts & Culture", "sources": ["https://www.drishtiias.com/daily-updates/daily-news-analysis/konark-wheels-at-rashtrapati-bhavan/print_manually", "https://artsandculture.google.com/story/QQWBA0GilmjVKA"]},
  {"claim": "The wheels are popularly read as sundials; sources differ on how many work (two, four, or all)", "ref": "Google Arts & Culture; Drishti IAS; Incredible India", "sources": ["https://artsandculture.google.com/story/QQWBA0GilmjVKA", "https://www.drishtiias.com/daily-updates/daily-news-analysis/konark-wheels-at-rashtrapati-bhavan/print_manually", "https://www.incredibleindia.gov.in/en/odisha/puri/konark-temple"]},
  {"claim": "UNESCO World Heritage Site since 1984", "ref": "UNESCO; The National", "sources": ["https://whc.unesco.org/en/list/246", "https://www.thenationalnews.com/travel/2023/12/31/india-konark-sun-temple-odisha-visit-photos"]}],
 research="""# R140 · Konark ke pahiye: kya ye ghadi hain? (Desh Ke Ajoobe)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | 13th c., Narasimhadeva I, chariot design | Incredible India ; World History Encyclopedia |
| C2 | 24 wheels, 12 pairs, 8+8 spokes | Drishti IAS ; Google Arts & Culture |
| C3 | Sundial reading is popular; counts differ; design intent undocumented | Google A&C ; Drishti ; Incredible India |
| C4 | UNESCO 1984 | UNESCO ; The National |

Framed honestly: popular claim, not proven design intent. Skipped: the 3-hour/1.5-hour/3-minute scheme (single-source detail), wheel diameter, horse count (sources differ).
## Proof photo: TODO `wheel` (shot 3): a Konark wheel close-up (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🛞', anim: 'shake' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '☀️', anim: 'pulse' }, labels: [{ text: 'KONARK · 13VI SADI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SURYA DEV KA RATH!', at: 's2+0.3', y: 560, size: 80 } },
  3: { bg: 'sunset', proof: { key: 'wheel', at: 0.3, len: 's2+1.5', label: 'ASLI · KONARK KA PAHIYA', credit: '', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🛞', anim: 'bob' }, stamp: { text: '24 PAHIYE · 8+8 TEELIYAN', at: 's2+1.5', y: 560, size: 66 } },
  4: { bg: 'sunset', hero: { emoji: '🕰️', anim: 'shake' }, labels: [{ text: 'PARCHHAAIN PADHO', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DHOOP-GHADI JAISA!', at: 's2+0.3', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🤔', anim: 'bob' }, labels: [{ text: 'KITNE PAHIYE? SROT ALAG', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GHADI BANAANA THA? SAABIT NAHI', at: 's2+0.3', y: 560, size: 54 } },
  6: { bg: 'sunset', hero: { emoji: '🏅', anim: 'bob' }, labels: [{ text: 'UNESCO · 1984', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PATTHAR MEIN KAMAAL!', at: 's2+0.3', size: 80 } },
  7: { cta: true },
};""",
 photos={"wheel": "proof_wheel.jpg"},
 avoid=["'all 24 wheels are accurate clocks' as fact", "minute-level accuracy claims"],
 verify_note="13th c. Narasimhadeva I, chariot, 24 wheels/8+8 spokes, popular sundial reading with disagreement, UNESCO 1984 (Incredible India, WHE, Drishti, Google A&C, UNESCO).",
 caption="Konark Surya Mandir ke patthar ke pahiye time bataate hain, aisa kaha jaata hai! Kya yeh sach hai? 🛞\n\nOdisha ka Konark mandir 13vi sadi mein Raja Narasimhadeva I ne banwaaya, poora Surya Dev ke rath jaisa. 24 pahiye, har ek mein 8 moti aur 8 patli teeliyan. Guide dikhaate hain ki teeliyon par parchhaain padhkar dhoop-ghadi ki tarah samay bataaya ja sakta hai! Par sach: kitne pahiye aise kaam karte hain, is par srot alag hain, aur koi record nahi ki inhe ghadi ke liye hi banaaya gaya. 1984 se UNESCO World Heritage Site.\n\nSources: Incredible India, World History Encyclopedia, Drishti IAS, Google Arts & Culture, UNESCO.\n\nComment karo: tum Konark gaye ho? 👇",
 yt_title="Konark Ke Pahiye: Kya Yeh Ghadi Hain? 🛞 | Kya Baat Facts #Shorts",
 comment="Konark gaye ho? 👇",
 tags=["#KyaBaatFacts", "#DeshKeAjoobe", "#Konark", "#Odisha", "#SunTemple", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "KONARK KE PAHIYE", "stamp": "GHADI HAIN?", "line": "The Sun Temple's wheels", "badge": "DESH KE AJOOBE", "art_shift": 0},
 score_prompt="Sunlit Odishi temple underscore: mardala drum rhythms, a bright flute melody and a ticking clock-like motif, majestic curiosity under the setup, a radiant lift at the 'read like a sundial' reveal around 28 seconds, a thoughtful honest beat, then grand and proud for the loop. No vocals.",
 hooks=[{"hi": "[excited] कोणार्क के पत्थर के पहिये, टाइम बताते हैं? क्या ये सच है?", "en": "Do Konark's stone wheels tell time?", "card": ["KONARK KE PAHIYE", "GHADI HAIN?"]},
        {"hi": "[curious] सात सौ साल पुराने पत्थर के पहिये, जिनसे समय पढ़ा जाता है!", "en": "700-year-old stone wheels that read time!", "card": ["PATTHAR KE PAHIYE", "TIME BATAATE?"]}])
