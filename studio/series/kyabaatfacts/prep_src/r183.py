import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R183", title="Plane mein kaan kyun band ho jaate hain?", category="Sharir Ka Sach",
 shots=[
  {"en": "Blocked ears on a plane are a game of air pressure! And the fix can be as simple as one swallow or a yawn.",
   "units": ["[excited] प्लेन में कान बंद होना, असल में, हवा के दबाव का खेल है!", "[curious] और इसका इलाज, बस एक घूँट, या एक उबासी है!"],
   "card": [["PLANE MEIN KAAN BAND?", None], ["HAWA KA DABAAV!", "#FF4B3E"]]},
  {"en": "Behind your eardrum is a small air-filled room called the middle ear. It's joined to the back of your nose by a thin tube, the Eustachian tube, only about 3.5 cm long in adults!",
   "units": ["[curious] हमारे कान के पर्दे के पीछे, हवा भरा एक छोटा कमरा है, जिसे मिडिल ईयर कहते हैं.", "[curious] ये कमरा, एक पतली नली से, नाक के पीछे जुड़ा है: यूस्टेशियन ट्यूब, बड़ों में, बस करीब साढ़े तीन सेंटीमीटर लंबी!"],
   "cite": "Wikipedia (Eustachian tube) · Mayo Clinic"},
  {"en": "As the plane climbs, cabin air pressure drops: airliner cabins are kept at the pressure of up to about 8,000 feet. So the air inside your ear expands, and on the way down it shrinks!",
   "units": ["[curious] प्लेन ऊपर जाता है, तो केबिन में हवा का दबाव कम होता है: केबिन को, करीब आठ हज़ार फ़ुट की ऊँचाई तक के दबाव पर रखा जाता है.", "[surprised] तो कान के अंदर की हवा फैलती है, और नीचे आते समय, सिकुड़ती है!"],
   "cite": "Wikipedia (Cabin pressurization · Eustachian tube)"},
  {"en": "When the pressure inside and outside don't match, the eardrum gets stretched and your ears feel blocked. But swallowing or yawning opens that tube, the pressure evens out, and your ears pop open! Kya baat hai!",
   "units": ["[curious] जब अंदर और बाहर का दबाव, बराबर नहीं होता, तो पर्दा खिंचता है, और कान बंद लगते हैं.", "[amazed] पर निगलने या उबासी लेने से, ये नली खुलती है, दबाव बराबर होता है, और कान, पॉप करके खुल जाते हैं!", "क्या बात है!"],
   "cite": "Mayo Clinic · Wikipedia", "reveal": True},
  {"en": "It's most likely during the climb after takeoff and the descent for landing. So chew gum, suck a sweet or sip water. For babies, a bottle or pacifier helps!",
   "units": ["[curious] ये सबसे ज़्यादा होता है, उड़ान के बाद ऊपर जाते समय, और उतरते समय.", "[playfully] इसलिए च्युइंग गम चबाओ, टॉफ़ी चूसो, या पानी पियो. छोटे बच्चों को, बोतल या चुसनी दो!"],
   "cite": "Mayo Clinic"},
  {"en": "With a cold or blocked nose, the tube may not open easily, so it can hurt more. If the pain is bad or doesn't go away, see a doctor.",
   "units": ["[serious] सर्दी-ज़ुकाम में, ये नली आसानी से नहीं खुलती, तो दर्द ज़्यादा हो सकता है.", "[gently] दर्द ज़्यादा हो, या ठीक न हो, तो डॉक्टर को ज़रूर दिखाओ."],
   "cite": "Mayo Clinic · MedlinePlus"},
  {"en": "So next time your ears block on a plane... remember, it's air pressure. Take a sip, and pop!",
   "units": ["[playfully] तो अगली बार, प्लेन में कान बंद हों...", "[excited] याद रखना, ये हवा का दबाव है: एक घूँट लो, और पॉप!"]},
  {"cta": True}],
 claims=[
  {"claim": "The middle ear is an air space connected to the nasopharynx by the Eustachian tube (about 35 mm long in adults); it normally stays collapsed and opens with swallowing to equalise pressure", "ref": "Wikipedia (Eustachian tube); Mayo Clinic (Airplane ear)", "sources": ["https://en.wikipedia.org/wiki/Eustachian_tube", "https://www.mayoclinic.org/diseases-conditions/airplane-ear/symptoms-causes/syc-20351701"]},
  {"claim": "Commercial aircraft cabins are pressurised to a cabin altitude of 8,000 ft or less; middle-ear air expands on climb and shrinks on descent", "ref": "Wikipedia (Cabin pressurization; Eustachian tube)", "sources": ["https://en.wikipedia.org/wiki/Cabin_pressurization", "https://en.wikipedia.org/wiki/Eustachian_tube"]},
  {"claim": "Airplane ear happens when middle-ear and cabin pressure don't match, most likely during climb and descent; swallowing or yawning opens the tube and equalises pressure", "ref": "Mayo Clinic; Wikipedia (Eustachian tube)", "sources": ["https://www.mayoclinic.org/diseases-conditions/airplane-ear/symptoms-causes/syc-20351701", "https://en.wikipedia.org/wiki/Eustachian_tube"]},
  {"claim": "Chewing gum, sucking sweets help swallowing; give babies a bottle or pacifier during takeoff and landing", "ref": "Mayo Clinic (prevention); Cleveland Clinic", "sources": ["https://www.mayoclinic.org/diseases-conditions/airplane-ear/symptoms-causes/syc-20351701", "https://health.clevelandclinic.org/how-to-pop-your-ears/"]},
  {"claim": "Colds/congestion raise the risk; severe or lasting pain needs medical care", "ref": "Mayo Clinic; MedlinePlus", "sources": ["https://www.mayoclinic.org/diseases-conditions/airplane-ear/diagnosis-treatment/drc-20351706", "https://medlineplus.gov/ency/article/002077.htm"]}],
 research="""# R183 · Plane mein kaan kyun band ho jaate hain? (Sharir Ka Sach)

Researched 6 Dec 2026. Network note: only Wikipedia was readable by curl here; Mayo Clinic, Cleveland Clinic, MedlinePlus are "snippet only".

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Middle ear air space; Eustachian tube ~35 mm (adult); opens on swallowing | Wikipedia "Eustachian tube" ; Mayo Clinic "Airplane ear" | Wikipedia page read; Mayo snippet only |
| C2 | Cabin altitude ≤ 8,000 ft; air expands on climb, shrinks on descent | Wikipedia "Cabin pressurization" ; Wikipedia "Eustachian tube" (aircraft paragraph) | page read (both) |
| C3 | Mismatch → blocked feeling, mostly climb/descent; swallow/yawn equalises | Mayo Clinic ; Wikipedia | Wikipedia page read; Mayo snippet only |
| C4 | Gum, sweets; bottle/pacifier for babies | Mayo Clinic (prevention) ; Cleveland Clinic | snippet only |
| C5 | Colds raise risk; see a doctor for bad pain | Mayo Clinic ; MedlinePlus | snippet only |

Health framing: everyday tips only, no medicine advice (skipped decongestant timing, Valsalva technique, earplugs). Doctor line added for safety.
## Proof photo: see script.json → media (view above the clouds from a plane; no logos, no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'sky', hero: { emoji: '✈️', anim: 'fly' }, hero2: { emoji: '🥱', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sky', hero: { emoji: '👂', anim: 'bob' }, labels: [{ text: 'PARDE KE PEECHHE: MIDDLE EAR', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '~3.5 CM KI NALI', at: 's2+0.3', y: 560, size: 92, col: KB.INK } },
  3: { bg: 'sky', proof: { key: 'clouds', at: 0.3, len: 's2', label: 'ASLI · BAADALON KE OOPAR', credit: 'Harry Knight · Wikimedia · CC0', focus: [0.3, 0.7], zoom: 1.25, notes: [{ x: 0.15, y: 0.85, r: 0.08, at: 1.3, text: 'OOPAR = DABAAV KAM', tx: 0.55, ty: 0.5 }] },
       hero: { emoji: '✈️', anim: 'fly' }, hero2: { emoji: '🎈', at: 's2', anim: 'pulse' }, stamp: { text: 'HAWA PHAILTI, PHIR SIKUDTI!', at: 's2+0.2', y: 560, size: 62 } },
  4: { bg: 'sky', hero: { emoji: '👂', anim: 'shake' }, hero2: { emoji: '😮', at: 's2', anim: 'pulse' }, labels: [{ text: 'ANDAR ≠ BAAHAR = KAAN BAND', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NIGLO... POP!', at: 's2+0.4', y: 560, size: 104 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🛫', anim: 'fly' }, hero2: { emoji: '🍬', at: 's2', anim: 'bob' }, labels: [{ text: 'UDAAN + UTARTE SAMAY', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['CHEWING GUM / TOFFEE', 'PAANI KA GHOONT', 'BACHCHE: BOTTLE / CHUSNI'], at: 's2+0.2', gap: 1.1, y: 430 } },
  6: { bg: 'night', hero: { emoji: '🤧', anim: 'shake' }, hero2: { emoji: '🩺', at: 's2', anim: 'bob' }, labels: [{ text: 'ZUKAAM = ZYAADA DARD', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DARD ZYAADA? DOCTOR!', at: 's2+0.3', y: 560, size: 76 } },
  7: { bg: 'sky', hero: { emoji: '✈️', anim: 'fly' }, labels: [{ text: 'KAAN BAND? HAWA KA DABAAV!', at: 0.2, until: 's2' }],
       stamp: { text: 'EK GHOONT... POP!', at: 's2+0.3', size: 92 } },
  8: { cta: true },
};""",
 photos={"clouds": "proof_clouds.jpg"},
 avoid=["medicine/decongestant advice", "airline names or logos", "'ears can burst' scare claims"],
 verify_note="Middle ear + Eustachian tube (~35 mm), cabin altitude ≤8,000 ft, pressure mismatch on climb/descent, swallowing/yawning equalises, gum/sweets/bottle tips, colds raise risk (Wikipedia, Mayo Clinic, Cleveland Clinic, MedlinePlus).",
 caption="Plane mein kaan band hona asal mein hawa ke dabaav ka khel hai! Ilaaj: bas ek ghoont ya ek ubaasi ✈️\n\nKaan ke parde ke peechhe hawa bhara ek chhota kamra hai (middle ear), jo kareeb 3.5 cm ki nali (Eustachian tube) se naak ke peechhe juda hai. Plane oopar jaata hai toh cabin ka dabaav kam hota hai (kareeb 8,000 feet jitna), kaan ki hawa phailti hai, aur utarte samay sikudti hai. Nigalne ya ubaasi lene se nali khulti hai aur kaan pop! Tips: chewing gum, toffee, paani; bachchon ko bottle ya chusni. Dard zyaada ho toh doctor ko dikhao.\n\nSources: Wikipedia, Mayo Clinic, Cleveland Clinic, MedlinePlus.\nPhoto: Wikimedia Commons (credit on screen).\n\nComment karo: tumhare kaan plane mein band hote hain? 👇",
 yt_title="Plane Mein Kaan Band Kyun Hote Hain? ✈️ | Kya Baat Facts #Shorts",
 comment="Tumhare kaan band hote hain? 👇",
 tags=["#KyaBaatFacts", "#SharirKaSach", "#AirplaneEar", "#Travel", "#HealthFacts", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "PLANE MEIN KAAN BAND?", "stamp": "HAWA KA DABAAV!", "line": "Why your ears pop", "badge": "SHARIR KA SACH", "art_shift": 0},
 score_prompt="Light airy travel underscore: soft jet-hum pad, gentle plucked guitar and a muffled 'underwater' filter feel under the setup as the ears block, then the filter opens with a bright 'pop' and a cheerful lift at the 'ears pop open' reveal around 30 seconds, then a breezy upbeat groove for the loop ending. No vocals.",
 hooks=[{"hi": "[excited] प्लेन में कान बंद होना, असल में, हवा के दबाव का खेल है!", "en": "Blocked ears on a plane = air pressure!", "card": ["PLANE MEIN KAAN BAND?", "HAWA KA DABAAV!"]},
        {"hi": "[curious] बस एक घूँट, और प्लेन में बंद कान, पॉप करके खुल जाते हैं! क्यों?", "en": "One sip and your ears pop. Why?", "card": ["EK GHOONT...", "AUR KAAN POP!"]}])
