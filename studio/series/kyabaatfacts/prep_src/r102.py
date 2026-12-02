import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R102", title="Phone vibrate hua... par hua hi nahi! (phantom vibration)", category="Dimaag Ka Khel",
 shots=[
  {"en": "You felt your phone buzz in your pocket... you checked, and nothing! You're not alone!",
   "units": ["[excited] जेब में फ़ोन वाइब्रेट हुआ... निकाला, तो कुछ भी नहीं!", "[playfully] घबराओ मत, तुम अकेले नहीं हो!"],
   "card": [["PHONE VIBRATE HUA?", None], ["HUA HI NAHI!", "#FF4B3E"]]},
  {"en": "It's called 'phantom vibration': feeling your phone buzz when it didn't.",
   "units": ["[curious] इसे कहते हैं, 'फ़ैंटम वाइब्रेशन'...", "[playfully] यानी फ़ोन वाइब्रेट ना हो, फिर भी महसूस हो!"],
   "cite": "BMJ (2010) · NPR"},
  {"en": "In a 2010 study published in the BMJ, 68 percent of hospital staff surveyed said they had felt it.",
   "units": ["[curious] दो हज़ार दस में, BMJ जर्नल में छपी एक स्टडी में...", "[amazed] अस्पताल के अड़सठ प्रतिशत स्टाफ़ ने कहा, उन्होंने ये महसूस किया है!"],
   "cite": "BMJ (Rothberg et al., 2010)"},
  {"en": "And in a 2012 study, nearly 90 percent of college students said the same! Kya baat hai!",
   "units": ["[curious] और दो हज़ार बारह की एक स्टडी में...", "[amazed] करीब नब्बे प्रतिशत कॉलेज स्टूडेंट्स ने भी यही कहा!", "क्या बात है!"],
   "cite": "NPR (2013)", "reveal": True},
  {"en": "Why? Scientists aren't sure. One idea: the brain gets so tuned to expect a buzz that it misreads small signals, like clothes rubbing, as a vibration.",
   "units": ["[serious] क्यों? वैज्ञानिक पक्का नहीं जानते.", "[curious] एक आइडिया: दिमाग़ वाइब्रेशन का इतना इंतज़ार करता है, कि कपड़े की रगड़ जैसे छोटे सिग्नल को भी, वाइब्रेशन समझ बैठता है."],
   "cite": "BMJ study author (via Tufts Now) · Mental Floss"},
  {"en": "So next time your pocket buzzes and the phone is silent... that was your brain!",
   "units": ["[playfully] तो अगली बार जेब वाइब्रेट हो, और फ़ोन चुप हो...", "[excited] समझ जाना, वो तुम्हारा दिमाग़ था!"]},
  {"cta": True}],
 claims=[
  {"claim": "Phantom vibration: perceiving a phone vibration that didn't happen", "ref": "BMJ (2010); NPR", "sources": ["https://www.bmj.com/content/341/bmj.c6914.long", "https://npr.org/sections/alltechconsidered/2013/09/30/226820044/phantom-phone-vibrations-so-common-they-ve-changed-our-brains"]},
  {"claim": "In a 2010 BMJ survey of medical staff, 68% (115 of 169) reported phantom vibrations", "ref": "BMJ (Rothberg et al., 2010)", "sources": ["https://www.bmj.com/content/341/bmj.c6914.long", "https://pubmed.ncbi.nlm.nih.gov/21159761/"]},
  {"claim": "Nearly 90% of college undergraduates in a 2012 study reported phantom vibrations", "ref": "NPR (2013)", "sources": ["https://npr.org/sections/alltechconsidered/2013/09/30/226820044/phantom-phone-vibrations-so-common-they-ve-changed-our-brains"]},
  {"claim": "Cause not established; likely misinterpretation of sensory signals by the brain (Rothberg)", "ref": "Tufts Now; Mental Floss", "sources": ["https://now.tufts.edu/2011/11/03/old-familiar-feeling", "https://www.mentalfloss.com/science/mental-health/why-do-people-feel-phantom-cellphone-vibrations"]}],
 research="""# R102 · Phone vibrate hua... par hua hi nahi! (Dimaag Ka Khel)

Researched 2 Dec 2026 by web search (result text read). Plan note: frame as common; cause not certain.

| # | Claim | Sources |
|---|---|---|
| C1 | Definition | BMJ ; NPR |
| C2 | BMJ 2010: 68% (115/169) of medical staff | https://www.bmj.com/content/341/bmj.c6914.long ; PubMed 21159761 |
| C3 | ~90% of undergrads (2012 study, via NPR) | https://npr.org/sections/alltechconsidered/2013/09/30/226820044/phantom-phone-vibrations-so-common-they-ve-changed-our-brains |
| C4 | Cause unknown; misread sensory signals (idea) | Tufts Now ; Mental Floss |

No photos.
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '📳', anim: 'shake' }, hero2: { emoji: '🤨', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'night', hero: { emoji: '👻', anim: 'bob' }, labels: [{ text: "'PHANTOM VIBRATION'", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'BHOOTIYA VIBRATION!', at: 's2+0.3', y: 560, size: 80 } },
  3: { bg: 'night', hero: { emoji: '🏥', anim: 'bob' }, labels: [{ text: 'BMJ · 2010', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { to: 68, unit: '% STAFF!', at: 's2+0.2', dur: 1.0, y: 470, col: KB.Y } },
  4: { bg: 'night', hero: { emoji: '🎓', anim: 'pulse' }, labels: [{ text: '2012 · COLLEGE STUDENTS', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { to: 90, unit: '% (KARIB)!', at: 's2', dur: 1.0, y: 470, col: KB.Y }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🧠', anim: 'pulse' }, labels: [{ text: 'PAKKA NAHI PATA', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '👖', at: 's2', anim: 'shake' }, stamp: { text: 'KAPDE KI RAGAD = VIBRATION?', at: 's2+0.6', y: 560, size: 58 } },
  6: { bg: 'night', hero: { emoji: '📳', anim: 'shake' }, labels: [{ text: 'JEB VIBRATE, PHONE CHUP...', at: 0.2, until: 's2' }],
       stamp: { text: 'WOH DIMAAG THA!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 avoid=["calling it a disorder/'syndrome' as diagnosis", "stating a proven cause"],
 verify_note="68% of medical staff (BMJ 2010, Rothberg); ~90% undergrads 2012 (NPR); cause uncertain, misread signals idea (Tufts Now, Mental Floss).",
 caption="Jeb mein phone vibrate hua... nikaala toh kuch bhi nahi! Tum akele nahi ho 📳👻\n\nIse kehte hain 'phantom vibration'. 2010 mein BMJ ki ek study mein aspataal ke 68% staff ne kaha unhone yeh mehsoos kiya hai, aur 2012 ki ek study mein karib 90% college students ne bhi! Kyun? Pakka nahi pata. Ek idea: dimaag vibration ka itna intezaar karta hai ki kapde ki ragad ko bhi vibration samajh baithta hai.\n\nSources: BMJ (2010), NPR, Tufts Now, Mental Floss.\n\nComment karo: tumhe kitni baar hota hai? 👇",
 yt_title="Phone Vibrate Hua... Par Hua Hi Nahi! 📳 | Kya Baat Facts #Shorts",
 comment="Tumhe kitni baar hota hai? 👇",
 tags=["#KyaBaatFacts", "#DimaagKaKhel", "#PhantomVibration", "#Brain", "#Phone", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "PHONE VIBRATE HUA?", "stamp": "HUA HI NAHI!", "line": "Phantom phone vibrations", "badge": "DIMAAG KA KHEL", "art_shift": 0},
 score_prompt="Quirky, slightly spooky tech underscore: buzzing pizzicato that stops suddenly, ghostly synth whooshes and a ticking pulse, a playful 'gotcha' lift at the 'nearly 90 percent of students' reveal around 30 seconds, light for the loop. No vocals.",
 hooks=[{"hi": "[excited] जेब में फ़ोन वाइब्रेट हुआ... और निकाला, तो कुछ भी नहीं!", "en": "Your phone buzzed... but it didn't!", "card": ["PHONE VIBRATE HUA?", "HUA HI NAHI!"]},
        {"hi": "[amazed] नब्बे प्रतिशत स्टूडेंट्स को, नक़ली वाइब्रेशन महसूस होता है!", "en": "90% of students feel fake vibrations!", "card": ["90% LOGON KO", "NAKLI VIBRATION!"]}])
