import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R148", title="₹10 ke sikke: kai design, sab asli!", category="Paise Ki Kahani", kind="M",
 shots=[
  {"en": "Your ₹10 coin looks different from your friend's? Relax, both are real! RBI says so.",
   "units": ["[excited] तुम्हारा दस रुपये का सिक्का, दोस्त के सिक्के से अलग दिखता है?", "[playfully] टेंशन मत लो, दोनों असली हैं! ये RBI ख़ुद कहता है!"],
   "card": [["₹10 KE ALAG SIKKE?", None], ["SAB ASLI!", "#FF4B3E"]]},
  {"en": "The ₹10 coin first came in 2005. Later designs changed: some with lines, one with the new ₹ sign from 2011.",
   "units": ["[curious] दस रुपये का सिक्का, पहली बार दो हज़ार पाँच में आया.", "[curious] फिर डिज़ाइन बदलते गए: किसी पर लाइनें, और दो हज़ार ग्यारह से, नए रुपये वाले निशान के साथ."],
   "cite": "Wikipedia (Indian 10-rupee coin)"},
  {"en": "But rumours spread that some designs were fake, and many shopkeepers started refusing them.",
   "units": ["[serious] पर अफ़वाह फैल गई, कि कुछ डिज़ाइन नकली हैं.", "[sadly] और कई दुकानदार, सिक्के लेने से मना करने लगे."],
   "cite": "RBI press release (17 Jan 2018) · Wikipedia"},
  {"en": "So in 2018, RBI said clearly: it had issued ₹10 coins in 14 designs, and all of them are legal tender! Kya baat hai!",
   "units": ["[excited] तो दो हज़ार अठारह में, RBI ने साफ़ कहा:", "[amazed] उसने दस रुपये के सिक्के, चौदह डिज़ाइन में जारी किए हैं, और सब के सब, लीगल टेंडर हैं!", "क्या बात है!"],
   "cite": "RBI press release (17 Jan 2018) · Hindustan Times", "reveal": True},
  {"en": "RBI also told banks to accept these coins at all their branches. And in 2019, another new design came, part of a series made easier for visually impaired people to tell apart.",
   "units": ["[serious] RBI ने बैंकों से भी कहा, कि अपनी सारी ब्रांचों में, ये सिक्के लें.", "[curious] और दो हज़ार उन्नीस में, एक और नया डिज़ाइन आया, ऐसी सीरीज़ में, जिसे देख न पाने वाले लोग भी, छूकर पहचान सकें."],
   "cite": "RBI (2018) · PIB (7 Mar 2019)"},
  {"en": "So if a shop says your ₹10 coin is fake... tell them, RBI says it's real!",
   "units": ["[playfully] तो अगर कोई दुकान बोले, ये दस का सिक्का नकली है...", "[excited] बोलो, RBI कहता है, ये असली है!"]},
  {"cta": True}],
 claims=[
  {"claim": "The ₹10 coin was introduced in 2005; later designs include the 2008 'lines' design, the 2011 design with the ₹ sign and the 2019 grain-series design", "ref": "Wikipedia (Indian 10-rupee coin); PIB", "sources": ["https://en.wikipedia.org/wiki/Indian_10-rupee_coin", "https://pib.gov.in/PressReleasePage.aspx?PRID=1567736"]},
  {"claim": "RBI noted reluctance among traders and the public to accept ₹10 coins due to suspicion about their genuineness", "ref": "RBI press release 17 Jan 2018; Wikipedia", "sources": ["https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=42887", "https://en.wikipedia.org/wiki/Indian_10-rupee_coin"]},
  {"claim": "RBI (Jan 2018): it has issued ₹10 coins in 14 designs and all are legal tender", "ref": "RBI press release 17 Jan 2018; Hindustan Times", "sources": ["https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=42887", "https://www.pressreader.com/india/hindustan-times-jalandhar/20180118/282252370941251"]},
  {"claim": "RBI advised banks to accept ₹10 coins for transactions and exchange at all their branches", "ref": "RBI press release 17 Jan 2018", "sources": ["https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=42887", "https://website.rbi.org.in/web/rbi/-/press-releases/rbi-reiterates-legal-tender-status-of-%E2%82%B9-10-coins-of-different-designs-42887"]},
  {"claim": "A new visually-impaired-friendly coin series including ₹10 was released on 7 March 2019", "ref": "PIB; Business Standard", "sources": ["https://pib.gov.in/PressReleasePage.aspx?PRID=1567736", "https://www.business-standard.com/article/news-ians/modi-releases-visually-impaired-friendly-coins-119030700537_1.html"]}],
 research="""# R148 · ₹10 ke sikke: kai design, sab asli! (Paise Ki Kahani)

Researched 4 Dec 2026. Network here reaches only Wikipedia/Commons/NCBI/Nature: RBI, PIB and newspapers are "snippet only" (web search result text, which quoted the RBI release).

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | ₹10 coin since 2005; 2008 lines design; 2011 ₹-sign design; 2019 grain series | https://en.wikipedia.org/wiki/Indian_10-rupee_coin ; PIB PRID=1567736 | Wikipedia page read; PIB snippet only |
| C2 | Traders/public reluctant, suspecting genuineness | RBI press release 17 Jan 2018 (prid=42887) ; Wikipedia ("rumored to be a fake one due to chaos on social media") | RBI snippet only (quoted); Wikipedia page read |
| C3 | "So far the Reserve Bank has issued ₹10 coin in 14 designs... All these coins are legal tender" | RBI prid=42887 ; Hindustan Times 18 Jan 2018 (PressReader) | snippet only (both). Wikipedia page read: "All ₹10 coins with and without the rupee sign are legal tender" |
| C4 | Banks advised to accept/exchange at all branches | RBI prid=42887 (also website.rbi.org.in copy) | snippet only |
| C5 | 7 Mar 2019 visually-impaired-friendly series (₹1, 2, 5, 10, 20) | PIB PRID=1567736 ; Business Standard (IANS) | snippet only (both) |

Angle note: "14 designs" is RBI's count as of Jan 2018 (includes commemorative designs); the 2019 design came later, so the narration does not give a running total.
Skipped: "₹10 coin with 10 lines vs 15 lines is fake" details, any penalty for refusing coins (not found in sources read).
## Proof photos: none (coins carry readable text/emblems); drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: ['🪙', '🪙'], anim: 'spin' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '🪙', anim: 'spin', y: 1130, size: 170 }, labels: [{ text: 'PEHLA ₹10 SIKKA · 2005', at: 0.2, until: 's2', fill: KB.W }],
       list: { items: ['2005 · PEHLA DESIGN', '2008 · LINES WALA', '2011 · ₹ NISHAAN'], at: 's2', gap: 1.2, y: 560 } },
  3: { bg: 'night', hero: { emoji: '📱', anim: 'shake' }, hero2: { emoji: '🙅', at: 's2', anim: 'shake' }, labels: [{ text: 'AFWAAH: "YE NAKLI HAI!"', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'DUKAANDAAR: "NAHI LENGE"', at: 's2+0.3', y: 560, size: 62 } },
  4: { bg: 'sunset', hero: { emoji: '🏦', anim: 'pulse' }, labels: [{ text: 'RBI · JAN 2018', at: 0.2, until: 's2', fill: KB.W }],
       counter: { from: 1, to: 14, unit: 'DESIGN', at: 's2', dur: 1.4, y: 720, col: KB.Y, until: 's2+2.4' },
       stamp: { text: 'SAB LEGAL TENDER!', at: 's2+2.4', y: 560, size: 88 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🏦', anim: 'bob' }, hero2: { emoji: '👆', at: 's2', anim: 'pulse' }, labels: [{ text: 'HAR BRANCH MEIN LO!', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '2019 · CHHOOKAR PEHCHAANO', at: 's2+0.3', y: 560, size: 62 } },
  6: { bg: 'yellow', hero: { emoji: '🪙', anim: 'spin' }, labels: [{ text: '"YE SIKKA NAKLI HAI"?', at: 0.2, until: 's2' }],
       stamp: { text: 'RBI: YE ASLI HAI!', at: 's2+0.3', size: 90 } },
  7: { cta: true },
};""",
 photos={}, avoid=["claiming a fine/jail for refusing coins", "total count including 2019 design", "any design being fake"],
 verify_note="₹10 coin since 2005, 2011 ₹-sign design, rumours of fakes, RBI Jan 2018: 14 designs all legal tender, banks to accept at all branches, 2019 visually-impaired-friendly series (Wikipedia, RBI, Hindustan Times, PIB, Business Standard).",
 caption="Tumhaara ₹10 ka sikka dost ke sikke se alag dikhta hai? Tension mat lo, dono asli hain! 🪙\n\n₹10 ka sikka pehli baar 2005 mein aaya, phir design badalte gaye (2011 se naye ₹ nishaan ke saath). Afwaah phaili ki kuch design nakli hain aur kai dukaandaar sikke lene se mana karne lage. Toh Jan 2018 mein RBI ne saaf kaha: ₹10 ke sikke 14 design mein jaari hue hain aur sab legal tender hain! Bankon ko bhi har branch mein sikke lene ko kaha. 2019 mein ek aur naya design aaya.\n\nSources: RBI press release (17 Jan 2018), Hindustan Times, Wikipedia, PIB (7 Mar 2019).\n\nComment karo: kisi dukaan ne tumhara ₹10 ka sikka mana kiya hai? 👇",
 yt_title="₹10 Ke Alag Sikke: Sab Asli! 🪙 RBI Ne Kya Kaha | Kya Baat Facts #Shorts",
 comment="Kisi ne ₹10 ka sikka mana kiya? 👇",
 tags=["#KyaBaatFacts", "#PaiseKiKahani", "#RBI", "#10RupeeCoin", "#Money", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "₹10 KE ALAG SIKKE?", "stamp": "SAB ASLI!", "line": "RBI: 14 designs, all legal tender", "badge": "PAISE KI KAHANI", "art_shift": 0},
 score_prompt="Playful bazaar underscore: jingling coin percussion and light tabla with a suspicious, sneaky tension during the 'fake coin' rumour, a bright triumphant brass-and-sitar lift at the RBI '14 designs, all legal tender' reveal around 25 seconds, then a bouncy confident groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] तुम्हारा दस रुपये का सिक्का, दोस्त के सिक्के से अलग दिखता है? दोनों असली हैं!", "en": "Different ₹10 coins? Both are real!", "card": ["₹10 KE ALAG SIKKE?", "SAB ASLI!"]},
        {"hi": "[curious] दस रुपये के सिक्के के, चौदह डिज़ाइन! और सब असली!", "en": "14 designs of the ₹10 coin, all real!", "card": ["₹10 KE 14 DESIGN", "SAB ASLI!"]}])
