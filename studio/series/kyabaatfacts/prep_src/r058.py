import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R058", title="GPS ko sahi chalne ke liye Einstein ki theory chahiye!", category="Tech Ka Jaadu",
 shots=[
  {"en": "Without Einstein, your phone's GPS would be off by about 10 km... in just one day!",
   "units": ["[excited] आइंस्टीन के बिना, तुम्हारे फ़ोन का GPS...", "[amazed] बस एक दिन में, करीब दस किलोमीटर ग़लत हो जाता!"],
   "card": [["EINSTEIN KE BINA GPS?", None], ["ROZ 10 KM GALAT!", "#FF4B3E"]]},
  {"en": "GPS satellites circle about 20,000 km above us, carrying super-accurate atomic clocks. Your phone works out where you are from the timing of their signals.",
   "units": ["[curious] GPS सैटेलाइट, हमसे करीब बीस हज़ार किलोमीटर ऊपर घूमते हैं, और उनमें होती हैं बहुत सटीक atomic घड़ियाँ.", "[playfully] तुम्हारा फ़ोन, उनके सिग्नल के टाइम से, तुम्हारी जगह निकालता है."],
   "cite": "GPS.gov · Ohio State University"},
  {"en": "Einstein said: a fast-moving clock runs slow, about 7 microseconds a day... but a clock in weaker gravity runs fast, about 45 microseconds a day!",
   "units": ["[curious] आइंस्टीन ने कहा: तेज़ चलती घड़ी धीमी चलती है, रोज़ करीब सात माइक्रोसेकंड...", "[amazed] पर कम gravity में घड़ी तेज़ चलती है, रोज़ करीब पैंतालीस माइक्रोसेकंड!"],
   "cite": "Ohio State University (Prof. Richard Pogge)"},
  {"en": "Net result: the satellite clock gains about 38 microseconds a day. Sounds like nothing... but uncorrected, your location would drift about 10 km every day! Kya baat hai!",
   "units": ["[curious] कुल मिलाकर, सैटेलाइट की घड़ी रोज़ करीब अड़तीस माइक्रोसेकंड आगे. सुनने में कुछ भी नहीं...", "[amazed] पर बिना सुधार के, तुम्हारी लोकेशन रोज़ करीब दस किलोमीटर खिसक जाती!", "क्या बात है!"],
   "cite": "Ohio State University (Prof. Richard Pogge)", "reveal": True},
  {"en": "That's why engineers correct for relativity: the satellite clocks are tuned slightly slower before launch.",
   "units": ["[serious] इसीलिए इंजीनियर रिलेटिविटी का सुधार करते हैं...", "[excited] सैटेलाइट की घड़ियों को, लॉन्च से पहले ही थोड़ा धीमा सेट किया जाता है!"],
   "cite": "Ohio State University · Penn State (GEOG 862)"},
  {"en": "So next time you open a map... say thank you, Einstein!",
   "units": ["[playfully] तो अगली बार मैप खोलो...", "[excited] तो बोलना, थैंक यू आइंस्टीन!"]},
  {"cta": True}],
 claims=[
  {"claim": "GPS satellites orbit at about 20,200 km and carry atomic clocks; receivers find position from signal timing", "ref": "GPS.gov; Ohio State University", "sources": ["https://www.gps.gov/systems/gps/space/", "https://www.astronomy.ohio-state.edu/pogge.1/Ast162/Unit5/gps"]},
  {"claim": "Special relativity: satellite clocks fall behind by ~7 µs/day; general relativity: they gain ~45 µs/day; net ~38 µs/day faster", "ref": "Ohio State University (Pogge)", "sources": ["https://www.astronomy.ohio-state.edu/pogge.1/Ast162/Unit5/gps"]},
  {"claim": "Uncorrected, position errors would accumulate at about 10 km per day", "ref": "Ohio State University (Pogge)", "sources": ["https://www.astronomy.ohio-state.edu/pogge.1/Ast162/Unit5/gps"]},
  {"claim": "The satellite clocks' frequency is offset (set slightly slow) before launch to compensate", "ref": "Ohio State University; Penn State GEOG 862", "sources": ["https://www.astronomy.ohio-state.edu/pogge.1/Ast162/Unit5/gps", "https://courses.ems.psu.edu/geog862/book/export/html/1714"]}],
 research="""# R058 · GPS ko sahi chalne ke liye Einstein ki theory chahiye! (Tech Ka Jaadu)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | ~20,200 km orbit, atomic clocks, timing → position | https://www.gps.gov/systems/gps/space/ ; https://www.astronomy.ohio-state.edu/pogge.1/Ast162/Unit5/gps |
| C2 | SR −7 µs/day, GR +45 µs/day, net +38 µs/day | Ohio State (Pogge) ; arXiv gr-qc/9504017 (~38,000 ns/day) |
| C3 | ~10 km/day error if uncorrected (38 µs × c ≈ 11.4 km) | Ohio State |
| C4 | Clocks offset before launch | Ohio State ; https://courses.ems.psu.edu/geog862/book/export/html/1714 |

No photos (no openly licensed GPS-satellite photo found on NASA's library); emoji + counters.
""",
 vis_js="""const VIS = {
  1: { bg: 'space', hero: { emoji: '📱', anim: 'shake' }, hero2: { emoji: '🗺️', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'space', hero: { emoji: '🛰️', anim: 'fly' }, counter: { to: 20000, unit: 'KM UPAR', at: 0.5, dur: 1.4, y: 470, until: 's2', col: KB.Y },
       hero2: { emoji: '⏱️', at: 's2-1', anim: 'pulse' }, stamp: { text: 'SIGNAL KA TIME = TUMHARI JAGAH', at: 's2+0.3', y: 560, size: 54 } },
  3: { bg: 'space', hero: { emoji: '🧑‍🔬', anim: 'bob' },
       list: { items: ['TEZ RAFTAAR → −7 µs / DIN', 'KAM GRAVITY → +45 µs / DIN'], at: 0.6, gap: 3.0, y: 420 } },
  4: { bg: 'space', hero: { emoji: '⏰', anim: 'shake' }, big: { text: '+38 µs / DIN', at: 0.4, until: 's2', y: 520, size: 100, col: KB.Y, stroke: 10 },
       stamp: { text: 'ROZ ~10 KM GALAT!', at: 's2+0.3', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🛠️', anim: 'shake' }, labels: [{ text: 'RELATIVITY KA SUDHAAR', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'LAUNCH SE PEHLE DHEEMA SET!', at: 's2+0.3', y: 560, size: 60 } },
  6: { bg: 'space', hero: { emoji: '🗺️', anim: 'bob' }, labels: [{ text: 'AGLI BAAR MAP KHOLO...', at: 0.2, until: 's2' }],
       stamp: { text: 'THANK YOU, EINSTEIN!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 avoid=["claiming phones themselves correct relativity", "seconds instead of microseconds"],
 verify_note="−7 µs (SR), +45 µs (GR), net +38 µs/day, ~10 km/day error; clocks offset before launch (Ohio State/Pogge, Penn State); ~20,200 km orbit (GPS.gov).",
 caption="Einstein ke bina tumhara GPS roz ~10 km galat ho jaata! 📱🛰️\n\nGPS satellite ~20,000 km upar atomic ghadiyon ke saath ghoomte hain. Einstein ke hisaab se tez raftaar se ghadi roz ~7 microsecond dheemi, aur kam gravity se ~45 microsecond tez chalti hai. Kul: roz ~38 microsecond aage! Bina sudhaar ke location roz ~10 km khisak jaati. Isliye satellite ki ghadiyan launch se pehle hi thodi dheemi set hoti hain.\n\nSources: Ohio State University, GPS.gov, Penn State.\n\nComment karo: Einstein ki kaun si baat sabse mazedaar lagi? 👇",
 yt_title="Einstein Ke Bina GPS Roz 10 KM Galat! 🛰️ | Kya Baat Facts #Shorts",
 comment="Einstein ki mazedaar baat? 👇",
 tags=["#KyaBaatFacts", "#TechKaJaadu", "#GPS", "#Einstein", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "EINSTEIN KE BINA GPS?", "stamp": "ROZ 10 KM GALAT!", "line": "Why GPS needs relativity", "badge": "TECH KA JAADU", "art_shift": 0},
 score_prompt="Sleek, techy science underscore: pulsing synth bass, precise clock-tick percussion and satellite-ping sounds, building tension through the clock maths, a big bright lift at the '10 km every day' reveal around 30 seconds, upbeat for the loop. No vocals.",
 hooks=[{"hi": "[excited] आइंस्टीन के बिना, तुम्हारा GPS रोज़ दस किलोमीटर ग़लत हो जाता!", "en": "Without Einstein, GPS would be 10 km off daily!", "card": ["EINSTEIN KE BINA GPS?", "ROZ 10 KM GALAT!"]},
        {"hi": "[amazed] अंतरिक्ष में घड़ियाँ, धरती से तेज़ चलती हैं... सच में!", "en": "Clocks in space really run faster!", "card": ["SPACE MEIN GHADI", "TEZ CHALTI HAI!"]}])
