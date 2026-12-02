import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R121", title="Fibre optics ke pioneer: Narinder Singh Kapany", category="Kisne Banaya?",
 shots=[
  {"en": "The internet runs on light, through thin glass threads. And one of the pioneers of that technology was born in Moga, Punjab!",
   "units": ["[excited] इंटरनेट, काँच के पतले धागों में, रोशनी से चलता है!", "[amazed] और इस टेक्नोलॉजी के एक बड़े पायनियर, पंजाब के मोगा में पैदा हुए थे!"],
   "card": [["INTERNET KI ROSHNI", None], ["MOGA SE SHURU!", "#FF4B3E"]]},
  {"en": "His name: Narinder Singh Kapany, born in 1926 in Moga and raised in Dehradun.",
   "units": ["[curious] उनका नाम: नरिंदर सिंह कपानी.", "[curious] उन्नीस सौ छब्बीस में मोगा में जन्मे, और देहरादून में बड़े हुए."],
   "cite": "UC Santa Cruz · Optica"},
  {"en": "In 1954, in London, he and Harold Hopkins published a paper in Nature showing images sent through a bundle of glass fibres.",
   "units": ["[curious] उन्नीस सौ चौवन में लंदन में, उन्होंने और हैरल्ड हॉपकिन्स ने, नेचर जर्नल में रिसर्च छापी.", "[excited] काँच के रेशों के गुच्छे से, तस्वीर भेजकर दिखाई!"],
   "cite": "Nature (1954)"},
  {"en": "And in 1960, he wrote an article in Scientific American that made the term 'fibre optics' famous! Kya baat hai!",
   "units": ["[curious] और उन्नीस सौ साठ में, उन्होंने साइंटिफ़िक अमेरिकन में एक लेख लिखा...", "[amazed] जिसने 'फ़ाइबर ऑप्टिक्स' शब्द को मशहूर कर दिया!", "क्या बात है!"],
   "cite": "UC Santa Cruz · Computer History Museum", "reveal": True},
  {"en": "He's often called the 'father of fibre optics'. In 2021, India honoured him with the Padma Vibhushan.",
   "units": ["[curious] उन्हें अक्सर 'फ़ादर ऑफ़ फ़ाइबर ऑप्टिक्स' कहा जाता है.", "[excited] दो हज़ार इक्कीस में, भारत ने उन्हें पद्म विभूषण से सम्मानित किया!"],
   "cite": "Gulf News (AP) · Wikipedia"},
  {"en": "So every video you stream travels on light... and that story has a chapter from Punjab!",
   "units": ["[playfully] तो तुम्हारा हर वीडियो, रोशनी पर सफ़र करता है...", "[excited] और उस कहानी में, पंजाब का भी एक पन्ना है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Narinder Singh Kapany was born on 31 Oct 1926 in Moga, Punjab, and raised in Dehradun", "ref": "UC Santa Cruz; Optica", "sources": ["https://news.ucsc.edu/2020/12/narinder-kapany-in-memoriam/", "https://www.optica.org/about/newsroom/obituaries/2020/narinder_s_kapany/"]},
  {"claim": "Hopkins & Kapany, 'A Flexible Fibrescope, using Static Scanning', Nature 173, 39-41 (1954)", "ref": "Nature", "sources": ["https://www.nature.com/articles/173039b0", "https://computerhistory.org/blog/narinder-kapany-hidden-figure-of-fiber-optics/"]},
  {"claim": "Kapany's November 1960 Scientific American article 'Fiber Optics' introduced/popularised the term", "ref": "UC Santa Cruz; Computer History Museum", "sources": ["https://news.ucsc.edu/2020/12/narinder-kapany-in-memoriam/", "https://computerhistory.org/blog/narinder-kapany-hidden-figure-of-fiber-optics/"]},
  {"claim": "Called the 'father of fiber optics'; posthumous Padma Vibhushan in 2021", "ref": "Gulf News (AP); Wikipedia", "sources": ["https://gulfnews.com/world/americas/narinder-singh-kapany-father-of-fiber-optics-dies-at-94-1.1610255843371", "https://en.wikipedia.org/wiki/Narinder_Singh_Kapany"]}],
 research="""# R121 · Fibre optics ke pioneer: Narinder Singh Kapany (Kisne Banaya?)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Born 1926 Moga, raised Dehradun | https://news.ucsc.edu/2020/12/narinder-kapany-in-memoriam/ ; Optica |
| C2 | 1954 Nature paper with Hopkins | Nature 173, 39–41 ; Computer History Museum |
| C3 | 1960 Sci Am article, term "fiber optics" | UCSC ; CHM |
| C4 | "Father of fiber optics"; Padma Vibhushan 2021 (posthumous) | Gulf News/AP ; Wikipedia |

Framed as "a pioneer" (many contributed). Skipped: "robbed of the Nobel" (opinion; the 2009 prize went to Charles Kao).
## Proof photo: TODO `fibre` (shot 1 or 3): glowing optical fibre strands (no people, no logos); no portrait.
""",
 vis_js="""const VIS = {
  1: { bg: 'tech', hero: { emoji: '🌐', anim: 'shake' }, card: true },
  2: { bg: 'tech', hero: { emoji: '🇮🇳', anim: 'bob' }, labels: [{ text: 'NARINDER SINGH KAPANY', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'MOGA · 1926', at: 's2+0.3', y: 560, size: 96 } },
  3: { bg: 'tech', proof: { key: 'fibre', at: 0.3, len: 's2+1', label: 'ASLI · OPTICAL FIBRE', credit: '', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🔬', anim: 'bob' }, stamp: { text: 'NATURE · 1954', at: 's2+1', y: 560, size: 90 } },
  4: { bg: 'tech', hero: { emoji: '📰', anim: 'pulse' }, labels: [{ text: 'SCIENTIFIC AMERICAN · 1960', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '"FIBRE OPTICS"!', at: 's2+0.3', y: 560, size: 96 }, kya: 's3' },
  5: { bg: 'tech', hero: { emoji: '🏅', anim: 'shake' }, labels: [{ text: '"FATHER OF FIBRE OPTICS"', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PADMA VIBHUSHAN · 2021', at: 's2+0.3', y: 560, size: 70 } },
  6: { bg: 'tech', hero: { emoji: '📱', anim: 'bob' }, labels: [{ text: 'HAR VIDEO = ROSHNI', at: 0.2, until: 's2' }],
       stamp: { text: 'PUNJAB KA PANNA!', at: 's2+0.3', size: 84 } },
  7: { cta: true },
};""",
 photos={"fibre": "proof_fibre.jpg"},
 avoid=["'inventor of the internet'", "'robbed of the Nobel'", "a portrait photo"],
 verify_note="Born 1926 Moga, 1954 Nature fibrescope paper with Hopkins, 1960 Sci Am term, Padma Vibhushan 2021 (UCSC, Optica, Nature, CHM, AP, Wikipedia).",
 caption="Internet kaanch ke patle dhaagon mein roshni se chalta hai! Aur is technology ke ek bade pioneer Punjab ke Moga mein paida hue the 🌐\n\nNarinder Singh Kapany (1926, Moga) ne 1954 mein Harold Hopkins ke saath Nature mein research chhaapi: kaanch ke reshon se tasveer bheji! 1960 mein unke Scientific American lekh ne \"fibre optics\" shabd ko mashhoor kiya. 2021 mein Bharat ne unhe Padma Vibhushan diya.\n\nSources: UC Santa Cruz, Optica, Nature, Computer History Museum, AP.\n\nComment karo: tumhare ghar fibre internet hai? 👇",
 yt_title="Fibre Optics Ke Pioneer: Narinder Singh Kapany 🌐 | Kya Baat Facts #Shorts",
 comment="Ghar pe fibre internet hai? 👇",
 tags=["#KyaBaatFacts", "#KisneBanaya", "#FibreOptics", "#Punjab", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "INTERNET KI ROSHNI", "stamp": "MOGA SE SHURU!", "line": "Narinder Singh Kapany", "badge": "KISNE BANAYA?", "art_shift": 0},
 score_prompt="Luminous tech underscore with a Punjabi touch: shimmering synth arpeggios like light pulses, a soft tumbi riff and dhol groove, curious build through the research years, a glowing triumphant lift at the 'made fibre optics famous' reveal around 28 seconds, proud and energetic for the loop. No vocals.",
 hooks=[{"hi": "[excited] इंटरनेट, काँच के धागों में रोशनी से चलता है! और इसके एक पायनियर, मोगा से थे!", "en": "A fibre-optics pioneer from Moga, Punjab!", "card": ["INTERNET KI ROSHNI", "MOGA SE SHURU!"]},
        {"hi": "[curious] 'फ़ाइबर ऑप्टिक्स' शब्द को मशहूर करने वाले, एक भारतीय थे!", "en": "An Indian made 'fibre optics' famous!", "card": ["'FIBRE OPTICS'", "EK INDIAN NE!"]}])
