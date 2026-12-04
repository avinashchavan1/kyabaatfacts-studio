import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R157", title="'I'm not a robot' tick se computer kaise pehchanta hai?", category="Tech Ka Jaadu",
 shots=[
  {"en": "The 'I'm not a robot' tick... isn't really the test! The checking starts before you even click.",
   "units": ["[excited] 'आई एम नॉट अ रोबोट' वाला टिक... असल में टेस्ट है ही नहीं!", "[playfully] जाँच तो, क्लिक से पहले ही शुरू हो जाती है!"],
   "card": [["TICK TEST NAHI HAI!", None], ["JAANCH PEHLE SHURU!", "#FF4B3E"]]},
  {"en": "CAPTCHA stands for 'Completely Automated Public Turing test to tell Computers and Humans Apart'. The name was coined in 2003.",
   "units": ["[curious] कैप्चा का फुल फॉर्म है, कंप्यूटर और इंसान को अलग पहचानने वाला, ऑटोमैटिक टेस्ट.", "[curious] ये नाम, दो हज़ार तीन में रखा गया."],
   "cite": "Wikipedia (CAPTCHA) · Google Support"},
  {"en": "Old CAPTCHAs made you type twisted letters. Then in 2014, Google launched a new version: people who look low-risk only tick one box.",
   "units": ["[curious] पुराने कैप्चा में, टेढ़े-मेढ़े अक्षर टाइप करने पड़ते थे.", "[excited] फिर दो हज़ार चौदह में, गूगल ने नया तरीका लाया: जो लोग भरोसेमंद लगें, उन्हें बस एक टिक लगाना है!"],
   "cite": "Wikipedia (reCAPTCHA) · Google Security Blog (2014)"},
  {"en": "Behind the scenes, it looks at your browser: its cookies and how it draws the page. So the tick is just an excuse, your browser is the one taking the test! Kya baat hai!",
   "units": ["[curious] पीछे से, ये तुम्हारे ब्राउज़र को देखता है: उसकी कुकीज़, और वो पेज कैसे बनाता है.", "[amazed] मतलब टिक तो बस बहाना है, असली टेस्ट, तुम्हारा ब्राउज़र दे रहा है!", "क्या बात है!"],
   "cite": "Wikipedia (reCAPTCHA) · Google Security Blog (2014)", "reveal": True},
  {"en": "If it's not sure, it gives you a picture puzzle: crosswalks, traffic lights. And the newest version runs quietly in the background, with no box at all.",
   "units": ["[curious] अगर उसे शक हो, तो तस्वीरों वाली पहेली देता है: ज़ेब्रा क्रॉसिंग, ट्रैफ़िक लाइट.", "[excited] और सबसे नया वर्ज़न, बिना किसी बॉक्स के, चुपचाप पीछे चलता है!"],
   "cite": "Wikipedia (reCAPTCHA) · Google Developers (reCAPTCHA v3)"},
  {"en": "Many people think it watches how you move your mouse. But a 2016 Columbia University study found mouse movement didn't seem to matter. Google keeps the full recipe secret.",
   "units": ["[thoughtfully] बहुत लोग सोचते हैं, ये माउस की चाल देखता है.", "[surprised] पर दो हज़ार सोलह की, कोलंबिया यूनिवर्सिटी की एक स्टडी में, माउस का कोई ख़ास असर नहीं दिखा.", "[whispers] और पूरी रेसिपी, गूगल सीक्रेट रखता है!"],
   "cite": "Sivakorn et al., IEEE EuroS&P 2016 · Wikipedia (CAPTCHA)"},
  {"en": "Bonus: the old typing version also helped computers read scanned books and old New York Times pages!",
   "units": ["[excited] बोनस: पुराना टाइपिंग वाला वर्ज़न, स्कैन की हुई किताबें और न्यू यॉर्क टाइम्स के पुराने पन्ने पढ़ने में भी मदद करता था!"],
   "cite": "Wikipedia (reCAPTCHA) · New York Times (2011)"},
  {"en": "So next time you tick that box, remember: the test was already over!",
   "units": ["[playfully] तो अगली बार टिक लगाओ, तो याद रखना...", "[excited] टेस्ट तो, पहले ही हो चुका था!"]},
  {"cta": True}],
 claims=[
  {"claim": "CAPTCHA = 'Completely Automated Public Turing test to tell Computers and Humans Apart', term coined in 2003 by von Ahn, Blum, Hopper and Langford", "ref": "Wikipedia (CAPTCHA); Google Support", "sources": ["https://en.wikipedia.org/wiki/CAPTCHA", "https://support.google.com/a/answer/1217728"]},
  {"claim": "Older reCAPTCHA asked users to read distorted text; in 2014 Google launched 'No CAPTCHA reCAPTCHA' where low-risk users only tick a checkbox", "ref": "Wikipedia (reCAPTCHA); Google Security Blog 2014", "sources": ["https://en.wikipedia.org/wiki/ReCAPTCHA", "https://security.googleblog.com/2014/12/are-you-robot-introducing-no-captcha.html"]},
  {"claim": "The checkbox version relies on checks of cookies and canvas rendering / behavioural analysis of the browser; a challenge appears only when it suspects a bot", "ref": "Wikipedia (reCAPTCHA, CAPTCHA); Google Security Blog 2014", "sources": ["https://en.wikipedia.org/wiki/ReCAPTCHA", "https://en.wikipedia.org/wiki/CAPTCHA", "https://security.googleblog.com/2014/12/are-you-robot-introducing-no-captcha.html"]},
  {"claim": "Image challenges (crosswalks, street lights) appear when the system is unsure; reCAPTCHA v3 runs in the background without interrupting users", "ref": "Wikipedia (reCAPTCHA); Google Developers", "sources": ["https://en.wikipedia.org/wiki/ReCAPTCHA", "https://developers.google.com/recaptcha/docs/v3"]},
  {"claim": "A 2016 Columbia University study (Sivakorn, Polakis, Keromytis) found mouse movement does not seem to affect reCAPTCHA's risk analysis", "ref": "IEEE EuroS&P 2016 (Sivakorn et al.); Wikipedia (CAPTCHA)", "sources": ["https://www.cs.columbia.edu/~angelos/Papers/2016/recaptcha.pdf", "https://en.wikipedia.org/wiki/CAPTCHA"]},
  {"claim": "The first reCAPTCHA helped digitize scanned books and the New York Times archives", "ref": "Wikipedia (reCAPTCHA); New York Times 2011", "sources": ["https://en.wikipedia.org/wiki/ReCAPTCHA", "https://www.nytimes.com/2011/03/29/science/29recaptcha.html"]}],
 research="""# R157 · 'I'm not a robot' tick se computer kaise pehchanta hai? (Tech Ka Jaadu)

Researched 4 Dec 2026. From this environment only wikipedia.org could be fetched with curl (Google blogs, Google Support,
developers.google.com, Wired, Columbia PDF and NYT were refused by the network proxy), so those are "snippet only" (search result text).

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | CAPTCHA full form; coined 2003 (von Ahn, Blum, Hopper, Langford) | https://en.wikipedia.org/wiki/CAPTCHA ; Google Support https://support.google.com/a/answer/1217728 (quoted in the Wikipedia ref) | page read (Wikipedia); Google snippet only |
| C2 | Old version = distorted text; Dec 2014 "No CAPTCHA reCAPTCHA": low-risk users tick one checkbox, unsure → still a challenge | https://en.wikipedia.org/wiki/ReCAPTCHA ; Google Security Blog 2014 (Vinay Shet) | page read (Wikipedia); blog snippet only |
| C3 | v2 shows challenges only when checks of cookies and canvas rendering / behavioural analysis suggest a bot | Wikipedia reCAPTCHA (lead + v2 section) ; Wikipedia CAPTCHA ("behavior and attributes of the user, e.g. canvas fingerprinting") | page read |
| C4 | Image grid challenges (crosswalks, street lights); v3 runs in the background without interrupting | Wikipedia reCAPTCHA ; developers.google.com/recaptcha/docs/v3 | page read (Wikipedia); Google docs snippet only |
| C5 | 2016 Columbia study: mouse movement does not seem to affect the risk analysis | Wikipedia CAPTCHA (cites Sivakorn, Polakis, Keromytis, IEEE EuroS&P 2016) ; Black Hat Asia 2016 paper (search snippet: browser checks, request with browser info on click) | page read (Wikipedia sentence); paper snippet only |
| C6 | v1 helped digitize books and NYT archives | Wikipedia reCAPTCHA ; NYT 28 Mar 2011 | page read (Wikipedia); NYT snippet only |

Angle: the title asks "how does the computer know?" The honest answer: Google's checkbox mostly judges the browser (cookies,
rendering, risk signals) and keeps the exact recipe secret. The popular "it watches your mouse wiggle" story is framed as a belief,
with the 2016 study as the counterpoint ("koi khaas asar nahi dikha"), not as Google's official word.
Skipped: Waymo/self-driving-car training claim (denied by Google, disputed); VPN / Google-account bias (single magazine source);
"100 million CAPTCHAs a day" (2010 figure, dated).
## Proof photo: none (abstract tech topic; a zebra-crossing photo was tried but the clean candidates were rate-limited or showed a business logo); drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'tech', hero: { emoji: '🤖', anim: 'shake' }, hero2: { emoji: '☑️', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'tech', hero: { emoji: '🧑‍💻', anim: 'bob' }, labels: [{ text: 'C.A.P.T.C.H.A.', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: 'INSAAN YA COMPUTER?', at: 0.8, until: 's2', y: 690, size: 70, col: KB.Y, stroke: 12 },
       stamp: { text: 'NAAM · 2003', at: 's2+0.2', y: 600, size: 96 } },
  3: { bg: 'tech', hero: { emoji: '🔤', anim: 'shake' }, hero2: { emoji: '☑️', at: 's2', anim: 'pulse' },
       labels: [{ text: 'PEHLE: TEDHE-MEDHE AKSHAR', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '2014 · BAS EK TICK!', at: 's2+0.4', y: 560, size: 84 } },
  4: { bg: 'tech', hero: { emoji: '🌐', anim: 'spin', y: 1080, size: 120 }, list: { items: ['COOKIES', 'PAGE KAISE BANTA HAI', 'SHAK? TOH PAHELI'], times: [0.6, 1.6, 2.6], y: 620 },
       stamp: { text: 'TEST = TUMHARA BROWSER!', at: 's2+0.2', y: 450, size: 64 }, kya: 's3' },
  5: { bg: 'tech', hero: ['🚦', '🦓', '🚌'], hero2: { emoji: '👻', at: 's2', anim: 'pulse' }, labels: [{ text: 'SHAK? TASVEER WALI PAHELI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NAYA: KOI BOX HI NAHI!', at: 's2+0.4', y: 560, size: 70 } },
  6: { bg: 'tech', hero: { emoji: '🖱️', anim: 'fly' }, hero2: { emoji: '🤫', at: 's3', anim: 'pulse' },
       labels: [{ text: 'MOUSE KI CHAAL?', at: 0.2, until: 's2', fill: KB.W }],
       stamp: [{ text: '2016 STUDY: KHAAS ASAR NAHI', at: 's2+0.3', until: 's3', y: 560, size: 58 }, { text: 'RECIPE SECRET!', at: 's3+0.2', y: 560, size: 90 }] },
  7: { bg: 'tech', hero: ['📚', '📰'], labels: [{ text: 'BONUS', at: 0.2, fill: KB.Y }],
       stamp: { text: 'KITAABEN PADHNE MEIN MADAD!', at: 1.6, y: 640, size: 60 } },
  8: { bg: 'tech', hero: { emoji: '☑️', anim: 'pulse' }, labels: [{ text: 'AGLI BAAR TICK...', at: 0.2, until: 's2' }],
       stamp: { text: 'TEST PEHLE HI HO CHUKA!', at: 's2+0.3', size: 70 } },
  9: { cta: true },
};""",
 photos={},
 avoid=["'it tracks your mouse' as fact", "Waymo / self-driving training claim (denied by Google)", "privacy accusations as fact"],
 verify_note="CAPTCHA full form + 2003, 2014 checkbox for low-risk users, cookies/canvas/behaviour checks, image puzzles when unsure, v3 background, 2016 mouse-movement finding, v1 book digitising (Wikipedia read; Google blog/docs, NYT, Columbia paper by search snippets).",
 caption="'I'm not a robot' wala tick asal mein test hai hi nahi! Jaanch toh click se pehle hi shuru ho jaati hai ☑️\n\nCAPTCHA ka matlab: computer aur insaan ko alag pehchaanne wala automatic test (naam 2003 mein rakha gaya). 2014 mein Google ne naya tareeka laaya: bharosemand lagne waalon ko bas ek tick. Peeche se yeh tumhaare browser ko dekhta hai: cookies aur page kaise banta hai. Shak ho toh tasveeron wali paheli. Log kehte hain yeh mouse ki chaal dekhta hai, par 2016 ki Columbia University study mein mouse ka khaas asar nahi dikha. Poori recipe Google secret rakhta hai!\n\nSources: Wikipedia (CAPTCHA, reCAPTCHA), Google Security Blog (2014), Google Developers, Sivakorn et al. (IEEE EuroS&P 2016), New York Times (2011).\n\nComment karo: tumhe kitni baar traffic light wali paheli mili hai? 👇",
 yt_title="'I'm Not a Robot' Tick Ka Asli Raaz ☑️ | Kya Baat Facts #Shorts",
 comment="Traffic light wali paheli kitni baar mili? 👇",
 tags=["#KyaBaatFacts", "#TechKaJaadu", "#CAPTCHA", "#Internet", "#Technology", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "TICK TEST NAHI HAI!", "stamp": "JAANCH PEHLE SHURU!", "line": "How 'I'm not a robot' works", "badge": "TECH KA JAADU", "art_shift": 0},
 score_prompt="Playful techno-spy underscore: soft glitchy synth pulses and clicky percussion with a hint of mystery under the setup, a bright digital whoosh and lift at the 'your browser takes the test' reveal around 25 seconds, a sneaky whisper-quiet break for the 'secret recipe' line, then bouncy upbeat electro for the loop ending. No vocals.",
 hooks=[{"hi": "[excited] 'आई एम नॉट अ रोबोट' वाला टिक... असल में टेस्ट है ही नहीं!", "en": "The 'I'm not a robot' tick isn't the test!", "card": ["TICK TEST NAHI HAI!", "JAANCH PEHLE SHURU!"]},
        {"hi": "[curious] टिक लगाते ही कंप्यूटर कैसे जान लेता है, कि तुम इंसान हो?", "en": "How does one tick prove you're human?", "card": ["EK TICK SE", "INSAAN KAISE PATA?"]}])
