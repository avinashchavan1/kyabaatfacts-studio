import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R087", title="Kisi number ko zero se bhaag kyun nahi kar sakte?", category="Numbers Ka Jaadu",
 shots=[
  {"en": "Type '10 divided by 0' into a calculator and it says 'Error'! Why? The answer is surprisingly simple!",
   "units": ["[excited] कैलकुलेटर में दस भाग ज़ीरो डालो, तो लिखता है 'Error'!", "[curious] क्यों? जवाब बड़ा आसान है!"],
   "card": [["10 ÷ 0 = ?", None], ["ERROR! KYUN?", "#FF4B3E"]]},
  {"en": "Division is just multiplication backwards. 10 divided by 2 is 5, because 5 times 2 is 10.",
   "units": ["[curious] भाग, गुणा का उल्टा है.", "[playfully] दस भाग दो, पाँच... क्योंकि पाँच गुणा दो, दस!"],
   "cite": "Basic arithmetic"},
  {"en": "So 10 divided by 0 would need a number that, times 0, gives 10. But anything times 0 is always 0!",
   "units": ["[curious] तो दस भाग ज़ीरो के लिए, ऐसा नंबर चाहिए जिसे ज़ीरो से गुणा करो, तो दस आए.", "[amazed] पर किसी भी नंबर को ज़ीरो से गुणा करो, जवाब हमेशा ज़ीरो!"],
   "cite": "Basic arithmetic"},
  {"en": "No such number exists... so maths says: dividing by zero is 'undefined'. And 0 divided by 0? Every number would work, so that's undefined too! Kya baat hai!",
   "units": ["[curious] ऐसा कोई नंबर है ही नहीं... इसलिए गणित कहता है, ज़ीरो से भाग 'अपरिभाषित' है.", "[amazed] और ज़ीरो भाग ज़ीरो? हर नंबर फ़िट हो जाता है... तो वो भी अपरिभाषित!", "क्या बात है!"],
   "cite": "MacTutor (St Andrews)", "reveal": True},
  {"en": "Even India's great mathematician Brahmagupta, who first wrote rules for zero in 628, said 0 divided by 0 is 0... and that part was wrong!",
   "units": ["[curious] भारत के महान गणितज्ञ ब्रह्मगुप्त ने, छह सौ अट्ठाईस में, ज़ीरो के नियम पहली बार लिखे...", "[playfully] पर उन्होंने कहा, ज़ीरो भाग ज़ीरो बराबर ज़ीरो... और वो हिस्सा ग़लत निकला!"],
   "cite": "MacTutor (St Andrews) · Wikipedia (Brahmasphutasiddhanta)"},
  {"en": "So next time the calculator says 'Error'... it's not broken, it's just being honest!",
   "units": ["[playfully] तो अगली बार कैलकुलेटर 'Error' दिखाए...", "[excited] वो ख़राब नहीं, बस ईमानदार है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Division is the inverse of multiplication; a/0 would need a number x with x×0 = a, impossible for a ≠ 0; 0/0 is indeterminate since every x works; division by zero is undefined", "ref": "Basic arithmetic; MacTutor", "sources": ["https://mathshistory.st-andrews.ac.uk/Biographies/Brahmagupta/"]},
  {"claim": "Brahmagupta's Brahmasphutasiddhanta (628 CE) was the first book giving arithmetic rules for zero; he stated 0/0 = 0, which is wrong", "ref": "MacTutor (St Andrews); Wikipedia (Brahmasphutasiddhanta)", "sources": ["https://mathshistory.st-andrews.ac.uk/Biographies/Brahmagupta/", "https://en.wikipedia.org/wiki/Br%C4%81hmasphu%E1%B9%ADasiddh%C4%81nta"]}],
 research="""# R087 · Kisi number ko zero se bhaag kyun nahi kar sakte? (Numbers Ka Jaadu)

Researched 2 Dec 2026 by web search (result text read) + standard arithmetic.

| # | Claim | Sources |
|---|---|---|
| C1 | a ÷ b = c ⇔ c × b = a; no c with c × 0 = 10; 0/0 indeterminate → undefined | arithmetic ; MacTutor |
| C2 | Brahmagupta 628 CE first rules for zero; 0/0 = 0 (wrong) | https://mathshistory.st-andrews.ac.uk/Biographies/Brahmagupta/ ; Wikipedia |

No photos: the maths is the visual.
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '🧮', anim: 'shake' }, hero2: { emoji: '⚠️', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '✖️', anim: 'pulse' }, big: { text: '10 ÷ 2 = 5', at: 0.4, until: 's2', y: 520, size: 110, col: KB.RED },
       stamp: { text: 'KYUNKI 5 × 2 = 10', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'yellow', hero: { emoji: '🤔', anim: 'shake' }, big: { text: '? × 0 = 10', at: 0.4, until: 's2', y: 520, size: 110, col: KB.RED },
       stamp: { text: 'KUCH BHI × 0 = 0!', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'night', hero: { emoji: '🚫', anim: 'pulse' }, labels: [{ text: 'AISA KOI NUMBER NAHI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'UNDEFINED!', at: 's2+0.3', y: 560, size: 100 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'BRAHMAGUPTA · 628', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '0 ÷ 0 = 0? GALAT!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'night', hero: { emoji: '🧮', anim: 'bob' }, labels: [{ text: "CALCULATOR: 'ERROR'", at: 0.2, until: 's2' }],
       stamp: { text: 'BAS IMAANDAAR HAI!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 avoid=["'infinity' as the answer"],
 verify_note="Division as inverse of multiplication → undefined; 0/0 indeterminate; Brahmagupta 628 rules incl. wrong 0/0=0 (MacTutor, Wikipedia).",
 caption="Calculator mein 10 ÷ 0 daalo toh likhta hai 'Error'! Kyun? 🧮⚠️\n\nBhaag, guna ka ulta hai: 10 ÷ 2 = 5 kyunki 5 × 2 = 10. Toh 10 ÷ 0 ke liye aisa number chahiye jise 0 se guna karo toh 10 aaye, par kuch bhi × 0 = 0! Isliye ganit kehta hai: 'undefined'. Aur 0 ÷ 0? Har number fit, toh woh bhi undefined! Brahmagupta ne 628 mein zero ke niyam pehli baar likhe, par 0 ÷ 0 = 0 wala hissa galat tha.\n\nSources: MacTutor (University of St Andrews) + basic maths.\n\nComment karo: school mein maths pasand tha? 👇",
 yt_title="Zero Se Bhaag Kyun Nahi Kar Sakte? 🧮 | Kya Baat Facts #Shorts",
 comment="School mein maths pasand tha? 👇",
 tags=["#KyaBaatFacts", "#NumbersKaJaadu", "#Maths", "#Zero", "#Brahmagupta", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "10 ÷ 0 = ?", "stamp": "ERROR! KYUN?", "line": "Why you can't divide by zero", "badge": "NUMBERS KA JAADU", "art_shift": 0},
 score_prompt="Clever, puzzle-like underscore: ticking calculator blips, plucky pizzicato and a curious bass walk, a satisfying 'click' lift at the 'undefined' reveal around 30 seconds, playful for the loop. No vocals.",
 hooks=[{"hi": "[excited] कैलकुलेटर में दस भाग ज़ीरो डालो, तो लिखता है 'Error'! क्यों?", "en": "10 ÷ 0 gives 'Error'. Why?", "card": ["10 ÷ 0 = ?", "ERROR! KYUN?"]},
        {"hi": "[curious] ज़ीरो से भाग देना, गणित में मना क्यों है?", "en": "Why does maths forbid dividing by zero?", "card": ["ZERO SE BHAAG", "MANA KYUN?"]}])
