import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R151", title="Googol: 1 ke baad 100 zero - aur Google ka naam", category="Numbers Ka Jaadu",
 shots=[
  {"en": "Google's name comes from a number! A 1 followed by one hundred zeros.",
   "units": ["[excited] गूगल का नाम, एक नंबर से आया है!", "[amazed] एक के बाद, पूरे सौ ज़ीरो!"],
   "card": [["GOOGLE KA NAAM?", None], ["EK NUMBER SE!", "#FF4B3E"]]},
  {"en": "That number is called a googol: 10 to the power 100.",
   "units": ["[curious] इस नंबर का नाम है, गूगॉल.", "[excited] यानी दस की पावर सौ!"],
   "cite": "Wikipedia (Googol) · Wolfram MathWorld"},
  {"en": "And who named it? A nine-year-old boy, Milton Sirotta, nephew of the American mathematician Edward Kasner!",
   "units": ["[curious] और इसका नाम किसने रखा?", "[amazed] एक नौ साल के बच्चे ने! मिल्टन सिरोटा, अमेरिकी गणितज्ञ एडवर्ड कैसनर का भतीजा!"],
   "cite": "Wikipedia (Googol) · Live Science"},
  {"en": "Kasner made the word famous in his 1940 book. Decades later, Google's founders named their search engine after it, spelt differently, to suggest huge amounts of information! Kya baat hai!",
   "units": ["[curious] कैसनर ने, उन्नीस सौ चालीस की अपनी किताब में, ये शब्द मशहूर किया.", "[excited] और कई साल बाद, गूगल बनाने वालों ने, इसी से नाम रखा, बस स्पेलिंग अलग! मतलब, ढेर सारी जानकारी!", "क्या बात है!"],
   "cite": "Wikipedia (Googol, History of Google) · Live Science", "reveal": True},
  {"en": "How big is a googol? Scientists estimate the whole observable universe has around 10 to the power 80 atoms. A googol is way bigger!",
   "units": ["[curious] गूगॉल कितना बड़ा है?", "[amazed] वैज्ञानिकों के अंदाज़े से, पूरे दिखने वाले ब्रह्मांड में, लगभग दस की पावर अस्सी एटम हैं. गूगॉल, उससे भी कहीं बड़ा है!"],
   "cite": "Wikipedia (Googol) · Live Science"},
  {"en": "But even a googol is nowhere near infinity! Kasner used it to show that numbers never end. His nephew even named a bigger one: the googolplex, a 1 followed by a googol zeros!",
   "units": ["[surprised] पर गूगॉल भी, इन्फ़िनिटी के आसपास भी नहीं है!", "[thoughtfully] कैसनर ने इसी से समझाया, कि नंबर कभी ख़त्म नहीं होते.", "[playfully] भतीजे ने एक और बड़ा नाम भी दिया: गूगॉलप्लेक्स! एक के बाद, गूगॉल जितने ज़ीरो!"],
   "cite": "Wikipedia (Googol) · Wonderopolis"},
  {"en": "So every time you 'Google' something... you're saying a number with a hundred zeros!",
   "units": ["[playfully] तो जब भी तुम कुछ गूगल करते हो...", "[excited] तुम सौ ज़ीरो वाला नंबर बोल रहे हो!"]},
  {"cta": True}],
 claims=[
  {"claim": "A googol is 10^100, a 1 followed by 100 zeros", "ref": "Wikipedia (Googol); Wolfram MathWorld", "sources": ["https://en.wikipedia.org/wiki/Googol", "https://mathworld.wolfram.com/Googol.html"]},
  {"claim": "The term was coined by nine-year-old Milton Sirotta, nephew of mathematician Edward Kasner", "ref": "Wikipedia (Googol); Live Science", "sources": ["https://en.wikipedia.org/wiki/Googol", "https://www.livescience.com/31981-googol.html"]},
  {"claim": "Kasner popularised it in the 1940 book Mathematics and the Imagination", "ref": "Wikipedia (Googol); Live Science", "sources": ["https://en.wikipedia.org/wiki/Googol", "https://www.livescience.com/31981-googol.html"]},
  {"claim": "The name Google is a misspelling of googol, picked to signify large quantities of information", "ref": "Wikipedia (History of Google); Live Science", "sources": ["https://en.wikipedia.org/wiki/History_of_Google", "https://www.livescience.com/31981-googol.html"]},
  {"claim": "Kasner used the googol to illustrate the difference between an unimaginably large number and infinity; the googolplex (10^googol) was also named by his nephew", "ref": "Wikipedia (Googol); Wonderopolis", "sources": ["https://en.wikipedia.org/wiki/Googol", "https://wonderopolis.org/wonder/how-many-is-a-googol"]},
  {"claim": "The observable universe holds roughly 10^80 atoms/particles, far fewer than a googol", "ref": "Wikipedia (Googol); Live Science", "sources": ["https://en.wikipedia.org/wiki/Googol", "https://www.livescience.com/31981-googol.html"]}],
 research="""# R151 · Googol: 1 ke baad 100 zero - aur Google ka naam (Numbers Ka Jaadu)

Researched 4 Dec 2026. Network here reaches only Wikipedia/Commons/NCBI/Nature: other publishers are "snippet only" (web search result text).

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Googol = 10^100 | https://en.wikipedia.org/wiki/Googol ; MathWorld | Wikipedia page read; MathWorld snippet only |
| C2 | Coined by 9-year-old Milton Sirotta, Kasner's nephew | Wikipedia (Googol) ; Live Science 31981-googol | Wikipedia page read; Live Science snippet only |
| C3 | Popularised in Kasner's 1940 book Mathematics and the Imagination | Wikipedia ; Live Science | Wikipedia page read; snippet only |
| C4 | Google = misspelling of googol, to signify large quantities of information | https://en.wikipedia.org/wiki/History_of_Google ; Live Science | Wikipedia page read; Live Science snippet only |
| C5 | ~10^80 elementary particles/atoms in the observable universe; googol is bigger | Wikipedia (Googol: Sagan, ~10^80 particles) ; Live Science (googol exceeds hydrogen atoms in observable universe) | Wikipedia page read; Live Science snippet only |

Year of coinage left out: Wikipedia says 1920 (Milton born 1911), Guinness/MathWorld say 1938 (first print). Whether the "Google" spelling was an accident (Live Science) or deliberate (Wikipedia) is disputed, so the narration only says "bas spelling alag".
| C6 | Kasner used googol to contrast huge numbers with infinity; googolplex also named by the nephew | Wikipedia (Googol: 'Kasner used it to illustrate the difference between an unimaginably large number and infinity'; the cited Kasner & Newman passage attributes both names to the nephew) ; Wonderopolis | Wikipedia page read; Wonderopolis snippet only |

Skipped: Kasner heirs/lawsuit, 1e100.net.
## Proof photos: none (abstract number); drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'tech', hero: { emoji: '🔍', anim: 'pulse' }, hero2: { emoji: '💯', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'tech', labels: [{ text: 'GOOGOL =', at: 0.2, until: 's2', fill: KB.W }],
       big: [{ text: '10¹⁰⁰', at: 's2', y: 640, size: 170, col: KB.Y, stroke: 16 }], stamp: { text: '1 + 100 ZERO!', at: 's2+1.0', y: 820, size: 74 } },
  3: { bg: 'sunset', hero: { emoji: '🧒', anim: 'bob' }, labels: [{ text: 'NAAM KISNE RAKHA?', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '9 SAAL KA BACHCHA!', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'tech', hero: { emoji: '📘', anim: 'bob' }, hero2: { emoji: '🔍', at: 's2', anim: 'pulse' }, labels: [{ text: '1940 · KASNER KI KITAAB', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: 'GOOGOL → GOOGLE', at: 's2+0.3', y: 600, size: 84, col: KB.W, stroke: 14 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🌌', anim: 'spin' }, labels: [{ text: 'BRAHMAAND KE ATOM ≈ 10⁸⁰', at: 0.2, fill: KB.W }],
       stamp: { text: 'GOOGOL = 10¹⁰⁰ · KAHIN BADA!', at: 's2+1.2', y: 650, size: 58 } },
  6: { bg: 'space', hero: { emoji: '♾️', anim: 'pulse' }, hero2: { emoji: '🤯', at: 's3', anim: 'shake' }, labels: [{ text: 'GOOGOL ≠ INFINITY', at: 0.2, until: 's2', fill: KB.W }, { text: 'NUMBER KABHI KHATAM NAHI', at: 's2', until: 's3', fill: KB.Y }],
       stamp: { text: 'GOOGOLPLEX = 1 + GOOGOL ZERO!', at: 's3+0.6', y: 560, size: 56 } },
  7: { bg: 'tech', hero: { emoji: '🔍', anim: 'shake' }, labels: [{ text: 'JAB BHI "GOOGLE" KARO...', at: 0.2, until: 's2' }],
       stamp: { text: '100 ZERO WAALA NUMBER!', at: 's2+0.3', size: 70 } },
  8: { cta: true },
};""",
 photos={}, avoid=["a single coinage year (1920 vs 1938 conflict)", "'Google typo' as certain", "Google logo/brand imagery"],
 verify_note="Googol = 10^100, named by 9-year-old Milton Sirotta (Kasner's nephew), popularised in 1940 book, Google = misspelling of googol, ~10^80 atoms in observable universe (Wikipedia, MathWorld, Live Science).",
 caption="Google ka naam ek number se aaya hai: 1 ke baad poore 100 zero! 🔍\n\nIs number ka naam hai googol (10^100). Aur yeh naam rakha ek 9 saal ke bachche ne: Milton Sirotta, ganitagya Edward Kasner ka bhatija! Kasner ne 1940 ki apni kitaab mein ise mashhoor kiya. Kai saal baad Google banaane waalon ne isi se naam rakha, bas spelling alag, matlab dher saari jaankaari! Aur poore dikhne waale brahmaand mein lagbhag 10^80 atom hain, googol usse bhi kahin bada hai. Phir bhi googol infinity ke aas-paas bhi nahi!\n\nSources: Wikipedia (Googol, History of Google), Wolfram MathWorld, Live Science.\n\nComment karo: tumhe pata tha Google ek number hai? 👇",
 yt_title="Google Ka Naam Ek Number Se Aaya! 🔢 Googol | Kya Baat Facts #Shorts",
 comment="Pata tha Google ek number hai? 👇",
 tags=["#KyaBaatFacts", "#NumbersKaJaadu", "#Googol", "#Maths", "#Numbers", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "GOOGLE KA NAAM?", "stamp": "EK NUMBER SE!", "line": "1 followed by 100 zeros", "badge": "NUMBERS KA JAADU", "art_shift": 0},
 score_prompt="Clever digital underscore: ticking clock-like synth arpeggios and soft glitchy percussion with a curious counting tension under the setup, a playful bright lift for the 'nine-year-old named it' surprise, a big shimmering swell at the 'Googol to Google' reveal around 25 seconds, a vast cosmic pad for the universe line, then an upbeat bouncy groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] गूगल का नाम, एक नंबर से आया है!", "en": "Google is named after a number!", "card": ["GOOGLE KA NAAM?", "EK NUMBER SE!"]},
        {"hi": "[curious] एक नौ साल के बच्चे ने, सबसे मशहूर नंबरों में से एक का नाम रखा!", "en": "A 9-year-old named a famous giant number!", "card": ["9 SAAL KE BACHCHE NE", "NUMBER KA NAAM RAKHA!"]}])
