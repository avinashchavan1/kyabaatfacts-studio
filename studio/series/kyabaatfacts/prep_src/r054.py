import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R054", title="Agar duniya ke saare log ek saath jump karein toh?", category="Agar Aisa Ho Toh?",
 shots=[
  {"en": "What if all 8 billion people on Earth jumped at the same time... would the Earth shake?",
   "units": ["[excited] अगर दुनिया के सारे आठ अरब लोग, एक साथ जंप करें...", "[curious] तो क्या धरती हिल जाएगी?"],
   "card": [["8 ARAB LOG, EK JUMP!", None], ["DHARTI HILEGI?", "#FF4B3E"]]},
  {"en": "When you jump, you push the Earth down a little. That's Newton's third law: every push has an equal push back.",
   "units": ["[curious] जब तुम जंप करते हो, तो धरती को थोड़ा नीचे धकेलते हो.", "[playfully] ये है न्यूटन का तीसरा नियम: हर धक्के का, उतना ही उल्टा धक्का!"],
   "cite": "NASA Glenn (Newton's third law)"},
  {"en": "But the Earth is more than 10 trillion times heavier than all of us put together!",
   "units": ["[serious] पर धरती, हम सब इंसानों को मिलाकर भी...", "[amazed] दस लाख करोड़ गुना से ज़्यादा भारी है!"],
   "cite": "Mental Floss · calculation"},
  {"en": "Physicist Randall Munroe worked it out: the Earth would move down by less than the width of a single atom! Kya baat hai!",
   "units": ["[curious] फ़िज़िसिस्ट रैंडल मनरो ने हिसाब लगाया...", "[amazed] धरती बस एक एटम की चौड़ाई से भी कम नीचे खिसकेगी!", "क्या बात है!"],
   "cite": "xkcd What If? (Randall Munroe)", "reveal": True},
  {"en": "And when we all land, the Earth goes right back. The real problem? Getting 8 billion people to one place... and then back home!",
   "units": ["[playfully] और जब सब नीचे गिरेंगे, धरती वापस अपनी जगह.", "[excited] असली प्रॉब्लम? आठ अरब लोगों को एक जगह लाना... और फिर घर वापस भेजना!"],
   "cite": "xkcd What If? (Randall Munroe)"},
  {"en": "So jump as much as you like... the Earth won't even notice!",
   "units": ["[playfully] तो जितना मर्ज़ी जंप करो...", "[excited] धरती को पता भी नहीं चलेगा!"]},
  {"cta": True}],
 claims=[
  {"claim": "Jumping pushes the Earth the opposite way (Newton's third law)", "ref": "NASA Glenn Research Center", "sources": ["https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/newtons-laws-of-motion/"]},
  {"claim": "Earth's mass (~6×10^24 kg) is over ten trillion times the combined mass of all humans (~8.2 billion × ~62 kg ≈ 5×10^11 kg; ratio ≈ 1.2×10^13)", "ref": "Mental Floss; calculation", "sources": ["https://www.mentalfloss.com/article/54836/what-would-happen-if-everyone-jumped-once"]},
  {"claim": "Even if Earth were rigid, everyone jumping at once would push it down by less than an atom's width; Earth returns when we land", "ref": "xkcd What If? (Randall Munroe)", "sources": ["https://what-if.xkcd.com/8/"]},
  {"claim": "Munroe's scenario notes the real problem would be the logistics of gathering everyone in one place", "ref": "xkcd What If?", "sources": ["https://what-if.xkcd.com/8/"]}],
 research="""# R054 · Agar duniya ke saare log ek saath jump karein toh? (Agar Aisa Ho Toh?)

Researched 1 Dec 2026 by web search (result text read) + calculation.

| # | Claim | Sources |
|---|---|---|
| C1 | Newton's third law | https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/newtons-laws-of-motion/ |
| C2 | Earth 6e24 kg / (8.2e9 × 62 kg) ≈ 1.2e13 → "10 lakh crore guna se zyada" | calculation ; https://www.mentalfloss.com/article/54836/what-would-happen-if-everyone-jumped-once |
| C3 | Rigid Earth moves less than an atom's width | https://what-if.xkcd.com/8/ |
| C4 | Real problem = logistics of everyone in one place / getting home | https://what-if.xkcd.com/8/ |

No photos (thought experiment). "8 arab": UN puts world population above 8.2 billion (2025).
""",
 vis_js="""const VIS = {
  1: { bg: 'sky', hero: { emoji: '🦘', anim: 'shake' }, hero2: { emoji: '🌍', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🏃', anim: 'bob' }, labels: [{ text: 'JUMP = DHARTI KO DHAKKA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NEWTON KA 3RA NIYAM!', at: 's2+0.6', y: 560, size: 72 } },
  3: { bg: 'space', hero: { emoji: '🌍', anim: 'pulse', size: 300 }, labels: [{ text: 'HUM SAB vs DHARTI', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '10 LAKH CRORE GUNA!', at: 's2+0.3', y: 600, size: 78, col: KB.Y, stroke: 10 } },
  4: { bg: 'space', hero: { emoji: '⚛️', anim: 'pulse' }, labels: [{ text: 'XKCD · RANDALL MUNROE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'EK ATOM SE BHI KAM!', at: 's2+0.3', y: 560, size: 78 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🌍', anim: 'bob' }, hero2: { emoji: '🚌', at: 's2', anim: 'fly' }, labels: [{ text: 'WAPAS APNI JAGAH', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ASLI PROBLEM: GHAR WAPSI!', at: 's2+0.6', y: 560, size: 64 } },
  6: { bg: 'sky', hero: { emoji: '🦘', anim: 'shake' }, labels: [{ text: 'JITNA MARZI JUMP KARO...', at: 0.2, until: 's2' }],
       stamp: { text: 'DHARTI KO PATA BHI NAHI!', at: 's2+0.3', size: 64 } },
  7: { cta: true },
};""",
 avoid=["earthquake/axis-tilt claims", "inventing a displacement number"],
 verify_note="Newton III (NASA Glenn); Earth ≈1.2e13× all humans (calc, Mental Floss 'over ten trillion'); <1 atom width and logistics joke (xkcd What If #8).",
 caption="Agar duniya ke saare 8 arab log ek saath jump karein, toh kya dharti hilegi? 🦘🌍\n\nJump karte waqt hum dharti ko thoda neeche dhakelte hain (Newton ka teesra niyam). Par dharti hum sab se 10 lakh crore guna se zyada bhaari hai! Physicist Randall Munroe (xkcd) ke hisaab se dharti ek atom ki chaudai se bhi kam khiskegi, aur jab sab girenge, wapas apni jagah. Asli problem? 8 arab logon ko ghar wapas bhejna! 😄\n\nSources: xkcd What If?, NASA Glenn, Mental Floss + calculation.\n\nComment karo: tum kitna ooncha jump kar sakte ho? 👇",
 yt_title="Agar Saari Duniya Ek Saath Jump Kare Toh? 🦘🌍 | Kya Baat Facts #Shorts",
 comment="Kitna ooncha jump kar sakte ho? 👇",
 tags=["#KyaBaatFacts", "#AgarAisaHoToh", "#Physics", "#WhatIf", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "8 ARAB LOG, EK JUMP!", "stamp": "DHARTI HILEGI?", "line": "What if everyone jumped at once", "badge": "AGAR AISA HO TOH?", "art_shift": 0},
 score_prompt="Bouncy, comedic what-if underscore: springy pizzicato and boing-like synth hits, a drumroll build of suspense, a funny anticlimactic 'tiny' sting then a bright lift at the 'less than one atom' reveal around 30 seconds, playful for the loop. No vocals.",
 hooks=[{"hi": "[excited] अगर दुनिया के सारे आठ अरब लोग, एक साथ जंप करें... तो क्या धरती हिल जाएगी?", "en": "If 8 billion people jumped at once, would Earth shake?", "card": ["8 ARAB LOG, EK JUMP!", "DHARTI HILEGI?"]},
        {"hi": "[playfully] सारी दुनिया एक साथ कूदे, तो धरती बस एक एटम से भी कम खिसकेगी!", "en": "Everyone jumps; Earth moves less than an atom!", "card": ["SAB EK SAATH KOODE?", "ATOM SE BHI KAM!"]}])
