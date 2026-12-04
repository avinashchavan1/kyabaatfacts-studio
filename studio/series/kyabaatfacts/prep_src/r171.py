import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R171", title="Pi kabhi khatam kyun nahi hota?", category="Numbers Ka Jaadu",
 shots=[
  {"en": "Pi never ends! 3.14159... and it just keeps going! But why?",
   "units": ["[excited] Pi कभी ख़त्म नहीं होता!", "[excited] तीन point एक चार एक पाँच नौ... और ये चलता ही रहता है! [curious] पर क्यों?"],
   "card": [["PI KABHI", None], ["KHATAM NAHI HOTA!", "#FF4B3E"]]},
  {"en": "The distance around any circle is always about 3.14 times its width, its diameter. That number is Pi!",
   "units": ["[curious] किसी भी circle का घेरा, उसकी चौड़ाई, यानी diameter से, हमेशा क़रीब तीन point एक चार गुना होता है.", "[excited] यही नंबर है, Pi!"],
   "cite": "Wikipedia (Pi)"},
  {"en": "In school we write 22 over 7, but that's only close. Pi can't be written exactly as one whole number divided by another. It's an irrational number.",
   "units": ["[curious] स्कूल में हम, बाईस बटा सात लिखते हैं, पर वो सिर्फ़ क़रीब-क़रीब है.", "[serious] Pi को, किसी भी दो पूरे नंबरों के भाग से, बिल्कुल सही नहीं लिखा जा सकता. इसे कहते हैं, irrational number."],
   "cite": "Wikipedia (Pi) · Live Science"},
  {"en": "In 1768, Johann Lambert proved it. That's why Pi's digits never end, and never fall into a pattern that repeats forever! Kya baat hai!",
   "units": ["[curious] सत्रह सौ अड़सठ में, Johann Lambert ने, ये साबित कर दिया...", "[amazed] इसलिए Pi के digits, कभी ख़त्म नहीं होते, और कभी एक ही pattern में, बार-बार नहीं दोहराते!", "क्या बात है!"],
   "cite": "Wikipedia (Pi)", "reveal": True},
  {"en": "In 2025, computers worked out 314 trillion digits of Pi! But NASA uses only about 15 decimal places, even for navigating spacecraft!",
   "units": ["[excited] दो हज़ार पच्चीस में, कंप्यूटरों ने, Pi के, तीन सौ चौदह trillion digits निकाल दिए!", "[playfully] पर NASA, spacecraft का रास्ता तय करने के लिए भी, सिर्फ़ क़रीब पंद्रह decimal digits इस्तेमाल करता है!"],
   "cite": "Wikipedia (Chronology of π) · StorageReview · NASA JPL"},
  {"en": "So looking for the end of Pi? It will never end!",
   "units": ["[playfully] तो Pi का आख़िरी digit ढूँढ रहे हो?", "[excited] वो कभी ख़त्म नहीं होगा!"]},
  {"cta": True}],
 claims=[
  {"claim": "Pi is the ratio of a circle's circumference to its diameter, about 3.14159", "ref": "Wikipedia (Pi)", "sources": ["https://en.wikipedia.org/wiki/Pi", "https://www.livescience.com/physics-mathematics/mathematics/pi-has-been-calculated-to-trillions-of-digits-is-that-completely-irrational"]},
  {"claim": "Pi is irrational: it cannot be written exactly as a ratio of two integers; 22/7 is only an approximation; its decimal expansion never ends nor settles into a permanently repeating pattern", "ref": "Wikipedia (Pi); Live Science", "sources": ["https://en.wikipedia.org/wiki/Pi", "https://www.livescience.com/physics-mathematics/mathematics/pi-has-been-calculated-to-trillions-of-digits-is-that-completely-irrational"]},
  {"claim": "Johann Heinrich Lambert proved pi irrational in 1768", "ref": "Wikipedia (Pi)", "sources": ["https://en.wikipedia.org/wiki/Pi", "https://en.wikipedia.org/wiki/Proof_that_%CF%80_is_irrational"]},
  {"claim": "Record: 314 trillion digits of pi (StorageReview, announced late 2025)", "ref": "Wikipedia (Chronology of computation of π); StorageReview", "sources": ["https://en.wikipedia.org/wiki/Chronology_of_computation_of_%CF%80", "https://www.storagereview.com/review/storagereview-sets-new-pi-record-314-trillion-digits-on-a-dell-poweredge-r7725"]},
  {"claim": "NASA JPL uses about 15 decimal places of pi (3.141592653589793) for its highest-accuracy interplanetary navigation calculations", "ref": "NASA JPL; Wikipedia (Pi)", "sources": ["https://www.jpl.nasa.gov/edu/news/how-many-decimals-of-pi-do-we-really-need/", "https://en.wikipedia.org/wiki/Pi"]}],
 research="""# R171 · Pi kabhi khatam kyun nahi hota? (Numbers Ka Jaadu)

Researched 4 Dec 2026. Wikipedia fetched with curl (page read); Live Science, StorageReview and NASA JPL are blocked by this
session's network ("snippet only").

| # | Claim | Sources | Checked |
|---|---|---|---|
| C1 | Pi = circumference / diameter ≈ 3.14159 | https://en.wikipedia.org/wiki/Pi | page read |
| C2 | Irrational; 22/7 only approximates; digits never end, no permanent repeating pattern | Wikipedia Pi ; Live Science | page read ; snippet only |
| C3 | Lambert proved irrationality in 1768 | Wikipedia Pi | page read (some sources say 1761, when the proof was presented; Wikipedia gives 1768, used here) |
| C4 | 314 trillion digits, 23 Nov 2025 (Kevin O'Brien, Divyansh Jain, Brian Beeler / StorageReview) | https://en.wikipedia.org/wiki/Chronology_of_computation_of_%CF%80 ; StorageReview ; Guinness (June 2026) | Wikipedia page read ; others snippet only. No newer pi record found (search, Dec 2026). |
| C5 | NASA JPL uses ~15 decimals | NASA JPL Edu "How many decimals of pi do we really need?" ; Wikipedia: "hundreds of digits ... enough for all practical scientific computations" | JPL snippet only ; Wikipedia page read |

Notes: "transcendental" (Lindemann 1882) skipped for simplicity. "Normal number" (every digit pattern appears) is unproven: avoided.
## Proof photo: none (abstract maths); drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'space', hero: { emoji: '🥧', anim: 'spin' }, card: true, big: { text: '3.14159265358979...', at: 's2', y: 720, size: 64, col: KB.Y, stroke: 12 } },
  2: { bg: 'space', hero: { emoji: '⭕', anim: 'spin' }, labels: [{ text: 'GHERA ÷ DIAMETER', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'HAMESHA ~3.14 = PI!', at: 's2+0.1', y: 560, size: 80 } },
  3: { bg: 'night', hero: { emoji: '✏️', anim: 'bob' }, labels: [{ text: '22/7 = SIRF KAREEB', at: 0.2, until: 's2', fill: KB.W }],
       big: [{ text: '22/7 = 3.142857...', at: 0.8, until: 's2', y: 645, size: 54, col: KB.W, stroke: 12 }, { text: 'PI = 3.141592...', at: 1.6, until: 's2', y: 725, size: 54, col: KB.Y, stroke: 12 }],
       stamp: { text: 'IRRATIONAL NUMBER!', at: 's2+0.3', y: 560, size: 80 } },
  4: { bg: 'space', hero: { emoji: '📜', anim: 'bob' }, hero2: { emoji: '♾️', at: 's2', anim: 'pulse' }, labels: [{ text: '1768 · LAMBERT KA PROOF', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'NA KHATAM, NA REPEAT!', at: 's2+0.3', y: 560, size: 76 }, kya: 's3' },
  5: { bg: 'tech', hero: { emoji: '💻', anim: 'shake' }, hero2: { emoji: '🚀', at: 's2', anim: 'fly' },
       counter: { from: 0, to: 314, unit: 'TRILLION DIGITS', at: 0.5, dur: 1.4, y: 560, until: 's2', col: KB.Y },
       stamp: { text: 'NASA: SIRF ~15 DIGITS!', at: 's2+0.3', y: 560, size: 76 } },
  6: { bg: 'space', hero: { emoji: '♾️', anim: 'pulse' }, labels: [{ text: 'PI KA AAKHIRI DIGIT?', at: 0.2, until: 's2' }],
       stamp: { text: 'KABHI KHATAM NAHI!', at: 's2+0.3', size: 86 } },
  7: { cta: true },
};""",
 photos={}, avoid=["'pi contains every number pattern' (normality unproven)", "Lambert 1761 vs 1768 debate", "transcendence details"],
 verify_note="Pi = C/d; irrational, 22/7 approximation, digits never end or repeat (Wikipedia Pi, Live Science); Lambert 1768; 314 trillion digits Nov 2025 (Wikipedia chronology, StorageReview); NASA JPL ~15 decimals.",
 caption="Pi kabhi khatam nahi hota! 3.14159... aur yeh chalta hi rehta hai. Par kyun? 🥧\n\nKisi bhi circle ka ghera uske diameter se hamesha lagbhag 3.14 guna hota hai: yahi hai Pi. 22/7 sirf kareeb-kareeb hai. Pi ko do poore numbers ke bhaag se bilkul sahi nahi likh sakte: yeh irrational number hai (Lambert ne 1768 mein saabit kiya). Isliye iske digits na khatam hote, na repeat! 2025 mein computers ne 314 trillion digits nikaale, par NASA ko sirf lagbhag 15 chahiye.\n\nSources: Wikipedia (Pi, Chronology of computation of pi), Live Science, StorageReview, NASA JPL.\n\nComment karo: tumhe Pi ke kitne digits yaad hain? 👇",
 yt_title="Pi Kabhi Khatam Kyun Nahi Hota? 🥧♾️ | Kya Baat Facts #Shorts",
 comment="Tumhe Pi ke kitne digits yaad hain? 👇",
 tags=["#KyaBaatFacts", "#NumbersKaJaadu", "#Pi", "#Maths", "#PiDay", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "PI KABHI", "stamp": "KHATAM NAHI HOTA!", "line": "3.14159265...", "badge": "NUMBERS KA JAADU", "art_shift": 0},
 score_prompt="Infinite-numbers underscore: twinkling arpeggiated synths that keep cycling without resolving under the setup, a curious ticking build through the 22/7 and proof section, an expansive cosmic lift at the 'never ends, never repeats' reveal around 28 seconds, then a playful upbeat electronic groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] Pi कभी ख़त्म नहीं होता!", "en": "Pi never ends!", "card": ["PI KABHI", "KHATAM NAHI HOTA!"]},
        {"hi": "[curious] बाईस बटा सात, असली Pi नहीं है!", "en": "22/7 is not really Pi!", "card": ["22/7", "ASLI PI NAHI!"]}])
