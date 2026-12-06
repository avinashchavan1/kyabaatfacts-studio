import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R160", title="Hummingbird ulta bhi ud sakti hai", category="Jaanwaron Ki Duniya",
 shots=[
  {"en": "A hummingbird can fly backwards! Yes, in reverse!",
   "units": ["[excited] हमिंगबर्ड, उल्टा भी उड़ सकती है!", "[playfully] हाँ, बिल्कुल रिवर्स गियर में!"],
   "card": [["HUMMINGBIRD", None], ["ULTA UDTI HAI!", "#FF4B3E"]]},
  {"en": "It's tiny. The ruby-throated hummingbird weighs just about 3 grams. Its wings beat up to 80 times a second, and that hum gives the bird its name!",
   "units": ["[curious] ये बहुत छोटी है. रूबी-थ्रोटेड हमिंगबर्ड का वज़न, बस लगभग तीन ग्राम!", "[excited] इसके पंख, एक सेकंड में अस्सी बार तक फड़कते हैं, और उसी गुनगुनाहट से, इसका नाम पड़ा!"],
   "cite": "Wikipedia (Hummingbird, Ruby-throated hummingbird)"},
  {"en": "One tiny species, a woodstar, was measured at 99 wingbeats per second while hovering!",
   "units": ["[amazed] और एक छोटी प्रजाति, वुडस्टार, में तो हवा में रुकते वक़्त, एक सेकंड में निन्यानवे बार पंख फड़कते नापे गए!"],
   "cite": "Wikipedia (Hummingbird)"},
  {"en": "The secret: its wings join the body only at the shoulder, so they can turn almost 180 degrees. Forward, backward, or standing still in the air! Kya baat hai!",
   "units": ["[curious] राज़ ये है: इसके पंख, शरीर से बस कंधे पर जुड़े हैं, तो वो लगभग एक सौ अस्सी डिग्री घूम जाते हैं.", "[amazed] आगे, पीछे, या हवा में एक जगह रुककर!", "क्या बात है!"],
   "cite": "Wikipedia (Ruby-throated hummingbird)", "reveal": True},
  {"en": "Its wings trace a figure 8, and they lift on the way down and on the way up: about 75 percent down, 25 percent up. A lot like insects!",
   "units": ["[excited] इसके पंख, हवा में आठ का आकार बनाते हैं, और नीचे आते भी, ऊपर जाते भी, ताक़त देते हैं.", "[curious] करीब पचहत्तर परसेंट नीचे, पच्चीस परसेंट ऊपर. बिल्कुल कीड़ों जैसा!"],
   "cite": "Wikipedia (Hummingbird, Bird flight)"},
  {"en": "Bonus: its heart can beat up to 1,260 times a minute!",
   "units": ["[surprised] बोनस: इसका दिल, एक मिनट में, बारह सौ साठ बार तक धड़क सकता है!"],
   "cite": "Wikipedia (Hummingbird)"},
  {"en": "So when it's done drinking from a flower, no need to turn around... it just flies backwards!",
   "units": ["[playfully] तो फूल का रस पीकर, मुड़ने की ज़रूरत ही नहीं...", "[excited] बस, उल्टा उड़ जाती है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Ruby-throated hummingbird weighs about 2-6 g (males average 3.4 g); typical hummingbird wings beat up to ~80 times per second, and the humming sound gives them their name", "ref": "Wikipedia (Ruby-throated hummingbird); Wikipedia (Hummingbird)", "sources": ["https://en.wikipedia.org/wiki/Ruby-throated_hummingbird", "https://en.wikipedia.org/wiki/Hummingbird"]},
  {"claim": "Highest recorded hovering wingbeat rate: 99.1 per second in male woodstars (Chaetocercus)", "ref": "Wikipedia (Hummingbird)", "sources": ["https://en.wikipedia.org/wiki/Hummingbird", "https://en.wikipedia.org/wiki/Little_woodstar"]},
  {"claim": "Hummingbird wings connect to the body only at the shoulder joint and can rotate almost 180 degrees, allowing forward and backward flight and hovering, unique among birds", "ref": "Wikipedia (Ruby-throated hummingbird); Stanford Birds (Hovering Flight)", "sources": ["https://en.wikipedia.org/wiki/Ruby-throated_hummingbird", "https://web.stanford.edu/group/stanfordbirds/text/essays/Hovering_Flight.html"]},
  {"claim": "Wings trace a figure-8; about 75% of weight support on the downstroke and 25% on the upstroke, similar to insects", "ref": "Wikipedia (Hummingbird); Wikipedia (Bird flight)", "sources": ["https://en.wikipedia.org/wiki/Hummingbird", "https://en.wikipedia.org/wiki/Bird_flight"]},
  {"claim": "Hummingbird heart rate can reach 1,260 beats per minute (blue-throated hummingbird)", "ref": "Wikipedia (Hummingbird); Wikipedia (Ruby-throated hummingbird)", "sources": ["https://en.wikipedia.org/wiki/Hummingbird", "https://en.wikipedia.org/wiki/Ruby-throated_hummingbird"]}],
 research="""# R160 · Hummingbird ulta bhi ud sakti hai (Jaanwaron Ki Duniya)

Researched 4 Dec 2026. Wikipedia pages read through its API (Hummingbird, Ruby-throated hummingbird, Bird flight). Stanford Birds,
National Geographic and Nature news (Hedrick 2011 X-ray study) are refused by this environment's network proxy: "snippet only".

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Ruby-throated weighs 2-6 g (avg 3.4-3.8 g); wings up to ~80/s; named for the hum | Wikipedia (Ruby-throated hummingbird ; Hummingbird) | page read |
| C2 | Record 99.1 beats/s while hovering (male woodstars) | Wikipedia (Hummingbird, "Wingbeats" section and lead: little woodstar 99/s) | page read (one article, two sections; primary study not fetched) |
| C3 | Wings attach only at the shoulder, rotate ~180 degrees: forward + backward flight + hover, unique among birds | Wikipedia (Ruby-throated hummingbird) ; Wikipedia (Hummingbird: "flight in any direction") ; Stanford Birds essay ("extremely mobile shoulder joint") | page read (Wikipedia); Stanford snippet only |
| C4 | Figure-8 stroke, 75% lift down / 25% up, insect-like | Wikipedia (Hummingbird) ; Wikipedia (Bird flight) | page read |
| C5 | Heart rate up to 1,260 bpm | Wikipedia (Hummingbird ; Ruby-throated hummingbird) | page read |

Not used: "the ONLY bird that can fly backwards" as an absolute (low-quality listicles; Wikipedia says the combination of
forward/backward/hover is "unique among birds", which is what the narration implies). Hedrick's 2011 wrist-twist finding (snippet only)
left out to keep the shoulder explanation simple.
## Proof photos: Commons "Hovering Hummingbird (14900025010).jpg" (USFWS Mountain-Prairie, public domain), shot 2; "Hummingbird and Chuparosa (52386819328).jpg" (Joshua Tree National Park, public domain), shot 4.
""",
 vis_js="""const VIS = {
  1: { bg: 'jungle', hero: { emoji: '🐦', anim: 'fly' }, hero2: { emoji: '⏪', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'jungle', proof: { key: 'hover', at: 0.3, len: 's2+0.2', label: 'ASLI · HUMMINGBIRD', credit: 'USFWS Mountain-Prairie · Wikimedia · Public domain', focus: [0.62, 0.35], zoom: 1.4, notes: [{ x: 0.62, y: 0.32, r: 0.15, at: 1.2, text: 'SIRF ~3 GRAM!', tx: 0.45, ty: 0.75 }] },
       hero: { emoji: '🪶', anim: 'bob' }, counter: { from: 0, to: 80, unit: 'BAAR / SECOND', at: 's2+0.4', y: 640, size: 96, col: KB.Y } },
  3: { bg: 'jungle', hero: { emoji: '🐦', anim: 'shake' }, labels: [{ text: 'WOODSTAR', at: 0.2, fill: KB.Y }],
       counter: { from: 0, to: 99, unit: 'BAAR / SECOND!', at: 1.0, y: 680, size: 96, col: KB.Y } },
  4: { bg: 'jungle', proof: { key: 'wings', at: 0.3, len: 's2', label: 'ASLI · PANKH KA KAMAAL', credit: 'Joshua Tree National Park · Wikimedia · Public domain', focus: [0.74, 0.48], zoom: 1.7, notes: [{ x: 0.73, y: 0.5, r: 0.1, at: 1.4, text: 'KANDHE SE GHOOMTE PANKH', tx: 0.45, ty: 0.8 }] },
       hero: ['⬆️', '⏸️', '⬇️'], stamp: { text: 'AAGE · PEECHE · RUKO!', at: 's2+0.2', y: 560, size: 72 }, kya: 's3' },
  5: { bg: 'jungle', hero: { emoji: '♾️', anim: 'spin' }, labels: [{ text: 'HAWA MEIN 8 KA AAKAAR', at: 0.2, until: 's2', fill: KB.Y }],
       compare: { a: ['NEECHE', 75], b: ['UPAR', 25], at: 's2+0.2', unit: '%', y: 500 } },
  6: { bg: 'jungle', hero: { emoji: '❤️', anim: 'pulse' }, counter: { from: 0, to: 1260, unit: 'DHADKAN / MINUTE', at: 0.8, y: 620, size: 90, col: KB.Y } },
  7: { bg: 'jungle', hero: { emoji: '🌺', anim: 'bob' }, hero2: { emoji: '🐦', at: 's2', anim: 'fly' }, labels: [{ text: 'MUDNA? ZAROORAT NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'BAS ULTA UD JAAO!', at: 's2+0.3', size: 84 } },
  8: { cta: true },
};""",
 photos={"hover": "proof_hover.jpg", "wings": "proof_wings.jpg"},
 media=[{"file": "src/proof_hover.jpg", "what": "A hummingbird hovering in mid-air (USFWS)", "source": "https://commons.wikimedia.org/w/index.php?curid=47153908", "license": "Public domain", "credit": "USFWS Mountain-Prairie / Wikimedia Commons", "shot": 2}, {"file": "src/proof_wings.jpg", "what": "A hummingbird at a chuparosa flower, wings spread (Joshua Tree National Park)", "source": "https://commons.wikimedia.org/w/index.php?curid=161463786", "license": "Public domain", "credit": "Joshua Tree National Park / Wikimedia Commons", "shot": 4}],
 avoid=["'the only bird that can fly backwards' as an absolute", "exact wing angle beyond 'almost 180 degrees'"],
 verify_note="~3 g, up to 80 beats/s, record 99/s, shoulder-only wing joint rotating ~180 degrees (forward/backward/hover), figure-8 75/25 lift, 1,260 bpm heart (Wikipedia read; Stanford snippet).",
 caption="Hummingbird ulta bhi ud sakti hai! Haan, bilkul reverse gear mein 🐦\n\nRuby-throated hummingbird ka wazan bas lagbhag 3 gram! Pankh ek second mein 80 baar tak phadakte hain (woodstar mein 99 baar tak naape gaye). Raaz: pankh shareer se bas kandhe par jude hain, toh lagbhag 180 degree ghoom jaate hain: aage, peeche, ya hawa mein ruk kar. Pankh hawa mein 8 ka aakaar banaate hain, neeche aur upar dono taraf taaqat dete hain. Dil ek minute mein 1,260 baar tak dhadak sakta hai!\n\nSources: Wikipedia (Hummingbird, Ruby-throated hummingbird, Bird flight), Stanford Birds.\nPhotos: Wikimedia Commons (credits on screen).\n\nComment karo: tumne kabhi hummingbird dekhi hai? 👇",
 yt_title="Hummingbird Ulta Udti Hai! 🐦 | Kya Baat Facts #Shorts",
 comment="Kabhi hummingbird dekhi hai? 👇",
 tags=["#KyaBaatFacts", "#JaanwaronKiDuniya", "#Hummingbird", "#Birds", "#Nature", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "HUMMINGBIRD", "stamp": "ULTA UDTI HAI!", "line": "Forward, backward, hover", "badge": "JAANWARON KI DUNIYA", "art_shift": 0},
 score_prompt="Light garden-nature underscore: fluttering pizzicato strings, soft buzzing synth and chirpy woodwinds with a curious build under the setup, a sparkling magical lift at the 'wings turn almost 180 degrees' reveal around 25 seconds, a quick heartbeat-like pulse for the heart-rate line, then a bouncy playful groove that 'rewinds' for the loop. No vocals.",
 hooks=[{"hi": "[excited] हमिंगबर्ड, उल्टा भी उड़ सकती है!", "en": "A hummingbird can fly backwards!", "card": ["HUMMINGBIRD", "ULTA UDTI HAI!"]},
        {"hi": "[curious] एक चिड़िया, जो पीछे की तरफ़ उड़ती है?", "en": "A bird that flies in reverse?", "card": ["REVERSE GEAR", "WAALI CHIDIYA!"]}])
