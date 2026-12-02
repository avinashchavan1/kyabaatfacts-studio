import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R047", title="'Rupee' ka matlab kya hai? Chaandi!", category="Shabdon Ki Kahani",
 shots=[
  {"en": "The 'rupee' in your pocket... do you know what the word means? Silver!",
   "units": ["[excited] तुम्हारी जेब में जो 'रुपया' है... उस शब्द का मतलब पता है?", "[amazed] चाँदी!"],
   "card": [["'RUPEE' KA MATLAB?", None], ["CHAANDI!", "#FF4B3E"]]},
  {"en": "It comes from the Sanskrit word 'rupya', which means coined silver. And 'rupya' itself comes from 'roop', meaning shape or image.",
   "units": ["[curious] ये आया है संस्कृत के शब्द 'रूप्य' से... मतलब, सिक्का बनी हुई चाँदी.", "[playfully] और 'रूप्य' बना है 'रूप' से... यानी शक्ल, छाप."],
   "cite": "Merriam-Webster (etymology)"},
  {"en": "Then in the 1540s, Sher Shah Suri issued a silver coin of 178 grains, about 11.6 grams... and named it 'Rupiya'!",
   "units": ["[serious] फिर पंद्रह सौ चालीस के दशक में, शेरशाह सूरी ने चाँदी का एक सिक्का चलाया...", "[excited] एक सौ अठहत्तर grain का, करीब साढ़े ग्यारह ग्राम... और नाम रखा, 'रुपिया'!"],
   "cite": "RBI · CSMVS Museum, Mumbai"},
  {"en": "The RBI itself calls that coin the forerunner of today's rupee. A name almost 500 years old! Kya baat hai!",
   "units": ["[curious] RBI खुद उस सिक्के को आज के रुपये का पूर्वज कहता है.", "[amazed] यानी करीब पाँच सौ साल पुराना नाम!", "क्या बात है!"],
   "cite": "RBI Monetary Museum", "reveal": True},
  {"en": "And the ₹ sign? Adopted only in 2010! Designed by D. Udaya Kumar, mixing the Devanagari 'ra' and the Roman 'R'.",
   "units": ["[curious] और ये ₹ का निशान? ये तो बस 2010 में अपनाया गया!", "[excited] डी. उदय कुमार ने बनाया, देवनागरी के 'र' और अंग्रेज़ी के 'R' को मिलाकर."],
   "cite": "Know India (Govt of India) · IMF F&D"},
  {"en": "So next time you count rupees... remember, you're counting 'silver'!",
   "units": ["[playfully] तो अगली बार रुपये गिनो...", "[excited] याद रखना, तुम असल में 'चाँदी' गिन रहे हो!"]},
  {"cta": True}],
 claims=[
  {"claim": "'Rupee' comes from Hindi/Urdu rupaiya, from Sanskrit rupya, 'coined silver'; rupya derives from rupa, 'shape, image'", "ref": "Merriam-Webster", "sources": ["https://www.merriam-webster.com/dictionary/rupee", "https://en.wikipedia.org/wiki/Rupee"]},
  {"claim": "Sher Shah Suri (1540s) issued a silver coin of 178 grains (~11.6 g) called the Rupiya", "ref": "RBI; CSMVS Museum", "sources": ["https://rbi.org.in/commonman/english/Currency/Scripts/Mughal.aspx", "https://csmvs.in/collections/rupiya-of-sher-shah-suri"]},
  {"claim": "The RBI describes Sher Shah's rupiya as the precursor of the modern rupee", "ref": "RBI Monetary Museum", "sources": ["https://rbi.org.in/commonman/english/Currency/Scripts/Mughal.aspx"]},
  {"claim": "The ₹ sign was adopted on 15 July 2010; designed by D. Udaya Kumar; blends Devanagari र and Roman R", "ref": "Know India (Govt of India); IMF F&D", "sources": ["https://knowindia.india.gov.in/national-identity-elements/currency-symbol.php", "https://www.imf.org/external/pubs/ft/fandd/2015/12/currency.htm"]}],
 research="""# R047 · 'Rupee' ka matlab kya hai? Chaandi! (Shabdon Ki Kahani)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | rupee < Hindi/Urdu rupaiya < Sanskrit rupya "coined silver"; rupya < rupa "shape, image" | https://www.merriam-webster.com/dictionary/rupee ; https://en.wikipedia.org/wiki/Rupee |
| C2 | Sher Shah Suri's silver Rupiya, 178 grains (11.6 g) | https://rbi.org.in/commonman/english/Currency/Scripts/Mughal.aspx ; https://csmvs.in/collections/rupiya-of-sher-shah-suri ; SBP museum |
| C3 | RBI: "precursor of the modern rupee"; 1540 → 2026 ≈ 486 yrs ("almost 500") | RBI |
| C4 | ₹ adopted 15 Jul 2010, D. Udaya Kumar, र + R | https://knowindia.india.gov.in/national-identity-elements/currency-symbol.php ; https://www.imf.org/external/pubs/ft/fandd/2015/12/currency.htm |

Skipped: Arthashastra "rupyarupa" and rupiah/rufiyaa cognates (only Wikipedia-level sources found); Dravidian-root theory (weak).

## Proof photo: TODO `coin` (shot 3): a Sher Shah Suri silver rupiya (museum photo, openly licensed).
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🪙', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'SANSKRIT: RUPYA', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['RUPYA = SIKKA BANI CHAANDI', 'ROOP = SHAKAL, CHHAAP'], at: 's2+0.2', gap: 1.4, y: 520 } },
  3: { bg: 'yellow', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: 'SHER SHAH SURI · 1540s', at: 0.2, until: 's2', fill: KB.Y }],
       proof: { key: 'coin', at: 's2', len: 4.0, label: 'ASLI · SHER SHAH KA RUPIYA', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       counter: { to: 178, unit: 'GRAIN · ~11.6 G', at: 's2+0.3', dur: 1.2, y: 600, col: KB.RED } },
  4: { bg: 'yellow', hero: { emoji: '🏛️', anim: 'pulse' }, labels: [{ text: 'RBI: AAJ KE RUPEE KA POORVAJ', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '~500 SAAL PURAANA NAAM!', at: 's2+0.2', y: 560, size: 66 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '₹', anim: 'pulse' }, labels: [{ text: '₹ SIGN · 2010', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: 'र + R = ₹', at: 's2+0.2', y: 600, size: 110 } },
  6: { bg: 'yellow', hero: { emoji: '🪙', anim: 'bob' }, labels: [{ text: 'RUPAYE GINO...', at: 0.2, until: 's2' }],
       stamp: { text: 'CHAANDI GIN RAHE HO!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"coin": "proof_coin.jpg"},
 avoid=["dollar or banknote emojis", "claiming Sher Shah invented the word (the Sanskrit word is older)"],
 verify_note="rupya 'coined silver' (Merriam-Webster); Sher Shah's 178-grain Rupiya, precursor of modern rupee (RBI, CSMVS); ₹ adopted 15 Jul 2010, D. Udaya Kumar (Know India, IMF).",
 caption="'Rupee' ka matlab pata hai? Chaandi! 🪙\n\nYeh shabd aaya hai Sanskrit 'rupya' se, matlab sikka bani chaandi (aur 'rupya' bana 'roop' se: shakal, chhaap). 1540s mein Sher Shah Suri ne 178 grain ka chaandi ka sikka chalaya aur naam rakha 'Rupiya'. RBI khud use aaj ke rupee ka poorvaj kehta hai. Aur ₹ ka nishaan? Bas 2010 mein aaya, D. Udaya Kumar ne banaya!\n\nSources: Merriam-Webster, RBI, CSMVS Museum, Govt of India (Know India), IMF.\n\nComment karo: tumhari jeb mein abhi kitni 'chaandi' hai? 👇",
 yt_title="'Rupee' Ka Matlab Kya Hai? Chaandi! 🪙 | Kya Baat Facts #Shorts",
 comment="Jeb mein kitni 'chaandi' hai? 👇",
 tags=["#KyaBaatFacts", "#ShabdonKiKahani", "#Rupee", "#History", "#Words", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "'RUPEE' KA MATLAB?", "stamp": "CHAANDI!", "line": "Where the word rupee comes from", "badge": "SHABDON KI KAHANI", "art_shift": 0},
 score_prompt="Light, curious storytelling underscore with an Indian flavour: plucked santoor and soft tabla, a coin-like shimmer, gentle build through the history, a bright regal lift at the '500-year-old name' reveal around 30 seconds, playful for the loop. No vocals.",
 hooks=[{"hi": "[excited] तुम्हारी जेब में जो 'रुपया' है... उस शब्द का मतलब पता है? चाँदी!", "en": "'Rupee' means silver!", "card": ["'RUPEE' KA MATLAB?", "CHAANDI!"]},
        {"hi": "[curious] 'रुपया' नाम करीब पाँच सौ साल पुराना है... और इसका मतलब है चाँदी!", "en": "The name 'rupee' is ~500 years old and means silver.", "card": ["500 SAAL PURAANA", "NAAM: RUPEE"]}])
