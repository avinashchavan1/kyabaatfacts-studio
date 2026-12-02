import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R085", title="Gaana dimaag mein atak kyun jaata hai? (earworm)", category="Dimaag Ka Khel",
 shots=[
  {"en": "A song stuck in your head on repeat? Scientists have a name for it... and a cure: chewing gum!",
   "units": ["[excited] कोई गाना दिमाग़ में अटक गया, बार-बार बज रहा है?", "[amazed] वैज्ञानिकों के पास इसका नाम भी है... और इलाज भी: च्युइंग गम!"],
   "card": [["GAANA DIMAAG MEIN ATKA?", None], ["ILAAJ: CHEWING GUM!", "#FF4B3E"]]},
  {"en": "It's called an 'earworm'. Scientists call it involuntary musical imagery: music playing in your mind without you wanting it.",
   "units": ["[curious] इसे कहते हैं 'ईयरवर्म'... यानी कान का कीड़ा!", "[playfully] वैज्ञानिक भाषा में: दिमाग़ में अपने आप बजता संगीत, बिना तुम्हारी मर्ज़ी के."],
   "cite": "Psychonomic Bulletin & Review (2020)"},
  {"en": "The songs that stick are usually short, simple and repetitive... and songs you already know well.",
   "units": ["[curious] जो गाने अटकते हैं, वो अक्सर छोटे, सीधे, और बार-बार दोहराने वाले होते हैं...", "[excited] और वो गाने, जो तुम पहले से अच्छे से जानते हो!"],
   "cite": "University of Reading · research review (Kellaris)"},
  {"en": "In a 2015 University of Reading study, people who chewed gum 'heard' the stuck song about one third less! Kya baat hai!",
   "units": ["[curious] दो हज़ार पंद्रह में, यूनिवर्सिटी ऑफ़ रीडिंग की स्टडी में, जिन लोगों ने च्युइंग गम चबाई...", "[amazed] उनके दिमाग़ में अटका गाना, करीब एक तिहाई कम बजा!", "क्या बात है!"],
   "cite": "University of Reading (Beaman, 2015)", "reveal": True},
  {"en": "Why? Chewing keeps busy the same inner 'silent singing' system the brain uses to replay the song.",
   "units": ["[curious] क्यों? क्योंकि चबाना, दिमाग़ के उसी 'मन में गुनगुनाने' वाले सिस्टम को बिज़ी कर देता है...", "[playfully] जिससे गाना दोबारा बजता है!"],
   "cite": "University of Reading"},
  {"en": "So next time a song won't leave your head... try a piece of chewing gum!",
   "units": ["[playfully] तो अगली बार कोई गाना दिमाग़ से ना निकले...", "[excited] एक च्युइंग गम ट्राई करना!"]},
  {"cta": True}],
 claims=[
  {"claim": "Earworms are involuntary musical imagery: music experienced in the mind without deliberate effort", "ref": "Psychonomic Bulletin & Review (2020)", "sources": ["https://pmc.ncbi.nlm.nih.gov/articles/PMC7704448"]},
  {"claim": "Earworm segments tend to be short, simple and repetitive, and people report earworms of songs they know well", "ref": "University of Reading; research review citing Kellaris", "sources": ["https://archive.reading.ac.uk/news-events/2015/April/pr631000.html", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10585939/"]},
  {"claim": "In a 2015 University of Reading study (98 volunteers, Dr Phil Beaman), chewing gum reduced how much people 'heard' a catchy song by about one third", "ref": "University of Reading (Beaman, 2015)", "sources": ["https://archive.reading.ac.uk/news-events/2015/April/pr631000.html"]},
  {"claim": "Gum is thought to work by blocking the sub-vocal rehearsal part of auditory working memory", "ref": "University of Reading", "sources": ["https://archive.reading.ac.uk/news-events/2015/April/pr631000.html", "https://core.ac.uk/download/161395982.pdf"]}],
 research="""# R085 · Gaana dimaag mein atak kyun jaata hai? (Dimaag Ka Khel)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | INMI definition | https://pmc.ncbi.nlm.nih.gov/articles/PMC7704448 |
| C2 | Short, simple, repetitive; familiar songs | Reading ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10585939/ |
| C3 | Reading 2015 (Beaman, 98 volunteers, QJEP): gum cut 'hearing' by ~1/3 | https://archive.reading.ac.uk/news-events/2015/April/pr631000.html |
| C4 | Mechanism: blocks sub-vocal rehearsal | Reading ; core.ac.uk review |

Skipped: "90% of people weekly" and "98%" figures (no primary source found).
No photos.
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '🎵', anim: 'shake' }, hero2: { emoji: '🍬', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'night', hero: { emoji: '🐛', anim: 'bob' }, labels: [{ text: "'EARWORM' = KAAN KA KEEDA", at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🧠', at: 's2', anim: 'pulse' }, stamp: { text: 'APNE AAP BAJTA SANGEET!', at: 's2+0.3', y: 560, size: 64 } },
  3: { bg: 'night', hero: { emoji: '🔁', anim: 'pulse' }, list: { items: ['CHHOTA', 'SEEDHA', 'BAAR-BAAR', 'JAANA-PEHCHAANA'], at: 0.4, gap: 1.0, y: 360 } },
  4: { bg: 'night', hero: { emoji: '🍬', anim: 'shake' }, labels: [{ text: 'READING UNIVERSITY · 2015', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1/3 KAM BAJA!', at: 's2+0.3', y: 560, size: 96 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🤐', anim: 'bob' }, labels: [{ text: "'MAN MEIN GUNGUNAANA' BUSY", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GAANA RUK GAYA!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'night', hero: { emoji: '🎧', anim: 'bob' }, labels: [{ text: 'GAANA NA NIKLE?', at: 0.2, until: 's2' }],
       stamp: { text: 'CHEWING GUM TRY KARO!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};""",
 avoid=["unsourced percentages", "naming copyrighted songs"],
 verify_note="INMI (PB&R 2020); short/simple/familiar (Reading, review); gum cut earworm 'hearing' by ~1/3 (Reading 2015, Beaman); sub-vocal rehearsal mechanism.",
 caption="Koi gaana dimaag mein atak gaya? Iska naam bhi hai aur ilaaj bhi: chewing gum! 🎵🍬\n\nIse kehte hain 'earworm': dimaag mein apne aap bajta sangeet. Atakne waale gaane aksar chhote, seedhe, baar-baar dohraane waale aur jaane-pehchaane hote hain. 2015 mein University of Reading ki study mein chewing gum chabaane waalon ke dimaag mein gaana ~1/3 kam baja! Kyunki chabaana 'man mein gungunaane' waale system ko busy kar deta hai.\n\nSources: University of Reading, Psychonomic Bulletin & Review.\n\nComment karo: abhi tumhaare dimaag mein kaun sa gaana atka hai? 👇",
 yt_title="Gaana Dimaag Mein Atak Kyun Jaata Hai? Ilaaj: Chewing Gum! 🎵 | Kya Baat Facts #Shorts",
 comment="Kaun sa gaana atka hai? 👇",
 tags=["#KyaBaatFacts", "#DimaagKaKhel", "#Earworm", "#Brain", "#Music", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "GAANA DIMAAG MEIN ATKA?", "stamp": "ILAAJ: CHEWING GUM!", "line": "Why songs get stuck in your head", "badge": "DIMAAG KA KHEL", "art_shift": 0},
 score_prompt="Catchy, looping playful underscore built on a deliberately sticky four-note hook that repeats and mutates, light claps and synth plucks, a pop-sparkle lift at the 'one third less' reveal around 30 seconds, ending with the hook cut off mid-phrase for the loop. Original melody, no vocals.",
 hooks=[{"hi": "[excited] कोई गाना दिमाग़ में अटक गया? इसका इलाज है, च्युइंग गम!", "en": "Song stuck in your head? Chew gum!", "card": ["GAANA DIMAAG MEIN ATKA?", "ILAAJ: CHEWING GUM!"]},
        {"hi": "[curious] दिमाग़ में अटके गाने को, वैज्ञानिक 'कान का कीड़ा' कहते हैं!", "en": "Scientists call a stuck song an 'earworm'!", "card": ["ATKA GAANA =", "'KAAN KA KEEDA'!"]}])
