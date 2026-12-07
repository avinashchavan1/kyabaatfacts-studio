import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R192", title="Bharat ka pehla ATM: 1987, Mumbai", category="Bharat Ka Pehla",
 shots=[
  {"en": "India's first ATM came in 1987, in Mumbai! And the man behind the ATM has a surprising India connection.",
   "units": ["[excited] भारत का पहला ATM, उन्नीस सौ सत्तासी में, मुंबई में लगा!", "[curious] और ATM बनाने वाले का, भारत से एक कमाल का रिश्ता है!"],
   "card": [["BHARAT KA PEHLA ATM:", None], ["1987, MUMBAI!", "#FF4B3E"]]},
  {"en": "It was installed by HSBC bank, in Andheri East, Mumbai.",
   "units": ["[curious] इसे HSBC बैंक ने लगाया था, मुंबई के अंधेरी ईस्ट में."],
   "cite": "HSBC India · The Week · Open magazine"},
  {"en": "The world's first cash machine had come 20 years earlier: on 27 June 1967, outside a Barclays bank in Enfield, London.",
   "units": ["[curious] दुनिया की पहली कैश मशीन, बीस साल पहले आ चुकी थी:", "[curious] सत्ताईस जून, उन्नीस सौ सड़सठ को, लंदन के एनफ़ील्ड में, एक बैंक के बाहर."],
   "cite": "Wikipedia: Automated teller machine · BBC"},
  {"en": "Its inventor, John Shepherd-Barron, led the team. And he was born in 1925... in Shillong, India! Kya baat hai!",
   "units": ["[curious] इसकी टीम के लीडर थे, जॉन शेफ़र्ड-बैरन.", "[amazed] और उनका जन्म, उन्नीस सौ पच्चीस में, भारत के शिलॉन्ग में हुआ था!", "क्या बात है!"],
   "cite": "Wikipedia: John Shepherd-Barron · Deccan Herald", "reveal": True},
  {"en": "That first machine didn't even use cards! You put in a cheque-like paper token, then typed a number to get cash.",
   "units": ["[surprised] उस पहली मशीन में, कार्ड था ही नहीं!", "[curious] चेक जैसा, एक काग़ज़ी टोकन डालो, फिर नंबर दबाओ, और कैश लो."],
   "cite": "Wikipedia: John Shepherd-Barron · Automated teller machine"},
  {"en": "And in 2021, the Shillong hospital where he was born finally got its own ATM!",
   "units": ["[excited] और दो हज़ार इक्कीस में, शिलॉन्ग के जिस अस्पताल में वो पैदा हुए थे...", "[playfully] वहाँ आख़िरकार, एक ATM लगा!"],
   "cite": "Deccan Herald · EastMojo"},
  {"en": "So next time you use an ATM, remember: 1987, Mumbai... and an inventor born in Shillong!",
   "units": ["[playfully] तो अगली बार ATM से पैसे निकालो, तो याद रखना:", "[excited] उन्नीस सौ सत्तासी, मुंबई... और शिलॉन्ग में जन्मा inventor!"]},
  {"cta": True}],
 claims=[
  {"claim": "HSBC installed India's first ATM in 1987 in Mumbai (Andheri East / Sahar Road branch)", "ref": "HSBC India; The Week; Open magazine", "sources": ["https://www.about.hsbc.co.in/hsbc-in-india", "https://www.theweek.in/news/sci-tech/50-years-of-the-atm-a-walk-down-memory-lane.html", "https://openthemagazine.com/shorts/money-machine"]},
  {"claim": "The world's first cash machine opened at Barclays, Enfield, north London, on 27 June 1967", "ref": "Wikipedia: Automated teller machine; Wikipedia: John Shepherd-Barron", "sources": ["https://en.wikipedia.org/wiki/Automated_teller_machine", "https://en.wikipedia.org/wiki/John_Shepherd-Barron"]},
  {"claim": "John Shepherd-Barron, who led the team, was born on 23 June 1925 in Shillong, India", "ref": "Wikipedia: John Shepherd-Barron; Deccan Herald", "sources": ["https://en.wikipedia.org/wiki/John_Shepherd-Barron", "https://www.deccanherald.com/national/east-and-northeast/atm-installed-at-shillong-hospital-where-inventor-was-born-96-years-ago-1018330.html"]},
  {"claim": "The first machine used cheque-like paper tokens (impregnated with carbon-14) matched against a PIN, not cards", "ref": "Wikipedia: John Shepherd-Barron; Wikipedia: Automated teller machine", "sources": ["https://en.wikipedia.org/wiki/John_Shepherd-Barron", "https://en.wikipedia.org/wiki/Automated_teller_machine"]},
  {"claim": "In August 2021 an ATM was installed at the Shillong hospital where he was born", "ref": "Deccan Herald; EastMojo", "sources": ["https://www.deccanherald.com/national/east-and-northeast/atm-installed-at-shillong-hospital-where-inventor-was-born-96-years-ago-1018330.html", "https://eastmojo.com/meghalaya/2021/08/11/meghalaya-hospital-where-inventor-of-atm-was-born-in-1925-finally-gets-one/"]}],
 research="""# R192 · Bharat ka pehla ATM: 1987, Mumbai (Bharat Ka Pehla)

Researched 4 Dec 2026. Network note: only Wikipedia/Wikimedia pages could be opened with curl in this session; news and bank sites were checked through web-search result text ("snippet only").

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | HSBC, 1987, Mumbai, Andheri East (Sahar Road branch) | HSBC India site ; The Week ; Open magazine | snippet only (all three agree on HSBC/1987/Mumbai; month differs: June vs September) |
| C2 | World's first: Barclays Enfield, 27 June 1967 | https://en.wikipedia.org/wiki/Automated_teller_machine ; https://en.wikipedia.org/wiki/John_Shepherd-Barron | page read (both) |
| C3 | Shepherd-Barron born 23 June 1925 in Shillong | Wikipedia John Shepherd-Barron ; Deccan Herald | Wikipedia page read; Deccan Herald snippet only |
| C4 | First machine used carbon-14 cheque-like tokens + PIN | Wikipedia John Shepherd-Barron ; Wikipedia ATM | page read |
| C5 | Aug 2021: SBI ATM at the Shillong hospital where he was born | Deccan Herald ; EastMojo ; ATMIA | snippet only |

Framing: no exact month for India's first ATM (sources say June or September 1987); "Andheri East" is common to all. "Led the team" (Wikipedia credits the De La Rue team led by him); James Goodfellow's PIN/card patent not mentioned to avoid an inventor dispute.
Skipped: the "4-digit PIN because of his wife" story (anecdote), India's current ATM count.
## Proof photos: TODO (Wikimedia downloads were throttled for two days; drawn art for now). Candidates: `shillong` (shot 6): File:A top view of Shillong.jpg
""",
 vis_js="""const VIS = {
  1: { bg: 'tech', hero: { emoji: '🏧', anim: 'pulse' }, card: true },
  2: { bg: 'tech', hero: { emoji: '🏦', anim: 'bob' }, labels: [{ text: 'HSBC · 1987', at: 0.2, until: 1.15, fill: KB.Y }],
       stamp: { text: 'ANDHERI EAST, MUMBAI', at: 1.2, y: 560, size: 70 } },
  3: { bg: 'sky', hero: { emoji: '💷', anim: 'bob' }, labels: [{ text: 'DUNIYA KA PEHLA: 20 SAAL PEHLE', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '27 JUNE 1967', at: 's2', y: 540, size: 100, col: KB.INK }, stamp: { text: 'ENFIELD, LONDON', at: 's2+1.2', y: 700, size: 76 } },
  4: { bg: 'tech', hero: { emoji: '👨‍🔧', anim: 'bob' }, hero2: { emoji: '⛰️', at: 's2', anim: 'pulse' }, labels: [{ text: 'JOHN SHEPHERD-BARRON', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'JANAM: SHILLONG, 1925!', at: 's2+0.8', y: 560, size: 74 }, kya: 's3' },
  5: { bg: 'tech', hero: { emoji: '🎫', anim: 'shake' }, labels: [{ text: 'CARD? THA HI NAHI!', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['TOKEN DAALO', 'NUMBER DABAO', 'CASH LO!'], times: ['s2', 's2+1.0', 's2+2.0'], y: 450 } },
  6: { bg: 'jungle', hero: { emoji: '🏥', anim: 'bob' }, hero2: { emoji: '🏧', at: 's2', anim: 'pulse' }, labels: [{ text: '2021 · SHILLONG', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'AAKHIR ATM AAYA!', at: 's2+0.4', y: 560, size: 84 } },
  7: { bg: 'tech', hero: { emoji: '🏧', anim: 'bob' }, labels: [{ text: '1987, MUMBAI...', at: 0.2, until: 's2' }],
       stamp: { text: 'INVENTOR: SHILLONG!', at: 's2+0.6', size: 80 } },
  8: { cta: true },
};""",
 photos={}, avoid=["exact month/day of India's first ATM", "'Shepherd-Barron alone invented the ATM'", "PIN-wife anecdote"],
 verify_note="HSBC first ATM in India 1987 Andheri East Mumbai (HSBC, The Week, Open), world's first Barclays Enfield 27 June 1967, Shepherd-Barron born Shillong 1925, carbon-14 paper tokens, 2021 ATM at his birth hospital (Wikipedia ATM / John Shepherd-Barron, Deccan Herald, EastMojo).",
 caption="Bhaarat ka pehla ATM 1987 mein Mumbai mein laga! 🏧 Aur ATM banaane waale ka Bhaarat se ek kamaal ka rishta hai.\n\nIse HSBC ne Mumbai ke Andheri East mein lagaaya. Duniya ki pehli cash machine 20 saal pehle aayi: 27 June 1967, Enfield, London. Iski team ke leader John Shepherd-Barron ka janam 1925 mein Shillong mein hua tha! Pehli machine mein card tha hi nahi, cheque jaisa token daalte the. Aur 2021 mein Shillong ke usi hospital mein aakhirkaar ATM laga.\n\nSources: HSBC India, The Week, Open magazine, Wikipedia (ATM, John Shepherd-Barron), Deccan Herald, EastMojo.\n\nComment karo: tumne pehli baar ATM kab use kiya? 👇",
 yt_title="Bhaarat Ka Pehla ATM: 1987, Mumbai! 🏧 | Kya Baat Facts #Shorts",
 comment="Pehli baar ATM kab use kiya? 👇",
 tags=["#KyaBaatFacts", "#BharatKaPehla", "#ATM", "#Mumbai", "#Shillong", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "BHARAT KA PEHLA ATM:", "stamp": "1987, MUMBAI!", "line": "Inventor born in Shillong", "badge": "BHARAT KA PEHLA", "art_shift": 0},
 score_prompt="Retro-tech city underscore: 80s synth bass, keypad beeps and a light Mumbai street percussion feel under the setup, a London-flavoured curious interlude for 1967, a warm surprising lift with strings at the 'born in Shillong' reveal around 25 seconds, then an upbeat bouncy synth groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] भारत का पहला ATM, उन्नीस सौ सत्तासी में, मुंबई में लगा!", "en": "India's first ATM: 1987, Mumbai!", "card": ["BHARAT KA PEHLA ATM:", "1987, MUMBAI!"]},
        {"hi": "[curious] ATM बनाने वाले का जन्म, शिलॉन्ग में हुआ था!", "en": "The ATM's inventor was born in Shillong!", "card": ["ATM KA INVENTOR", "SHILLONG MEIN JANMA!"]}])
