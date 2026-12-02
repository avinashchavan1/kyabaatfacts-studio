import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R082", title="Aryabhata ne 1,500 saal pehle bataya ki dharti ghoomti hai", category="Antriksh",
 shots=[
  {"en": "Over 1,500 years ago, an Indian mathematician said: the stars aren't moving... the Earth is spinning!",
   "units": ["[excited] पंद्रह सौ साल से भी पहले, एक भारतीय गणितज्ञ ने कहा...", "[amazed] तारे नहीं घूम रहे... धरती घूम रही है!"],
   "card": [["1500 SAAL PEHLE", None], ["'DHARTI GHOOMTI HAI!'", "#FF4B3E"]]},
  {"en": "His name was Aryabhata. Around 499 CE, at just 23, he wrote the book 'Aryabhatiya'.",
   "units": ["[curious] उनका नाम था आर्यभट. करीब चार सौ निन्यानवे ईसवी में...", "[excited] सिर्फ़ तेईस साल की उम्र में, उन्होंने किताब लिखी, 'आर्यभटीय'!"],
   "cite": "MacTutor (St Andrews) · Britannica"},
  {"en": "In it he explained that the stars seem to move west because the Earth turns on its own axis... like a man in a moving boat sees the trees on the bank moving backwards!",
   "units": ["[curious] उसमें लिखा, तारे पश्चिम की ओर घूमते इसलिए दिखते हैं, क्योंकि धरती अपनी धुरी पे घूमती है...", "[playfully] जैसे चलती नाव में बैठे आदमी को, किनारे के पेड़ पीछे जाते दिखते हैं!"],
   "cite": "Britannica (Aryabhatiya)"},
  {"en": "And his value of pi was 3.1416, astonishingly close to the true value! Kya baat hai!",
   "units": ["[curious] और उन्होंने पाई की वैल्यू बताई...", "[amazed] तीन दशमलव एक चार एक छह... असली वैल्यू के बिल्कुल क़रीब!", "क्या बात है!"],
   "cite": "Britannica", "reveal": True},
  {"en": "That's why India named its very first satellite, launched in 1975, 'Aryabhata'!",
   "units": ["[curious] इसीलिए, भारत ने अपना सबसे पहला सैटेलाइट, उन्नीस सौ पचहत्तर में...", "[excited] नाम दिया, 'आर्यभट'!"],
   "cite": "MacTutor (St Andrews) · ISRO"},
  {"en": "So the next time the stars seem to move... remember, Aryabhata knew it's the Earth turning!",
   "units": ["[playfully] तो अगली बार तारे घूमते दिखें...", "[excited] याद रखना, आर्यभट जानते थे, धरती घूम रही है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Aryabhata composed the Aryabhatiya around 499 CE, aged 23 (some scholars date it c. 510)", "ref": "MacTutor (St Andrews); Britannica", "sources": ["https://mathshistory.st-andrews.ac.uk/Projects/Pearce/chapter-10/", "https://www.britannica.com/biography/Aryabhata-I"]},
  {"claim": "The Aryabhatiya states that the apparent westward motion of the stars is due to the Earth's rotation on its axis (boat analogy)", "ref": "Britannica", "sources": ["https://www.britannica.com/biography/Aryabhata-I"]},
  {"claim": "He gave π ≈ 62,832/20,000 = 3.1416", "ref": "Britannica", "sources": ["https://www.britannica.com/biography/Aryabhata-I"]},
  {"claim": "India's first satellite (1975) was named Aryabhata", "ref": "MacTutor (St Andrews); ISRO", "sources": ["https://mathshistory.st-andrews.ac.uk/SH/aryabhata_sh.pdf", "https://www.isro.gov.in/Aryabhata.html"]}],
 research="""# R082 · Aryabhata ne 1,500 saal pehle bataya ki dharti ghoomti hai (Antriksh)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Aryabhatiya c. 499 CE at 23 (Billard: c. 510) | https://mathshistory.st-andrews.ac.uk/Projects/Pearce/chapter-10/ ; Britannica |
| C2 | Stars' westward motion due to Earth's axial rotation; boat analogy | https://www.britannica.com/biography/Aryabhata-I |
| C3 | π = 62832/20000 = 3.1416 | Britannica |
| C4 | First Indian satellite "Aryabhata", 1975 | MacTutor ; ISRO |

Honesty: rotation on its AXIS only. The text is largely geocentric for planets; nothing claims he said the Earth orbits the Sun. Some scholars (Swerdlow) dispute the rotation reading; Britannica states it plainly, so we follow Britannica.
No photos.
""",
 vis_js="""const VIS = {
  1: { bg: 'space', hero: { emoji: '✨', anim: 'pulse' }, hero2: { emoji: '🌍', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'space', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'AARYABHAT · ~499 CE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: "SIRF 23 SAAL · 'AARYABHATIYA'", at: 's2+0.3', y: 560, size: 60 } },
  3: { bg: 'space', hero: { emoji: '🌍', anim: 'pulse' }, labels: [{ text: 'DHARTI APNI DHURI PE GHOOMTI', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🛶', at: 's2', anim: 'fly' }, stamp: { text: 'KINAARE KE PED PEECHHE!', at: 's2+0.6', y: 560, size: 64 } },
  4: { bg: 'night', hero: { emoji: '🥧', anim: 'pulse' }, big: { text: 'π ≈ 3.1416', at: 's2', y: 520, size: 120, col: KB.Y, stroke: 10 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🛰️', anim: 'fly' }, big: { text: '1975', at: 0.4, until: 's2', y: 520, size: 120, col: KB.Y, stroke: 10 },
       stamp: { text: "PEHLA SATELLITE: 'AARYABHAT'", at: 's2+0.2', y: 560, size: 60 } },
  6: { bg: 'space', hero: { emoji: '🌌', anim: 'pulse' }, labels: [{ text: 'TAARE GHOOMTE DIKHEIN...', at: 0.2, until: 's2' }],
       stamp: { text: 'DHARTI GHOOM RAHI HAI!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};""",
 avoid=["claiming Aryabhata said the Earth orbits the Sun", "made-up portrait likeness"],
 verify_note="Aryabhatiya c.499 CE at 23 (MacTutor, Britannica); axial rotation + boat analogy, π 3.1416 (Britannica); 1975 satellite (MacTutor, ISRO).",
 caption="1500 saal se bhi pehle ek Bharatiya ganitagya ne kaha: taare nahi, dharti ghoom rahi hai! ✨🌍\n\nAaryabhat ne ~499 CE mein, sirf 23 saal ki umar mein 'Aaryabhatiya' likhi. Usmein bataaya ki taare pashchim ki or isliye ghoomte dikhte hain kyunki dharti apni dhuri pe ghoomti hai, jaise chalti naav se kinaare ke ped peechhe jaate dikhte hain! Pi ki value: 3.1416! Isiliye 1975 mein Bharat ke pehle satellite ka naam rakha gaya 'Aaryabhat'.\n\nSources: Britannica, MacTutor (University of St Andrews), ISRO.\n\nComment karo: tumhara favourite Bharatiya vaigyanik? 👇",
 yt_title="1500 Saal Pehle Aaryabhat Ne Kaha: Dharti Ghoomti Hai! 🌍 | Kya Baat Facts #Shorts",
 comment="Favourite Bharatiya vaigyanik? 👇",
 tags=["#KyaBaatFacts", "#Antriksh", "#Aryabhata", "#Science", "#History", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "1500 SAAL PEHLE", "stamp": "'DHARTI GHOOMTI HAI!'", "line": "Aryabhata and the spinning Earth", "badge": "ANTRIKSH", "art_shift": 0},
 score_prompt="Wondrous, ancient-meets-cosmic underscore: tanpura drone and veena phrases under twinkling celesta, a slow rotating synth motif, a brilliant lift at the 'pi = 3.1416' reveal around 30 seconds, proud and uplifting for the satellite and loop. No vocals.",
 hooks=[{"hi": "[excited] पंद्रह सौ साल पहले, एक भारतीय ने कहा: धरती घूम रही है!", "en": "1,500 years ago an Indian said: the Earth spins!", "card": ["1500 SAAL PEHLE", "'DHARTI GHOOMTI HAI!'"]},
        {"hi": "[amazed] तेईस साल के आर्यभट ने, पाई की वैल्यू तीन दशमलव एक चार एक छह बताई!", "en": "At 23, Aryabhata gave pi as 3.1416!", "card": ["23 SAAL KI UMAR", "π = 3.1416!"]}])
