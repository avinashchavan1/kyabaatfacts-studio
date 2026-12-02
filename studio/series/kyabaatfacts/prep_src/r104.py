import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R104", title="Ullu apni gardan 270 degree ghuma sakta hai", category="Jaanwaron Ki Duniya",
 shots=[
  {"en": "An owl can turn its head 270 degrees! If we tried that, we'd hurt ourselves badly. So how does the owl do it?",
   "units": ["[excited] उल्लू अपनी गर्दन, दो सौ सत्तर डिग्री तक घुमा सकता है!", "[curious] हम ऐसा करें, तो बुरी तरह चोट लग जाए. तो उल्लू कैसे करता है?"],
   "card": [["ULLU KI GARDAN", None], ["270° GHOOMTI HAI!", "#FF4B3E"]]},
  {"en": "An owl's eyes can't move around in their sockets like ours. So to look around, it turns its whole head.",
   "units": ["[curious] उल्लू की आँखें, हमारी तरह इधर-उधर घूम नहीं सकतीं.", "[playfully] तो चारों तरफ़ देखने के लिए, वो पूरा सिर घुमाता है!"],
   "cite": "National Geographic · NPR"},
  {"en": "In 2013, Johns Hopkins scientists studied owls' necks with 3D scans to find out why their blood vessels don't tear.",
   "units": ["[curious] दो हज़ार तेरह में, जॉन्स हॉपकिन्स के वैज्ञानिकों ने, थ्री-डी स्कैन से उल्लू की गर्दन की जाँच की...", "[serious] ये जानने के लिए, कि उसकी ख़ून की नसें फटती क्यों नहीं."],
   "cite": "Science (2013) via ScienceDaily · NPR"},
  {"en": "They found little reservoirs below the jaw that store blood, so the brain keeps getting blood even while the head is twisted! Kya baat hai!",
   "units": ["[curious] उन्होंने पाया, जबड़े के नीचे छोटे-छोटे भंडार हैं, जो ख़ून जमा रखते हैं...", "[amazed] तो सिर मुड़ा हो, तब भी दिमाग़ को ख़ून मिलता रहता है!", "क्या बात है!"],
   "cite": "Science (2013) via ScienceDaily · National Geographic", "reveal": True},
  {"en": "And the bones in the neck have extra room around the arteries, giving them slack when the owl twists.",
   "units": ["[curious] और गर्दन की हड्डियों में, नसों के लिए ज़्यादा जगह होती है...", "[excited] तो मुड़ते वक़्त, नसें खिंचती नहीं!"],
   "cite": "Smithsonian · NPR"},
  {"en": "So when an owl looks back over its shoulder... its body has a secret design to make it safe!",
   "units": ["[playfully] तो जब उल्लू पीछे मुड़के देखे...", "[excited] उसके शरीर में, उसे सुरक्षित रखने का ख़ास डिज़ाइन है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Owls can rotate their heads about 270 degrees", "ref": "Science (2013) via ScienceDaily; NPR", "sources": ["https://www.sciencedaily.com/releases/2013/01/130131144102.htm", "https://www.npr.org/sections/health-shots/2013/01/31/170758750/how-owls-spin-their-heads-without-tearing-arteries"]},
  {"claim": "Owls' eyes are fixed in their sockets, so they turn their heads to look around", "ref": "National Geographic; NPR", "sources": ["https://www.nationalgeographic.com/animals/article/how-owls-twist-heads-almost-360-degrees", "https://www.npr.org/2013/02/01/170855382/how-owls-turn-heads"]},
  {"claim": "A 2013 Johns Hopkins study (Science) imaged owl necks (12 birds) and found blood-pooling reservoirs below the jaw and vessel connections that keep blood flowing to the brain during rotation", "ref": "Science (2013) via ScienceDaily; National Geographic", "sources": ["https://www.sciencedaily.com/releases/2013/01/130131144102.htm", "https://www.nationalgeographic.com/animals/article/how-owls-twist-heads-almost-360-degrees"]},
  {"claim": "Vertebral canals around the arteries are larger (and absent in the lowest neck vertebrae), giving slack", "ref": "Smithsonian; NPR", "sources": ["https://www.smithsonianmag.com/science-nature/solving-the-mystery-of-owls-head-turning-abilities-9561557/"]}],
 research="""# R104 · Ullu apni gardan 270 degree ghuma sakta hai (Jaanwaron Ki Duniya)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | 270° head rotation | https://www.sciencedaily.com/releases/2013/01/130131144102.htm ; NPR |
| C2 | Eyes fixed → turn head | National Geographic ; NPR |
| C3 | Johns Hopkins 2013 (Science), 12 owls, 3D imaging; reservoirs below the jaw; anastomoses | ScienceDaily ; NatGeo |
| C4 | Larger vertebral canals / slack | https://www.smithsonianmag.com/science-nature/solving-the-mystery-of-owls-head-turning-abilities-9561557/ |

Skipped: "14 neck vertebrae" (not verified in this search).
## Proof photo: TODO `owl` (shot 2): an owl looking over its shoulder (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '🦉', anim: 'shake' }, card: true },
  2: { bg: 'night', proof: { key: 'owl', at: 0.3, len: 's2+1', label: 'ASLI · ULLU', credit: '', focus: [0.5, 0.45], zoom: 1.3 },
       hero: { emoji: '👀', anim: 'bob' }, stamp: { text: 'AANKHEIN FIX, SIR GHOOMTA!', at: 's2+1', y: 560, size: 66 } },
  3: { bg: 'night', hero: { emoji: '🔬', anim: 'bob' }, labels: [{ text: 'JOHNS HOPKINS · 2013', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '3D SCAN!', at: 's2+0.3', y: 560, size: 96 } },
  4: { bg: 'night', hero: { emoji: '🩸', anim: 'pulse' }, labels: [{ text: 'JABDE KE NEECHE BHANDAAR', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DIMAAG KO KHOON MILTA RAHE!', at: 's2+0.3', y: 560, size: 60 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🦴', anim: 'bob' }, labels: [{ text: 'HADDIYON MEIN EXTRA JAGAH', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NASEIN NAHI KHINCHTI!', at: 's2+0.3', y: 560, size: 72 } },
  6: { bg: 'night', hero: { emoji: '🦉', anim: 'shake' }, labels: [{ text: 'ULLU PEECHHE DEKHE...', at: 0.2, until: 's2' }],
       stamp: { text: 'KHAAS DESIGN!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"owl": "proof_owl.jpg"},
 avoid=["'360 degrees' (it's ~270)", "unverified vertebra counts"],
 verify_note="270° rotation, fixed eyes, 2013 Johns Hopkins Science study: reservoirs + anastomoses, vertebral canals (ScienceDaily, NPR, NatGeo, Smithsonian).",
 caption="Ullu apni gardan 270 degree tak ghuma sakta hai! Hum aisa karein toh buri tarah chot lag jaaye 🦉\n\nUllu ki aankhein hamaari tarah idhar-udhar ghoom nahi sakti, isliye woh poora sir ghumaata hai. 2013 mein Johns Hopkins ke vaigyanikon ne 3D scan se paaya: jabde ke neeche chhote bhandaar khoon jama rakhte hain, toh sir muda ho tab bhi dimaag ko khoon milta rehta hai! Aur gardan ki haddiyon mein nason ke liye extra jagah hoti hai.\n\nSources: Science (2013) via ScienceDaily, NPR, National Geographic, Smithsonian.\n\nComment karo: tumne kabhi ullu dekha hai? 👇",
 yt_title="Ullu Gardan 270° Kaise Ghumata Hai? 🦉 | Kya Baat Facts #Shorts",
 comment="Kabhi ullu dekha? 👇",
 tags=["#KyaBaatFacts", "#JaanwaronKiDuniya", "#Owl", "#Animals", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "ULLU KI GARDAN", "stamp": "270° GHOOMTI HAI!", "line": "How owls turn their heads", "badge": "JAANWARON KI DUNIYA", "art_shift": 0},
 score_prompt="Mysterious, nocturnal forest underscore: soft hooting-like woodwinds, a slow turning synth motif and gentle night ambience, curious build, a wondrous lift at the 'blood reservoirs keep the brain fed' reveal around 30 seconds, playful for the loop. No vocals.",
 hooks=[{"hi": "[excited] उल्लू अपनी गर्दन, दो सौ सत्तर डिग्री तक घुमा सकता है!", "en": "Owls can turn their heads 270 degrees!", "card": ["ULLU KI GARDAN", "270° GHOOMTI HAI!"]},
        {"hi": "[curious] उल्लू इतना सिर घुमाता है, फिर भी उसकी नसें क्यों नहीं फटतीं?", "en": "Why don't an owl's blood vessels tear?", "card": ["ULLU KI NASEIN", "FAT-TI KYUN NAHI?"]}])
