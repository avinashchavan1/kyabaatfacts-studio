import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R095", title="Sushruta: 2,000+ saal pehle plastic surgery", category="Itihaas Ke Raaz",
 shots=[
  {"en": "Nose reconstruction surgery... was described in India over 2,000 years ago!",
   "units": ["[excited] नाक दोबारा बनाने की सर्जरी...", "[amazed] भारत में दो हज़ार साल से भी पहले लिखी गई थी!"],
   "card": [["PLASTIC SURGERY?", None], ["2000+ SAAL PEHLE!", "#FF4B3E"]]},
  {"en": "It's in an ancient Sanskrit text, the 'Sushruta Samhita', named after the surgeon Sushruta. Its exact date is debated, but it's more than 2,000 years old.",
   "units": ["[curious] ये लिखा है एक प्राचीन संस्कृत ग्रंथ में, 'सुश्रुत संहिता'... सर्जन सुश्रुत के नाम पे.", "[serious] इसकी सही तारीख़ पे बहस है, पर ये दो हज़ार साल से ज़्यादा पुराना है."],
   "cite": "PMC review (2024) · Hektoen International"},
  {"en": "It describes rebuilding a lost nose using a flap of skin taken from the patient's own cheek.",
   "units": ["[curious] इसमें बताया है, कटी हुई नाक को दोबारा कैसे बनाएँ...", "[excited] मरीज़ के अपने गाल की खाल का एक टुकड़ा लेकर!"],
   "cite": "PMC review (2024) · ENT & Audiology News"},
  {"en": "The idea of moving living skin from one part of the body to another is still a basic idea in plastic surgery today! Kya baat hai!",
   "units": ["[curious] शरीर के एक हिस्से की ज़िंदा खाल, दूसरे हिस्से पे लगाना...", "[amazed] ये आज भी प्लास्टिक सर्जरी का एक बुनियादी तरीक़ा है!", "क्या बात है!"],
   "cite": "PMC review · Hektoen International", "reveal": True},
  {"en": "Much later, in the 1790s, two British doctors of the East India Company saw an Indian nose operation with a forehead flap... and news of the 'Indian method' reached Europe!",
   "units": ["[curious] बहुत बाद में, सत्रह सौ नब्बे के दशक में, ईस्ट इंडिया कंपनी के दो अंग्रेज़ डॉक्टरों ने, माथे की खाल से नाक बनती देखी...", "[excited] और 'इंडियन मेथड' की ख़बर, यूरोप तक पहुँच गई!"],
   "cite": "ENT & Audiology News · Mental Floss"},
  {"en": "So plastic surgery's roots go back... to ancient India!",
   "units": ["[playfully] तो प्लास्टिक सर्जरी की जड़ें...", "[excited] प्राचीन भारत तक जाती हैं!"]},
  {"cta": True}],
 claims=[
  {"claim": "The Sushruta Samhita, an ancient Sanskrit medical text attributed to Sushruta, describes nasal reconstruction; its dating is debated (often placed c. 600 BCE or later)", "ref": "PMC review (2024); Hektoen International", "sources": ["https://pmc.ncbi.nlm.nih.gov/articles/PMC11000756/", "https://hekint.org/2024/07/22/sushruta-the-father-of-rhinoplasty/"]},
  {"claim": "The text describes a cheek-based (melolabial) flap for rebuilding the nose", "ref": "PMC review (2024); ENT & Audiology News", "sources": ["https://pmc.ncbi.nlm.nih.gov/articles/PMC11000756/", "https://www.entandaudiologynews.com/features/history-of-ent/post/the-indian-method-sushruta-s-influence-on-modern-nasal-reconstruction"]},
  {"claim": "A forehead-flap rhinoplasty in India was witnessed by two East India Company physicians (Cruso and Findlay) in the 1790s, spreading the 'Indian method' to Europe", "ref": "ENT & Audiology News; Mental Floss", "sources": ["https://www.entandaudiologynews.com/features/history-of-ent/post/the-indian-method-sushruta-s-influence-on-modern-nasal-reconstruction", "https://www.mentalfloss.com/article/502055/retrobituaries-sushruta-father-nose-job"]}],
 research="""# R095 · Sushruta: 2,000+ saal pehle plastic surgery (Itihaas Ke Raaz)

Researched 2 Dec 2026 by web search (result text read). Plan note: dating debated → "2,000 saal se zyada".

| # | Claim | Sources |
|---|---|---|
| C1 | Sushruta Samhita; dating debated; >2,000 years | https://pmc.ncbi.nlm.nih.gov/articles/PMC11000756/ ; https://hekint.org/2024/07/22/sushruta-the-father-of-rhinoplasty/ |
| C2 | Cheek (melolabial) flap, not forehead | PMC review ; ENT & Audiology News |
| C3 | 1790s East India Company physicians witnessed forehead-flap rhinoplasty → "Indian method" | ENT & Audiology News ; Mental Floss |

Skipped: "300 procedures / 120 instruments" (not verified), "father of surgery" superlatives.
No photos (historic surgery illustrations show people).
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '👃', anim: 'pulse' }, hero2: { emoji: '📜', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: "'SUSHRUT SAMHITA'", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '2000+ SAAL PURAANA', at: 's2+0.3', y: 560, size: 80 } },
  3: { bg: 'yellow', hero: { emoji: '👃', anim: 'bob' }, labels: [{ text: 'KATI NAAK DOBAARA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GAAL KI KHAAL SE!', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'yellow', hero: { emoji: '🏥', anim: 'pulse' }, labels: [{ text: 'ZINDA KHAAL KA TUKDA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'AAJ BHI BUNIYAADI TAREEKA!', at: 's2+0.3', y: 560, size: 62 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '⛵', anim: 'fly' }, labels: [{ text: '1790s · EAST INDIA COMPANY', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: "'INDIAN METHOD' YUROP PAHUNCHA!", at: 's2+0.3', y: 560, size: 58 } },
  6: { bg: 'yellow', hero: { emoji: '🇮🇳', anim: 'pulse' }, labels: [{ text: 'PLASTIC SURGERY KI JADEIN...', at: 0.2, until: 's2' }],
       stamp: { text: 'PRAACHEEN BHARAT!', at: 's2+0.3', size: 72 } },
  7: { cta: true },
};""",
 avoid=["a precise date for the Samhita", "unverified procedure/instrument counts", "graphic surgery images"],
 verify_note="Sushruta Samhita, debated dating, cheek-flap rhinoplasty (PMC review, Hektoen); 1790s East India Company witnesses, Indian method to Europe (ENT & Audiology News, Mental Floss).",
 caption="Naak dobaara banaane ki surgery Bharat mein 2,000 saal se bhi pehle likhi gayi thi! 👃📜\n\nYeh likha hai praacheen Sanskrit granth 'Sushrut Samhita' mein (sahi taareekh pe bahas hai, par 2,000+ saal puraana). Ismein bataaya hai kati naak ko mareez ke apne gaal ki khaal se kaise banaayein. Shareer ki zinda khaal ek jagah se doosri jagah lagaana aaj bhi plastic surgery ka buniyaadi tareeka hai! 1790s mein East India Company ke do angrez doctoron ne yeh dekha aur 'Indian method' Europe pahuncha.\n\nSources: PMC review (2024), Hektoen International, ENT & Audiology News, Mental Floss.\n\nComment karo: praacheen Bharat ka kaun sa gyaan tumhe sabse kamaal lagta hai? 👇",
 yt_title="2000 Saal Pehle Bharat Mein Plastic Surgery! Sushrut 👃 | Kya Baat Facts #Shorts",
 comment="Praacheen Bharat ka kamaal gyaan? 👇",
 tags=["#KyaBaatFacts", "#ItihaasKeRaaz", "#Sushruta", "#AncientIndia", "#Medicine", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "PLASTIC SURGERY?", "stamp": "2000+ SAAL PEHLE!", "line": "Sushruta and ancient nose surgery", "badge": "ITIHAAS KE RAAZ", "art_shift": 0},
 score_prompt="Reverent, ancient-Indian discovery underscore: tanpura drone, veena and soft mridangam, a scholarly build, a proud luminous lift at the 'still a basic method today' reveal around 30 seconds, then a voyage motif for the Europe beat and a proud loop. No vocals.",
 hooks=[{"hi": "[excited] प्लास्टिक सर्जरी, भारत में दो हज़ार साल से भी पहले लिखी गई थी!", "en": "Plastic surgery was described in India 2,000+ years ago!", "card": ["PLASTIC SURGERY?", "2000+ SAAL PEHLE, INDIA MEIN!"]},
        {"hi": "[amazed] प्राचीन भारत में, गाल की खाल से नाक बनाई जाती थी!", "en": "Ancient India rebuilt noses with cheek skin!", "card": ["GAAL KI KHAAL SE", "NAYI NAAK!"]}])
