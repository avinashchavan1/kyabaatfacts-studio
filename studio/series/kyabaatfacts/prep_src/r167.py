import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R167", title="Purani khidkiyon ka kaanch neeche mota kyun? Kaanch behta hai?", category="Science Wala Sach", kind="M",
 shots=[
  {"en": "Why is old window glass thicker at the bottom? People say glass slowly flows! But that's a myth!",
   "units": ["[excited] पुरानी खिड़कियों का काँच, नीचे से मोटा क्यों होता है? लोग कहते हैं, काँच धीरे-धीरे बहता है!", "[playfully] लेकिन ये एक myth है!"],
   "card": [["KAANCH BEHTA HAI?", None], ["MYTH!", "#FF4B3E"]]},
  {"en": "In the old days, glass was spun round and round into a big flat disc, like a plate, called crown glass. Thin at the edges, thick in the middle!",
   "units": ["[curious] पुराने ज़माने में, काँच को घुमा-घुमाकर, एक बड़ी गोल थाली जैसा बनाया जाता था, इसे crown glass कहते हैं.", "[excited] किनारे पतले, और बीच का हिस्सा मोटा!"],
   "cite": "Wikipedia (Crown glass)"},
  {"en": "Panes were cut from that disc, so many were thicker on one side. And fitters often put the thick side at the bottom, because it looked sturdier!",
   "units": ["[curious] फिर उस थाली से टुकड़े काटे जाते थे, तो कई टुकड़े एक तरफ़ से मोटे होते थे.", "[playfully] और कारीगर अक्सर, मोटी तरफ़ नीचे लगा देते थे, क्योंकि वो देखने में ज़्यादा मज़बूत लगता था!"],
   "cite": "Wikipedia · Corning Museum of Glass"},
  {"en": "A 2017 study did the maths for Westminster Abbey's glass from the year 1268. At most, it could flow about one nanometre in a billion years! Kya baat hai!",
   "units": ["[curious] दो हज़ार सत्रह की एक स्टडी ने, वेस्टमिंस्टर ऐबी के, बारह सौ अड़सठ वाले काँच का हिसाब लगाया...", "[amazed] वो काँच, ज़्यादा से ज़्यादा, एक अरब साल में, सिर्फ़ एक नैनोमीटर बह सकता है!", "क्या बात है!"],
   "cite": "Wikipedia (Glass) · Penn State", "reveal": True},
  {"en": "So once glass is solid, it doesn't flow in any human lifetime. Today's perfectly even float glass became common only in the 1960s.",
   "units": ["[serious] यानी जमने के बाद, काँच इंसान की ज़िंदगी में, बहता ही नहीं.", "[curious] आज का एकदम बराबर float glass, उन्नीस सौ साठ के दशक में आम हुआ."],
   "cite": "Wikipedia (Glass)"},
  {"en": "So window glass doesn't flow... it's the glassmaker's handiwork!",
   "units": ["[playfully] तो खिड़की का काँच बहता नहीं...", "[excited] ये तो बनाने वाले का कमाल है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Old windows are sometimes thicker at the bottom, offered as evidence that glass flows; this is incorrect: once solidified, glass stops flowing, and the unevenness was there from manufacture", "ref": "Wikipedia (Glass, 'Reputed flow'); Scientific American", "sources": ["https://en.wikipedia.org/wiki/Glass", "https://www.scientificamerican.com/article/fact-fiction-glass-liquid/"]},
  {"claim": "Crown glass was spun into a flat disc; thinnest at the edge, thicker toward the centre (bullseye); panes were cut from the disc", "ref": "Wikipedia (Crown glass)", "sources": ["https://en.wikipedia.org/wiki/Crown_glass_(window)", "https://www.newportrestoration.org/?p=5783"]},
  {"claim": "Fitters often installed uneven panes with the thicker side down, as it looked more stable", "ref": "Corning Museum of Glass; Newport Restoration", "sources": ["https://oldblog.cmog.org/?p=7689", "https://www.newportrestoration.org/?p=5783"]},
  {"claim": "A 2017 study of Westminster Abbey glass (from 1268) found a maximum flow rate of about 1 nm per billion years", "ref": "Wikipedia (Glass); Penn State News", "sources": ["https://en.wikipedia.org/wiki/Glass", "https://www.psu.edu/news/research/story/researcher-uses-westminster-abbey-windows-shine-light-glass-myth"]},
  {"claim": "Near-perfect float glass became widespread only in the 1960s", "ref": "Wikipedia (Glass)", "sources": ["https://en.wikipedia.org/wiki/Glass"]}],
 research="""# R167 · Purani khidkiyon ka kaanch neeche mota kyun? Kaanch behta hai? (Science Wala Sach · myth)

Researched 4 Dec 2026. Pages fetched with curl where the network allowed (Wikipedia); other sites blocked by the proxy, so their
support is from search-result text ("snippet only").

| # | Claim | Sources | Checked |
|---|---|---|---|
| C1 | Thick-bottom windows are not evidence of flow; solid glass stops flowing; unevenness was there from manufacture | https://en.wikipedia.org/wiki/Glass ("Reputed flow") ; Scientific American "Fact or Fiction?: Glass Is a (Supercooled) Liquid" | Wikipedia page read ; SciAm snippet only |
| C2 | Crown glass spun into a disc, thin edge, thick centre (bullseye), panes cut from it | https://en.wikipedia.org/wiki/Crown_glass_(window) ; Newport Restoration | Wikipedia page read ; Newport snippet only |
| C3 | Fitters often put the thick side down (looked more stable) | Corning Museum of Glass blog ; Newport Restoration | snippet only (both) — softened to "aksar" (often) |
| C4 | 2017 study, Westminster Abbey glass from 1268: max flow ~1 nm per billion years | https://en.wikipedia.org/wiki/Glass ; Penn State News | Wikipedia page read ; Penn State snippet only |
| C5 | Float glass widespread from the 1960s | https://en.wikipedia.org/wiki/Glass | page read |

Notes: "Glass is a supercooled liquid" debate (structure) skipped; reel is only about flow. Dropped "some old panes are thicker at the top"
(single Flickr note). 1998 estimate (10^32 years) skipped: numbers differ between sources.
## Proof photo: Commons "Bulls eye glass pane.jpg" (b3tarev3, public domain), shot 2: crown-glass panes with the thick bullseye centres.
""",
 vis_js="""const VIS = {
  1: { bg: 'sky', hero: { emoji: '🪟', anim: 'shake' }, card: true },
  2: { bg: 'sky', proof: { key: 'bullseye', at: 0.3, len: 's2+1.6', label: 'ASLI · CROWN GLASS KA BEECH', credit: '', focus: [0.45, 0.72], zoom: 1.5, notes: [{ x: 0.45, y: 0.73, r: 0.09, at: 1.3, text: 'BEECH KA MOTA HISSA!', tx: 0.5, ty: 0.42 }] },
       hero: { emoji: '💿', anim: 'spin' }, labels: [{ text: 'GHUMA-GHUMAAKAR GOL THAALI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'KINAARE PATLE, BEECH MOTA!', at: 's2+1.7', y: 560, size: 62 } },
  3: { bg: 'sky', hero: { emoji: '🔪', anim: 'bob' }, hero2: { emoji: '🪟', at: 's2', anim: 'bob' }, labels: [{ text: 'THAALI SE TUKDE KAATE', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'MOTI TARAF NEECHE!', at: 's2+0.3', y: 560, size: 80 } },
  4: { bg: 'night', hero: { emoji: '⛪', anim: 'bob' }, labels: [{ text: '2017 STUDY · KAANCH SAAL 1268', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: '1 nm / 1 ARAB SAAL', at: 's2+0.3', y: 660, size: 76, col: KB.Y, stroke: 12 },
       stamp: { text: 'ZYAADA SE ZYAADA!', at: 's2+1.6', y: 500, size: 66 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🧊', anim: 'pulse' }, labels: [{ text: 'JAMNE KE BAAD: BAHTA NAHI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'FLOAT GLASS · 1960s', at: 's2+0.3', y: 560, size: 76 } },
  6: { bg: 'sky', hero: { emoji: '🪟', anim: 'bob' }, labels: [{ text: 'KAANCH BAHTA NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'BANAANE WAALE KA KAMAAL!', at: 's2+0.3', size: 70 } },
  7: { cta: true },
};""",
 photos={"bullseye": "proof_bullseye.jpg"}, avoid=["'glass is a liquid'", "'some panes are thicker at the top' (single weak source)", "1998 10^32-year figure"],
 verify_note="Thick-bottom myth debunked (Wikipedia Glass 'Reputed flow'), crown glass disc thin edge/thick centre (Wikipedia Crown glass), fitters often put thick side down (CMOG, Newport Restoration snippets), 2017 Westminster Abbey study 1 nm per billion years (Wikipedia, Penn State), float glass 1960s.",
 caption="Puraani khidkiyon ka kaanch neeche se mota kyun? Log kehte hain kaanch behta hai. Yeh myth hai! 🪟\n\nPuraane zamaane mein kaanch ko ghuma-ghumaakar ek badi gol thaali banaate the: kinaare patle, beech mota. Usse kaate tukde ek taraf mote hote the, aur kaarigar aksar moti taraf neeche lagaate the. 2017 ki ek study ne Westminster Abbey ke 1268 waale kaanch ka hisaab lagaaya: zyaada se zyaada 1 nanometre har 1 arab saal mein!\n\nSources: Wikipedia (Glass, Crown glass), Penn State News, Scientific American, Corning Museum of Glass.\n\nComment karo: tumne yeh myth suna tha? 👇",
 yt_title="Kaanch Behta Hai? 🪟 Puraani Khidkiyon Ka Sach | Kya Baat Facts #Shorts",
 comment="Tumne yeh myth suna tha? 👇",
 tags=["#KyaBaatFacts", "#ScienceWalaSach", "#Glass", "#MythBusted", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "KAANCH BEHTA HAI?", "stamp": "MYTH!", "line": "Why old windows are thicker at the bottom", "badge": "SCIENCE WALA SACH", "art_shift": 0},
 score_prompt="Curious myth-buster underscore: glassy chimes and soft ticking clock under the setup, a playful pizzicato build while the old glass disc is spun and cut, a bright shimmering 'busted!' lift at the 'one nanometre in a billion years' reveal around 30 seconds, then a bouncy upbeat groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] पुरानी खिड़कियों का काँच, नीचे से मोटा क्यों होता है? लोग कहते हैं, काँच बहता है!", "en": "Old window glass is thicker at the bottom. Does glass flow?", "card": ["KAANCH BEHTA HAI?", "MYTH!"]},
        {"hi": "[curious] आठ सौ साल पुराना काँच, एक अरब साल में, सिर्फ़ एक नैनोमीटर बहेगा!", "en": "800-year-old glass: 1 nanometre per billion years!", "card": ["1 ARAB SAAL MEIN", "SIRF 1 NANOMETRE!"]}])
