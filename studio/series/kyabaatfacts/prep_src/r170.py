import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R170", title="Samundar ke paani mein ghula hai karodon ton sona!", category="Samundar Ke Raaz",
 shots=[
  {"en": "There's gold dissolved in seawater! But how much? The answer will surprise you!",
   "units": ["[excited] समुंदर के पानी में, सोना घुला हुआ है!", "[curious] पर कितना? जवाब, सबको चौंका देगा!"],
   "card": [["SAMUNDAR MEIN", None], ["GHULA HAI SONA!", "#FF4B3E"]]},
  {"en": "You'll often read online that the oceans hold about 20 million tonnes of gold! But that's an old estimate.",
   "units": ["[curious] इंटरनेट पर अक्सर लिखा मिलता है, कि समुंदर में, क़रीब दो करोड़ टन सोना है!", "[playfully] लेकिन ये, एक पुराना अंदाज़ा है."],
   "cite": "Popular estimate (Atlas Obscura · Geology In)"},
  {"en": "Cleaner measurements after 1988 showed the old numbers were about a thousand times too high. The old samples were contaminated!",
   "units": ["[serious] उन्नीस सौ अठासी के बाद के, ज़्यादा साफ़ measurements से पता चला, पुराने आँकड़े, लगभग हज़ार गुना ज़्यादा थे!", "[curious] वजह? पुराने सैंपल में, गंदगी मिली हुई थी."],
   "cite": "Wikipedia (Gold) · Earth and Planetary Science Letters (1990)"},
  {"en": "By the newer numbers, the oceans may hold around 15,000 tonnes of gold... spread so thin that there's about one gram in a hundred million tonnes of water! Kya baat hai!",
   "units": ["[curious] नए हिसाब से, समुंदर में शायद, क़रीब पंद्रह हज़ार टन सोना है...", "[amazed] पर इतना फैला हुआ, कि दस करोड़ टन पानी में, सिर्फ़ एक ग्राम!", "क्या बात है!"],
   "cite": "Wikipedia (Gold) · NOAA", "reveal": True},
  {"en": "In the 1920s, the famous scientist Fritz Haber tried to get gold out of the sea. He found so little that it wasn't worth it, and he gave up!",
   "units": ["[curious] उन्नीस सौ बीस के दशक में, मशहूर scientist Fritz Haber ने, समुंदर से सोना निकालने की कोशिश की.", "[sadly] पर सोना इतना कम मिला, कि उन्होंने हार मान ली!"],
   "cite": "Wikipedia (Fritz Haber · Gold)"},
  {"en": "So yes, there's gold dissolved in the sea... but there's still no cheap way to get it out!",
   "units": ["[playfully] तो हाँ, समुंदर में सोना घुला तो है...", "[excited] पर उसे निकालने का, आज भी कोई सस्ता तरीक़ा नहीं!"]},
  {"cta": True}],
 claims=[
  {"claim": "A widely repeated popular figure says the oceans hold about 20 million tons of gold (often attributed to NOAA)", "ref": "Atlas Obscura; Geology In", "sources": ["https://atlasobscura.com/articles/gold-ocean-sea-hoax-science-water-boom-rush-treasure", "https://www.geologyin.com/2017/07/there-are-20-million-tons-of-gold-in.html"]},
  {"claim": "Measured gold in seawater is 10-30 parts per quadrillion, three orders of magnitude below pre-1988 literature values, which suffered from contamination", "ref": "Wikipedia (Gold, 'Seawater'); Falkner & Edmond 1990", "sources": ["https://en.wikipedia.org/wiki/Gold", "https://doi.org/10.1016/0012-821X(90)90060-B"]},
  {"claim": "At 10 parts per quadrillion the oceans would hold about 15,000 tonnes of gold; NOAA: about one gram per 100 million metric tons of water (Atlantic and north Pacific), no cost-effective extraction", "ref": "Wikipedia (Gold); NOAA Ocean Service", "sources": ["https://en.wikipedia.org/wiki/Gold", "https://oceanservice.noaa.gov/facts/gold.html"]},
  {"claim": "In the 1920s Fritz Haber tried to extract gold from seawater and concluded it was uneconomic (concentration much lower than reported)", "ref": "Wikipedia (Fritz Haber; Gold)", "sources": ["https://en.wikipedia.org/wiki/Fritz_Haber", "https://en.wikipedia.org/wiki/Gold"]}],
 research="""# R170 · Samundar ke paani mein ghula hai karodon ton sona! (Samundar Ke Raaz · estimate)

Researched 4 Dec 2026. Wikipedia fetched with curl (page read); NOAA, Atlas Obscura and Geology In are blocked by this session's
network, so they are "snippet only".

**Angle changed:** the title's "karodon ton" (≈ 20 million tons) is the popular, old figure. Modern measurements (Falkner & Edmond 1990,
cited by Wikipedia) put it about a thousand times lower, ~15,000 tonnes at 10 parts per quadrillion. The reel says gold IS dissolved,
presents 20 million tons as an old/popular estimate, and gives the newer number as "shaayad" (may be). The title can stay as the hook
claim in the plan, but the on-screen hook is "Samundar mein ghula hai sona!" (no tonnage).

| # | Claim | Sources | Checked |
|---|---|---|---|
| C1 | Popular figure: ~20 million tons (often attributed to NOAA) | Atlas Obscura ; Geology In | snippet only (NOAA's own page snippet says "difficult to say exactly how much") |
| C2 | 10-30 ppq measured; pre-1988 values ~1000x too high (contamination) | https://en.wikipedia.org/wiki/Gold ("Seawater") ; Falkner & Edmond 1990 (EPSL) | Wikipedia page read ; paper not read (cited) |
| C3 | ~15,000 t at 10 ppq; ~1 g per 100 million t water; no cost-effective extraction | Wikipedia Gold ; NOAA Ocean Service "Is there gold in the ocean?" | Wikipedia page read ; NOAA snippet only |
| C4 | Haber, 1920s, concluded extraction uneconomic | https://en.wikipedia.org/wiki/Fritz_Haber ; Wikipedia Gold (4,000 samples, avg 0.004 ppb) | page read |

Skipped: dollar values ("$700 trillion"), Jernegan swindle (fine story, length), gold on the seabed (different topic).
## Proof photo: Commons "Gold-cat06c.jpg" (Robert M. Lavinsky, CC BY-SA 3.0), shot 4: a native gold nugget, to show what "15,000 tonnes" is made of.
""",
 vis_js="""const VIS = {
  1: { bg: 'ocean', hero: { emoji: '🌊', anim: 'bob' }, hero2: { emoji: '🪙', at: 's2', anim: 'spin' }, card: true },
  2: { bg: 'ocean', hero: { emoji: '📱', anim: 'bob' }, labels: [{ text: 'INTERNET PAR: ~2 CRORE TON?', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'PURAANA ANDAAZA!', at: 's2+0.3', y: 560, size: 88 } },
  3: { bg: 'sea', hero: { emoji: '🧪', anim: 'shake' }, labels: [{ text: '1988 KE BAAD · SAAF MEASUREMENTS', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: '~1000X ZYAADA THE!', at: 1.2, until: 's2', y: 690, size: 80, col: KB.Y, stroke: 12 },
       stamp: { text: 'SAMPLE MEIN GANDAGI!', at: 's2+0.3', y: 560, size: 76 } },
  4: { bg: 'ocean', proof: { key: 'gold', at: 0.3, len: 's2', label: 'ASLI · SONE KA DALA', credit: 'Robert M. Lavinsky · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.45], zoom: 1.4, notes: [{ x: 0.5, y: 0.45, r: 0.14, at: 1.2, text: 'ASLI SONA', tx: 0.5, ty: 0.85 }] },
       counter: { from: 0, to: 15000, unit: 'TON?', at: 's2+0.1', dur: 1.2, y: 700, until: 's3', col: KB.Y },
       hero: { emoji: '🌊', anim: 'bob' }, stamp: { text: '10 CRORE TON PAANI = 1 GRAM!', at: 's2+1.4', y: 510, size: 54 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '⚗️', anim: 'bob' }, hero2: { emoji: '🏳️', at: 's2', anim: 'shake' }, labels: [{ text: '1920s · FRITZ HABER KI KOSHISH', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'BAHUT KAM SONA!', at: 's2+0.3', y: 560, size: 90 } },
  6: { bg: 'ocean', hero: { emoji: '🌊', anim: 'bob' }, labels: [{ text: 'SONA GHULA TO HAI...', at: 0.2, until: 's2' }],
       stamp: { text: 'SASTA TAREEKA NAHI!', at: 's2+0.3', size: 84 } },
  7: { cta: true },
};""",
 photos={"gold": "proof_gold.jpg"},
 media=[{"file": "src/proof_gold.jpg", "what": "Native gold nugget (Alaska)", "source": "https://commons.wikimedia.org/w/index.php?curid=10449221", "license": "CC BY-SA 3.0", "credit": "Robert M. Lavinsky / Wikimedia Commons", "shot": 4}],
 avoid=["'20 million tons' stated as fact", "dollar values of ocean gold", "claims that ocean gold can be mined profitably"],
 verify_note="Popular 20 million tons figure = old estimate (Atlas Obscura, Geology In); measured 10-30 ppq, pre-1988 values ~1000x too high (Wikipedia Gold, Falkner & Edmond 1990); ~15,000 t; NOAA ~1 g per 100 million t; Haber 1920s uneconomic.",
 caption="Samundar ke paani mein sona ghula hua hai! Par kitna? Jawaab chaunka dega 🌊🪙\n\nInternet par aksar likha milta hai: lagbhag 2 crore ton. Lekin yeh puraana andaaza hai. 1988 ke baad ke saaf measurements se pata chala, puraane aankde lagbhag 1000 guna zyaada the (samples mein gandagi thi). Naye hisaab se shaayad lagbhag 15,000 ton, aur itna phaila hua ki 10 crore ton paani mein sirf 1 gram! 1920s mein Fritz Haber ne isse nikaalne ki koshish ki, par haar maan li.\n\nSources: Wikipedia (Gold, Fritz Haber), Falkner & Edmond 1990, NOAA Ocean Service, Atlas Obscura.\nPhoto: Robert M. Lavinsky, CC BY-SA 3.0, Wikimedia Commons.\n\nComment karo: tum samundar se sona nikaalte? 👇",
 yt_title="Samundar Mein Ghula Hai Sona! Par Kitna? 🌊🪙 | Kya Baat Facts #Shorts",
 comment="Tum samundar se sona nikaalte? 👇",
 tags=["#KyaBaatFacts", "#SamundarKeRaaz", "#Gold", "#Ocean", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SAMUNDAR MEIN", "stamp": "GHULA HAI SONA!", "line": "But how much?", "badge": "SAMUNDAR KE RAAZ", "art_shift": 0},
 score_prompt="Deep-sea treasure underscore: low ocean swells, sonar pings and shimmering glints under the setup, a suspicious detective-style pizzicato as the old estimate is questioned, a sparkling golden lift at the 'one gram in a hundred million tonnes' reveal around 30 seconds, then a playful adventurous groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] समुंदर के पानी में, सोना घुला हुआ है!", "en": "There's gold dissolved in seawater!", "card": ["SAMUNDAR MEIN", "GHULA HAI SONA!"]},
        {"hi": "[curious] दस करोड़ टन समुंदर के पानी में, सिर्फ़ एक ग्राम सोना!", "en": "One gram of gold in 100 million tonnes of seawater!", "card": ["10 CRORE TON PAANI", "SIRF 1 GRAM SONA!"]}])
