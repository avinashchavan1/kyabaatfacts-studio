import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R195", title="Gorilla saamne tha, phir bhi aadhe logon ko nahi dikha!", category="Dimaag Ka Khel",
 shots=[
  {"en": "A gorilla walked right across the screen, and half the people didn't see it! This is a real experiment.",
   "units": ["[excited] एक गोरिल्ला, स्क्रीन के बीच से निकल गया, और आधे लोगों को दिखा ही नहीं!", "[curious] ये एक असली एक्सपेरिमेंट है!"],
   "card": [["GORILLA SAAMNE THA...", None], ["AADHON KO DIKHA NAHI!", "#FF4B3E"]]},
  {"en": "In 1999, scientists Daniel Simons and Christopher Chabris showed people a short video of two teams passing basketballs, and asked them to count the passes of one team.",
   "units": ["[curious] उन्नीस सौ निन्यानवे में, वैज्ञानिक डैनियल साइमन्स और क्रिस्टोफ़र शैब्रिस ने, लोगों को एक छोटा वीडियो दिखाया...", "[curious] दो टीमें बास्केटबॉल पास कर रही थीं, और कहा, एक टीम के पास गिनो."],
   "cite": "Wikipedia: Inattentional blindness · Perception (1999)"},
  {"en": "In the middle of the video, a person in a full gorilla suit walked right through the game.",
   "units": ["[playfully] वीडियो के बीच में, एक इंसान, पूरा गोरिल्ला सूट पहनकर...", "[excited] सीधा खेल के बीच से, निकल गया!"],
   "cite": "Wikipedia: Inattentional blindness"},
  {"en": "And in most groups, about half the people did not notice the gorilla at all! Kya baat hai!",
   "units": ["[curious] और ज़्यादातर ग्रुप्स में...", "[amazed] लगभग आधे लोगों ने, गोरिल्ला को देखा ही नहीं!", "क्या बात है!"],
   "cite": "Wikipedia: Inattentional blindness · Perception (1999)", "reveal": True},
  {"en": "This is called inattentional blindness: when your attention is busy with one task, your brain can miss something right in front of your eyes.",
   "units": ["[thoughtfully] इसे कहते हैं, inattentional blindness:", "[curious] जब ध्यान एक काम में लगा हो, तो दिमाग़, आँखों के सामने की चीज़ भी, मिस कर सकता है."],
   "cite": "Wikipedia: Inattentional blindness"},
  {"en": "Even experts fall for it! In a 2013 study, a gorilla 48 times bigger than a typical lung nodule was hidden in lung scans, and 83% of radiologists missed it!",
   "units": ["[surprised] एक्सपर्ट्स भी फँस जाते हैं!", "[amazed] दो हज़ार तेरह की एक स्टडी में, फेफड़ों के स्कैन में, एक गोरिल्ला छिपाया गया, आम गाँठ से अड़तालीस गुना बड़ा...", "[excited] और तिरासी प्रतिशत रेडियोलॉजिस्ट्स ने, उसे मिस कर दिया!"],
   "cite": "Psychological Science (2013) via PMC · NPR"},
  {"en": "So next time someone says 'but it was right in front of you!'... remember, so was the gorilla!",
   "units": ["[playfully] तो अगली बार कोई कहे, अरे, सामने ही तो था...", "[laughs] याद रखना, गोरिल्ला भी, सामने ही था!"]},
  {"cta": True}],
 claims=[
  {"claim": "In 1999 Daniel Simons and Christopher Chabris published 'Gorillas in Our Midst' (Perception): viewers counted basketball passes by one team", "ref": "Wikipedia: Inattentional blindness; Perception (1999)", "sources": ["https://en.wikipedia.org/wiki/Inattentional_blindness", "https://journals.sagepub.com/doi/10.1068/p281059"]},
  {"claim": "A person in a full gorilla suit walked through the scene", "ref": "Wikipedia: Inattentional blindness; Wikipedia: The Invisible Gorilla", "sources": ["https://en.wikipedia.org/wiki/Inattentional_blindness", "https://en.wikipedia.org/wiki/The_Invisible_Gorilla"]},
  {"claim": "In most groups about 50% of subjects did not report seeing the gorilla", "ref": "Wikipedia: Inattentional blindness; Perception (1999)", "sources": ["https://en.wikipedia.org/wiki/Inattentional_blindness", "https://journals.sagepub.com/doi/10.1068/p281059"]},
  {"claim": "Inattentional blindness: failing to perceive an unexpected object in plain sight while attention is engaged elsewhere", "ref": "Wikipedia: Inattentional blindness", "sources": ["https://en.wikipedia.org/wiki/Inattentional_blindness", "https://www.npr.org/sections/health-shots/2013/02/11/171409656/why-even-radiologists-can-miss-a-gorilla-hiding-in-plain-sight"]},
  {"claim": "Drew, Vo & Wolfe (2013): a gorilla 48 times the size of an average nodule was inserted in lung CT scans; 83% of 24 radiologists did not see it", "ref": "Psychological Science (2013) via PMC; NPR", "sources": ["https://pmc.ncbi.nlm.nih.gov/articles/PMC3964612", "https://www.npr.org/sections/health-shots/2013/02/11/171409656/why-even-radiologists-can-miss-a-gorilla-hiding-in-plain-sight"]}],
 research="""# R195 · Gorilla saamne tha, phir bhi aadhe logon ko nahi dikha! (Dimaag Ka Khel)

Researched 6 Dec 2026. Network note: only Wikipedia/Wikimedia pages could be opened with curl in this session; PMC, NPR, the journal and Brigham and Women's pages were checked through web-search result text ("snippet only").

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | 1999, Simons & Chabris, "Gorillas in Our Midst", Perception; count passes of one team | https://en.wikipedia.org/wiki/Inattentional_blindness ; Perception (doi 10.1068/p281059) | Wikipedia page read; journal not opened |
| C2 | Person in a full gorilla suit walks through | Wikipedia Inattentional blindness | page read |
| C3 | "In most groups, 50% of the subjects did not report seeing the gorilla" (228 participants, 194 analysed) | Wikipedia Inattentional blindness | page read (wording kept to "about half, in most groups") |
| C4 | Definition of inattentional blindness | Wikipedia ; NPR | Wikipedia page read; NPR snippet only |
| C5 | 2013: gorilla 48x nodule size in lung CT, 83% of 24 radiologists missed it | PMC3964612 (Drew, Vo, Wolfe, Psychological Science) ; NPR ; Brigham and Women's | snippet only (three sources agree) |

Skipped: "the gorilla thumped its chest / was on screen 9 seconds" (not confirmed on a readable page), Memmert children studies.
## Proof photo: none (the original video and scans are not openly licensed; people in the study); drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '🦍', anim: 'bob' }, hero2: { emoji: '🙈', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'night', hero: ['🏀', '🏀'], labels: [{ text: '1999 · SIMONS & CHABRIS', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { from: 0, to: 15, unit: 'PASS?', at: 's2+0.6', dur: 2.6, y: 560, col: KB.Y, size: 110 } },
  3: { bg: 'night', hero: { emoji: '🏀', anim: 'bob' }, hero2: { emoji: '🦍', at: 's2', anim: 'fly' }, labels: [{ text: 'VIDEO KE BEECH MEIN...', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GORILLA SUIT!', at: 's2+0.2', y: 560, size: 100 } },
  4: { bg: 'night', hero: { emoji: '🙈', anim: 'pulse' }, big: { text: '~50% NE NAHI DEKHA!', at: 's2+0.4', y: 560, size: 84, col: KB.Y }, kya: 's3' },
  5: { bg: 'tech', hero: { emoji: '🧠', anim: 'pulse' }, labels: [{ text: 'INATTENTIONAL BLINDNESS', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DHYAAN = SPOTLIGHT', at: 's2+0.6', y: 560, size: 84 } },
  6: { bg: 'tech', hero: { emoji: '🩻', anim: 'bob' }, labels: [{ text: 'EXPERTS BHI!', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '48x BADA GORILLA', at: 's3', y: 560, size: 84 }, counter: { from: 0, to: 83, unit: '% NE MISS KIYA', at: 's3+1.0', dur: 1.3, y: 720, col: KB.Y, size: 84 } },
  7: { bg: 'night', hero: { emoji: '🦍', anim: 'bob' }, labels: [{ text: '"SAAMNE HI TOH THA!"', at: 0.2, until: 's2' }],
       stamp: { text: 'GORILLA BHI SAAMNE THA!', at: 's2+0.3', size: 74 } },
  8: { cta: true },
};""",
 photos={},
 avoid=["'50% of everyone' (it was about half in most groups)", "chest-thumping / 9-second details", "showing the original video"],
 verify_note="1999 Simons & Chabris gorilla study (Perception), about half missed the gorilla in most groups, inattentional blindness, 2013 radiologist study 83% missed a 48x gorilla (Wikipedia Inattentional blindness, PMC/Psychological Science, NPR).",
 caption="Ek gorilla screen ke beech se nikal gaya, aur aadhe logon ko dikha hi nahi! 🦍 Yeh ek asli experiment hai.\n\n1999 mein vaigyanik Daniel Simons aur Christopher Chabris ne logon ko basketball video dikhaaya aur ek team ke passes ginne ko kaha. Beech mein ek insaan poora gorilla suit pehen ke nikal gaya, aur zyaadatar groups mein lagbhag aadhe logon ne use dekha hi nahi! Ise kehte hain inattentional blindness. Experts bhi phans jaate hain: 2013 ki ek study mein lung scan mein 48 guna bada gorilla chhipaaya gaya, aur 83% radiologists ne miss kar diya!\n\nSources: Wikipedia (Inattentional blindness), Perception (1999), Psychological Science (2013) via PMC, NPR.\n\nComment karo: tumhe gorilla dikhta? 👇",
 yt_title="Gorilla Saamne Tha, Phir Bhi Nahi Dikha! 🦍 | Kya Baat Facts #Shorts",
 comment="Tumhe dikhta? 👇",
 tags=["#KyaBaatFacts", "#DimaagKaKhel", "#InvisibleGorilla", "#Psychology", "#Brain", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "GORILLA SAAMNE THA...", "stamp": "AADHON KO DIKHA NAHI!", "line": "The invisible gorilla test", "badge": "DIMAAG KA KHEL", "art_shift": 0},
 score_prompt="Playful brain-teaser underscore: bouncing basketball rhythm, sneaky tiptoe pizzicato and a curious ticking counter under the setup, a comic jungle-drum hint as the gorilla walks through, a bright 'gotcha' brass lift at the 'half didn't see it' reveal around 25 seconds, a tense hospital-scan pulse for the radiologist twist, then a bouncy cheeky groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] एक गोरिल्ला, स्क्रीन के बीच से निकल गया, और आधे लोगों को दिखा ही नहीं!", "en": "Half the people didn't see the gorilla!", "card": ["GORILLA SAAMNE THA...", "AADHON KO DIKHA NAHI!"]},
        {"hi": "[curious] तिरासी प्रतिशत डॉक्टर्स, स्कैन में छिपा गोरिल्ला, नहीं देख पाए!", "en": "83% of radiologists missed a gorilla in a scan!", "card": ["SCAN MEIN GORILLA", "83% NE MISS KIYA!"]}])
