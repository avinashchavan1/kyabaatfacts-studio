import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R129", title="Button 5,000 saal pehle Sindhu ghaati mein!", category="Kisne Banaya?",
 shots=[
  {"en": "One of the oldest buttons ever found is about 5,000 years old, from the Indus Valley!",
   "units": ["[excited] दुनिया के सबसे पुराने बटनों में से एक, लगभग पाँच हज़ार साल पुराना है...", "[amazed] और वो मिला, सिंधु घाटी में!"],
   "card": [["5,000 SAAL PURAANA", None], ["BUTTON!", "#FF4B3E"]]},
  {"en": "It was found at Mohenjo-daro, one of the great cities of the Indus Valley Civilisation. It's made of shell, with holes drilled through it.",
   "units": ["[curious] ये मिला, मोहनजोदड़ो में, सिंधु घाटी सभ्यता के बड़े शहरों में से एक.", "[curious] ये सीप से बना है, और इसमें छेद किए गए हैं."],
   "cite": "Wikipedia · AramcoWorld"},
  {"en": "But here's the surprise: it was probably not used to close clothes. It was more likely an ornament, a decoration!",
   "units": ["[curious] पर सरप्राइज़ ये है: शायद ये कपड़े बंद करने के लिए नहीं था.", "[amazed] ज़्यादा संभावना है, ये सजावट के लिए था!"],
   "cite": "Ian McNeil (1990) via Wikipedia · AramcoWorld"},
  {"en": "So the button began as jewellery! Kya baat hai!",
   "units": ["[excited] यानी बटन की शुरुआत, एक गहने की तरह हुई!", "क्या बात है!"],
   "cite": "Wikipedia · AramcoWorld", "reveal": True},
  {"en": "Buttons with buttonholes for fastening clothes became common much later, in medieval Europe. And archaeologists say 'oldest' titles can change with new finds.",
   "units": ["[curious] कपड़े बंद करने वाले बटन, काज के साथ, बहुत बाद में, मध्यकालीन यूरोप में आम हुए.", "[serious] और पुरातत्वविद कहते हैं, 'सबसे पुराना' का ख़िताब, नई खोज से बदल सकता है."],
   "cite": "AramcoWorld · Young Scientist India"},
  {"en": "So next time you button your shirt... remember, it started 5,000 years ago, in the Indus Valley!",
   "units": ["[playfully] तो अगली बार शर्ट का बटन लगाओ...", "[excited] याद करना, इसकी कहानी पाँच हज़ार साल पहले, सिंधु घाटी से शुरू हुई!"]},
  {"cta": True}],
 claims=[
  {"claim": "One of the earliest known buttons, about 5,000 years old, is a shell button from Mohenjo-daro (Indus Valley Civilisation)", "ref": "Wikipedia (Indus inventions, citing McNeil 1990); AramcoWorld", "sources": ["https://en.wikipedia.org/wiki/List_of_inventions_and_discoveries_of_the_Indus_Valley_Civilisation", "https://www.aramcoworld.com/articles/2020/the-westward-journeys-of-buttons"]},
  {"claim": "Early buttons were used more as ornaments than fasteners", "ref": "Ian McNeil via Wikipedia; AramcoWorld", "sources": ["https://en.wikipedia.org/wiki/List_of_inventions_and_discoveries_of_the_Indus_Valley_Civilisation", "https://www.aramcoworld.com/articles/2020/the-westward-journeys-of-buttons"]},
  {"claim": "Functional buttons with buttonholes became common in medieval (13th-century) Europe; 'oldest' claims are provisional (Kenoyer)", "ref": "AramcoWorld; Young Scientist India", "sources": ["https://www.aramcoworld.com/articles/2020/the-westward-journeys-of-buttons", "https://www.youngscientistindia.org/kBase/Inventions/Buttons%2012-25.pdf"]}],
 research="""# R129 · Button 5,000 saal pehle Sindhu ghaati mein! (Kisne Banaya?)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | ~5,000-yr-old shell button, Mohenjo-daro | Wikipedia (Indus inventions, McNeil 1990) ; AramcoWorld |
| C2 | Ornament rather than fastener | McNeil via Wikipedia ; AramcoWorld |
| C3 | Buttonholes later, medieval Europe; "oldest" is provisional (Kenoyer) | AramcoWorld ; Young Scientist India |

Framed "one of the oldest" (Aramco mentions a possible Mehrgarh shell disc ~7000 BCE that may be a button or pendant). Skipped exact date ranges (sources differ).
## Proof photo: TODO `button` (shot 2): an Indus shell ornament/button from a museum collection (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🔘', anim: 'shake' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '🐚', anim: 'bob' }, labels: [{ text: 'MOHENJO-DARO', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SEEP + CHHED', at: 's2+0.3', y: 560, size: 100 } },
  3: { bg: 'sunset', hero: { emoji: '👕', anim: 'shake' }, labels: [{ text: 'KAPDE BAND KARNE? SHAAYAD NAHI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SAJAAVAT!', at: 's2+0.3', y: 560, size: 110 } },
  4: { bg: 'sunset', hero: { emoji: '💍', anim: 'pulse' }, stamp: { text: 'BUTTON = GEHNA!', at: 0.6, y: 560, size: 96 }, kya: 's2' },
  5: { bg: 'sunset', hero: { emoji: '🧥', anim: 'bob' }, labels: [{ text: 'KAAJ WALE BUTTON: BAAD MEIN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '"SABSE PURAANA" BADAL SAKTA', at: 's2+0.3', y: 560, size: 60 } },
  6: { bg: 'sunset', hero: { emoji: '👔', anim: 'bob' }, labels: [{ text: 'AGLI BAAR BUTTON LAGAO...', at: 0.2, until: 's2' }],
       stamp: { text: 'SINDHU GHAATI YAAD KARO!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};""",
 photos={"button": "proof_button.jpg"},
 avoid=["'the first button ever' as fact", "exact dates"],
 verify_note="~5,000-yr Mohenjo-daro shell button, ornamental use, buttonholes later in Europe, provisional 'oldest' (Wikipedia/McNeil, AramcoWorld, Young Scientist India).",
 caption="Duniya ke sabse puraane buttonon mein se ek lagbhag 5,000 saal purana hai, aur woh mila Sindhu ghaati mein! 🔘\n\nMohenjo-daro mein seep ka button mila, jismein chhed kiye gaye hain. Sarprise: shaayad yeh kapde band karne ke liye nahi, sajaavat ke liye tha! Yaani button ki shuruaat ek gehne ki tarah hui. Kaaj waale button bahut baad mein madhyakaaleen Europe mein aam hue.\n\nSources: Wikipedia (Ian McNeil), AramcoWorld, Young Scientist India.\n\nComment karo: tumhari shirt mein kitne button hain? 👇",
 yt_title="5,000 Saal Puraana Button! Sindhu Ghaati 🔘 | Kya Baat Facts #Shorts",
 comment="Shirt mein kitne button? 👇",
 tags=["#KyaBaatFacts", "#KisneBanaya", "#IndusValley", "#MohenjoDaro", "#History", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "5,000 SAAL PURAANA", "stamp": "BUTTON!", "line": "From the Indus Valley", "badge": "KISNE BANAYA?", "art_shift": 0},
 score_prompt="Ancient-meets-everyday underscore: earthy clay percussion, a soft bansuri melody and gentle plucked strings, curious and warm through the discovery, a sparkling jewellery-like chime lift at the 'button began as jewellery' reveal around 22 seconds, light and charming for the loop. No vocals.",
 hooks=[{"hi": "[excited] दुनिया के सबसे पुराने बटनों में से एक, सिंधु घाटी में मिला!", "en": "One of the oldest buttons: from the Indus Valley!", "card": ["5,000 SAAL PURAANA", "BUTTON!"]},
        {"hi": "[curious] पहले बटन, कपड़े बंद करने के लिए नहीं थे!", "en": "The first buttons didn't close clothes!", "card": ["PEHLE BUTTON", "SAJAAVAT KE LIYE!"]}])
