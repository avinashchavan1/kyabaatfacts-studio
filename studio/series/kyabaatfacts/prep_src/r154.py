import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R154", title="Rasgulla kiska? Bengal vs Odisha", category="Khaane Ka Itihaas",
 shots=[
  {"en": "Whose rasgulla is it? Two Indian states fought over it for years, and both won!",
   "units": ["[excited] रसगुल्ला किसका है? इस पर, दो राज्य सालों तक लड़े...", "[amazed] और दोनों जीत गए!"],
   "card": [["RASGULLA KISKA?", None], ["BENGAL vs ODISHA!", "#FF4B3E"]]},
  {"en": "Everyone agrees it comes from eastern India. But exactly where? That's disputed.",
   "units": ["[curious] ये तो सब मानते हैं, कि रसगुल्ला, पूर्वी भारत से आया.", "[playfully] पर ठीक कहाँ से? यहीं झगड़ा है!"],
   "cite": "Wikipedia (Rasgulla) · BBC"},
  {"en": "Bengal's side: the soft, spongy white rosogolla is believed to have been introduced in Kolkata in 1868 by sweet maker Nobin Chandra Das.",
   "units": ["[excited] बंगाल कहता है: नरम, स्पंजी, सफ़ेद रोशोगोल्ला...", "[curious] माना जाता है, अठारह सौ अड़सठ में, कोलकाता के हलवाई, नोबिन चंद्र दास ने शुरू किया."],
   "cite": "Wikipedia (Rasgulla) · The Print"},
  {"en": "Odisha's side: rasgulla is offered at the Jagannath Temple in Puri, in a ritual that temple scholars say is centuries old.",
   "units": ["[excited] ओडिशा कहता है: पुरी के जगन्नाथ मंदिर में, रसगुल्ला चढ़ाया जाता है.", "[curious] और मंदिर के विद्वान कहते हैं, ये परंपरा सदियों पुरानी है."],
   "cite": "Wikipedia (Rasgulla) · Business Standard"},
  {"en": "In 2017, West Bengal got a GI tag for 'Banglar Rasogolla'. Then in 2019, Odisha got its own GI tag for 'Odisha Rasagola'! Kya baat hai!",
   "units": ["[curious] दो हज़ार सत्रह में, बंगाल को मिला, 'बांग्लार रोशोगोल्ला' का जी-आई टैग.", "[amazed] फिर दो हज़ार उन्नीस में, ओडिशा को भी मिला, 'ओडिशा रसगोला' का अपना जी-आई टैग!", "क्या बात है!"],
   "cite": "Wikipedia (Rasgulla) · Business Standard · Scroll", "reveal": True},
  {"en": "But a GI tag protects each state's own style. It doesn't decide who invented it. So the real origin is still debated.",
   "units": ["[serious] पर जी-आई टैग, हर राज्य के अपने स्टाइल को बचाता है.", "[thoughtfully] ये तय नहीं करता, कि रसगुल्ला किसने बनाया. तो असली जन्मस्थान, आज भी बहस में है."],
   "cite": "Wikipedia (Rasgulla) · The Print"},
  {"en": "So whose rasgulla is it? Both of theirs... and everyone who eats it!",
   "units": ["[playfully] तो रसगुल्ला किसका है?", "[excited] दोनों का... और हर खाने वाले का!"]},
  {"cta": True}],
 claims=[
  {"claim": "The dessert originated in eastern India, but the exact place of origin is disputed between West Bengal and Odisha", "ref": "Wikipedia (Rasgulla); BBC", "sources": ["https://en.wikipedia.org/wiki/Rasgulla", "https://www.bbc.com/news/world-asia-41993262"]},
  {"claim": "The spongy white rosogolla is believed to have been introduced in Kolkata in 1868 by confectioner Nobin Chandra Das (other Bengal claimants exist)", "ref": "Wikipedia (Rasgulla); The Print", "sources": ["https://en.wikipedia.org/wiki/Rasgulla", "https://theprint.in/report/why-bengal-is-celebrating-a-gi-tag-and-what-it-means/16430"]},
  {"claim": "In Odisha it is offered at the Puri Jagannath Temple (Niladri Bije); temple scholars say the tradition is centuries old", "ref": "Wikipedia (Rasgulla); Business Standard", "sources": ["https://en.wikipedia.org/wiki/Rasgulla", "https://www.business-standard.com/article/current-affairs/odisha-wants-gi-tag-for-its-own-brand-of-rasagola-117111501411_1.html"]},
  {"claim": "West Bengal got GI status for Banglar Rosogolla in 2017; Odisha got GI status for Odisha Rasagola in 2019", "ref": "Wikipedia (Rasgulla); Business Standard; Scroll", "sources": ["https://en.wikipedia.org/wiki/Rasgulla", "https://www.business-standard.com/article/pti-stories/odisha-rasagola-bags-much-awaited-gi-tag-119072900974_1.html", "https://scroll.in/latest/932160/scroll_in"]},
  {"claim": "The GI registry clarified that the 2017 tag covered the Bengal variant, not the sweet's origin", "ref": "Wikipedia (Rasgulla); The Print", "sources": ["https://en.wikipedia.org/wiki/Rasgulla", "https://theprint.in/report/why-bengal-is-celebrating-a-gi-tag-and-what-it-means/16430"]}],
 research="""# R154 · Rasgulla kiska? Bengal vs Odisha (Khaane Ka Itihaas)

Researched 4 Dec 2026. Network here reaches only Wikipedia/Commons/NCBI/Nature: BBC, Business Standard, Scroll, The Print are "snippet only" (web search result text).

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Eastern India origin agreed; exact place disputed (West Bengal vs Odisha) | https://en.wikipedia.org/wiki/Rasgulla ; BBC 15 Nov 2017 (cited in the article) | Wikipedia page read; BBC not opened |
| C2 | Spongy rosogolla "believed to have been introduced" in Kolkata, 1868, Nobin Chandra Das; other claimants (Braja Moira 1866, Haradhan Moira) | Wikipedia ; The Print | Wikipedia page read; The Print snippet only |
| C3 | Offered at Puri Jagannath Temple (Niladri Bije / Bachanika); scholars claim tradition dates to the 12th century, texts 300+ years old | Wikipedia ; Business Standard 15 Nov 2017 (Odisha: prasad during Rath Yatra) | Wikipedia page read; BS snippet only. Narration says "scholars kehte hain... sadiyon puraani" (no exact century: it is a claim) |
| C4 | GI: Banglar Rosogolla Nov 2017; Odisha Rasagola July 2019 | Wikipedia ; Business Standard (PTI 29 Jul 2019) ; Scroll | Wikipedia page read; others snippet only |
| C5 | Registry: GI for the Bengal variant, Odisha could claim its own | Wikipedia ; The Print | Wikipedia page read; snippet only |

PLAN note "disputed - say so": shots 2 and 6 say the origin is still debated; both states' claims are given as claims ("Bengal kehta hai", "Odisha kehta hai", "maana jaata hai").
Skipped: Pahala folklore, Rasagola Dibasa, Sri Chaitanya/dela rasagulla, which version is "better".
## Proof photos: TODO. Planned (CC BY-SA, Commons was rate-limiting downloads): 'File:Rasgulla.jpg' (HrichikHv, shot 3) and 'File:Rasgullas from Odisha and Bengal.jpg' (Utcursch/Psubhashish, shot 6). Drawn art for now.
""",
 vis_js="""const VIS = {
  1: { bg: 'kitchen', hero: { emoji: '🥣', anim: 'bob' }, hero2: { emoji: '🏆', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'kitchen', hero: { emoji: '🗺️', anim: 'bob' }, labels: [{ text: 'PURVI BHAARAT · SAB MAANTE', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'PAR THEEK KAHAAN? JHAGDA!', at: 's2+0.3', y: 560, size: 62 } },
  3: { bg: 'kitchen', hero: { emoji: '🥣', anim: 'pulse' }, labels: [{ text: 'BENGAL KEHTA HAI...', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '1868 · KOLKATA · NOBIN CHANDRA DAS', at: 's2+0.3', y: 560, size: 50 } },
  4: { bg: 'sunset', hero: { emoji: '🛕', anim: 'bob' }, labels: [{ text: 'ODISHA KEHTA HAI...', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'PURI MANDIR · SADIYON PURAANI?', at: 's2+0.3', y: 560, size: 56 } },
  5: { bg: 'kitchen', hero: { emoji: '🏷️', anim: 'shake' }, hero2: { emoji: ['🏷️', '🏷️'], at: 's2', anim: 'pulse' },
       stamp: [{ text: '2017 · BENGAL KO GI TAG', at: 0.6, until: 's2', y: 560, size: 66 }, { text: '2019 · ODISHA KO BHI!', at: 's2+0.3', y: 560, size: 76 }], kya: 's3' },
  6: { bg: 'kitchen', hero: { emoji: '⚖️', anim: 'bob' }, stamp: { text: 'GI = STYLE, JANM NAHI', at: 's2+0.6', y: 560, size: 70 } },
  7: { bg: 'kitchen', hero: { emoji: ['🥣', '❤️'], anim: 'bob' }, labels: [{ text: 'RASGULLA KISKA?', at: 0.2, until: 's2' }],
       stamp: { text: 'DONO KA... AUR TUMHAARA!', at: 's2+0.3', size: 70 } },
  8: { cta: true },
};""",
 photos={},
 avoid=["declaring a winner on origin", "exact century for the Puri tradition", "mocking either state"],
 verify_note="Origin disputed (eastern India agreed); Bengal: Nobin Chandra Das 1868 (believed); Odisha: Puri Jagannath offering (claimed centuries old); GI 2017 Banglar Rosogolla, 2019 Odisha Rasagola; GI covers variants, not origin (Wikipedia, BBC, Business Standard, Scroll, The Print).",
 caption="Rasgulla kiska hai? Is par do raajya saalon tak lade... aur dono jeet gaye! 🥣\n\nYeh sab maante hain ki rasgulla purvi Bhaarat se aaya, par theek kahaan se, yahi jhagda hai. Bengal: naram, spongy roshogolla maana jaata hai 1868 mein Kolkata ke Nobin Chandra Das ne shuru kiya. Odisha: Puri ke Jagannath Mandir mein rasgulla chadhaaya jaata hai, aur vidvaan kehte hain yeh parampara sadiyon puraani hai. 2017 mein Bengal ko 'Banglar Rosogolla' ka GI tag mila, 2019 mein Odisha ko 'Odisha Rasagola' ka! Par GI tag style bachaata hai, janm-sthaan tay nahi karta.\n\nSources: Wikipedia, BBC, Business Standard, Scroll, The Print.\nPhotos: Wikimedia Commons (credits on screen).\n\nComment karo: tum kis team mein ho? 👇",
 yt_title="Rasgulla Kiska? Bengal vs Odisha 🥣 | Kya Baat Facts #Shorts",
 comment="Tum kis team mein ho? 👇",
 tags=["#KyaBaatFacts", "#KhaaneKaItihaas", "#Rasgulla", "#Bengal", "#Odisha", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "RASGULLA KISKA?", "stamp": "BENGAL vs ODISHA!", "line": "Both got a GI tag", "badge": "KHAANE KA ITIHAAS", "art_shift": 0},
 score_prompt="Sweet-shop rivalry underscore: playful Bengali-folk style dotara and flute against Odia-style mardala percussion trading phrases, light comic tension under the setup, a joyful festive lift with bells at the 'both states got a GI tag' reveal around 30 seconds, a thoughtful pause, then a warm bouncy groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] रसगुल्ला किसका है? इस पर, दो राज्य सालों तक लड़े, और दोनों जीत गए!", "en": "Two states fought over rasgulla, and both won!", "card": ["RASGULLA KISKA?", "BENGAL vs ODISHA!"]},
        {"hi": "[curious] एक मिठाई, जिसके दो जी-आई टैग हैं!", "en": "One sweet, two GI tags!", "card": ["EK MITHAAI", "DO GI TAG!"]}])
