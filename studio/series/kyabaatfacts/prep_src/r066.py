import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R066", title="Namaste ka asli matlab kya hai?", category="Shabdon Ki Kahani",
 shots=[
  {"en": "Namaste doesn't just mean 'hello'... it literally means 'I bow to you'!",
   "units": ["[excited] नमस्ते का मतलब, सिर्फ़ 'हेलो' नहीं है...", "[amazed] इसका असली मतलब है, 'आपको प्रणाम... मैं आपके आगे झुकता हूँ'!"],
   "card": [["NAMASTE = HELLO?", None], ["NAHI: 'AAPKO PRANAAM!'", "#FF4B3E"]]},
  {"en": "It's Sanskrit: 'namah' means a bow, and 'te' means to you. Namaste: a bow to you!",
   "units": ["[curious] ये संस्कृत है: 'नमः' यानी झुकना, प्रणाम... और 'ते' यानी आपको.", "[playfully] नमः प्लस ते... नमस्ते! आपको प्रणाम!"],
   "cite": "Kripalu (Sanskrit greetings) · Yoga Journal"},
  {"en": "And the folded-hands gesture has a name too: Anjali Mudra. 'Anj' means to honour.",
   "units": ["[curious] और हाथ जोड़ने वाले इशारे का भी नाम है: अंजलि मुद्रा.", "[excited] 'अंज' यानी सम्मान करना!"],
   "cite": "Art of Living · Kripalu"},
  {"en": "In 2020, when coronavirus spread, world leaders stopped shaking hands and started doing namaste: Prince Charles, and Trump with Ireland's PM! Kya baat hai!",
   "units": ["[curious] दो हज़ार बीस में कोरोना फैला, तो दुनिया के बड़े नेता हाथ मिलाने की जगह, नमस्ते करने लगे...", "[amazed] प्रिंस चार्ल्स, और ट्रंप, आयरलैंड के प्रधानमंत्री के साथ!", "क्या बात है!"],
   "cite": "VOA · PBS NewsHour", "reveal": True},
  {"en": "No touching, not even words needed: just fold your hands, and respect is shown.",
   "units": ["[playfully] ना छूना, ना कुछ बोलना ज़रूरी...", "[excited] बस हाथ जोड़ो, और सम्मान हो गया!"],
   "cite": "Kripalu"},
  {"en": "So next time you say namaste... remember, you're saying 'I bow to you'!",
   "units": ["[playfully] तो अगली बार नमस्ते करो...", "[excited] याद रखना, तुम कह रहे हो, 'आपको प्रणाम'!"]},
  {"cta": True}],
 claims=[
  {"claim": "Namaste is Sanskrit: namah (bow) + te (to you), 'bow to you'", "ref": "Kripalu; Yoga Journal", "sources": ["https://kripalu.org/resources/sanskrit-greetings-what-we-re-saying-when-we-say-namaste", "https://www.yogajournal.com/practice/beginners/the-meaning-of-namaste"]},
  {"claim": "The folded-hands gesture is Anjali Mudra; 'anj' means to honour or celebrate; the gesture can replace the spoken word", "ref": "Art of Living; Kripalu", "sources": ["https://www.artofliving.org/in-en/yoga/yoga-poses/anjali-mudra", "https://kripalu.org/resources/sanskrit-greetings-what-we-re-saying-when-we-say-namaste"]},
  {"claim": "In March 2020, amid COVID-19, leaders such as Prince Charles (9 Mar) and Donald Trump with Irish PM Leo Varadkar (12 Mar) greeted with namaste instead of handshakes", "ref": "VOA; PBS NewsHour", "sources": ["https://www.voanews.com/science-health/coronavirus-outbreak/will-indias-namaste-greeting-go-global-amid-coronavirus", "https://www.pbs.org/newshour/world/watch-trump-and-irish-prime-minister-address-coronavirus-outbreak-concerns"]}],
 research="""# R066 · Namaste ka asli matlab kya hai? (Shabdon Ki Kahani)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | namah + te = "bow to you" | https://kripalu.org/resources/sanskrit-greetings-what-we-re-saying-when-we-say-namaste ; Yoga Journal |
| C2 | Anjali Mudra; anj = honour; gesture can replace the word | https://www.artofliving.org/in-en/yoga/yoga-poses/anjali-mudra ; Kripalu |
| C3 | March 2020: Prince Charles (9 Mar), Trump + Varadkar (12 Mar) used namaste | VOA ; PBS NewsHour |

Skipped: "pressure points / health benefits" claims (unsupported); Macron and Netanyahu examples (weaker sourcing).

## Proof photo: TODO `hands` (shot 3): hands folded in namaste (no face).
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🙏', anim: 'pulse' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '📜', anim: 'bob' }, big: { text: 'NAMAH + TE', at: 0.4, until: 's2', y: 520, size: 104, col: KB.RED },
       stamp: { text: '= AAPKO PRANAAM!', at: 's2+0.6', y: 560, size: 80 } },
  3: { bg: 'yellow', proof: { key: 'hands', at: 0.4, len: 's2+0.6', label: 'ANJALI MUDRA', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🙏', anim: 'pulse' }, labels: [{ text: "'ANJ' = SAMMAAN", at: 's2', fill: KB.Y }] },
  4: { bg: 'sky', hero: { emoji: '🦠', anim: 'shake' }, labels: [{ text: '2020 · CORONA', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🙏', at: 's2', anim: 'pulse' }, stamp: { text: 'HANDSHAKE NAHI, NAMASTE!', at: 's2+0.3', y: 560, size: 64 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🤝', anim: 'shake' }, hero2: { emoji: '🙏', at: 's2', anim: 'pulse' }, labels: [{ text: 'NA CHHOONA, NA BOLNA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'BAS HAATH JODO!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'yellow', hero: { emoji: '🙏', anim: 'pulse' }, labels: [{ text: 'AGLI BAAR NAMASTE KARO...', at: 0.2, until: 's2' }],
       stamp: { text: "'AAPKO PRANAAM!'", at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"hands": "proof_hands.jpg"},
 avoid=["health/pressure-point claims", "photos of leaders (identifiable people)"],
 verify_note="namah + te = bow to you (Kripalu, Yoga Journal); Anjali Mudra, anj = honour (Art of Living, Kripalu); March 2020 leaders' namaste (VOA, PBS).",
 caption="Namaste ka matlab sirf 'hello' nahi, iska asli matlab hai 'aapko pranaam'! 🙏\n\nSanskrit mein 'namah' yaani jhukna, aur 'te' yaani aapko. Haath jodne ke ishaare ka naam hai Anjali Mudra ('anj' = sammaan). Aur 2020 mein corona aaya toh Prince Charles aur Trump jaise neta bhi haath milaane ki jagah namaste karne lage!\n\nSources: Kripalu, Yoga Journal, Art of Living, VOA, PBS NewsHour.\n\nComment karo: tum kaise greet karte ho? 👇",
 yt_title="Namaste Ka Asli Matlab Kya Hai? 🙏 | Kya Baat Facts #Shorts",
 comment="Tum kaise greet karte ho? 👇",
 tags=["#KyaBaatFacts", "#ShabdonKiKahani", "#Namaste", "#Sanskrit", "#Culture", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "NAMASTE = HELLO?", "stamp": "AAPKO PRANAAM!", "line": "What namaste really means", "badge": "SHABDON KI KAHANI", "art_shift": 0},
 score_prompt="Warm, graceful Indian underscore: soft tanpura drone, gentle santoor and bansuri, a calm respectful pulse, a bright global lift with light hand percussion at the 'world leaders did namaste' reveal around 30 seconds, warm for the loop. No vocals.",
 hooks=[{"hi": "[excited] नमस्ते का मतलब, सिर्फ़ 'हेलो' नहीं है!", "en": "Namaste doesn't just mean 'hello'!", "card": ["NAMASTE = HELLO?", "NAHI: 'AAPKO PRANAAM!'"]},
        {"hi": "[amazed] दो हज़ार बीस में, पूरी दुनिया ने नमस्ते सीख लिया!", "en": "In 2020 the whole world learned namaste!", "card": ["2020 MEIN DUNIYA NE", "NAMASTE SEEKHA!"]}])
