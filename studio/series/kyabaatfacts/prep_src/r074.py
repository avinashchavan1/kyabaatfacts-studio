import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R074", title="Ladakh ki Magnetic Hill: gaadi upar kyun chadhti hai?", category="Desh Ke Ajoobe",
 shots=[
  {"en": "In Ladakh there's a hill where a car in neutral seems to roll uphill by itself! But the truth is even more interesting!",
   "units": ["[excited] लद्दाख में एक पहाड़ी है, जहाँ न्यूट्रल में खड़ी गाड़ी, अपने आप ऊपर चढ़ती दिखती है!", "[curious] पर सच, और भी मज़ेदार है!"],
   "card": [["GAADI KHUD UPAR CHADHE?", None], ["SACH KUCH AUR HAI!", "#FF4B3E"]]},
  {"en": "It's called Magnetic Hill, near Leh, on the Leh-Kargil highway. People say a magnet in the hill pulls cars.",
   "units": ["[curious] इसे कहते हैं मैग्नेटिक हिल, लेह के पास, लेह-कारगिल हाईवे पे.", "[playfully] लोग कहते हैं, पहाड़ी में चुंबक है जो गाड़ी खींचता है!"],
   "cite": "Incredible India · Maps of India"},
  {"en": "But the mountains all around hide the real horizon. Without a true horizon, our eyes can't judge which way is up.",
   "units": ["[curious] पर चारों तरफ़ के पहाड़, असली क्षितिज को छुपा देते हैं.", "[serious] और असली क्षितिज के बिना, आँखें समझ ही नहीं पातीं कि ऊपर कौन सा है."],
   "cite": "Discovery · Explorersweb"},
  {"en": "So the road that looks uphill is actually going slightly downhill! The car simply rolls down... it only looks like it's going up! Kya baat hai!",
   "units": ["[curious] तो जो सड़क चढ़ाई जैसी दिखती है, वो असल में हल्की ढलान है!", "[amazed] गाड़ी बस नीचे लुढ़क रही है... दिखती ऊपर जाती है!", "क्या बात है!"],
   "cite": "Maps of India · Discovery", "reveal": True},
  {"en": "Places like this are called 'gravity hills', and they exist in many countries. It's an optical illusion, not magic!",
   "units": ["[curious] ऐसी जगहों को कहते हैं 'ग्रैविटी हिल', और ये कई देशों में हैं.", "[excited] ये आँखों का धोखा है, जादू नहीं!"],
   "cite": "Explorersweb · Wikipedia"},
  {"en": "So the hill isn't pulling the car... it's tricking your eyes!",
   "units": ["[playfully] तो पहाड़ी गाड़ी नहीं खींचती...", "[excited] तुम्हारी आँखों को धोखा देती है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Magnetic Hill is near Leh on the Leh-Kargil highway in Ladakh; vehicles in neutral appear to roll uphill", "ref": "Incredible India; Maps of India", "sources": ["https://www.incredibleindia.gov.in/en/ladakh/leh/magnetic-hill", "https://www.mapsofindia.com/my-india/india/the-magnetic-hill-of-ladakh-gravity-defied-or-illusion"]},
  {"claim": "The surrounding mountains obstruct the horizon, the main factor in gravity-hill illusions", "ref": "Discovery; Explorersweb", "sources": ["https://discovery.com/exploration/are-these-hills-in-india-magnetic--supernatural--or-just-an-illu", "https://explorersweb.com/natural-wonders-gravity-hills"]},
  {"claim": "The apparent uphill road is actually downhill; cars roll down but appear to go up (optical illusion)", "ref": "Maps of India; Discovery; Wikipedia", "sources": ["https://www.mapsofindia.com/my-india/india/the-magnetic-hill-of-ladakh-gravity-defied-or-illusion", "https://en.wikipedia.org/wiki/Magnetic_Hill_(India)"]},
  {"claim": "Such 'gravity hills' occur in many countries", "ref": "Explorersweb", "sources": ["https://explorersweb.com/natural-wonders-gravity-hills"]}],
 research="""# R074 · Ladakh ki Magnetic Hill (Desh Ke Ajoobe)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Near Leh, Leh-Kargil highway; cars seem to roll uphill | https://www.incredibleindia.gov.in/en/ladakh/leh/magnetic-hill ; Maps of India |
| C2 | Obstructed horizon → illusion | Discovery ; https://explorersweb.com/natural-wonders-gravity-hills |
| C3 | Road actually slopes down | Maps of India ; https://en.wikipedia.org/wiki/Magnetic_Hill_(India) |
| C4 | Gravity hills worldwide | Explorersweb |

Skipped: "planes divert to avoid it" (unverified travel-site claim). Magnet theory mentioned only as what people say.
No photos: the famous viewpoint has a signboard (text); illustration via emojis.
""",
 vis_js="""const VIS = {
  1: { bg: 'sky', hero: { emoji: '🚗', anim: 'fly' }, hero2: { emoji: '⛰️', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🧲', anim: 'shake' }, labels: [{ text: 'MAGNETIC HILL · LEH', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: "'CHUMBAK KHEENCHTA HAI?'", at: 's2+0.2', y: 560, size: 66 } },
  3: { bg: 'sky', hero: { emoji: '🏔️', anim: 'bob' }, labels: [{ text: 'PAHAAD CHHUPAATE KSHITIJ', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '😵‍💫', at: 's2', anim: 'shake' }, stamp: { text: 'AANKHEIN CONFUSED!', at: 's2+0.3', y: 560, size: 78 } },
  4: { bg: 'sky', hero: { emoji: '📐', anim: 'pulse' }, labels: [{ text: 'DIKHTI CHADHAAI...', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🚗', at: 's2', anim: 'fly' }, stamp: { text: 'ASAL MEIN DHALAAN!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🌍', anim: 'pulse' }, labels: [{ text: "'GRAVITY HILLS' DUNIYA BHAR MEIN", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'AANKHON KA DHOKHA!', at: 's2+0.3', y: 560, size: 80 } },
  6: { bg: 'sky', hero: { emoji: '👀', anim: 'shake' }, labels: [{ text: 'PAHAADI GAADI NAHI KHEENCHTI...', at: 0.2, until: 's2' }],
       stamp: { text: 'AANKHON KO DHOKHA DETI!', at: 's2+0.3', size: 64 } },
  7: { cta: true },
};""",
 avoid=["magnet theory as fact", "'planes avoid the hill' claim"],
 verify_note="Location and phenomenon (Incredible India, Maps of India); obstructed horizon, downhill road, optical illusion, gravity hills elsewhere (Discovery, Explorersweb, Wikipedia).",
 caption="Ladakh mein ek pahaadi jahaan neutral mein khadi gaadi apne aap upar chadhti dikhti hai! Par sach aur mazedaar hai 🚗⛰️\n\nLeh ke paas Magnetic Hill pe log kehte hain chumbak khinchta hai. Asal mein chaaron taraf ke pahaad asli kshitij chhupa dete hain, aur aankhein samajh nahi paatin ki upar kaun sa hai. Jo sadak chadhaai lagti hai, woh hal ki dhalaan hai! Aisi 'gravity hills' duniya bhar mein hain: yeh aankhon ka dhokha hai, jaadu nahi.\n\nSources: Incredible India, Maps of India, Discovery, Explorersweb.\n\nComment karo: tum Ladakh gaye ho? 👇",
 yt_title="Ladakh Ki Magnetic Hill Ka Asli Sach! 🚗⛰️ | Kya Baat Facts #Shorts",
 comment="Ladakh gaye ho? 👇",
 tags=["#KyaBaatFacts", "#DeshKeAjoobe", "#Ladakh", "#MagneticHill", "#OpticalIllusion", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "GAADI KHUD UPAR CHADHE?", "stamp": "SACH KUCH AUR HAI!", "line": "The truth about Magnetic Hill", "badge": "DESH KE AJOOBE", "art_shift": 0},
 score_prompt="Mysterious-then-playful mountain underscore: airy Himalayan flute and a low magnetic hum, eerie suspense for the 'magnet' myth, a cheeky reveal sting and bright lift at 'it's actually downhill' around 30 seconds, bouncy for the loop. No vocals.",
 hooks=[{"hi": "[excited] लद्दाख में न्यूट्रल में खड़ी गाड़ी, अपने आप ऊपर चढ़ती दिखती है!", "en": "In Ladakh a car seems to roll uphill by itself!", "card": ["GAADI KHUD UPAR CHADHE?", "SACH KUCH AUR HAI!"]},
        {"hi": "[curious] मैग्नेटिक हिल में चुंबक नहीं... कुछ और है!", "en": "Magnetic Hill has no magnet. It's something else!", "card": ["MAGNETIC HILL?", "CHUMBAK NAHI!"]}])
