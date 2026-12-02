import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R117", title="Pet ka acid pet ko hi kyun nahi gala deta?", category="Sharir Ka Sach",
 shots=[
  {"en": "Your stomach is full of acid strong enough to eat into metal. So why doesn't it eat your stomach?",
   "units": ["[excited] तुम्हारे पेट में ऐसा एसिड है, जो धातु तक को गला दे!", "[curious] तो वो पेट को ही क्यों नहीं गलाता?"],
   "card": [["PET KA ACID", None], ["PET KO KYUN NAHI GALATA?", "#FF4B3E"]]},
  {"en": "It's hydrochloric acid. The stomach contents can reach a pH of about 1, and stomach juice can even dissolve zinc!",
   "units": ["[curious] ये है, हाइड्रोक्लोरिक एसिड. पेट के अंदर, पीएच लगभग एक तक पहुँच सकता है.", "[amazed] ये रस, ज़िंक धातु तक घोल सकता है!"],
   "cite": "Alaska Science Forum · RSC · IFLScience"},
  {"en": "The secret is a thick layer of mucus lining the stomach wall. It's full of bicarbonate, which neutralises acid that gets close.",
   "units": ["[curious] राज़ है, पेट की दीवार पर बलगम की एक मोटी परत.", "[excited] इसमें बाइकार्बोनेट भरा होता है, जो पास आए एसिड को बेअसर कर देता है!"],
   "cite": "Scientific American · Live Science · JoVE"},
  {"en": "And the lining replaces itself very fast. Old cells keep shedding, and the whole lining is renewed in about three days! Kya baat hai!",
   "units": ["[curious] और पेट की परत, बहुत तेज़ी से ख़ुद को बदलती है.", "[amazed] पुरानी कोशिकाएँ झड़ती रहती हैं, और लगभग तीन दिन में पूरी परत नई!", "क्या बात है!"],
   "cite": "Alaska Science Forum", "reveal": True},
  {"en": "Digestive enzymes are made in an inactive form, so they don't attack the cells that make them. When this protection breaks down, ulcers can form.",
   "units": ["[curious] पाचन वाले एंज़ाइम भी, बंद रूप में बनते हैं, ताकि बनाने वाली कोशिकाओं को न खाएँ.", "[serious] जब ये सुरक्षा टूटती है, तब अल्सर हो सकता है."],
   "cite": "Scientific American · JoVE"},
  {"en": "So your stomach holds a metal-eating acid... and keeps itself safe every single day!",
   "units": ["[playfully] तो तुम्हारा पेट, धातु गलाने वाला एसिड रखता है...", "[excited] और हर दिन, ख़ुद को बचाए भी रखता है!"]},
  {"cta": True}],
 claims=[
  {"claim": "The stomach makes hydrochloric acid; contents can reach about pH 1; stomach juice can dissolve zinc", "ref": "Alaska Science Forum; RSC; IFLScience", "sources": ["https://www.gi.alaska.edu/alaska-science-forum/why-doesnt-stomach-digest-itself", "https://edu.rsc.org/magnificent-molecules/hydrochloric-acid/3010539.article", "https://www.iflscience.com/your-stomach-juices-are-so-acidic-they-can-digest-zinc-and-meat-so-why-dont-they-digest-you-and-your-precious-organs-83615"]},
  {"claim": "A bicarbonate-rich mucus layer protects the lining by buffering acid", "ref": "Scientific American; Live Science; JoVE", "sources": ["https://www.scientificamerican.com/article/why-dont-our-digestive-ac/", "https://www.livescience.com/health/why-doesnt-stomach-acid-burn-through-our-stomachs", "https://www.jove.com/science-education/v/16198/mucosal-barrier-of-the-stomach"]},
  {"claim": "The lining sheds cells continuously and replaces itself in about three days", "ref": "Alaska Science Forum", "sources": ["https://www.gi.alaska.edu/alaska-science-forum/why-doesnt-stomach-digest-itself"]},
  {"claim": "Enzymes are made as inactive precursors; breakdown of the barrier can lead to ulcers", "ref": "Scientific American; JoVE", "sources": ["https://www.scientificamerican.com/article/why-dont-our-digestive-ac/", "https://www.jove.com/science-education/v/16198/mucosal-barrier-of-the-stomach"]}],
 research="""# R117 · Pet ka acid pet ko hi kyun nahi gala deta? (Sharir Ka Sach)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | HCl, pH ~1, dissolves zinc | Alaska Science Forum ; RSC ; IFLScience |
| C2 | Bicarbonate mucus barrier | Scientific American ; Live Science ; JoVE |
| C3 | Cells shed continuously, renewed in ~3 days | https://www.gi.alaska.edu/alaska-science-forum/why-doesnt-stomach-digest-itself |
| C4 | Inactive enzyme precursors; ulcers | Scientific American ; JoVE |

Skipped: "500,000 cells" figure (time unit unclear in the source summary).
## Proof photo: none; drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🧪', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '⚗️', anim: 'bob' }, labels: [{ text: 'HYDROCHLORIC ACID · pH ~1', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ZINC BHI GHUL JAAYE!', at: 's2+0.3', y: 560, size: 72 } },
  3: { bg: 'yellow', hero: { emoji: '🛡️', anim: 'pulse' }, labels: [{ text: 'BALGAM KI MOTI PARAT', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'BICARBONATE = DHAAL', at: 's2+0.3', y: 560, size: 72 } },
  4: { bg: 'yellow', hero: { emoji: '🔄', anim: 'shake' }, labels: [{ text: 'PARAT BADALTI RAHTI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '3 DIN MEIN NAYI!', at: 's2+0.3', y: 560, size: 90 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🔒', anim: 'bob' }, labels: [{ text: 'ENZYME: BAND ROOP MEIN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SURAKSHA TOOTI = ULCER', at: 's2+0.3', y: 560, size: 66 } },
  6: { bg: 'yellow', hero: { emoji: '💪', anim: 'bob' }, labels: [{ text: 'DHAATU GALAANE WALA ACID...', at: 0.2, until: 's2' }],
       stamp: { text: 'PHIR BHI SAFE!', at: 's2+0.3', size: 90 } },
  7: { cta: true },
};""",
 photos={}, avoid=["exact pH ranges beyond 'about 1'"],
 verify_note="HCl pH ~1 dissolves zinc, bicarbonate mucus, ~3-day renewal, inactive enzymes, ulcers (Alaska Science Forum, RSC, IFLScience, SciAm, Live Science, JoVE).",
 caption="Tumhare pet mein aisa acid hai jo dhaatu tak ko gala de! Toh woh pet ko hi kyun nahi galaata? 🧪\n\nPet mein hydrochloric acid hai, pH lagbhag 1 tak. Raaz: pet ki deewaar par balgam ki moti parat, jismein bicarbonate bhara hota hai jo acid ko beasar karta hai. Aur pet ki parat lagbhag 3 din mein poori nayi ho jaati hai! Jab yeh suraksha toot-ti hai, tab ulcer ho sakta hai.\n\nSources: Alaska Science Forum, RSC, IFLScience, Scientific American, Live Science, JoVE.\n\nComment karo: yeh pata tha? 👇",
 yt_title="Pet Ka Acid Pet Ko Kyun Nahi Galata? 🧪 | Kya Baat Facts #Shorts",
 comment="Yeh pata tha? 👇",
 tags=["#KyaBaatFacts", "#SharirKaSach", "#Stomach", "#HumanBody", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "PET KA ACID", "stamp": "PET KO KYUN NAHI GALATA?", "line": "How your stomach protects itself", "badge": "SHARIR KA SACH", "art_shift": 0},
 score_prompt="Bubbly lab-science underscore: fizzing synth textures, gurgling bass plucks and quirky marimba, tense bubbling under the 'metal-eating acid' setup, a heroic shield-like lift at the 'renews in three days' reveal around 28 seconds, upbeat and confident for the loop. No vocals.",
 hooks=[{"hi": "[excited] तुम्हारे पेट में ऐसा एसिड है, जो धातु तक को गला दे!", "en": "Your stomach acid can dissolve metal!", "card": ["PET KA ACID", "PET KO KYUN NAHI GALATA?"]},
        {"hi": "[curious] तुम्हारे पेट की अंदरूनी परत, हर तीन दिन में नई हो जाती है!", "en": "Your stomach lining renews every 3 days!", "card": ["PET KI PARAT", "3 DIN MEIN NAYI!"]}])
