import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R105", title="Shani Shingnapur: jahan gharon mein darwaze nahi", category="Desh Ke Ajoobe",
 shots=[
  {"en": "In a village in Maharashtra, houses traditionally have no doors! Just an empty door frame.",
   "units": ["[excited] महाराष्ट्र के एक गाँव में, घरों में दरवाज़े ही नहीं होते!", "[playfully] बस खाली चौखट!"],
   "card": [["EK GAANV JAHAN", None], ["GHARON MEIN DARWAZE NAHI!", "#FF4B3E"]]},
  {"en": "This is Shani Shingnapur, in Ahmednagar district. It's famous for its temple of Lord Shani.",
   "units": ["[curious] ये है शनि शिंगणापुर, अहमदनगर ज़िले में.", "[curious] ये शनि देव के मंदिर के लिए मशहूर है."],
   "cite": "Wikipedia · Deccan Herald (IANS)"},
  {"en": "People here believe Lord Shani himself protects the village. So no doors, and no locks either.",
   "units": ["[curious] यहाँ के लोग मानते हैं, कि ख़ुद शनि देव गाँव की रक्षा करते हैं.", "[playfully] इसलिए ना दरवाज़े, ना ताले!"],
   "cite": "Deccan Herald (IANS) · Wikipedia"},
  {"en": "In 2011, UCO Bank even opened a branch here, called India's first 'lockless' bank! Kya baat hai!",
   "units": ["[excited] दो हज़ार ग्यारह में, यूको बैंक ने यहाँ एक ब्रांच भी खोली...", "[amazed] जिसे भारत का पहला 'लॉकलेस' बैंक कहा गया!", "क्या बात है!"],
   "cite": "Daily FT / AFP (2011) · Wikipedia", "reveal": True},
  {"en": "But honestly: the 'zero crime' story isn't perfect. Some thefts were reported from 2010 onward, and some villagers have asked for doors.",
   "units": ["[serious] पर सच बताऊँ, 'ज़ीरो क्राइम' वाली बात पूरी तरह सही नहीं.", "[serious] दो हज़ार दस के बाद कुछ चोरियों की ख़बरें आईं, और कुछ लोगों ने दरवाज़े भी माँगे."],
   "cite": "AFP via Gulf News · Wikipedia"},
  {"en": "Still, a whole village without doors, trusting each other... that's a rare sight!",
   "units": ["[playfully] फिर भी, बिना दरवाज़ों का पूरा गाँव, एक-दूसरे पे भरोसा...", "[excited] ऐसा नज़ारा बहुत कम मिलता है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Houses in Shani Shingnapur traditionally have door frames but no doors or locks", "ref": "Deccan Herald (IANS); Wikipedia", "sources": ["https://www.deccanherald.com/india/temple-town-doorless-homes-gets-2385506", "https://en.wikipedia.org/wiki/Shani_Shingnapur"]},
  {"claim": "Village in Ahmednagar district, Maharashtra, known for its Shani temple; residents believe Shani protects it", "ref": "Wikipedia; Deccan Herald", "sources": ["https://en.wikipedia.org/wiki/Shani_Shingnapur"]},
  {"claim": "UCO Bank opened a 'lockless' branch there in January 2011, described as the first in India", "ref": "Daily FT (AFP); Wikipedia", "sources": ["https://www.ft.lk/financial-services/god-as-guard-bank-in-india-opens-e28098locklesse28099-branch/42-15325", "https://en.wikipedia.org/wiki/Shani_Shingnapur"]},
  {"claim": "Thefts were reported in 2010 and 2011 and later; some villagers have asked for doors", "ref": "Gulf News (AFP); Wikipedia", "sources": ["https://gulfnews.com/world/doorless-india-village-sure-thieves-wont-be-knocking-1.1436710", "https://en.wikipedia.org/wiki/Shani_Shingnapur"]}],
 research="""# R105 · Shani Shingnapur: jahan gharon mein darwaze nahi (Desh Ke Ajoobe)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Door frames, no doors/locks | https://www.deccanherald.com/india/temple-town-doorless-homes-gets-2385506 ; https://en.wikipedia.org/wiki/Shani_Shingnapur |
| C2 | Ahmednagar, Shani temple, belief in protection | Wikipedia |
| C3 | UCO Bank lockless branch, Jan 2011 | https://www.ft.lk/financial-services/god-as-guard-bank-in-india-opens-e28098locklesse28099-branch/42-15325 |
| C4 | Thefts 2010/2011+, some want doors | Gulf News (AFP) ; Wikipedia |

Framed honestly: "zero crime" is a belief, not a record. Skipped: "never a police complaint" and police-station claims (unverified/contested).
## Proof photo: TODO `shani` (shot 2): the Shani Shingnapur temple / a doorless house (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🏠', anim: 'shake' }, card: true },
  2: { bg: 'sunset', proof: { key: 'shani', at: 0.3, len: 's2+1', label: 'ASLI · SHANI SHINGNAPUR', credit: '', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🛕', anim: 'bob' }, labels: [{ text: 'AHMEDNAGAR, MAHARASHTRA', at: 's2+1', fill: KB.Y }] },
  3: { bg: 'sunset', hero: { emoji: '🔓', anim: 'shake' }, labels: [{ text: 'SHANI DEV KI RAKSHA (MAANYATA)', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NA DARWAZE, NA TAALE!', at: 's2+0.3', y: 560, size: 72 } },
  4: { bg: 'sunset', hero: { emoji: '🏦', anim: 'pulse' }, labels: [{ text: 'UCO BANK · 2011', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '"LOCKLESS" BRANCH!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '⚖️', anim: 'bob' }, labels: [{ text: 'ZERO CRIME? POORA SACH NAHI', at: 0.2, until: 's2', fill: KB.P }],
       stamp: { text: 'KUCH CHORIYAN HUI', at: 's2+0.3', y: 560, size: 76 } },
  6: { bg: 'sunset', hero: { emoji: '🤝', anim: 'bob' }, labels: [{ text: 'BINA DARWAZON KA GAANV', at: 0.2, until: 's2' }],
       stamp: { text: 'BHAROSA!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"shani": "proof_shani.jpg"},
 avoid=["'zero crime ever' as fact", "'no police station' claims", "'no doors anywhere today' (some homes now have them)"],
 verify_note="Doorless tradition, Shani belief, UCO lockless branch 2011, theft reports (Deccan Herald/IANS, AFP, Wikipedia). Crime record framed honestly.",
 caption="Maharashtra ke ek gaanv mein gharon mein darwaze hi nahi! Bas khaali chaukhat 🏠\n\nShani Shingnapur (Ahmednagar) ke log maante hain ki khud Shani Dev gaanv ki raksha karte hain, isliye na darwaze, na taale. 2011 mein UCO Bank ne yahan ek \"lockless\" branch bhi kholi! Par sach yeh bhi hai: 2010 ke baad kuch choriyon ki khabrein aayi aur kuch logon ne darwaze maange.\n\nSources: Deccan Herald (IANS), AFP, Wikipedia.\n\nComment karo: tum bina darwaze ke reh paoge? 👇",
 yt_title="Bina Darwaze Ka Gaanv! Shani Shingnapur 🏠 | Kya Baat Facts #Shorts",
 comment="Bina darwaze ke reh paoge? 👇",
 tags=["#KyaBaatFacts", "#DeshKeAjoobe", "#ShaniShingnapur", "#Maharashtra", "#India", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "EK GAANV JAHAN", "stamp": "DARWAZE NAHI!", "line": "Shani Shingnapur, Maharashtra", "badge": "DESH KE AJOOBE", "art_shift": 0},
 score_prompt="Warm Indian village underscore: soft tanpura drone, gentle dholak and a bansuri melody, curious and slightly mysterious under the setup, a bright lift at the 'lockless bank' reveal around 28 seconds, a thoughtful honest dip, then warm and hopeful for the loop. No vocals.",
 hooks=[{"hi": "[excited] महाराष्ट्र के एक गाँव में, घरों में दरवाज़े ही नहीं होते!", "en": "A village where houses have no doors!", "card": ["EK GAANV JAHAN", "GHARON MEIN DARWAZE NAHI!"]},
        {"hi": "[curious] एक बैंक, जिसके दरवाज़े पे ताला ही नहीं लगता!", "en": "A bank that never locks its doors!", "card": ["EK BANK JISME", "TAALA HI NAHI!"]}])
