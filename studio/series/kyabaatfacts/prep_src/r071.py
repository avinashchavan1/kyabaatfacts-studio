import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R071", title="Anandibai Joshi: Bharat ki pehli mahila doctors mein se ek", category="Bharat Ka Pehla",
 shots=[
  {"en": "In 1886, a 21-year-old Indian woman became a doctor... in America!",
   "units": ["[excited] अठारह सौ छियासी में, इक्कीस साल की एक भारतीय औरत...", "[amazed] अमेरिका जाकर डॉक्टर बनी!"],
   "card": [["1886 · 21 SAAL KI UMAR", None], ["AMERICA MEIN DOCTOR!", "#FF4B3E"]]},
  {"en": "Her name was Anandibai Joshi, born in 1865 in Maharashtra. She was married very young.",
   "units": ["[curious] उनका नाम था आनंदीबाई जोशी, जन्म अठारह सौ पैंसठ में, महाराष्ट्र में.", "[serious] बहुत कम उम्र में उनकी शादी हो गई थी."],
   "cite": "Library of Congress · Indian Culture portal"},
  {"en": "In 1883 she sailed to America and joined the Woman's Medical College of Pennsylvania.",
   "units": ["[curious] अठारह सौ तिरासी में, वो जहाज़ से अमेरिका गईं...", "[excited] और फ़िलाडेल्फ़िया के वुमन्स मेडिकल कॉलेज में दाख़िला लिया!"],
   "cite": "Drexel University Legacy Center"},
  {"en": "On 11 March 1886, she earned her MD degree: one of the first Indian women to qualify in Western medicine! Kya baat hai!",
   "units": ["[curious] ग्यारह मार्च अठारह सौ छियासी को, उन्हें MD की डिग्री मिली...", "[amazed] पश्चिमी चिकित्सा में डॉक्टर बनने वाली, पहली भारतीय औरतों में से एक!", "क्या बात है!"],
   "cite": "Drexel University · Library of Congress", "reveal": True},
  {"en": "Sadly, she fell ill and passed away in February 1887, before she turned 22. But she opened the door for countless women.",
   "units": ["[serious] अफ़सोस, वो बीमार पड़ीं, और फ़रवरी अठारह सौ सत्तासी में, बाईस की होने से पहले ही चल बसीं.", "[warm] पर उन्होंने, लाखों औरतों के लिए रास्ता खोल दिया."],
   "cite": "Library of Congress · Indian Culture portal"},
  {"en": "So when you see a woman doctor... remember Anandibai, who showed the way at just 21!",
   "units": ["[warm] तो जब किसी महिला डॉक्टर को देखो...", "[excited] याद करना आनंदीबाई को, जिन्होंने इक्कीस साल में रास्ता दिखाया!"]},
  {"cta": True}],
 claims=[
  {"claim": "Anandibai Joshi (Joshee) was born 31 March 1865 in Maharashtra and was married young", "ref": "Library of Congress; Indian Culture portal", "sources": ["https://blogs.loc.gov/international-collections/2020/03/anandibai-joshee-the-first-indian-woman-to-earn-a-medical-degree-in-the-united-states/", "https://www.indianculture.gov.in/snippets/title=Anandi_Gopal_Joshi/nid=2801297"]},
  {"claim": "In 1883 she joined the Woman's Medical College of Pennsylvania (now Drexel University College of Medicine)", "ref": "Drexel University Legacy Center", "sources": ["https://drexel.edu/legacy-center/the-collections/research-guides/joshee/"]},
  {"claim": "She received her MD on 11 March 1886, aged 21; among the first Indian women to qualify in Western medicine", "ref": "Drexel University; Library of Congress", "sources": ["https://drexel.edu/legacy-center/the-collections/research-guides/joshee/", "https://blogs.loc.gov/international-collections/2020/03/anandibai-joshee-the-first-indian-woman-to-earn-a-medical-degree-in-the-united-states/"]},
  {"claim": "She returned to India in late 1886 and died on 26 February 1887, before turning 22", "ref": "Library of Congress; Indian Culture portal", "sources": ["https://blogs.loc.gov/international-collections/2020/03/anandibai-joshee-the-first-indian-woman-to-earn-a-medical-degree-in-the-united-states/"]}],
 research="""# R071 · Anandibai Joshi: Bharat ki pehli mahila doctors mein se ek (Bharat Ka Pehla)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | b. 31 Mar 1865, Maharashtra; married young | https://blogs.loc.gov/international-collections/2020/03/anandibai-joshee-the-first-indian-woman-to-earn-a-medical-degree-in-the-united-states/ ; Indian Culture portal |
| C2 | 1883 joined Woman's Medical College of Pennsylvania (now Drexel) | https://drexel.edu/legacy-center/the-collections/research-guides/joshee/ |
| C3 | MD 11 Mar 1886 at 21; "one of the first" (Kadambini Ganguly qualified the same era in India: plan note says "one of the first") | Drexel ; LoC |
| C4 | Sailed home Oct 1886; died 26 Feb 1887 | LoC ; Wikipedia |

Skipped: cause of death specifics, crater on Venus (not verified in this search).
No photos: portraits are identifiable people (rule).
""",
 vis_js="""const VIS = {
  1: { bg: 'sky', hero: { emoji: '👩‍⚕️', anim: 'pulse' }, hero2: { emoji: '🇺🇸', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🏡', anim: 'bob' }, labels: [{ text: 'ANANDIBAI JOSHI · 1865', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KAM UMAR MEIN SHAADI', at: 's2+0.2', y: 560, size: 70 } },
  3: { bg: 'sea', hero: { emoji: '🚢', anim: 'fly' }, labels: [{ text: '1883 · JAHAAZ SE AMERICA', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🏫', at: 's2', anim: 'bob' }, stamp: { text: "WOMAN'S MEDICAL COLLEGE", at: 's2+0.3', y: 560, size: 64 } },
  4: { bg: 'sky', hero: { emoji: '🎓', anim: 'pulse' }, big: { text: '11 MARCH 1886', at: 0.4, until: 's2', y: 520, size: 96, col: KB.RED },
       stamp: { text: 'MD DOCTOR · SIRF 21 SAAL!', at: 's2+0.3', y: 560, size: 64 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🕯️', anim: 'bob' }, labels: [{ text: 'FEB 1887', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🚪', at: 's2', anim: 'pulse' }, stamp: { text: 'LAAKHON KE LIYE RAASTA KHOLA', at: 's2+0.3', y: 560, size: 58 } },
  6: { bg: 'sky', hero: { emoji: '👩‍⚕️', anim: 'pulse' }, labels: [{ text: 'MAHILA DOCTOR DEKHO...', at: 0.2, until: 's2' }],
       stamp: { text: 'ANANDIBAI KO YAAD KARO!', at: 's2+0.3', size: 64 } },
  7: { cta: true },
};""",
 avoid=["'the first Indian woman doctor' as a flat claim (say 'one of the first')", "portrait photos"],
 verify_note="b. 1865; WMCP 1883; MD 11 Mar 1886 at 21; died 26 Feb 1887 (Drexel, LoC, Indian Culture portal). 'One of the first' framing.",
 caption="1886 mein 21 saal ki ek Bharatiya aurat America jaakar doctor bani! 👩‍⚕️🎓\n\nAnandibai Joshi ka janm 1865 mein Maharashtra mein hua, shaadi bahut kam umar mein ho gayi. 1883 mein woh jahaaz se America gayin aur Woman's Medical College of Pennsylvania mein daakhila liya. 11 March 1886 ko MD ki degree: pashchimi chikitsa mein doctor banne wali pehli Bharatiya auraton mein se ek! Afsos, Feb 1887 mein woh 22 ki hone se pehle chal basin.\n\nSources: Drexel University Legacy Center, Library of Congress, Indian Culture portal (Govt of India).\n\nComment karo: tumhare ghar mein koi doctor hai? 👇",
 yt_title="21 Saal Ki Umar Mein America Mein Doctor: Anandibai Joshi 👩‍⚕️ | Kya Baat Facts #Shorts",
 comment="Ghar mein koi doctor? 👇",
 tags=["#KyaBaatFacts", "#BharatKaPehla", "#AnandibaiJoshi", "#WomenInScience", "#History", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "1886 · 21 SAAL KI UMAR", "stamp": "AMERICA MEIN DOCTOR!", "line": "Anandibai Joshi, pioneer doctor", "badge": "BHARAT KA PEHLA", "art_shift": 0},
 score_prompt="Inspiring, heartfelt biography underscore: gentle piano and sarangi, a hopeful voyage motif with soft strings, a proud swelling lift at the 'MD on 11 March 1886' reveal around 30 seconds, a tender dip for her passing, then warm and uplifting for the loop. No vocals.",
 hooks=[{"hi": "[excited] अठारह सौ छियासी में, इक्कीस साल की एक भारतीय औरत, अमेरिका जाकर डॉक्टर बनी!", "en": "In 1886 a 21-year-old Indian woman became a doctor in America!", "card": ["1886 · 21 SAAL KI UMAR", "AMERICA MEIN DOCTOR!"]},
        {"hi": "[curious] भारत की पहली महिला डॉक्टरों में से एक... जिनका नाम कम लोग जानते हैं!", "en": "One of India's first women doctors, few know her name!", "card": ["PEHLI MAHILA DOCTORS", "MEIN SE EK!"]}])
