import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R094", title="Ubaasi kyun aati hai? Science ko bhi poora pata nahi!", category="Sharir Ka Sach",
 shots=[
  {"en": "Why do we yawn? Believe it or not... even science doesn't fully know! And you'll probably yawn watching this!",
   "units": ["[excited] उबासी क्यों आती है? यक़ीन मानो... साइंस को भी पूरा पता नहीं!", "[playfully] और ये देखते-देखते, तुम्हें शायद उबासी आ ही जाएगी!"],
   "card": [["UBAASI KYUN AATI HAI?", None], ["SCIENCE BHI CONFUSED!", "#FF4B3E"]]},
  {"en": "The popular idea is that we yawn to get more oxygen. But a 1987 study found that breathing extra oxygen didn't change how much people yawned!",
   "units": ["[curious] मशहूर बात है: ऑक्सीजन लेने के लिए उबासी आती है.", "[amazed] पर उन्नीस सौ सत्तासी की एक स्टडी में, ज़्यादा ऑक्सीजन देने पर भी, उबासी कम-ज़्यादा नहीं हुई!"],
   "cite": "Review in Frontiers in Neuroscience (2012) · Frontiers for Young Minds"},
  {"en": "The leading idea now: yawning may cool the brain. A deep breath of air and a big stretch of the jaw could bring in cooler blood.",
   "units": ["[curious] अब सबसे बड़ा आइडिया: उबासी, शायद दिमाग़ को ठंडा करती है.", "[playfully] गहरी साँस और जबड़े का बड़ा खिंचाव, ठंडा ख़ून ला सकता है."],
   "cite": "Gallup et al. · Scientific American"},
  {"en": "And a 2021 study of 101 animal species found that animals with bigger brains yawn longer! Kya baat hai!",
   "units": ["[curious] और दो हज़ार इक्कीस की एक स्टडी में, एक सौ एक जानवरों की प्रजातियाँ देखी गईं...", "[amazed] जिनका दिमाग़ बड़ा, उनकी उबासी लंबी!", "क्या बात है!"],
   "cite": "Psychology Today · Frontiers for Young Minds", "reveal": True},
  {"en": "But it's still debated, and why yawns are contagious is another mystery. In one 2022 study, 69 percent of people caught a yawn just from watching animals yawn!",
   "units": ["[serious] पर ये अभी भी बहस में है. और उबासी फैलती क्यों है, वो एक और रहस्य!", "[excited] दो हज़ार बाईस की एक स्टडी में, उनहत्तर प्रतिशत लोगों को, जानवरों की उबासी देखकर ही उबासी आ गई!"],
   "cite": "Animals journal (2022) · NIH-indexed review"},
  {"en": "So, did you yawn? Even science can't fully explain why!",
   "units": ["[playfully] तो... उबासी आई?", "[excited] क्यों आई, साइंस भी पूरा नहीं बता सकता!"]},
  {"cta": True}],
 claims=[
  {"claim": "A 1987 study found breathing elevated oxygen or CO2 did not affect yawning (though it changed breathing rate)", "ref": "Review (Gallup & Eldakar, 2012); Frontiers for Young Minds", "sources": ["https://pmc.ncbi.nlm.nih.gov/articles/PMC3534187/", "https://kids.frontiersin.org/articles/10.3389/frym.2017.00052"]},
  {"claim": "The brain-cooling hypothesis (Gallup, 2007) proposes yawning cools the brain; it is the leading but debated explanation", "ref": "Gallup et al.; Scientific American", "sources": ["https://pmc.ncbi.nlm.nih.gov/articles/PMC3534187/", "https://www.scientificamerican.com/podcast/episode/yawns-help-the-brain-keep-its-cool/"]},
  {"claim": "A 2021 study of 101 species found larger-brained animals yawn longer", "ref": "Psychology Today; Frontiers", "sources": ["https://www.psychologytoday.com/us/blog/the-asymmetric-brain/202105/why-we-yawn"]},
  {"claim": "In a 2022 study, 69% reported yawn contagion when watching animal yawns", "ref": "Animals journal (2022)", "sources": ["https://pmc.ncbi.nlm.nih.gov/articles/PMC9332820"]}],
 research="""# R094 · Ubaasi kyun aati hai? Science ko bhi poora pata nahi! (Sharir Ka Sach)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | 1987: extra O2/CO2 didn't change yawning | https://pmc.ncbi.nlm.nih.gov/articles/PMC3534187/ ; Frontiers for Young Minds |
| C2 | Brain-cooling hypothesis (leading, debated: framed "shaayad") | PMC3534187 ; Scientific American |
| C3 | 2021: 101 species, bigger brains → longer yawns | https://www.psychologytoday.com/us/blog/the-asymmetric-brain/202105/why-we-yawn |
| C4 | 2022: 69% contagion from animal yawns | https://pmc.ncbi.nlm.nih.gov/articles/PMC9332820 |

Skipped: empathy link (inconclusive per 2017 review).
No photos (yawning faces = identifiable people).
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '🥱', anim: 'pulse' }, hero2: { emoji: '🤷', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'night', hero: { emoji: '🫁', anim: 'bob' }, labels: [{ text: "'OXYGEN KE LIYE?'", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1987: NAHI!', at: 's2+0.4', y: 560, size: 96 } },
  3: { bg: 'night', hero: { emoji: '🧠', anim: 'pulse' }, labels: [{ text: 'DIMAAG KA AC?', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '❄️', at: 's2', anim: 'pulse' }, stamp: { text: 'SHAAYAD THANDA KARTI HAI', at: 's2+0.3', y: 560, size: 64 } },
  4: { bg: 'night', hero: { emoji: '🦁', anim: 'bob' }, counter: { to: 101, unit: 'PRAJAATIYAAN', at: 0.4, dur: 1.2, y: 470, until: 's2', col: KB.Y },
       stamp: { text: 'BADA DIMAAG = LAMBI UBAASI!', at: 's2+0.3', y: 560, size: 62 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🐕', anim: 'shake' }, labels: [{ text: 'UBAASI FAILTI KYUN?', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { to: 69, unit: '% KO AA GAYI!', at: 's2+0.3', dur: 1.0, y: 470, col: KB.Y } },
  6: { bg: 'night', hero: { emoji: '🥱', anim: 'pulse' }, labels: [{ text: 'TOH... UBAASI AAI?', at: 0.2, until: 's2' }],
       stamp: { text: 'SCIENCE BHI CONFUSED!', at: 's2+0.3', size: 70 } },
  7: { cta: true },
};""",
 avoid=["stating brain cooling as proven", "empathy/psychopathy claims"],
 verify_note="1987 oxygen study (review PMC3534187); brain-cooling hypothesis framed as leading/debated (Gallup, SciAm); 101-species study (Psychology Today); 69% animal-yawn contagion (Animals 2022).",
 caption="Ubaasi kyun aati hai? Yakeen maano, science ko bhi poora pata nahi! 🥱\n\nMashhoor baat: oxygen ke liye. Par 1987 ki study mein zyaada oxygen dene pe bhi ubaasi kam-zyaada nahi hui! Ab sabse bada idea: ubaasi shaayad dimaag ko thanda karti hai. 2021 mein 101 jaanwaron ki prajaatiyon mein dekha gaya: bada dimaag, lambi ubaasi! Aur ubaasi phailti kyun hai, woh ek aur rahasya: 2022 ki study mein 69% logon ko jaanwaron ki ubaasi dekhkar hi ubaasi aa gayi!\n\nSources: Frontiers in Neuroscience review, Frontiers for Young Minds, Scientific American, Animals (2022).\n\nComment karo: yeh dekhte-dekhte ubaasi aayi? 🙋👇",
 yt_title="Ubaasi Kyun Aati Hai? Science Ko Bhi Pata Nahi! 🥱 | Kya Baat Facts #Shorts",
 comment="Ubaasi aayi? 👇",
 tags=["#KyaBaatFacts", "#SharirKaSach", "#Yawn", "#Brain", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "UBAASI KYUN AATI HAI?", "stamp": "SCIENCE BHI CONFUSED!", "line": "Why we yawn is still a mystery", "badge": "SHARIR KA SACH", "art_shift": 0},
 score_prompt="Sleepy, playful mystery underscore: lazy lounge piano and soft brushed drums with a stretched yawning trombone-like synth slide, a curious build, a bright surprised lift at the 'bigger brains yawn longer' reveal around 30 seconds, drowsy and fun for the loop. No vocals.",
 hooks=[{"hi": "[excited] उबासी क्यों आती है? साइंस को भी पूरा पता नहीं!", "en": "Why we yawn: even science isn't sure!", "card": ["UBAASI KYUN AATI HAI?", "SCIENCE BHI CONFUSED!"]},
        {"hi": "[playfully] ये वीडियो देखते-देखते, तुम्हें उबासी आ जाएगी!", "en": "You'll yawn watching this!", "card": ["YEH DEKHO...", "UBAASI AAYEGI!"]}])
