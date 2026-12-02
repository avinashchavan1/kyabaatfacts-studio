import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R045", title="Mangal laal kyun hai? Us par zang lagi hai!", category="Antriksh",
 shots=[
  {"en": "Mars is called the Red Planet... but that red is actually rust! Yes, the same rust you see on old iron.",
   "units": ["[excited] मंगल को लाल ग्रह कहते हैं... पर उसका लाल रंग, असल में ज़ंग है!", "[playfully] हाँ, वही ज़ंग जो पुराने लोहे पे लगता है."],
   "card": [["MANGAL LAAL KYUN?", None], ["ZANG LAGI HAI!", "#FF4B3E"]]},
  {"en": "Mars's rocks have a lot of iron. Billions of years ago that iron reacted with water and air... and became iron oxide, that is, rust.",
   "units": ["[curious] मंगल की चट्टानों में बहुत सारा लोहा है.", "[serious] अरबों साल पहले ये लोहा पानी और हवा के साथ मिला... और बन गया आयरन ऑक्साइड, यानी ज़ंग."],
   "cite": "NASA · ESA"},
  {"en": "Then the winds ground that rust into fine dust and spread it over the whole planet. Huge dust storms still blow there today.",
   "units": ["[amazed] फिर हवाओं ने इस ज़ंग को बारीक धूल बना दिया, और पूरे ग्रह पे फैला दिया.", "[excited] आज भी वहाँ बड़ी-बड़ी धूल की आँधियाँ चलती हैं!"],
   "cite": "ESA · NASA"},
  {"en": "And the best part? In 2013 NASA's Curiosity rover drilled into a rock... and grey powder came out! Mars's red is just the dust on top. Kya baat hai!",
   "units": ["[curious] और मज़े की बात? 2013 में NASA के Curiosity rover ने एक चट्टान में छेद किया...", "[amazed] और अंदर से निकला... ग्रे पाउडर! यानी मंगल का लाल रंग, बस ऊपर की धूल है!", "क्या बात है!"],
   "cite": "NASA JPL (John Klein drill, Feb 2013)", "reveal": True},
  {"en": "Which rust exactly? A 2025 study says it may be ferrihydrite, which forms in cool water. A sign that Mars once had water!",
   "units": ["[curious] कौन सा ज़ंग? 2025 की एक स्टडी कहती है, शायद फ़ेरीहाइड्राइट... जो ठंडे पानी में बनता है.", "[excited] यानी कभी मंगल पे पानी था!"],
   "cite": "NASA (2025 study, Nature Communications)"},
  {"en": "So next time you see red Mars shining at night... remember, the whole planet is wearing a blanket of rust!",
   "units": ["[playfully] तो अगली बार रात में लाल चमकता मंगल दिखे...", "[excited] याद रखना, पूरा ग्रह ज़ंग की चादर ओढ़े बैठा है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Mars looks red because of iron oxide (rust) in its dust and soil", "ref": "NASA; ESA", "sources": ["https://www.nasa.gov/solar-system/nasa-new-study-on-why-mars-is-red-supports-potentially-habitable-past", "https://www.esa.int/ESA_Multimedia/Images/2025/02/Why_is_Mars_red"]},
  {"claim": "Iron in Martian rocks reacted with water, or water and oxygen, forming iron oxide; over billions of years it broke down into dust spread by winds; dust storms still occur", "ref": "ESA; NASA", "sources": ["https://www.esa.int/ESA_Multimedia/Images/2025/02/Why_is_Mars_red", "https://www.jpl.nasa.gov/news/nasa-new-study-on-why-mars-is-red-supports-potentially-habitable-past/"]},
  {"claim": "In Feb 2013 Curiosity drilled the John Klein rock (Gale Crater); the powder was grey, not red, because the red is a surface layer of oxidised dust", "ref": "NASA JPL; Space.com", "sources": ["https://www.jpl.nasa.gov/images/pia16726-curiosity-first-sample-drilling/", "https://www.space.com/19932-mars-color-gray-curiosity-rover.html"]},
  {"claim": "A 2025 study (partly NASA-funded) suggests the dust's rust is ferrihydrite, which forms with cool water, pointing to a wetter past", "ref": "NASA; ESA", "sources": ["https://www.nasa.gov/solar-system/nasa-new-study-on-why-mars-is-red-supports-potentially-habitable-past"]}],
 research="""# R045 · Mangal laal kyun hai? Us par zang lagi hai! (Antriksh)

Replaces the planned "Suraj ki roshni 8 minute purani" (already covered by R035). Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Red = iron oxide (rust) in dust/soil | https://www.nasa.gov/solar-system/nasa-new-study-on-why-mars-is-red-supports-potentially-habitable-past ; https://www.esa.int/ESA_Multimedia/Images/2025/02/Why_is_Mars_red |
| C2 | Iron + water/oxygen → iron oxide; winds made it dust over billions of years; dust storms today | ESA ; NASA JPL |
| C3 | Curiosity, Feb 2013, John Klein: grey powder under red dust (one site; say "a rock", not "all of Mars") | https://www.jpl.nasa.gov/images/pia16726-curiosity-first-sample-drilling/ ; https://www.space.com/19932-mars-color-gray-curiosity-rover.html |
| C4 | 2025 study: ferrihydrite (forms in cool water), not dry hematite, best matches; framed as "may be" | NASA 2025 release ; ESA |

## Proof photos (NASA, public domain)
- `globe` (shot 3): Global Color Views of Mars, PIA00407.
- `drill` (shot 4): Curiosity's first drill hole at John Klein, PIA16726.
""",
 vis_js="""const VIS = {
  1: { bg: 'space', hero: { emoji: '🔴', anim: 'pulse' }, hero2: { emoji: '🔩', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'space', hero: { emoji: '🪨', anim: 'bob' }, labels: [{ text: 'CHATTAANON MEIN LOHA', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['LOHA', '+ PAANI + HAWA', '= ZANG (IRON OXIDE)'], at: 's2+0.2', gap: 1.1, y: 560 } },
  3: { bg: 'space', proof: { key: 'globe', at: 0.4, len: 's2+1.0', label: 'ASLI · MANGAL KI PHOTO', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.3,
         notes: [{ x: 0.5, y: 0.5, r: 0.2, at: 1.2, text: 'POORA GRAH DHOOL SE DHAKA', tx: 0.5, ty: 0.1 }] },
       hero: { emoji: '🌪️', anim: 'shake' }, stamp: { text: 'DHOOL KI AANDHIYAAN!', at: 's2+1.1', y: 560, size: 72 } },
  4: { bg: 'space', hero: { emoji: '🤖', anim: 'bob' }, labels: [{ text: 'CURIOSITY ROVER · 2013', at: 0.2, until: 's2', fill: KB.Y }],
       proof: { key: 'drill', at: 's2', len: 4.0, label: 'ASLI · CURIOSITY KA CHHED', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.6,
         notes: [{ x: 0.5, y: 0.5, r: 0.1, at: 1.0, text: 'ANDAR GREY!', tx: 0.5, ty: 0.12 }] },
       stamp: { text: 'LAAL BAS UPAR KI DHOOL!', at: 's3-0.6', y: 520, size: 62 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '💧', anim: 'bob' }, labels: [{ text: '2025 STUDY', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KABHI PAANI THA!', at: 's2+0.3', y: 560, size: 74 } },
  6: { bg: 'night', hero: { emoji: '🔴', anim: 'pulse' }, labels: [{ text: 'RAAT KA LAAL MANGAL', at: 0.2, until: 's2' }],
       stamp: { text: 'ZANG KI CHAADAR!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"globe": "proof_globe.jpg", "drill": "proof_drill.jpg"},
 avoid=["saying all of Mars is grey underneath (one drill site)", "stating ferrihydrite as settled fact"],
 verify_note="Red = iron oxide dust (NASA, ESA); grey drill powder at John Klein, Feb 2013 (JPL); ferrihydrite = 2025 study, framed as 'may be'.",
 caption="Mangal laal kyun hai? Kyunki us par zang lagi hai! Haan, wahi zang jo purane lohe pe lagta hai 🔴🔩\n\n🪨 Mangal ki chattaanon ka loha arabon saal pehle paani aur hawa se milkar iron oxide ban gaya. Hawaon ne use dhool bana ke poore grah pe phaila diya. Aur 2013 mein Curiosity rover ne chattaan mein chhed kiya: andar se nikla grey powder! 2025 ki ek study kehti hai yeh zang shayad thande paani mein bana tha.\n\nSources: NASA, NASA JPL, ESA, Space.com.\nPhotos: NASA (public domain).\n\nComment karo: Mangal pe jaane ka mauka mile toh jaoge? 👇",
 yt_title="Mangal Laal Kyun Hai? Us Par Zang Lagi Hai! 🔴 | Kya Baat Facts #Shorts",
 comment="Mangal pe jaoge? 👇",
 tags=["#KyaBaatFacts", "#Antriksh", "#Mars", "#Space", "#NASA", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "MANGAL LAAL KYUN?", "stamp": "ZANG LAGI HAI!", "line": "Why Mars is red: rust", "badge": "ANTRIKSH", "art_shift": 0},
 score_prompt="Spacey, curious underscore: deep synth pads and a ticking pulse like a rover exploring, light tension through the setup, a bright cosmic lift at the 'grey powder' reveal around 30 seconds, ending with playful energy for the loop. No vocals.",
 hooks=[{"hi": "[excited] मंगल को लाल ग्रह कहते हैं... पर उसका लाल रंग, असल में ज़ंग है!", "en": "Mars's red is actually rust!", "card": ["MANGAL LAAL KYUN?", "ZANG LAGI HAI!"]},
        {"hi": "[curious] मंगल अंदर से लाल नहीं है... ये NASA ने छेद करके देखा!", "en": "Mars isn't red inside. NASA drilled to check!", "card": ["MANGAL ANDAR SE", "LAAL NAHI!"]}])
