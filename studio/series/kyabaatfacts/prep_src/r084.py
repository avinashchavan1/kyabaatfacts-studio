import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R084", title="Gulab jamun mein na gulab, na jamun!", category="Khaane Ka Itihaas",
 shots=[
  {"en": "Gulab jamun has no rose petals and no jamun fruit in it... so why the name?",
   "units": ["[excited] गुलाब जामुन में, ना गुलाब होता है, ना जामुन!", "[curious] तो फिर ये नाम क्यों?"],
   "card": [["GULAB JAMUN MEIN...", None], ["NA GULAB, NA JAMUN!", "#FF4B3E"]]},
  {"en": "'Gulab' comes from Persian: 'gul' means flower and 'aab' means water. Together: rose water!",
   "units": ["[curious] 'गुलाब' फ़ारसी से आया है: 'गुल' यानी फूल, और 'आब' यानी पानी.", "[excited] गुल प्लस आब... गुलाब जल!"],
   "cite": "Wikipedia (Gulab jamun) · Gulf News"},
  {"en": "Its syrup was traditionally flavoured with rose water. That's the 'gulab' part!",
   "units": ["[curious] इसकी चाशनी में, पारंपरिक रूप से गुलाब जल डाला जाता था...", "[playfully] वही है 'गुलाब' वाला हिस्सा!"],
   "cite": "Wikipedia · The Tribune"},
  {"en": "And 'jamun'? The little dark sweet looks just like the jamun fruit: same size, same shape, same dark colour! Kya baat hai!",
   "units": ["[curious] और 'जामुन'? ये छोटी, गहरे रंग की मिठाई, बिल्कुल जामुन फल जैसी दिखती है...", "[amazed] वही साइज़, वही आकार, वही गहरा रंग!", "क्या बात है!"],
   "cite": "Wikipedia (Gulab jamun)", "reveal": True},
  {"en": "Who invented it is still debated: some food historians point to Persian influence, others to Indian sweet-makers. Nobody knows for sure!",
   "units": ["[serious] इसे किसने बनाया, ये अभी भी बहस है...", "[playfully] कुछ इतिहासकार फ़ारसी असर बताते हैं, कुछ भारतीय हलवाई. पक्का कोई नहीं जानता!"],
   "cite": "Gulf News (Michael Krondl) · Slurrp"},
  {"en": "So next time you eat gulab jamun... remember, the name means 'rose-water jamun'!",
   "units": ["[playfully] तो अगली बार गुलाब जामुन खाओ...", "[excited] याद रखना, नाम का मतलब है, 'गुलाब जल वाला जामुन'!"]},
  {"cta": True}],
 claims=[
  {"claim": "'Gulab' is from Persian gul (flower) + āb (water) = rose water; 'jamun' is the Indian black plum the sweet resembles in size and shape", "ref": "Wikipedia (Gulab jamun)", "sources": ["https://en.wikipedia.org/wiki/Gulab_jamun", "https://en.wikipedia.org/wiki/Gulab"]},
  {"claim": "The syrup is traditionally flavoured with rose water", "ref": "Wikipedia; The Tribune", "sources": ["https://en.wikipedia.org/wiki/Gulab_jamun", "https://m.tribuneindia.com/article/vignettes/716165"]},
  {"claim": "Its invention is disputed: Persian influence (Michael Krondl) vs local Indian sweet-makers", "ref": "Gulf News; Slurrp", "sources": ["https://gulfnews.com/food/find-out-what-connects-the-indian-gulab-jamun-to-the-emirati-luqaimat-1.1642692180983", "https://www.slurrp.com/article/gulab-jamun-the-mughals-gift-to-india-1678429792387"]}],
 research="""# R084 · Gulab jamun mein na gulab, na jamun! (Khaane Ka Itihaas)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | gul + āb = rose water; jamun = black plum lookalike | https://en.wikipedia.org/wiki/Gulab_jamun |
| C2 | Rose-water syrup (traditional) | Wikipedia ; The Tribune |
| C3 | Origin disputed (Krondl: Persian fritter; others: local) | Gulf News ; Slurrp |

Skipped: "Shah Jahan's chef invented it" (legend-level). Honest "nobody knows" beat included.
## Proof photo: TODO `jamun` (shot 4): jamun fruit (Syzygium cumini), no people.
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🌹', anim: 'shake' }, hero2: { emoji: '🫐', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '📖', anim: 'bob' }, big: { text: 'GUL + AAB', at: 0.4, until: 's2', y: 520, size: 110, col: KB.RED },
       stamp: { text: '= GULAB JAL!', at: 's2+0.6', y: 560, size: 90 } },
  3: { bg: 'yellow', hero: { emoji: '🍯', anim: 'pulse' }, labels: [{ text: 'CHAASHNI MEIN GULAB JAL', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: "YAHI HAI 'GULAB'!", at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'yellow', proof: { key: 'jamun', at: 0.3, len: 's2+1', label: 'ASLI · JAMUN PHAL', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🫐', anim: 'bob' }, stamp: { text: 'SAME SIZE · SAME RANG!', at: 's2+1', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🤷', anim: 'shake' }, labels: [{ text: 'KISNE BANAAYA?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PAKKA KOI NAHI JAANTA!', at: 's2+0.3', y: 560, size: 70 } },
  6: { bg: 'yellow', hero: { emoji: '🍮', anim: 'pulse' }, labels: [{ text: 'AGLI BAAR GULAB JAMUN...', at: 0.2, until: 's2' }],
       stamp: { text: 'GULAB JAL WALA JAMUN!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};""",
 photos={"jamun": "proof_jamun.jpg"},
 avoid=["'invented by Shah Jahan's chef' as fact"],
 verify_note="gul+āb, jamun lookalike, rose-water syrup (Wikipedia, Tribune); disputed origin (Gulf News/Krondl, Slurrp).",
 caption="Gulab jamun mein na gulab hota hai, na jamun! Toh naam kyun? 🌹🫐\n\n'Gulab' Faarsi se aaya: 'gul' yaani phool, 'aab' yaani paani, matlab gulab jal! Iski chaashni mein paaramparik roop se gulab jal daala jaata tha. Aur 'jamun'? Yeh chhoti gehre rang ki mithaai bilkul jamun phal jaisi dikhti hai! Kisne banaayi? Abhi bhi bahas hai.\n\nSources: Wikipedia, The Tribune, Gulf News (Michael Krondl), Slurrp.\n\nComment karo: garam ya thanda gulab jamun? 👇",
 yt_title="Gulab Jamun Mein Na Gulab, Na Jamun! 🌹 | Kya Baat Facts #Shorts",
 comment="Garam ya thanda? 👇",
 tags=["#KyaBaatFacts", "#KhaaneKaItihaas", "#GulabJamun", "#IndianSweets", "#Food", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "GULAB JAMUN MEIN...", "stamp": "NA GULAB, NA JAMUN!", "line": "Where gulab jamun got its name", "badge": "KHAANE KA ITIHAAS", "art_shift": 0},
 score_prompt="Sweet, playful festive underscore: santoor and light dholak with a syrupy legato melody, a cheeky question motif, a delighted lift at the 'looks just like the jamun fruit' reveal around 30 seconds, warm for the loop. No vocals.",
 hooks=[{"hi": "[excited] गुलाब जामुन में, ना गुलाब होता है, ना जामुन!", "en": "No rose and no jamun in gulab jamun!", "card": ["GULAB JAMUN MEIN...", "NA GULAB, NA JAMUN!"]},
        {"hi": "[curious] गुलाब जामुन का नाम, एक फ़ारसी शब्द और एक फल से बना है!", "en": "Gulab jamun = a Persian word + a fruit!", "card": ["GULAB + JAMUN", "= ?"]}])
