import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R149", title="'OK' kahan se aaya?", category="Shabdon Ki Kahani",
 shots=[
  {"en": "The word 'OK' probably started as a joke! A deliberate spelling mistake, almost 190 years ago.",
   "units": ["[excited] 'ओके' शब्द, शायद एक मज़ाक से शुरू हुआ था!", "[amazed] जान-बूझकर की गई, एक ग़लत स्पेलिंग, लगभग एक सौ नब्बे साल पहले!"],
   "card": [["'OK' EK MAZAAK THA?", None], ["GALAT SPELLING!", "#FF4B3E"]]},
  {"en": "In the late 1830s, Boston newspapers had a funny trend: short forms of silly misspellings.",
   "units": ["[curious] अठारह सौ तीस के दशक के आख़िर में, बोस्टन के अख़बारों में, एक मज़ेदार ट्रेंड था.", "[playfully] उल्टी-सीधी स्पेलिंग वाले शब्दों के, छोटे रूप बनाना!"],
   "cite": "Wikipedia (OK) · Merriam-Webster"},
  {"en": "On 23 March 1839, the Boston Morning Post printed 'O.K.' for 'oll korrect', a joke spelling of 'all correct'! Kya baat hai!",
   "units": ["[curious] तेईस मार्च, अठारह सौ उनतालीस को, बोस्टन मॉर्निंग पोस्ट में छपा, 'ओ के'...", "[amazed] मतलब, 'ओल कोरेक्ट', यानी 'ऑल करेक्ट' की, मज़ाकिया स्पेलिंग!", "क्या बात है!"],
   "cite": "Wikipedia (OK) · Smithsonian", "reveal": True},
  {"en": "In 1840 it spread across America, when supporters of President Martin Van Buren used 'OK' for his nickname, 'Old Kinderhook'.",
   "units": ["[excited] अठारह सौ चालीस में, ये पूरे अमेरिका में फैल गया.", "[curious] जब प्रेसिडेंट मार्टिन वैन ब्यूरन के सपोर्टर्स ने, 'ओके' को, उनके निकनेम 'ओल्ड किंडरहुक' के लिए इस्तेमाल किया."],
   "cite": "Wikipedia (OK) · History.com"},
  {"en": "But it's not 100 percent settled. Other theories link it to a Choctaw word, 'okeh', or to West African languages. Linguist Allen Walker Read's Boston story is the one most dictionaries accept.",
   "units": ["[thoughtfully] पर ये सौ परसेंट तय नहीं है.", "[curious] कुछ थ्योरी इसे, चॉक्टॉ भाषा के 'ओके', या पश्चिम अफ़्रीकी भाषाओं से जोड़ती हैं.", "[serious] पर ज़्यादातर डिक्शनरी, एलन वॉकर रीड की, बोस्टन वाली कहानी मानती हैं."],
   "cite": "Wikipedia (OK) · NPR"},
  {"en": "So every time you say 'OK'... you're repeating a 190-year-old spelling joke!",
   "units": ["[playfully] तो जब भी तुम 'ओके' बोलते हो...", "[excited] तुम एक सौ नब्बे साल पुराना, स्पेलिंग वाला मज़ाक दोहरा रहे हो!"]},
  {"cta": True}],
 claims=[
  {"claim": "Most modern reference works hold that OK began in Boston in a late-1830s fad of abbreviating comic misspellings, as 'oll korrect' (all correct)", "ref": "Wikipedia (OK); Merriam-Webster", "sources": ["https://en.wikipedia.org/wiki/OK", "https://www.merriam-webster.com/wordplay/the-hilarious-history-of-ok-okay"]},
  {"claim": "Earliest known use in print: Boston Morning Post, 23 March 1839 (identified by Allen Walker Read)", "ref": "Wikipedia (OK); Smithsonian", "sources": ["https://en.wikipedia.org/wiki/OK", "https://www.smithsonianmag.com/smart-news/how-one-man-discovered-the-obscure-origins-of-the-word-ok-180953258/"]},
  {"claim": "In the 1840 election Democrats used OK for 'Old Kinderhook' (Martin Van Buren), which spread it nationally", "ref": "Wikipedia (OK); History.com", "sources": ["https://en.wikipedia.org/wiki/OK", "https://www.history.com/this-day-in-history/march-23/ok-enters-national-vernacular"]},
  {"claim": "The origin is disputed: Choctaw 'okeh' and West African theories exist; Read's etymology is accepted by most dictionaries", "ref": "Wikipedia (OK); NPR", "sources": ["https://en.wikipedia.org/wiki/OK", "https://www.npr.org/2025/07/23/nx-s1-5463788/ok-origin-martin-van-buren"]}],
 research="""# R149 · 'OK' kahan se aaya? (Shabdon Ki Kahani)

Researched 4 Dec 2026. Network here reaches only Wikipedia/Commons/NCBI/Nature: other publishers are "snippet only" (web search result text).

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Most reference works: Boston late-1830s fad of abbreviated comic misspellings; "oll korrect" = all correct | https://en.wikipedia.org/wiki/OK ; Merriam-Webster "The Hilarious History of OK" | Wikipedia page read ("The origin of OK is disputed; however, most modern reference works hold..."); M-W snippet only |
| C2 | First known print use: Boston Morning Post, 23 March 1839 (Allen Walker Read, American Speech 1963-64) | Wikipedia ; Smithsonian (smart-news) | Wikipedia page read; Smithsonian snippet only |
| C3 | 1840 election, "Old Kinderhook" (Van Buren) spread it nationally | Wikipedia ; History.com | Wikipedia page read; History.com snippet only |
| C4 | Disputed: Choctaw "okeh", West African (Wolof/Mande) theories; Read's version "offered without reservation in most dictionaries" | Wikipedia ; NPR (Jul 2025) | Wikipedia page read; NPR snippet only |

PLAN note "origin theories - say so": hook says "shaayad" (probably); shot 5 says it is not 100% settled and names the rival theories.
"~190 years": 1839 to 2026 = 187 years (said as "lagbhag").
Skipped: "most spoken word on the planet" (single newspaper headline), Woodrow Wilson "okeh" anecdote.
## Proof photos: none (newspaper/portrait = text/people); drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '👌', anim: 'pulse' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '📰', anim: 'bob', y: 1130, size: 170 }, labels: [{ text: 'BOSTON · 1830s', at: 0.2, until: 's2', fill: KB.W }],
       list: { items: ['NG = "NO GO"', 'SP = "SMALL POTATOES"', 'OK = ?'], at: 's2+0.2', gap: 1.0, y: 560 } },
  3: { bg: 'sunset', hero: { emoji: '🗞️', anim: 'shake', y: 1130, size: 170 }, labels: [{ text: '23 MARCH 1839', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: 'O.K. = OLL KORRECT', at: 's2', y: 600, size: 74, col: KB.W, stroke: 14 }, stamp: { text: '= ALL CORRECT!', at: 's2+1.6', y: 760, size: 80 }, kya: 's3' },
  4: { bg: 'night', hero: { emoji: '🗳️', anim: 'bob' }, labels: [{ text: '1840 · CHUNAAV', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'OK = OLD KINDERHOOK', at: 's2+0.3', y: 560, size: 68 } },
  5: { bg: 'night', hero: { emoji: '🤔', anim: 'bob' }, hero2: { emoji: '📚', at: 's3', anim: 'pulse' }, labels: [{ text: '100% TAY NAHI', at: 0.2, until: 's2', fill: KB.W }, { text: 'CHOCTAW "OKEH"? WEST AFRICA?', at: 's2', until: 's3', fill: KB.Y }],
       stamp: { text: 'ZYAADATAR DICTIONARY: BOSTON', at: 's3+0.3', y: 560, size: 56 } },
  6: { bg: 'yellow', hero: { emoji: '👌', anim: 'shake' }, labels: [{ text: 'JAB BHI "OK" BOLO...', at: 0.2, until: 's2' }],
       stamp: { text: '190 SAAL PURAANA MAZAAK!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};""",
 photos={}, avoid=["stating the origin as certain", "'most spoken word on the planet'"],
 verify_note="Boston 1830s abbreviation fad, 'oll korrect', Boston Morning Post 23 Mar 1839, 1840 'Old Kinderhook' spread, rival Choctaw/West African theories (Wikipedia, Merriam-Webster, Smithsonian, History.com, NPR).",
 caption="'OK' shabd shaayad ek mazaak se shuru hua tha: jaan-boojhkar ki gayi galat spelling! 👌\n\n1830s mein Boston ke akhbaaron mein trend tha ulti-seedhi spelling ke short forms banaane ka. 23 March 1839 ko Boston Morning Post mein chhapa 'O.K.' = 'oll korrect', yaani 'all correct'! 1840 ke chunaav mein Martin Van Buren ke supporters ne 'Old Kinderhook' ke liye OK use kiya aur yeh poore America mein phail gaya. Par yeh 100% tay nahi: Choctaw aur West African theories bhi hain. Zyaadatar dictionaries Boston waali kahaani maanti hain.\n\nSources: Wikipedia, Merriam-Webster, Smithsonian, History.com, NPR.\n\nComment karo: tum din mein kitni baar 'OK' bolte ho? 👇",
 yt_title="'OK' Kahan Se Aaya? Ek Spelling Ka Mazaak! 👌 | Kya Baat Facts #Shorts",
 comment="Din mein kitni baar 'OK' bolte ho? 👇",
 tags=["#KyaBaatFacts", "#ShabdonKiKahani", "#OK", "#Words", "#Etymology", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "'OK' EK MAZAAK THA?", "stamp": "GALAT SPELLING!", "line": "Boston, 1839", "badge": "SHABDON KI KAHANI", "art_shift": 0},
 score_prompt="Old-timey newsroom underscore: ragtime piano, typewriter clicks and a light brushed snare with a curious, mischievous tension under the setup, a cheeky brass 'ta-da' lift at the 'oll korrect' reveal around 20 seconds, a marching campaign-rally feel for 1840, then a bouncy playful groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] 'ओके' शब्द, शायद एक मज़ाक से शुरू हुआ था!", "en": "'OK' probably started as a joke!", "card": ["'OK' EK MAZAAK THA?", "GALAT SPELLING!"]},
        {"hi": "[curious] 'ओके' का मतलब, असल में 'ओल कोरेक्ट' था!", "en": "OK meant 'oll korrect'!", "card": ["OK KA MATLAB?", "OLL KORRECT!"]}])
