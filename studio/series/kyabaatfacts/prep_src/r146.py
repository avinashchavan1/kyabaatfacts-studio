import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R146", title="Bajirao: the general who, it's said, never lost a battle", category="Itihaas Ke Raaz",
 shots=[
  {"en": "A general who, it's said, never lost a battle in his whole life! His name: Bajirao.",
   "units": ["[excited] एक सेनापति, जिनके बारे में कहा जाता है, कि वो ज़िंदगी में एक भी लड़ाई नहीं हारे!", "[amazed] नाम: बाजीराव!"],
   "card": [["KABHI NAHI HAARA?", None], ["BAJIRAO!", "#FF4B3E"]]},
  {"en": "Bajirao the First became Peshwa, the chief minister of the Maratha Empire, in 1720, when he was only about 20 years old.",
   "units": ["[curious] बाजीराव प्रथम, सत्रह सौ बीस में, मराठा साम्राज्य के पेशवा बने.", "[excited] तब उनकी उम्र, सिर्फ़ लगभग बीस साल थी!"],
   "cite": "Wikipedia (Bajirao I)"},
  {"en": "In 1728, at Palkhed, he cut off the Nizam's army from its supplies and forced it to surrender without a big fight.",
   "units": ["[curious] सत्रह सौ अट्ठाईस में, पालखेड़ में, उन्होंने निज़ाम की सेना की रसद काट दी...", "[excited] और बिना बड़ी लड़ाई के, उसे हार मानने पर मजबूर कर दिया!"],
   "cite": "Wikipedia · Swarajya"},
  {"en": "Military writers praise his lightning-fast cavalry. In 1737 he raided right up to the outskirts of Delhi, the Mughal capital! Kya baat hai!",
   "units": ["[curious] सैन्य जानकार, उनकी बिजली जैसी तेज़ घुड़सवार सेना की तारीफ़ करते हैं.", "[amazed] सत्रह सौ सैंतीस में, वो मुग़ल राजधानी दिल्ली के बाहरी इलाक़े तक जा पहुँचे!", "क्या बात है!"],
   "cite": "Wikipedia · ForumIAS", "reveal": True},
  {"en": "But honestly, 'never lost a battle' is his reputation, not a fully checked record. He died young, of a fever, at Raverkhedi in 1740.",
   "units": ["[serious] पर सच कहें तो, 'कभी नहीं हारे', ये उनकी ख्याति है, पूरी तरह जाँचा रिकॉर्ड नहीं.", "[serious] सत्रह सौ चालीस में, रावेरखेड़ी में, बुख़ार से, कम उम्र में उनका निधन हुआ."],
   "cite": "Wikipedia · BYJU'S"},
  {"en": "In just 20 years as Peshwa, Bajirao changed the map of India!",
   "units": ["[playfully] सिर्फ़ बीस साल पेशवा रहकर...", "[excited] बाजीराव ने, भारत का नक़्शा बदल दिया!"]},
  {"cta": True}],
 claims=[
  {"claim": "Bajirao I became Peshwa of the Maratha Empire in 1720, aged about 20", "ref": "Wikipedia (Bajirao I)", "sources": ["https://en.wikipedia.org/wiki/Bajirao_I"]},
  {"claim": "At Palkhed (1728) the Nizam was decisively defeated after being cut off", "ref": "Wikipedia; Swarajya", "sources": ["https://en.wikipedia.org/wiki/Bajirao_I", "https://swarajyamag.com/culture/the-real-bajirao-the-peshwa-who-built-the-maratha-empire"]},
  {"claim": "In 1737 he advanced to Delhi's outskirts (did not capture the city)", "ref": "Wikipedia; ForumIAS", "sources": ["https://en.wikipedia.org/wiki/Bajirao_I", "https://forumias.com/blog/maratha-peshwa-bajirao-i/"]},
  {"claim": "He is 'reputed to have never lost a battle'; died of fever at Raverkhedi on 28 April 1740", "ref": "Wikipedia; BYJU'S", "sources": ["https://en.wikipedia.org/wiki/Bajirao_I", "https://byjus.com/free-ias-prep/baji-rao-1700-1740"]}],
 research="""# R146 · Bajirao: the general who, it's said, never lost a battle (Itihaas Ke Raaz)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Peshwa in 1720, ~20 years old | https://en.wikipedia.org/wiki/Bajirao_I |
| C2 | Palkhed 1728, Nizam cut off and defeated | Wikipedia ; Swarajya |
| C3 | 1737 raid to Delhi's outskirts | Wikipedia ; ForumIAS |
| C4 | "Reputed" never lost; died 28 Apr 1740, Raverkhedi | Wikipedia ; BYJU'S |

Framed "it's said / reputation". Skipped: "41 battles", Montgomery quote (single secondary source).
## Proof photo: none planned (no reliable contemporary portrait); drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🐎', anim: 'shake' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '🚩', anim: 'bob' }, labels: [{ text: 'PESHWA · 1720', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SIRF ~20 SAAL KE!', at: 's2+0.3', y: 560, size: 90 } },
  3: { bg: 'sunset', hero: { emoji: '⚔️', anim: 'shake' }, labels: [{ text: 'PALKHED · 1728', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'RASAD KAATI, NIZAM HAARA!', at: 's2+0.3', y: 560, size: 64 } },
  4: { bg: 'sunset', hero: { emoji: '⚡', anim: 'pulse' }, labels: [{ text: 'BIJLI JAISI GHUDSAVAAR SENA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1737 · DILLI KE BAAHAR!', at: 's2+0.3', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🤔', anim: 'bob' }, labels: [{ text: '"KABHI NAHI HAARE" = KHYAATI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'RAVERKHEDI · 1740', at: 's2+0.3', y: 560, size: 80 } },
  6: { bg: 'sunset', hero: { emoji: '🗺️', anim: 'bob' }, labels: [{ text: 'SIRF 20 SAAL...', at: 0.2, until: 's2' }],
       stamp: { text: 'NAKSHA BADAL DIYA!', at: 's2+0.3', size: 84 } },
  7: { cta: true },
};""",
 photos={}, avoid=["'never lost' as verified fact", "battle counts", "portraits"],
 verify_note="Peshwa 1720, Palkhed 1728, Delhi 1737, 'reputed' undefeated, died Raverkhedi 1740 (Wikipedia, Swarajya, ForumIAS, BYJU'S).",
 caption="Ek senaapati jinke baare mein kaha jaata hai ki woh zindagi mein ek bhi ladaai nahi haare! Naam: Bajirao 🐎\n\nBajirao I sirf ~20 saal ki umr mein 1720 mein Maratha saamraajya ke Peshwa bane. 1728 mein Palkhed mein unhone Nizam ki sena ki rasad kaat di aur use haar maanne par majboor kiya. 1737 mein woh Mughal raajdhaani Dilli ke baahari ilaake tak ja pahunche! Sach: \"kabhi nahi haare\" unki khyaati hai, poori tarah jaancha record nahi. 1740 mein Raverkhedi mein bukhaar se unka nidhan hua.\n\nSources: Wikipedia, Swarajya, ForumIAS, BYJU'S.\n\nComment karo: Bajirao ki kahaani pehli baar kahan suni? 👇",
 yt_title="Bajirao: Kabhi Nahi Haara? 🐎 | Kya Baat Facts #Shorts",
 comment="Pehli baar kahan suni? 👇",
 tags=["#KyaBaatFacts", "#ItihaasKeRaaz", "#Bajirao", "#Maratha", "#Peshwa", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "KABHI NAHI HAARA?", "stamp": "BAJIRAO!", "line": "Peshwa Bajirao I", "badge": "ITIHAAS KE RAAZ", "art_shift": 0},
 score_prompt="Thundering Maratha cavalry underscore: galloping dhol and tasha rhythms, bold brass and a heroic shehnai theme, fast-moving strategic tension at Palkhed, a soaring triumphant lift at 'raided up to Delhi' around 28 seconds, a solemn beat for his early death, then grand and proud for the loop. No vocals.",
 hooks=[{"hi": "[excited] एक सेनापति, जो कहा जाता है, कभी एक लड़ाई नहीं हारे!", "en": "The general said to have never lost a battle!", "card": ["KABHI NAHI HAARA?", "BAJIRAO!"]},
        {"hi": "[curious] बीस साल की उम्र में पेशवा, और दिल्ली तक धावा!", "en": "Peshwa at 20, and a raid up to Delhi!", "card": ["20 SAAL MEIN PESHWA", "DILLI TAK DHAAVA!"]}])
