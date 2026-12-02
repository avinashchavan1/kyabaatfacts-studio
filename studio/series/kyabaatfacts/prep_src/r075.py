import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R075", title="Saand laal rang se bhadakta hai? Myth!", category="Myth or Fact?", kind="M",
 shots=[
  {"en": "Does red make a bull angry? No! A bull can't even tell red apart properly!",
   "units": ["[excited] लाल रंग देखकर साँड भड़कता है? नहीं!", "[amazed] साँड को तो लाल रंग ठीक से दिखता भी नहीं!"],
   "card": [["SAAND + LAAL RANG?", None], ["MYTH!", "#FF4B3E"]]},
  {"en": "Cattle, including bulls, are dichromats: they see with only two kinds of colour cells. Red and green look much the same to them.",
   "units": ["[curious] साँड समेत सारे मवेशियों की आँखों में, बस दो तरह के रंग वाले सेल्स होते हैं.", "[playfully] उनके लिए लाल और हरा, लगभग एक जैसे दिखते हैं!"],
   "cite": "Live Science · West Texas A&M (Dr. Christopher Baird)"},
  {"en": "Then why does it charge? Because of movement! The cape waving in front of it is what triggers the charge.",
   "units": ["[curious] तो फिर हमला क्यों करता है?", "[excited] हरकत की वजह से! आँखों के सामने लहराता कपड़ा, उसे भड़काता है."],
   "cite": "Live Science · ScienceBlog"},
  {"en": "The show MythBusters tested it in 2007: the bull charged at the moving flag and left the still one alone... it even ignored a still person dressed in red! Kya baat hai!",
   "units": ["[curious] मिथबस्टर्स शो ने दो हज़ार सात में टेस्ट किया: साँड ने हिलते झंडे पे हमला किया, खड़े झंडे को छोड़ दिया...", "[amazed] और लाल कपड़े पहने चुपचाप खड़े आदमी को भी अनदेखा कर दिया!", "क्या बात है!"],
   "cite": "Live Science (MythBusters, 2007)", "reveal": True},
  {"en": "In fact, bulls charge the bigger pink-and-yellow cape used earlier in the fight just as fiercely.",
   "units": ["[serious] असल में, पहले इस्तेमाल होने वाले बड़े गुलाबी-पीले कपड़े पे भी...", "[excited] साँड उतने ही ग़ुस्से से दौड़ता है!"],
   "cite": "Live Science"},
  {"en": "So it's not the red... it's the waving that makes a bull charge!",
   "units": ["[playfully] तो लाल रंग नहीं...", "[excited] लहराता कपड़ा साँड को भड़काता है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Cattle (including bulls) are dichromats; they do not distinguish red from green well", "ref": "Live Science; West Texas A&M (Baird)", "sources": ["https://www.livescience.com/33700-bulls-charge-red.html", "https://wtamu.edu/~cbaird/sq/2012/12/12/what-is-it-about-red-that-makes-bulls-so-angry/"]},
  {"claim": "The movement of the cape, not its colour, triggers the charge", "ref": "Live Science; ScienceBlog", "sources": ["https://www.livescience.com/33700-bulls-charge-red.html", "https://scienceblog.com/m-bulls-arent-enraged-by-red-theyre-red-green-colour-blind-and-its-the-movement-of-the-cape-that-triggers-the-charge/"]},
  {"claim": "MythBusters (2007) found the bull charged the moving flag, not the stationary one, and ignored a motionless person in red", "ref": "Live Science", "sources": ["https://www.livescience.com/33700-bulls-charge-red.html"]},
  {"claim": "Bulls charge the larger capote (magenta/pink and yellow) with equal fury", "ref": "Live Science", "sources": ["https://www.livescience.com/33700-bulls-charge-red.html"]}],
 research="""# R075 · Saand laal rang se bhadakta hai? Myth! (Myth or Fact?)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Cattle are dichromats; red ≈ green to them | https://www.livescience.com/33700-bulls-charge-red.html ; https://wtamu.edu/~cbaird/sq/2012/12/12/what-is-it-about-red-that-makes-bulls-so-angry/ |
| C2 | Movement triggers the charge | Live Science ; ScienceBlog |
| C3 | MythBusters 2007: moving vs still flag; ignored a still person in red | Live Science |
| C4 | Equal fury at the capote | Live Science |

No photos: bullfight photos show people/cruelty; a plain bull photo isn't needed (emojis).
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🐂', anim: 'shake' }, hero2: { emoji: '🟥', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '👁️', anim: 'pulse' }, labels: [{ text: 'SIRF 2 TARAH KE RANG-SELLS', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['🟥 LAAL ≈ 🟩 HARA'], at: 's2+0.2', gap: 1, y: 420 } },
  3: { bg: 'yellow', hero: { emoji: '🚩', anim: 'shake' }, labels: [{ text: 'TOH HAMLA KYUN?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'HARKAT!', at: 's2+0.2', y: 560, size: 110 } },
  4: { bg: 'yellow', hero: { emoji: '📺', anim: 'pulse' }, labels: [{ text: 'MYTHBUSTERS · 2007', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🧍', at: 's2', anim: 'bob' }, stamp: { text: 'LAAL KAPDA? ANDEKHA!', at: 's2+0.3', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🌸', anim: 'shake' }, labels: [{ text: 'GULAABI-PEELA KAPDA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'UTNA HI GUSSA!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'yellow', hero: { emoji: '🐂', anim: 'shake' }, labels: [{ text: 'LAAL RANG NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'LEHRAATA KAPDA!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 avoid=["glorifying bullfighting", "bullfight photos"],
 verify_note="Dichromat cattle (Live Science, WTAMU Baird); movement triggers charge, MythBusters 2007, capote (Live Science, ScienceBlog).",
 caption="Laal rang dekhkar saand bhadakta hai? Nahi! Saand ko toh laal theek se dikhta bhi nahi 🐂🟥\n\nMaveshiyon ki aankhon mein bas do tarah ke rang-cells hote hain, unke liye laal aur hara lagbhag ek jaise. Asli wajah? Harkat! MythBusters ne 2007 mein test kiya: saand ne hilte jhande pe hamla kiya, khade jhande ko chhod diya, aur laal kapde mein chupchaap khade aadmi ko bhi andekha kar diya!\n\nSources: Live Science, West Texas A&M University, ScienceBlog.\n\nComment karo: aur kaun sa myth todein? 👇",
 yt_title="Saand Laal Rang Se Bhadakta Hai? MYTH! 🐂 | Kya Baat Facts #Shorts",
 comment="Agla myth kaun sa? 👇",
 tags=["#KyaBaatFacts", "#MythOrFact", "#Bull", "#Animals", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SAAND + LAAL RANG?", "stamp": "MYTH!", "line": "Bulls don't hate red", "badge": "MYTH OR FACT?", "art_shift": 0},
 score_prompt="Cheeky Spanish-flavoured myth-busting underscore: flamenco guitar strums and handclaps, a mock-dramatic build, a comic 'busted' sting and bright lift at the 'ignored the person in red' reveal around 30 seconds, playful for the loop. No vocals.",
 hooks=[{"hi": "[excited] लाल रंग देखकर साँड भड़कता है? नहीं!", "en": "Red makes bulls angry? No!", "card": ["SAAND + LAAL RANG?", "MYTH!"]},
        {"hi": "[amazed] साँड को लाल रंग ठीक से दिखता भी नहीं!", "en": "Bulls can't even see red properly!", "card": ["SAAND KO LAAL", "DIKHTA HI NAHI!"]}])
