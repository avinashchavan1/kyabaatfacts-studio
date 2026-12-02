import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R093", title="Touchscreen dastaane pehen ke kyun nahi chalti?", category="Tech Ka Jaadu",
 shots=[
  {"en": "Your phone doesn't feel your touch... it feels the electricity in your finger! That's why gloves don't work!",
   "units": ["[excited] तुम्हारा फ़ोन तुम्हारा छूना महसूस नहीं करता...", "[amazed] वो तुम्हारी उंगली की बिजली महसूस करता है! इसीलिए दस्ताने नहीं चलते!"],
   "card": [["PHONE KO CHHOOTE HO?", None], ["NAHI, BIJLI SE!", "#FF4B3E"]]},
  {"en": "Most phones have a capacitive screen: it spreads a tiny electric field across the glass.",
   "units": ["[curious] ज़्यादातर फ़ोन की स्क्रीन, कैपेसिटिव होती है...", "[playfully] वो काँच पे एक बहुत हल्का, बिजली का जाल फैलाए रखती है."],
   "cite": "McGill Office for Science and Society · ScienceAlert"},
  {"en": "Your finger conducts electricity, so when you touch, it draws away a little charge. The phone sees exactly where!",
   "units": ["[curious] तुम्हारी उंगली बिजली की सुचालक है, तो छूते ही थोड़ा सा चार्ज खींच लेती है.", "[excited] और फ़ोन देख लेता है, ठीक कहाँ!"],
   "cite": "McGill OSS · Scienceline (NYU)"},
  {"en": "A normal woollen glove is an insulator: it blocks that charge... so for the phone, your finger simply isn't there! Kya baat hai!",
   "units": ["[curious] आम ऊनी दस्ताना, बिजली रोक देता है...", "[amazed] तो फ़ोन के लिए, तुम्हारी उंगली वहाँ है ही नहीं!", "क्या बात है!"],
   "cite": "ScienceAlert · Gear Patrol", "reveal": True},
  {"en": "Touchscreen gloves have conductive thread woven into the fingertips, which carries your hand's charge to the screen.",
   "units": ["[curious] टचस्क्रीन वाले दस्तानों की उंगलियों में, बिजली चलाने वाला धागा बुना होता है...", "[excited] जो तुम्हारे हाथ का चार्ज, स्क्रीन तक पहुँचा देता है!"],
   "cite": "Scienceline (NYU) · Gear Patrol"},
  {"en": "So your phone isn't feeling your touch... it's feeling you!",
   "units": ["[playfully] तो फ़ोन तुम्हारा छूना नहीं...", "[excited] तुम्हें महसूस करता है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Capacitive touchscreens maintain an electrostatic field; a conductive finger draws off some charge, and the screen locates the touch", "ref": "McGill Office for Science and Society; ScienceAlert", "sources": ["https://www.mcgill.ca/oss/node/11574", "https://www.sciencealert.com/how-does-a-touchscreen-actually-work"]},
  {"claim": "Insulating gloves block this, so the touch isn't registered", "ref": "ScienceAlert; Gear Patrol", "sources": ["https://www.sciencealert.com/how-does-a-touchscreen-actually-work", "https://www.gearpatrol.com/outdoors/a38804510/smartphone-compatible-gloves-explained/"]},
  {"claim": "Touchscreen gloves use conductive thread at the fingertips to carry the hand's charge to the screen", "ref": "Scienceline (NYU); Gear Patrol", "sources": ["https://scienceline.org/2012/01/okay-but-how-do-touch-screens-actually-work/comment-page-1/", "https://www.gearpatrol.com/outdoors/a38804510/smartphone-compatible-gloves-explained/"]}],
 research="""# R093 · Touchscreen dastaane pehen ke kyun nahi chalti? (Tech Ka Jaadu)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Capacitive field; finger draws charge | https://www.mcgill.ca/oss/node/11574 ; ScienceAlert |
| C2 | Insulating gloves block it | ScienceAlert ; Gear Patrol |
| C3 | Conductive thread in touchscreen gloves | Scienceline (NYU) ; Gear Patrol |

Nuance: thin latex/nitrile gloves can work; resistive screens work with gloves (not stated, keeps it simple, "aam ooni dastaana" said).
No photos.
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '📱', anim: 'shake' }, hero2: { emoji: '⚡', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'night', hero: { emoji: '📱', anim: 'pulse' }, labels: [{ text: 'CAPACITIVE SCREEN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KAANCH PE BIJLI KA JAAL', at: 's2+0.3', y: 560, size: 70 } },
  3: { bg: 'night', hero: { emoji: '☝️', anim: 'pulse' }, labels: [{ text: 'UNGLI = BIJLI KI SUCHAALAK', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'THODA CHARGE KHEENCHA!', at: 's2+0.3', y: 560, size: 72 } },
  4: { bg: 'night', hero: { emoji: '🧤', anim: 'shake' }, labels: [{ text: 'OONI DASTAANA = ROK', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'UNGLI GAAYAB!', at: 's2+0.3', y: 560, size: 90 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🧵', anim: 'bob' }, labels: [{ text: 'TOUCHSCREEN DASTAANE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'BIJLI WALA DHAAGA!', at: 's2+0.3', y: 560, size: 80 } },
  6: { bg: 'night', hero: { emoji: '📱', anim: 'pulse' }, labels: [{ text: 'PHONE CHHOONA NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'TUMHE MEHSOOS KARTA HAI!', at: 's2+0.3', size: 64 } },
  7: { cta: true },
};""",
 avoid=["'all gloves block' (thin medical gloves can work)"],
 verify_note="Capacitive field + conductive finger (McGill OSS, ScienceAlert); insulating gloves block (ScienceAlert, Gear Patrol); conductive thread (Scienceline, Gear Patrol).",
 caption="Tumhaara phone tumhaara chhoona nahi, tumhaari ungli ki bijli mehsoos karta hai! Isiliye dastaane nahi chalte 📱🧤\n\nZyaadatar phone ki screen kaanch pe bahut halka bijli ka jaal phailaaye rakhti hai. Ungli bijli ki suchaalak hai, chhoote hi thoda charge kheench leti hai aur phone dekh leta hai theek kahaan. Aam ooni dastaana bijli rok deta hai, toh phone ke liye ungli wahaan hai hi nahi! Touchscreen dastaanon mein bijli waala dhaaga buna hota hai.\n\nSources: McGill Office for Science and Society, ScienceAlert, Scienceline (NYU), Gear Patrol.\n\nComment karo: sardi mein phone kaise chalaate ho? 👇",
 yt_title="Touchscreen Dastaane Pehen Ke Kyun Nahi Chalti? 📱🧤 | Kya Baat Facts #Shorts",
 comment="Sardi mein phone kaise chalaate ho? 👇",
 tags=["#KyaBaatFacts", "#TechKaJaadu", "#Touchscreen", "#Tech", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "PHONE KO CHHOOTE HO?", "stamp": "NAHI, BIJLI SE!", "line": "Why touchscreens ignore gloves", "badge": "TECH KA JAADU", "art_shift": 0},
 score_prompt="Sleek, electric tech underscore: crisp static crackles, pulsing synth grid and tap-like percussion, a mysterious build, a sparkling 'zap' lift at the 'your finger simply isn't there' reveal around 30 seconds, upbeat for the loop. No vocals.",
 hooks=[{"hi": "[excited] तुम्हारा फ़ोन, तुम्हारी उंगली की बिजली महसूस करता है!", "en": "Your phone feels the electricity in your finger!", "card": ["PHONE KO CHHOOTE HO?", "NAHI, BIJLI SE!"]},
        {"hi": "[curious] दस्ताने पहनकर फ़ोन क्यों नहीं चलता?", "en": "Why don't phones work with gloves?", "card": ["DASTAANE + PHONE", "= ✗ KYUN?"]}])
