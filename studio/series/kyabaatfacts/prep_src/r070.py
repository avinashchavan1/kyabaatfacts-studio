import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R070", title="Shatranj ke 64 khaane aur chawal ke daane", category="Numbers Ka Jaadu",
 shots=[
  {"en": "One grain of rice on a chessboard, doubled on every square... and all the world's rice wouldn't be enough!",
   "units": ["[excited] शतरंज के पहले ख़ाने पे चावल का एक दाना, हर ख़ाने पे डबल...", "[amazed] और दुनिया का सारा चावल भी कम पड़ जाए!"],
   "card": [["1 DAANA, HAR KHAANE PE DOUBLE", None], ["DUNIYA KA CHAWAL KAM!", "#FF4B3E"]]},
  {"en": "There's an old story: the inventor of chess asked a king for this as his reward. It's a legend... but the maths is completely real!",
   "units": ["[curious] एक पुरानी कहानी है: शतरंज बनाने वाले ने राजा से यही इनाम माँगा.", "[playfully] कहानी तो किंवदंती है... पर गणित, पूरा सच्चा!"],
   "cite": "Wheat and chessboard problem (legend)"},
  {"en": "1, 2, 4, 8... by square 10 it's 512 grains. By square 20, over 5 lakh!",
   "units": ["[curious] एक, दो, चार, आठ... दसवें ख़ाने पे, पाँच सौ बारह दाने.", "[amazed] बीसवें ख़ाने पे, पाँच लाख से ज़्यादा!"],
   "cite": "Maths: 2ⁿ⁻¹"},
  {"en": "And across all 64 squares: about 1,845 crore crore grains! That's 18 followed by 18 zeros! Kya baat hai!",
   "units": ["[curious] और पूरे चौंसठ ख़ानों में मिलाकर...", "[amazed] करीब अठारह सौ पैंतालीस करोड़-करोड़ दाने! यानी अठारह के बाद, अठारह ज़ीरो!", "क्या बात है!"],
   "cite": "Maths: 2⁶⁴ − 1", "reveal": True},
  {"en": "If one grain weighs about 25 milligrams, that's around 460 billion tonnes. The world grows about 535 million tonnes of rice a year... so over 800 years' worth!",
   "units": ["[curious] अगर एक दाना करीब पच्चीस मिलीग्राम का मानो, तो ये हुआ करीब चार सौ साठ अरब टन.", "[excited] दुनिया एक साल में करीब तिरेपन करोड़ टन चावल उगाती है... यानी आठ सौ साल से भी ज़्यादा का चावल!"],
   "cite": "FAO (Rice Market Monitor) · calculation"},
  {"en": "That's the power of doubling: small at first... then unstoppable!",
   "units": ["[playfully] यही है डबलिंग की ताक़त...", "[excited] पहले छोटी, फिर बेक़ाबू!"]},
  {"cta": True}],
 claims=[
  {"claim": "The chessboard-and-grains reward story is a legend (often told with wheat or rice); the doubling maths is exact", "ref": "Wheat and chessboard problem (legend)", "sources": ["https://en.wikipedia.org/wiki/Wheat_and_chessboard_problem"]},
  {"claim": "Square n holds 2^(n−1) grains: square 10 = 512, square 20 = 524,288; total over 64 squares = 2^64 − 1 = 18,446,744,073,709,551,615 (~1.845 × 10^19)", "ref": "Maths (calculation)", "sources": ["https://en.wikipedia.org/wiki/Wheat_and_chessboard_problem"]},
  {"claim": "At ~25 mg per grain that is ~461 billion tonnes; world rice production is ~535 million tonnes (milled, 2023/24) → ~860 years", "ref": "FAO Rice Market Monitor; calculation", "sources": ["https://openknowledge.fao.org/server/api/core/bitstreams/0640f1d6-f2a3-4282-87c7-e0be6a4df820/content"]}],
 research="""# R070 · Shatranj ke 64 khaane aur chawal ke daane (Numbers Ka Jaadu)

Researched 1 Dec 2026 by web search (result text read) + calculation (python).

| # | Claim | Sources |
|---|---|---|
| C1 | The reward story is a legend (said on screen: "kahaani kimvadanti hai, ganit sachcha") | https://en.wikipedia.org/wiki/Wheat_and_chessboard_problem |
| C2 | 2^(n−1): sq 10 = 512; sq 20 = 524,288; total 2^64−1 = 18,446,744,073,709,551,615 ≈ 1.845e19 ("1,845 crore crore") | calculation |
| C3 | 25 mg/grain (stated as an assumption) → 4.61e11 t; FAO 2023/24 world rice 535.2 Mt (milled) → ~862 years ("800 saal se zyada") | FAO Rice Market Monitor ; calculation |

No photos: the maths is the visual.
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '♟️', anim: 'bob' }, hero2: { emoji: '🍚', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: 'PURAANI KAHAANI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KAHAANI KIMVADANTI · GANIT SACHCHA!', at: 's2+0.3', y: 560, size: 52 } },
  3: { bg: 'yellow', hero: { emoji: '🌾', anim: 'pulse' },
       list: { items: ['1 → 2 → 4 → 8 ...', 'KHAANA 10 = 512', 'KHAANA 20 = 5,24,288'], at: 0.4, gap: 1.6, y: 380 } },
  4: { bg: 'night', hero: { emoji: '🤯', anim: 'shake' }, big: { text: '18,446,744,073,709,551,615', at: 0.4, y: 520, size: 52, col: KB.Y, stroke: 8 },
       stamp: { text: '18 KE BAAD 18 ZERO!', at: 's2+0.3', y: 620, size: 70 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '⚖️', anim: 'bob' }, labels: [{ text: 'AGAR 1 DAANA ≈ 25 MG', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '~460 ARAB TON', at: 0.6, until: 's2', y: 600, size: 84, col: KB.RED },
       stamp: { text: '800+ SAAL KA CHAWAL!', at: 's2+0.6', y: 560, size: 74 } },
  6: { bg: 'yellow', hero: { emoji: '📈', anim: 'pulse' }, labels: [{ text: 'DOUBLING KI TAAKAT', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PEHLE CHHOTI, PHIR BEKAABOO!', at: 's2+0.3', size: 60 } },
  7: { cta: true },
};""",
 avoid=["presenting the legend as history", "a grain weight without saying it's an assumption"],
 verify_note="2^64−1 grains (maths); legend framed as legend; 25 mg/grain assumption → ~461 bn t vs FAO 535 Mt/yr → ~860 years.",
 caption="Shatranj ke pehle khaane pe chawal ka ek daana, har khaane pe double... aur duniya ka saara chawal bhi kam pad jaaye! ♟️🍚\n\nKahaani kimvadanti hai, par ganit sachcha: khaana 10 = 512 daane, khaana 20 = 5 laakh+, aur 64 khaanon mein kul 18,446,744,073,709,551,615 daane! Ek daana ~25 mg maano toh ~460 arab ton, jabki duniya saal mein ~53.5 crore ton chawal ugaati hai: 800 saal se zyada ka chawal!\n\nSources: FAO Rice Market Monitor + simple maths.\n\nComment karo: double karne ka jaadu aur kahaan dikhta hai? 👇",
 yt_title="Shatranj Pe Chawal Double Karo, Duniya Ka Chawal Kam! ♟️ | Kya Baat Facts #Shorts",
 comment="Doubling ka jaadu aur kahaan? 👇",
 tags=["#KyaBaatFacts", "#NumbersKaJaadu", "#Chess", "#Maths", "#Rice", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "1 DAANA, DOUBLE...", "stamp": "DUNIYA KA CHAWAL KAM!", "line": "Rice grains on a chessboard", "badge": "NUMBERS KA JAADU", "art_shift": 0},
 score_prompt="Regal, clever storytelling underscore: a courtly sitar and tabla theme, a counting motif that doubles in pace square by square, tension rising with the numbers, a huge cosmic lift at the '18 followed by 18 zeros' reveal around 30 seconds, playful for the loop. No vocals.",
 hooks=[{"hi": "[excited] शतरंज पे चावल का एक दाना, हर ख़ाने पे डबल... दुनिया का सारा चावल कम पड़ जाए!", "en": "Double rice on a chessboard; the world runs out!", "card": ["1 DAANA, HAR KHAANE PE DOUBLE", "DUNIYA KA CHAWAL KAM!"]},
        {"hi": "[amazed] शतरंज के आख़िरी ख़ाने के लिए, आठ सौ साल का चावल चाहिए!", "en": "The last square needs 800 years of rice!", "card": ["64 KHAANE =", "800 SAAL KA CHAWAL!"]}])
