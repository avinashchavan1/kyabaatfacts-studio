import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R139", title="Ek company jiske paas apni army thi - East India Company", category="Itihaas Ke Raaz",
 shots=[
  {"en": "A trading company that had its own army, bigger than the British Army! It sounds unbelievable, but it's true.",
   "units": ["[excited] एक व्यापारी कंपनी, जिसके पास अपनी सेना थी...", "[amazed] ब्रिटिश सेना से भी बड़ी! सुनने में अजीब, पर सच!"],
   "card": [["EK COMPANY KI", None], ["APNI ARMY!", "#FF4B3E"]]},
  {"en": "The East India Company began with a royal charter from Queen Elizabeth the First, on 31 December 1600. It came to trade spices, cotton and tea.",
   "units": ["[curious] ईस्ट इंडिया कंपनी शुरू हुई, महारानी एलिज़ाबेथ प्रथम के शाही चार्टर से, इकतीस दिसंबर, सोलह सौ को.", "[curious] ये आई थी, मसाले, कपास, और चाय का व्यापार करने."],
   "cite": "Britannica · History.com"},
  {"en": "But slowly, it began fighting wars and taking control of land in India.",
   "units": ["[serious] पर धीरे-धीरे, ये लड़ाइयाँ लड़ने लगी, और भारत में ज़मीन पर क़ब्ज़ा करने लगी."],
   "cite": "National Army Museum · World History Encyclopedia"},
  {"en": "By the early 1800s, its army was around 250,000 strong, by some accounts twice the size of the British Army! Kya baat hai!",
   "units": ["[curious] अठारह सौ की शुरुआत तक, इसकी सेना, लगभग ढाई लाख की थी...", "[amazed] कुछ स्रोतों के हिसाब से, ब्रिटिश सेना से दोगुनी!", "क्या बात है!"],
   "cite": "National Army Museum · History Collection", "reveal": True},
  {"en": "Most of its soldiers were Indian. After the revolt of 1857, the British Crown took over in 1858, and the company was finally dissolved in 1874.",
   "units": ["[serious] इसके ज़्यादातर सैनिक, भारतीय थे.", "[serious] अठारह सौ सत्तावन के विद्रोह के बाद, अठारह सौ अट्ठावन में ब्रिटिश राज ने कमान ली, और अठारह सौ चौहत्तर में कंपनी ख़त्म कर दी गई."],
   "cite": "National Army Museum · Britannica · Wikipedia"},
  {"en": "So a company that came to sell spices... ended up ruling a huge part of India!",
   "units": ["[playfully] तो मसाले बेचने आई एक कंपनी...", "[serious] भारत के बड़े हिस्से पर, राज करने लगी!"]},
  {"cta": True}],
 claims=[
  {"claim": "The East India Company was incorporated by royal charter from Elizabeth I on 31 December 1600", "ref": "Britannica; History.com", "sources": ["https://www.britannica.com/question/When-was-the-East-India-Company-founded", "https://www.history.com/this-day-in-history/december-31/charter-granted-to-the-east-india-company"]},
  {"claim": "It moved from trade into war and territorial control in India", "ref": "National Army Museum; World History Encyclopedia", "sources": ["https://www.nam.ac.uk/explore/armies-east-india-company", "https://www.worldhistory.org/article/2080/the-armies-of-the-east-india-company/"]},
  {"claim": "By the early 19th century its army was about 250,000 strong, by some accounts twice the British Army; most soldiers were Indian", "ref": "National Army Museum; History Collection", "sources": ["https://www.nam.ac.uk/explore/armies-east-india-company", "https://historycollection.com/?p=116106"]},
  {"claim": "After 1857 the Crown took over (Government of India Act 1858); the company was dissolved in 1874", "ref": "Britannica; Wikipedia", "sources": ["https://www.britannica.com/story/5-fast-facts-about-the-east-india-company", "https://en.wikipedia.org/wiki/East_India_Company"]}],
 research="""# R139 · Ek company jiske paas apni army thi - East India Company (Itihaas Ke Raaz)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Charter 31 Dec 1600, Elizabeth I | Britannica ; History.com |
| C2 | Trade → war and territory | National Army Museum ; World History Encyclopedia |
| C3 | ~250,000 by early 1800s; "twice the British Army" (some accounts); mostly Indian | NAM ; History Collection |
| C4 | Crown takeover 1858; dissolved 1874 (Act 1873) | Britannica ; Wikipedia |

Skipped: "260,000 in 1803" (unconfirmed).
## Proof photo: TODO `eic` (shot 2): East India House or a Company-era ship painting (public domain, no text).
""",
 vis_js="""const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🪙', anim: 'shake' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: '31 DEC 1600 · CHARTER', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'MASAALE · KAPAAS · CHAAY', at: 's2+0.3', y: 560, size: 66 } },
  3: { bg: 'sunset', hero: { emoji: '⚔️', anim: 'shake' }, labels: [{ text: 'VYAAPAAR SE YUDDH TAK', at: 0.2, fill: KB.Y }] },
  4: { bg: 'sunset', hero: { emoji: '🛡️', anim: 'pulse' }, labels: [{ text: '1800s KI SHURUAAT', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '~2.5 LAAKH SENA!', at: 's2+0.2', y: 560, size: 100, col: KB.RED, stroke: 10 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: 'ZYAADATAR SAINIK BHAARATEEY', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1858 RAJ · 1874 KHATAM', at: 's2+0.3', y: 560, size: 70 } },
  6: { bg: 'sunset', hero: { emoji: '🌶️', anim: 'bob' }, labels: [{ text: 'MASAALE BECHNE AAYI...', at: 0.2, until: 's2' }],
       stamp: { text: 'RAAJ KARNE LAGI!', at: 's2+0.3', size: 86 } },
  7: { cta: true },
};""",
 photos={"eic": "proof_eic.jpg"},
 avoid=["exact army size in a specific year", "company logos or flags with text"],
 verify_note="1600 charter, army ~250,000 by early 1800s, mostly Indian soldiers, 1858 Crown takeover, 1874 dissolution (Britannica, History.com, NAM, WHE, Wikipedia).",
 caption="Ek vyaapaari company, jiske paas apni sena thi, British sena se bhi badi! Sunne mein ajeeb, par sach 🏢\n\nEast India Company 31 December 1600 ko Maharani Elizabeth I ke charter se shuru hui, masaale aur kapaas ka vyaapaar karne. Dheere-dheere yeh ladaaiyan ladne lagi. 1800s ki shuruaat tak iski sena ~2.5 laakh ki thi! Zyaadatar sainik Bhaarateey the. 1857 ke baad 1858 mein British Raj ne kamaan li, aur 1874 mein company khatam ki gayi.\n\nSources: Britannica, History.com, National Army Museum, World History Encyclopedia, Wikipedia.\n\nComment karo: yeh pata tha? 👇",
 yt_title="Ek Company Jiske Paas Apni Army Thi! 🏢 | Kya Baat Facts #Shorts",
 comment="Yeh pata tha? 👇",
 tags=["#KyaBaatFacts", "#ItihaasKeRaaz", "#EastIndiaCompany", "#History", "#India", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "EK COMPANY KI", "stamp": "APNI ARMY!", "line": "The East India Company", "badge": "ITIHAAS KE RAAZ", "art_shift": 0},
 score_prompt="Dark colonial-era underscore: harpsichord-like trading motif turning into marching snare drums and low brass, growing menace as trade becomes conquest, an ominous powerful lift at the '250,000 soldiers' reveal around 28 seconds, sombre and reflective for the loop. No vocals.",
 hooks=[{"hi": "[excited] एक व्यापारी कंपनी, जिसके पास अपनी सेना थी, ब्रिटिश सेना से भी बड़ी!", "en": "A company with an army bigger than Britain's!", "card": ["EK COMPANY KI", "APNI ARMY!"]},
        {"hi": "[curious] मसाले बेचने आई एक कंपनी, भारत पर राज करने लगी. कैसे?", "en": "How did a spice company end up ruling India?", "card": ["MASAALE SE", "RAAJ TAK?"]}])
