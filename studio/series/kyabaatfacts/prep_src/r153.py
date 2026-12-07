import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R153", title="Iceland mein machhar nahi the... phir 2025 mein mil gaye!", category="Ajeeb Duniya",
 shots=[
  {"en": "Iceland had no mosquitoes at all... then, in 2025, someone found some!",
   "units": ["[excited] आइसलैंड में, एक भी मच्छर नहीं था...", "[surprised] फिर दो हज़ार पच्चीस में, किसी को मच्छर मिल गए!"],
   "card": [["ICELAND MEIN MACHHAR?", None], ["2025 MEIN MILE!", "#FF4B3E"]]},
  {"en": "Mosquitoes live on almost every land on Earth, except Antarctica and a few islands. Iceland was famous as one of those mosquito-free places.",
   "units": ["[curious] मच्छर, धरती की लगभग हर ज़मीन पर रहते हैं, बस अंटार्कटिका और कुछ द्वीपों को छोड़कर.", "[impressed] और आइसलैंड, मच्छर-फ़्री जगह के तौर पर मशहूर था!"],
   "cite": "Wikipedia (Mosquito) · Live Science"},
  {"en": "Why? Scientists aren't sure. One theory: Iceland's winters keep freezing and thawing, so mosquitoes wake up, then freeze before finishing their life cycle.",
   "units": ["[curious] क्यों? वैज्ञानिक पक्का नहीं जानते.", "[thoughtfully] एक थ्योरी है: वहाँ सर्दियों में, बार-बार बर्फ़ जमती और पिघलती है.", "[curious] तो मच्छर जाग जाते हैं, और अपनी ज़िंदगी पूरी होने से पहले, फिर जम जाते हैं."],
   "cite": "Wikipedia (Mosquito) · Britannica"},
  {"en": "Then in October 2025, insect lover Björn Hjaltason spotted mosquitoes in Kjós, near Reykjavík. Experts confirmed: three mosquitoes, two females and one male! Kya baat hai!",
   "units": ["[curious] फिर अक्टूबर दो हज़ार पच्चीस में, कीड़ों के शौक़ीन, ब्योर्न ह्यालटासन को, रेक्याविक के पास, मच्छर दिखे.", "[amazed] एक्सपर्ट्स ने पक्का किया: तीन मच्छर, दो मादा, एक नर!", "क्या बात है!"],
   "cite": "NPR · Wikipedia (Culiseta annulata)", "reveal": True},
  {"en": "The species, Culiseta annulata, can survive cold winters by hiding in sheds and basements. It probably arrived with ships or cargo.",
   "units": ["[curious] ये प्रजाति, कुलिसेटा एनुलाटा, सर्दियों में, शेड और बेसमेंट में छिपकर बच सकती है.", "[serious] शायद ये, जहाज़ या सामान के साथ आए."],
   "cite": "NPR · Wikipedia (Culiseta annulata)"},
  {"en": "But here's the twist: in summer 2026, no new mosquitoes were found. So nobody knows yet if they'll stay.",
   "units": ["[surprised] पर ट्विस्ट ये है: दो हज़ार छब्बीस की गर्मियों में, एक भी नया मच्छर नहीं मिला!", "[thoughtfully] तो अभी कोई नहीं जानता, कि ये रुकेंगे या नहीं."],
   "cite": "Wikipedia (Mosquito, Culiseta annulata) · UNRIC"},
  {"en": "So is Iceland mosquito-free again? Keep watching... and keep your mosquito net ready!",
   "units": ["[playfully] तो क्या आइसलैंड फिर से मच्छर-फ़्री है?", "[excited] देखते रहो, और मच्छरदानी तैयार रखो!"]},
  {"cta": True}],
 claims=[
  {"claim": "Mosquitoes occur in every land region except Antarctica and a few islands; Iceland was mosquito-free", "ref": "Wikipedia (Mosquito); Live Science", "sources": ["https://en.wikipedia.org/wiki/Mosquito", "https://www.livescience.com/animals/mosquitos/are-there-any-countries-with-no-mosquitoes"]},
  {"claim": "The reason is not certain; one theory is that sudden mid-winter warm spells make mosquitoes emerge and then freeze before completing their life cycle", "ref": "Wikipedia (Mosquito); Britannica", "sources": ["https://en.wikipedia.org/wiki/Mosquito", "https://www.britannica.com/one-good-fact/what-country-has-no-mosquitos"]},
  {"claim": "In October 2025 Björn Hjaltason found mosquitoes (Culiseta annulata) in Kjós; two females and one male were confirmed by the Natural Science Institute of Iceland", "ref": "NPR; Wikipedia (Culiseta annulata)", "sources": ["https://www.npr.org/2025/10/22/nx-s1-5582748/iceland-mosquitoes-first-time", "https://en.wikipedia.org/wiki/Culiseta_annulata"]},
  {"claim": "Culiseta annulata is cold-tolerant, overwinters as an adult sheltering in outbuildings/basements; likely arrived via shipping/freight", "ref": "NPR; Wikipedia (Culiseta annulata)", "sources": ["https://www.npr.org/2025/10/22/nx-s1-5582748/iceland-mosquitoes-first-time", "https://en.wikipedia.org/wiki/Culiseta_annulata"]},
  {"claim": "None were found over the summer of 2026; whether they establish is unknown", "ref": "Wikipedia (Mosquito; Culiseta annulata, citing Vísir 18 Sep 2026); UNRIC", "sources": ["https://en.wikipedia.org/wiki/Culiseta_annulata", "https://unric.org/en/the-last-mosquito-free-bastion-has-fallen/"]}],
 research="""# R153 · Iceland mein machhar nahi the... phir 2025 mein mil gaye! (Ajeeb Duniya)

Researched 4 Dec 2026. Network here reaches only Wikipedia/Commons/NCBI/Nature: NPR, Britannica, UNRIC, Live Science are "snippet only" (web search result text).

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Mosquitoes everywhere except Antarctica and a few islands; Iceland was mosquito-free | https://en.wikipedia.org/wiki/Mosquito ; Live Science | Wikipedia page read; Live Science snippet only |
| C2 | Theory: freeze-thaw / sudden mid-winter warm spells | Wikipedia (Mosquito) ; Britannica One Good Fact ("scientists are unsure... one theory") | Wikipedia page read; Britannica snippet only. Framed as "ek theory", "pakka nahi jaante" |
| C3 | 16 Oct 2025, Björn Hjaltason, Kjós; 2 females + 1 male confirmed | NPR 22 Oct 2025 ; https://en.wikipedia.org/wiki/Culiseta_annulata | NPR snippet only; Wikipedia page read ("On 16 October 2025 it became the first mosquito species with both male and females identified in Iceland") |
| C4 | Cold-tolerant, overwinters as adult in sheds/cellars; likely arrived with freight | NPR ; Wikipedia (Culiseta annulata) | NPR snippet only; Wikipedia page read (overwinters in adult stage) |
| C5 | None seen over summer 2026; establishment unknown | Wikipedia (Mosquito + Culiseta annulata, both citing Vísir 18 Sep 2026) ; UNRIC ("no new discoveries this year") | Wikipedia page read; UNRIC snippet only |

PLAN note "verify 2025 reports": verified. Important update found: no new mosquitoes in summer 2026, so the reel ends on "nobody knows yet if they'll stay" instead of "Iceland now has mosquitoes". The "only Antarctica is mosquito-free now" line was dropped (Wikipedia says Antarctica and a few islands, and the 2026 update makes it shaky).
Skipped: exact find site (garden vs farm), climate-change cause (reported as likely, not proven).
## Proof photos: NASA GSFC_20171208_Archive_e000775 (shot 4, Iceland in winter, public domain). TODO: mosquito photo 'File:Culiseta annulata 02.JPG' (CC BY-SA 4.0, shot 5) - Commons was rate-limiting downloads.
""",
 vis_js="""const VIS = {
  1: { bg: 'sky', hero: { emoji: '🦟', anim: 'fly' }, hero2: { emoji: '😱', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🌍', anim: 'spin', y: 1130, size: 150 }, labels: [{ text: 'MACHHAR: LAGBHAG HAR JAGAH', at: 0.2, until: 's2', fill: KB.W }],
       list: { items: ['ANTARCTICA · NAHI', 'KUCH DWEEP · NAHI', 'ICELAND · NAHI!'], at: 's2', gap: 1.0, y: 560 } },
  3: { bg: 'night', hero: { emoji: '❄️', anim: 'spin' }, hero2: { emoji: '🧊', at: 's3', anim: 'shake' }, labels: [{ text: 'PAKKA NAHI PATA · EK THEORY', at: 0.2, until: 's2', fill: KB.W }],
       stamp: [{ text: 'JAMO · PIGHLO · JAMO!', at: 's2+0.3', until: 's3', y: 560, size: 76 }, { text: 'MACHHAR JAAGE... PHIR JAME', at: 's3+0.2', y: 560, size: 62 }] },
  4: { bg: 'sky', proof: { key: 'iceland', at: 0.3, len: 's2', label: 'ASLI · SARDI MEIN ICELAND (NASA)', credit: 'NASA · public domain', focus: [0.35, 0.5], zoom: 1.35, notes: [{ x: 0.28, y: 0.46, r: 0.06, at: 1.2, text: 'KJOS · YAHAN MILE', tx: 0.32, ty: 0.78 }] },
       hero: { emoji: '🔎', anim: 'pulse' }, labels: [{ text: 'OCT 2025 · KJOS', at: 's2', until: 's2+0.6', fill: KB.W }],
       counter: { from: 0, to: 3, unit: 'MACHHAR!', at: 's2+0.3', dur: 1.0, y: 620, col: KB.Y }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🚢', anim: 'bob' }, stamp: { text: 'SHAAYAD JAHAAZ SE AAYE', at: 's2+0.2', y: 560, size: 66 } },
  6: { bg: 'sky', hero: { emoji: '☀️', anim: 'spin' }, hero2: { emoji: '🤷', at: 's2', anim: 'bob' }, labels: [{ text: 'GARMI 2026 · 0 NAYE MACHHAR', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'RUKENGE? PATA NAHI!', at: 's2+0.3', y: 560, size: 78 } },
  7: { bg: 'sky', hero: { emoji: ['🦟', '🛏️'], anim: 'bob' }, labels: [{ text: 'ICELAND PHIR MACHHAR-FREE?', at: 0.2, until: 's2' }],
       stamp: { text: 'MACHHARDAANI READY!', at: 's2+0.3', size: 78 } },
  8: { cta: true },
};""",
 media=[{"file": "src/proof_iceland.jpg", "what": "Iceland in winter seen by NASA's Terra satellite", "source": "https://images.nasa.gov/details/GSFC_20171208_Archive_e000775", "license": "public domain", "credit": "NASA", "shot": 4}],
 photos={"iceland": "proof_iceland.jpg"},
 avoid=["'Iceland now has mosquitoes' as settled (none found summer 2026)", "'only Antarctica is mosquito-free'", "climate change as proven cause"],
 verify_note="Mosquitoes everywhere except Antarctica/few islands; freeze-thaw theory (uncertain); Oct 2025 Kjós find, 2F+1M Culiseta annulata; cold-tolerant, likely via freight; none found summer 2026 (Wikipedia, NPR, Britannica, UNRIC, Live Science).",
 caption="Iceland mein ek bhi machhar nahi tha... phir 2025 mein kisi ko machhar mil gaye! 🦟\n\nMachhar dharti ki lagbhag har zameen par rehte hain, bas Antarctica aur kuch dweepon ko chhodkar, aur Iceland machhar-free mashhoor tha. Kyon? Pakka nahi pata, ek theory hai ki wahan sardiyon mein baar-baar barf jamti aur pighalti hai. Oct 2025 mein Björn Hjaltason ko Kjós mein machhar dikhe: 3 machhar, 2 maada, 1 nar (Culiseta annulata). Par twist: 2026 ki garmiyon mein ek bhi naya machhar nahi mila. Rukenge ya nahi, abhi koi nahi jaanta!\n\nSources: Wikipedia (Mosquito, Culiseta annulata), NPR, Britannica, UNRIC, Live Science.\nPhoto: NASA (public domain).\n\nComment karo: tumhare shehar mein machhar kitne hain? 👇",
 yt_title="Iceland Mein Machhar Nahi The... Phir Mil Gaye! 🦟 | Kya Baat Facts #Shorts",
 comment="Tumhare shehar mein machhar kitne hain? 👇",
 tags=["#KyaBaatFacts", "#AjeebDuniya", "#Iceland", "#Mosquito", "#Nature", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "ICELAND MEIN MACHHAR?", "stamp": "2025 MEIN MILE!", "line": "And then they vanished?", "badge": "AJEEB DUNIYA", "art_shift": 0},
 score_prompt="Icy Nordic underscore: shimmering glassy synths, soft wind and a buzzing insect-like string tremolo creeping in as tension under the setup, a sharp surprised orchestral hit with bright bells at the 'three mosquitoes confirmed' reveal around 30 seconds, a hushed questioning pause for the 2026 twist, then a playful bouncy groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] आइसलैंड में, एक भी मच्छर नहीं था... फिर दो हज़ार पच्चीस में मिल गए!", "en": "Iceland had no mosquitoes... until 2025!", "card": ["ICELAND MEIN MACHHAR?", "2025 MEIN MILE!"]},
        {"hi": "[curious] एक देश, जहाँ मच्छर थे ही नहीं!", "en": "A country with no mosquitoes!", "card": ["EK DESH", "BINA MACHHAR KE!"]}])
