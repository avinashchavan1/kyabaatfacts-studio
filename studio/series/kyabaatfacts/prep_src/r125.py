import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R125", title="Ungliyan chatkaane se arthritis hota hai?", category="Myth or Fact?", kind="M",
 shots=[
  {"en": "Cracking your knuckles gives you arthritis? One doctor tested it on himself, for decades!",
   "units": ["[excited] उँगलियाँ चटकाने से गठिया होता है?", "[amazed] एक डॉक्टर ने, ख़ुद पर दशकों तक, ये टेस्ट किया!"],
   "card": [["UNGLIYAN CHATKAANA", None], ["= GATHIYA?", "#FF4B3E"]]},
  {"en": "Dr Donald Unger cracked the knuckles of only his left hand, at least twice a day. His right hand he never cracked.",
   "units": ["[curious] डॉक्टर डोनल्ड उंगर ने, सिर्फ़ बाएँ हाथ की उँगलियाँ चटकाईं, दिन में कम से कम दो बार.", "[playfully] दाएँ हाथ की, कभी नहीं!"],
   "cite": "Scientific American · The Conversation"},
  {"en": "Decades later, he checked: no arthritis in either hand, and no difference between them! He even won an Ig Nobel Prize in 2009.",
   "units": ["[curious] दशकों बाद जाँचा: किसी हाथ में गठिया नहीं, दोनों में कोई फ़र्क़ नहीं!", "[excited] इसके लिए, दो हज़ार नौ में, उन्हें आईजी नोबेल प्राइज़ भी मिला!"],
   "cite": "Scientific American · PopSci"},
  {"en": "Bigger studies agree. A 2011 study of 215 people found arthritis was just as common in knuckle-crackers as in non-crackers! Kya baat hai!",
   "units": ["[curious] बड़ी रिसर्च भी यही कहती है.", "[amazed] दो हज़ार ग्यारह में, दो सौ पंद्रह लोगों की स्टडी: चटकाने वालों में भी, गठिया उतना ही, जितना बाक़ियों में!", "क्या बात है!"],
   "cite": "The Conversation · Wikipedia", "reveal": True},
  {"en": "The pop is linked to a gas bubble in the fluid inside the joint. But one older study did find more hand swelling in habitual crackers.",
   "units": ["[curious] वो 'चट' की आवाज़, जोड़ के अंदर के तरल में, गैस के बुलबुले से जुड़ी है.", "[serious] पर एक पुरानी स्टडी में, आदतन चटकाने वालों के हाथ में, सूजन ज़्यादा मिली."],
   "cite": "PopSci · The Conversation"},
  {"en": "So cracking knuckles doesn't seem to cause arthritis... but don't overdo it!",
   "units": ["[playfully] तो उँगलियाँ चटकाने से, गठिया नहीं होता लगता...", "[excited] पर ज़्यादा भी मत करना!"]},
  {"cta": True}],
 claims=[
  {"claim": "Dr Donald Unger cracked only his left-hand knuckles (at least twice a day) for decades, keeping the right as a control", "ref": "Scientific American; The Conversation", "sources": ["https://www.scientificamerican.com/article/crack-research/", "https://theconversation.com/mondays-medical-myth-cracking-your-knuckles-causes-arthritis-2749"]},
  {"claim": "He found no arthritis in either hand and no difference; won the 2009 Ig Nobel Prize in Medicine", "ref": "Scientific American; PopSci", "sources": ["https://www.scientificamerican.com/article/crack-research/", "https://www.popsci.com/knuckle-cracking-health-myths/"]},
  {"claim": "A 2011 study of 215 people (aged 50-89) found the same arthritis incidence in crackers and non-crackers", "ref": "The Conversation; Wikipedia", "sources": ["https://theconversation.com/mondays-medical-myth-cracking-your-knuckles-causes-arthritis-2749", "https://en.wikipedia.org/wiki/Joint_cracking"]},
  {"claim": "The pop is associated with gas bubbles in joint fluid; a 1990 study found more hand swelling and lower grip strength in habitual crackers", "ref": "PopSci; The Conversation", "sources": ["https://www.popsci.com/health/is-cracking-knuckles-bad-arthritis/", "https://theconversation.com/mondays-medical-myth-cracking-your-knuckles-causes-arthritis-2749"]}],
 research="""# R125 · Ungliyan chatkaane se arthritis hota hai? (Myth or Fact?)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Unger: left hand only, decades | Scientific American ; The Conversation |
| C2 | No arthritis; Ig Nobel 2009 | SciAm ; PopSci |
| C3 | 2011 study, 215 people, same incidence | The Conversation ; Wikipedia |
| C4 | Gas bubble; 1990 study: swelling, grip | PopSci ; The Conversation |

Unger's duration given as "decades" (sources say 50 or 60 years). Framed "doesn't seem to" (evidence isn't 100% conclusive).
## Proof photo: none (hands = people); drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '✋', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '🫲', anim: 'shake' }, hero2: { emoji: '🫱', anim: 'bob', at: 's2' }, labels: [{ text: 'DR DONALD UNGER', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DAAYAN: KABHI NAHI!', at: 's2+0.3', y: 560, size: 76 } },
  3: { bg: 'yellow', hero: { emoji: '🏆', anim: 'pulse' }, labels: [{ text: 'GATHIYA? DONO MEIN NAHI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'IG NOBEL · 2009', at: 's2+0.3', y: 560, size: 90 } },
  4: { bg: 'yellow', hero: { emoji: '📊', anim: 'shake' }, labels: [{ text: '2011 · 215 LOG', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GATHIYA UTNA HI!', at: 's2+0.3', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🫧', anim: 'pulse' }, labels: [{ text: '"CHAT" = GAS KA BULBULA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PAR SOOJAN ZYAADA', at: 's2+0.3', y: 560, size: 76 } },
  6: { bg: 'yellow', hero: { emoji: '✋', anim: 'bob' }, labels: [{ text: 'GATHIYA? NAHI LAGTA', at: 0.2, until: 's2' }],
       stamp: { text: 'ZYAADA MAT KARO!', at: 's2+0.3', size: 84 } },
  7: { cta: true },
};""",
 photos={}, avoid=["'100% proven harmless'", "exact Unger duration"],
 verify_note="Unger left-hand experiment + Ig Nobel 2009, 2011 study of 215, gas bubble, 1990 swelling finding (SciAm, The Conversation, PopSci, Wikipedia).",
 caption="Ungliyan chatkaane se gathiya hota hai? Ek doctor ne khud par dashakon tak yeh test kiya! 🤞\n\nDr Donald Unger ne sirf baayein haath ki ungliyan chatkaayi, daayein ki kabhi nahi. Dashakon baad: kisi haath mein gathiya nahi! Unhe 2009 mein Ig Nobel Prize mila. 2011 ki 215 logon ki study bhi yahi kehti hai. Par ek puraani study mein aadatan chatkaane walon ke haath mein soojan zyaada mili, toh zyaada mat karo!\n\nSources: Scientific American, The Conversation, PopSci, Wikipedia.\n\nComment karo: tum ungliyan chatkaate ho? 👇",
 yt_title="Ungliyan Chatkaane Se Gathiya? 🤞 Myth Busted | Kya Baat Facts #Shorts",
 comment="Tum ungliyan chatkaate ho? 👇",
 tags=["#KyaBaatFacts", "#MythOrFact", "#KnuckleCracking", "#Arthritis", "#Health", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "UNGLIYAN CHATKAANA", "stamp": "= GATHIYA?", "line": "A doctor tested it on himself", "badge": "MYTH OR FACT?", "art_shift": 0},
 score_prompt="Quirky experiment underscore: snappy finger-snap percussion, popping bubble sounds, plucky strings and a curious clarinet, playful suspense through the decades-long test, a triumphant comic lift at the '215-person study' reveal around 30 seconds, light and fun for the loop. No vocals.",
 hooks=[{"hi": "[excited] उँगलियाँ चटकाने से गठिया होता है? एक डॉक्टर ने ख़ुद पर टेस्ट किया!", "en": "Does knuckle cracking cause arthritis?", "card": ["UNGLIYAN CHATKAANA", "= GATHIYA?"]},
        {"hi": "[curious] एक डॉक्टर ने, दशकों तक, सिर्फ़ एक हाथ की उँगलियाँ चटकाईं!", "en": "A doctor cracked one hand's knuckles for decades!", "card": ["SIRF EK HAATH", "DASHAKON TAK!"]}])
