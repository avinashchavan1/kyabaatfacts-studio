import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R193", title="Singapore mein chewing gum bechna mana hai", category="Ajeeb Duniya",
 shots=[
  {"en": "In Singapore, selling chewing gum is against the law! But wait, the real rule has a twist.",
   "units": ["[excited] सिंगापुर में, च्युइंग गम बेचना, क़ानून के ख़िलाफ़ है!", "[curious] पर रुको, असली रूल में, एक ट्विस्ट है!"],
   "card": [["SINGAPORE MEIN", None], ["CHEWING GUM BECHNA MANA!", "#FF4B3E"]]},
  {"en": "Since 3 January 1992, both importing and selling chewing gum have been banned in Singapore.",
   "units": ["[curious] तीन जनवरी, उन्नीस सौ बानवे से, सिंगापुर में च्युइंग गम का import, और बिक्री, दोनों बंद हैं."],
   "cite": "Wikipedia · Singapore Customs"},
  {"en": "Why? People were sticking used gum on lift buttons, in keyholes, and even on the door sensors of the new metro trains. The doors wouldn't work, and trains got delayed!",
   "units": ["[curious] क्यों? लोग चबाई हुई गम, लिफ़्ट के बटन, चाबी के छेद, और नई मेट्रो ट्रेन के दरवाज़ों के सेंसर पर चिपका देते थे.", "[surprised] दरवाज़े ठीक से नहीं चलते, और ट्रेनें लेट हो जातीं!"],
   "cite": "Wikipedia (citing Lee Kuan Yew's memoir, The Straits Times)"},
  {"en": "But here's the twist: chewing gum itself is not illegal there! What's banned is importing and selling it. Kya baat hai!",
   "units": ["[curious] पर ट्विस्ट ये है:", "[amazed] वहाँ गम चबाना, ख़ुद ग़ैर-क़ानूनी नहीं है! मना है, उसे लाना और बेचना!", "क्या बात है!"],
   "cite": "Wikipedia · Singapore Customs", "reveal": True},
  {"en": "And since 2004, there's an exception: medical gums, like dental or nicotine gum, can be bought from a doctor or a registered pharmacist.",
   "units": ["[curious] और दो हज़ार चार से, एक छूट है:", "[excited] दवाई वाली गम, जैसे दाँतों की, या निकोटीन गम, डॉक्टर या रजिस्टर्ड फ़ार्मासिस्ट से मिल सकती है."],
   "cite": "Wikipedia · WTO / Singapore Customs"},
  {"en": "When a reporter asked if this would stop creativity, Singapore's leader Lee Kuan Yew reportedly said: 'If you can't think because you can't chew, try a banana!'",
   "units": ["[playfully] जब एक रिपोर्टर ने पूछा, कि इससे क्रिएटिविटी रुकेगी...", "[laughs] तो ली कुआन यू ने कहा बताते हैं: अगर बिना चबाए सोच नहीं पाते, तो केला खाओ!"],
   "cite": "Wikipedia (citing BBC)"},
  {"en": "So in Singapore, chewing gum isn't banned... selling it is!",
   "units": ["[playfully] तो सिंगापुर में, गम चबाना मना नहीं...", "[excited] बेचना मना है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Since 3 January 1992 the import and sale of chewing gum have been banned in Singapore", "ref": "Wikipedia: Chewing gum sales ban in Singapore; Singapore Customs", "sources": ["https://en.wikipedia.org/wiki/Chewing_gum_sales_ban_in_Singapore", "https://www.customs.gov.sg/businesses/national-single-window/tradenet/competent-authorities-requirements/chewing-gum"]},
  {"claim": "Motivations included gum stuck in lift buttons, keyholes and mailboxes, and on MRT door sensors, which disrupted train services", "ref": "Wikipedia: Chewing gum sales ban in Singapore (citing Lee Kuan Yew's memoir and The Straits Times)", "sources": ["https://en.wikipedia.org/wiki/Chewing_gum_sales_ban_in_Singapore"]},
  {"claim": "Chewing gum itself is not illegal; importing and selling it are prohibited (with exceptions)", "ref": "Wikipedia; Singapore Customs", "sources": ["https://en.wikipedia.org/wiki/Chewing_gum_sales_ban_in_Singapore", "https://www.customs.gov.sg/businesses/national-single-window/tradenet/competent-authorities-requirements/chewing-gum"]},
  {"claim": "Since 2004 therapeutic, dental and nicotine gum can be bought from a doctor or registered pharmacist", "ref": "Wikipedia; WTO quantitative restrictions database", "sources": ["https://en.wikipedia.org/wiki/Chewing_gum_sales_ban_in_Singapore", "https://qr.wto.org/en/qrs/5829/9297"]},
  {"claim": "Lee Kuan Yew told a BBC reporter: 'If you can't think because you can't chew, try a banana'", "ref": "Wikipedia (citing BBC)", "sources": ["https://en.wikipedia.org/wiki/Chewing_gum_sales_ban_in_Singapore"]}],
 research="""# R193 · Singapore mein chewing gum bechna mana hai (Ajeeb Duniya)

Researched 4 Dec 2026. PLAN note: "rule nuance - say so". Network note: only Wikipedia/Wikimedia pages could be opened with curl in this session; Singapore Customs, WTO and FAO pages were checked through web-search result text ("snippet only").

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Import + sale banned from 3 Jan 1992 | https://en.wikipedia.org/wiki/Chewing_gum_sales_ban_in_Singapore ; Singapore Customs (import "absolutely prohibited" under the Regulation of Imports and Exports (Chewing Gum) Regulations) | Wikipedia page read; Customs snippet only |
| C2 | Reasons: lift buttons, keyholes, mailboxes; MRT door sensors (MRT opened 1987) | Wikipedia (Lee Kuan Yew memoir; Straits Times 31 Dec 1991) | page read |
| C3 | Chewing is not illegal; import/sale are | Wikipedia ; Singapore Customs | Wikipedia page read; Customs snippet only |
| C4 | 2004 exception: therapeutic/dental/nicotine gum via doctor or registered pharmacist | Wikipedia ; WTO QR database | Wikipedia page read; WTO snippet only |
| C5 | "Try a banana" quote (to a BBC reporter) | Wikipedia | page read (single source, said as "reportedly") |

Rule nuance said on screen and in narration: chewing is NOT banned; the ban is on import and sale. Bringing gum in is also an import, so the reel does not say "you can carry gum in".
Skipped: current fine amounts (1992 figure S$2,000 for selling; current penalties not confirmed), the Wrigley lobbying story.
## Proof photo: none (gum/brands/text, MRT photos show people); drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🍬', anim: 'shake' }, hero2: { emoji: '🚫', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '🛃', anim: 'bob' }, labels: [{ text: '3 JAN 1992', at: 0.2, fill: KB.Y }],
       list: { items: ['IMPORT: BAND', 'BIKRI: BAND'], times: [1.4, 2.6], y: 640 } },
  3: { bg: 'tech', hero: { emoji: '🛗', anim: 'bob' }, hero2: { emoji: '🚇', at: 's2-1.5', anim: 'shake' }, labels: [{ text: 'LIFT BUTTON · CHAABI KA CHHED', at: 0.2, until: 's2-1.5', fill: KB.Y }],
       stamp: { text: 'TRAIN DOOR SENSOR!', at: 's2-1.4', y: 560, size: 80 } },
  4: { bg: 'sunset', hero: { emoji: '😮', anim: 'pulse' }, labels: [{ text: 'TWIST...', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['CHABAANA: MANA NAHI', 'LAANA: MANA', 'BECHNA: MANA'], times: ['s2', 's2+1.6', 's2+2.4'], y: 450 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🦷', anim: 'bob' }, hero2: { emoji: '💊', at: 's2', anim: 'pulse' }, labels: [{ text: '2004 · CHHOOT', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DOCTOR / PHARMACIST SE', at: 's2+1.0', y: 560, size: 66 } },
  6: { bg: 'yellow', hero: { emoji: '🎤', anim: 'bob' }, hero2: { emoji: '🍌', at: 's2', anim: 'shake' }, labels: [{ text: 'CREATIVITY RUKEGI?', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '"TRY A BANANA!"', at: 's2+1.6', y: 560, size: 96 } },
  7: { bg: 'sunset', hero: { emoji: '🍬', anim: 'bob' }, labels: [{ text: 'CHABAANA MANA NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'BECHNA MANA HAI!', at: 's2+0.3', size: 90 } },
  8: { cta: true },
};""",
 photos={}, avoid=["'chewing gum is illegal in Singapore'", "'you can bring gum in'", "current fine amounts"],
 verify_note="Import and sale banned from 3 Jan 1992, reasons incl. MRT door sensors, chewing itself not illegal, 2004 therapeutic gum exception, Lee Kuan Yew banana quote (Wikipedia Chewing gum sales ban in Singapore, Singapore Customs, WTO).",
 caption="Singapore mein chewing gum bechna kaanoon ke khilaaf hai! Par asli rule mein ek twist hai 🍬\n\n3 January 1992 se wahaan gum ka import aur bikri dono band hain. Wajah: log chabaai hui gum lift ke button, chaabi ke chhed aur nayi metro train ke darwaazon ke sensor par chipka dete the, darwaaze nahi chalte aur trainein late hoti! Twist: gum chabaana khud gair-kaanooni nahi hai, mana hai use laana aur bechna. 2004 se dawaai waali gum (daanton ki, nicotine) doctor ya registered pharmacist se mil sakti hai.\n\nSources: Wikipedia (Chewing gum sales ban in Singapore), Singapore Customs, WTO.\n\nComment karo: tumhe gum pasand hai ya nahi? 👇",
 yt_title="Singapore Mein Chewing Gum Bechna Mana! 🍬 | Kya Baat Facts #Shorts",
 comment="Gum pasand hai? 👇",
 tags=["#KyaBaatFacts", "#AjeebDuniya", "#Singapore", "#ChewingGum", "#WeirdLaws", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SINGAPORE MEIN", "stamp": "CHEWING GUM BECHNA MANA!", "line": "Chabaana mana nahi!", "badge": "AJEEB DUNIYA", "art_shift": 0},
 score_prompt="Quirky city-life underscore: bouncy pizzicato, chewing-gum 'pop' sounds and a light metro-train rhythm under the setup, a sticky comic tension for the door-sensor problem, a bright surprised brass lift at the 'chewing itself is not illegal' twist around 25 seconds, a cheeky banana comedy beat, then an upbeat playful groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] सिंगापुर में, च्युइंग गम बेचना, क़ानून के ख़िलाफ़ है!", "en": "Selling chewing gum is illegal in Singapore!", "card": ["SINGAPORE MEIN", "CHEWING GUM BECHNA MANA!"]},
        {"hi": "[curious] एक देश, जहाँ गम चबा सकते हो, पर ख़रीद नहीं सकते!", "en": "A country where you can chew gum but can't buy it!", "card": ["CHABAA SAKTE HO,", "KHAREED NAHI SAKTE!"]}])
