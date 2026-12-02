import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R141", title="Cheeni bachchon ko hyper banati hai?", category="Myth or Fact?", kind="M",
 shots=[
  {"en": "Sugar makes kids hyper? Science says... probably not! The real twist is in the parents' minds.",
   "units": ["[excited] चीनी बच्चों को हाइपर बनाती है? विज्ञान कहता है, शायद नहीं!", "[playfully] असली ट्विस्ट, माँ-बाप के दिमाग़ में है!"],
   "card": [["CHEENI SE BACHCHE", None], ["HYPER? MYTH!", "#FF4B3E"]]},
  {"en": "In 1995, researchers combined many careful, blinded studies where kids got either sugar or a sugar-free substitute, without knowing which.",
   "units": ["[curious] उन्नीस सौ पचानवे में, वैज्ञानिकों ने कई सावधान स्टडीज़ को मिलाकर देखा...", "[curious] जिनमें बच्चों को चीनी, या बिना चीनी वाला विकल्प मिला, बिना बताए कि कौन सा."],
   "cite": "JAMA (1995) meta-analysis via PubMed"},
  {"en": "The result: sugar did not affect children's behaviour or thinking.",
   "units": ["[excited] नतीजा: चीनी से, बच्चों के व्यवहार या सोच पर, कोई असर नहीं दिखा!"],
   "cite": "JAMA (1995) via PubMed"},
  {"en": "And here's the twist: in another study, mothers who were told their child had sugar rated them as more hyperactive, even though the drink was sugar-free! Kya baat hai!",
   "units": ["[curious] और ट्विस्ट ये: एक और स्टडी में, माँओं को बताया गया कि बच्चे ने चीनी खाई है...", "[amazed] तो उन्होंने बच्चे को ज़्यादा हाइपर बताया, जबकि ड्रिंक में चीनी थी ही नहीं!", "क्या बात है!"],
   "cite": "PubMed (expectancy study, 1994) · Medical News Today", "reveal": True},
  {"en": "Scientists say a small effect in some children can't be fully ruled out. And too much sugar is still bad for teeth and health!",
   "units": ["[serious] वैज्ञानिक कहते हैं, कुछ बच्चों पर छोटा असर, पूरी तरह ख़ारिज नहीं किया जा सकता.", "[playfully] और ज़्यादा चीनी, दाँतों और सेहत के लिए, फिर भी बुरी है!"],
   "cite": "JAMA (1995) via PubMed · Medical News Today"},
  {"en": "So maybe it's not the sugar... it's the party!",
   "units": ["[playfully] तो शायद चीनी नहीं...", "[excited] पार्टी का मज़ा है!"]},
  {"cta": True}],
 claims=[
  {"claim": "A 1995 JAMA meta-analysis of blinded, placebo-controlled studies found sugar does not affect children's behaviour or cognition (small effect in subsets not ruled out)", "ref": "PubMed 7474248", "sources": ["https://pubmed.ncbi.nlm.nih.gov/7474248/"]},
  {"claim": "In an expectancy study, mothers told their child had sugar rated the child as more hyperactive although the drink was a placebo", "ref": "PubMed 7963081; Medical News Today", "sources": ["https://pubmed.ncbi.nlm.nih.gov/7963081/", "https://www.medicalnewstoday.com/articles/medical-myths-does-sugar-make-children-hyperactive"]},
  {"claim": "Excess sugar is still unhealthy", "ref": "Medical News Today", "sources": ["https://www.medicalnewstoday.com/articles/medical-myths-does-sugar-make-children-hyperactive"]}],
 research="""# R141 · Cheeni bachchon ko hyper banati hai? (Myth or Fact?)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | 1995 JAMA meta-analysis: no effect (subsets not ruled out) | https://pubmed.ncbi.nlm.nih.gov/7474248/ |
| C2 | Mothers' expectancy study (placebo drink) | https://pubmed.ncbi.nlm.nih.gov/7963081/ ; Medical News Today |
| C3 | Too much sugar still unhealthy | Medical News Today |

Framed "probably not". ADHD question is still open per commentary. Skipped exact study counts (sources differ).
## Proof photo: none (children = people); drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🍭', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '🔬', anim: 'bob' }, labels: [{ text: '1995 · KAI STUDIES MILAAYI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'CHEENI YA NAKLI? PATA NAHI!', at: 's2+0.3', y: 560, size: 60 } },
  3: { bg: 'yellow', hero: { emoji: '📊', anim: 'shake' }, stamp: { text: 'KOI ASAR NAHI!', at: 1.0, y: 560, size: 100 } },
  4: { bg: 'yellow', hero: { emoji: '🥤', anim: 'pulse' }, labels: [{ text: 'MAA KO BATAAYA: "CHEENI"', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DRINK MEIN CHEENI THI HI NAHI!', at: 's2+0.3', y: 560, size: 56 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🦷', anim: 'bob' }, labels: [{ text: 'CHHOTA ASAR? KHAARIJ NAHI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ZYAADA CHEENI = BURI', at: 's2+0.3', y: 560, size: 78 } },
  6: { bg: 'yellow', hero: { emoji: '🎉', anim: 'shake' }, labels: [{ text: 'CHEENI NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'PARTY KA MAZAA!', at: 's2+0.3', size: 90 } },
  7: { cta: true },
};""",
 photos={}, avoid=["'sugar is harmless'", "ADHD claims"],
 verify_note="1995 JAMA meta-analysis (no effect, subsets not ruled out), mothers' expectancy study, sugar still unhealthy (PubMed, Medical News Today).",
 caption="Cheeni bachchon ko hyper banaati hai? Vigyaan kehta hai, shaayad nahi! 🍭\n\n1995 mein vaigyanikon ne kai saavdhaan studies milaayi: bachchon ko cheeni ya nakli meetha mila, bina bataaye. Nateeja: vyavhaar ya soch par koi asar nahi! Twist: ek study mein maaon ko bataaya gaya ki bachche ne cheeni khaayi, toh unhone use zyaada hyper bataaya, jabki drink mein cheeni thi hi nahi! (Zyaada cheeni phir bhi daanton aur sehat ke liye buri hai.)\n\nSources: JAMA (1995) via PubMed, Medical News Today.\n\nComment karo: tumhare ghar mein yeh kaha jaata hai? 👇",
 yt_title="Cheeni Se Bachche Hyper? 🍭 Myth Busted | Kya Baat Facts #Shorts",
 comment="Ghar mein yeh kaha jaata hai? 👇",
 tags=["#KyaBaatFacts", "#MythOrFact", "#Sugar", "#Parenting", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "CHEENI SE BACHCHE", "stamp": "HYPER? MYTH!", "line": "What the studies found", "badge": "MYTH OR FACT?", "art_shift": 0},
 score_prompt="Hyper-playful underscore that calms down: sugary bouncing synths and party noisemakers at the start, a curious lab-style plucked section during the studies, a comic twist sting at the 'there was no sugar in the drink' reveal around 30 seconds, then a fun party groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] चीनी बच्चों को हाइपर बनाती है? विज्ञान कहता है, शायद नहीं!", "en": "Sugar doesn't make kids hyper!", "card": ["CHEENI SE BACHCHE", "HYPER? MYTH!"]},
        {"hi": "[curious] माँओं ने बच्चों को हाइपर बताया, पर ड्रिंक में चीनी थी ही नहीं!", "en": "Moms saw 'hyper' kids, but there was no sugar!", "card": ["CHEENI THI HI NAHI", "PHIR BHI HYPER?"]}])
