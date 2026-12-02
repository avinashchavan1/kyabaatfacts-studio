import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R122", title="Space mein awaaz kyun nahi hoti?", category="Antriksh",
 shots=[
  {"en": "In space, no one can hear you scream. Why? And is space really completely silent?",
   "units": ["[excited] स्पेस में, कोई तुम्हारी चीख़ नहीं सुन सकता!", "[curious] क्यों? और क्या स्पेस सच में बिल्कुल ख़ामोश है?"],
   "card": [["SPACE MEIN AAWAAZ", None], ["KYUN NAHI?", "#FF4B3E"]]},
  {"en": "Sound is a vibration that needs something to travel through, like air, water, or a wall.",
   "units": ["[curious] आवाज़ एक कंपन है, जिसे चलने के लिए कुछ चाहिए.", "[curious] जैसे हवा, पानी, या दीवार."],
   "cite": "NASA"},
  {"en": "But most of space is nearly empty, almost a vacuum. With nothing to carry it, sound can't travel there.",
   "units": ["[serious] पर स्पेस का ज़्यादातर हिस्सा, लगभग ख़ाली है.", "[curious] ले जाने के लिए कुछ नहीं, तो आवाज़ चल ही नहीं पाती!"],
   "cite": "NASA"},
  {"en": "But here's the twist: in the Perseus galaxy cluster, there's so much hot gas that a black hole makes real sound waves in it! Kya baat hai!",
   "units": ["[curious] पर ट्विस्ट ये है: पर्सियस गैलेक्सी क्लस्टर में, इतनी गर्म गैस है...", "[amazed] कि वहाँ एक ब्लैक होल, असली आवाज़ की लहरें बनाता है!", "क्या बात है!"],
   "cite": "NASA · Chandra X-ray Center", "reveal": True},
  {"en": "That note is about 57 octaves below middle C, far too low for us. So NASA scientists raised it to make it audible.",
   "units": ["[curious] वो सुर, मिडल सी से लगभग सत्तावन ऑक्टेव नीचे है. हम सुन ही नहीं सकते.", "[excited] तो नासा के वैज्ञानिकों ने, उसे ऊपर करके सुनने लायक़ बनाया!"],
   "cite": "Chandra X-ray Center · NPR"},
  {"en": "So space is mostly silent... but where there's gas, even a black hole can sing!",
   "units": ["[playfully] तो स्पेस ज़्यादातर ख़ामोश है...", "[excited] पर जहाँ गैस हो, वहाँ ब्लैक होल भी गा सकता है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Sound needs a medium; most of space is nearly empty, so sound can't travel there", "ref": "NASA", "sources": ["https://science.nasa.gov/learners/highlights/data-sonifications", "https://www.npr.org/2022/08/24/1119192909/nasa-says-there-is-a-misconception-that-there-is-no-sound-in-space"]},
  {"claim": "The Perseus galaxy cluster's hot gas carries pressure waves from its central black hole", "ref": "NASA; Chandra X-ray Center", "sources": ["https://chandra.si.edu/sound/perseus.html", "https://science.nasa.gov/learners/highlights/data-sonifications"]},
  {"claim": "The note is about 57 octaves below middle C; NASA scaled it up 57-58 octaves to make it audible (released May 2022)", "ref": "Chandra X-ray Center; NPR", "sources": ["https://chandra.si.edu/sound/perseus.html", "https://www.npr.org/2022/08/24/1119192909/nasa-says-there-is-a-misconception-that-there-is-no-sound-in-space"]}],
 research="""# R122 · Space mein awaaz kyun nahi hoti? (Antriksh)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Sound needs a medium; space nearly empty | NASA data sonifications ; NPR 2022 |
| C2 | Perseus cluster gas carries black-hole pressure waves | https://chandra.si.edu/sound/perseus.html |
| C3 | ~57 octaves below middle C, scaled up 57–58 octaves (May 2022) | Chandra ; NPR |

Skipped: how astronauts talk by radio (not sourced in this search). "No one can hear you scream" is a well-known film tagline, used only as a hook phrase.
## Proof photo: TODO `perseus` (shot 4): NASA/Chandra image of the Perseus cluster.
""",
 vis_js="""const VIS = {
  1: { bg: 'space', hero: { emoji: '😱', anim: 'shake' }, card: true },
  2: { bg: 'space', hero: { emoji: '🔊', anim: 'pulse' }, labels: [{ text: 'AAWAAZ = KAMPAN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'HAWA · PAANI · DEEWAAR', at: 's2+0.1', y: 560, size: 70 } },
  3: { bg: 'space', hero: { emoji: '🌌', anim: 'bob' }, labels: [{ text: 'SPACE = LAGBHAG KHAALI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'AAWAAZ NAHI CHALTI!', at: 's2+0.3', y: 560, size: 76 } },
  4: { bg: 'space', proof: { key: 'perseus', at: 0.3, len: 's2+1', label: 'ASLI · PERSEUS CLUSTER (NASA)', credit: '', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🕳️', anim: 'pulse' }, stamp: { text: 'BLACK HOLE KI AAWAAZ!', at: 's2+1', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🎵', anim: 'shake' }, labels: [{ text: '57 OCTAVE NEECHE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NASA NE UPAR KIYA!', at: 's2+0.3', y: 560, size: 80 } },
  6: { bg: 'space', hero: { emoji: '🎤', anim: 'bob' }, labels: [{ text: 'SPACE ZYAADATAR KHAAMOSH...', at: 0.2, until: 's2' }],
       stamp: { text: 'BLACK HOLE GAATA HAI!', at: 's2+0.3', size: 74 } },
  7: { cta: true },
};""",
 photos={"perseus": "proof_perseus.jpg"},
 avoid=["'space is 100% silent everywhere'", "claiming people could hear it directly"],
 verify_note="Sound needs a medium, space nearly empty, Perseus black-hole sound waves 57 octaves below middle C, scaled up (NASA, Chandra, NPR).",
 caption="Space mein koi tumhaari cheekh nahi sun sakta! Kyun? Aur kya space sach mein bilkul khaamosh hai? 😱\n\nAawaaz ek kampan hai jise chalne ke liye hawa, paani ya deewaar chahiye. Space lagbhag khaali hai, toh aawaaz chal hi nahi paati. Par twist: Perseus galaxy cluster mein itni garam gas hai ki ek black hole asli aawaaz ki lehrein banaata hai! Woh sur middle C se ~57 octave neeche hai, NASA ne use upar karke sunne laayak banaaya.\n\nSources: NASA, Chandra X-ray Center, NPR.\n\nComment karo: tum black hole ki aawaaz sunoge? 👇",
 yt_title="Space Mein Aawaaz Kyun Nahi Hoti? 🔊 | Kya Baat Facts #Shorts",
 comment="Black hole ki aawaaz sunoge? 👇",
 tags=["#KyaBaatFacts", "#Antriksh", "#Space", "#BlackHole", "#NASA", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SPACE MEIN AAWAAZ", "stamp": "KYUN NAHI?", "line": "And the black hole that sings", "badge": "ANTRIKSH", "art_shift": 0},
 score_prompt="Eerie silent-space underscore: near-silence with airy pads and distant shimmer, a hollow vacuum feel under the setup, then a deep, otherworldly low drone that rises into a haunting choir-like synth at the 'black hole makes real sound waves' reveal around 27 seconds, wondrous and pulsing for the loop. No vocals.",
 hooks=[{"hi": "[excited] स्पेस में, कोई तुम्हारी चीख़ नहीं सुन सकता! क्यों?", "en": "Why is there no sound in space?", "card": ["SPACE MEIN AAWAAZ", "KYUN NAHI?"]},
        {"hi": "[curious] अंतरिक्ष में एक ब्लैक होल, सच में आवाज़ की लहरें बनाता है!", "en": "A black hole that makes real sound waves!", "card": ["BLACK HOLE KI", "AAWAAZ!"]}])
