import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R144", title="Chanakya vs Nanda: one insult that changed history", category="Itihaas Ke Raaz",
 shots=[
  {"en": "Legend says one insult in a king's court led to the end of an empire, and the birth of the Maurya Empire!",
   "units": ["[excited] कहानी कहती है, एक राजदरबार में हुए एक अपमान ने, एक साम्राज्य ख़त्म कर दिया...", "[amazed] और मौर्य साम्राज्य को जन्म दिया!"],
   "card": [["EK APMAAN NE", None], ["ITIHAAS BADAL DIYA?", "#FF4B3E"]]},
  {"en": "The story: a brilliant teacher named Chanakya was insulted by the Nanda king, who ruled Magadha. Chanakya vowed to destroy him.",
   "units": ["[curious] कहानी: चाणक्य नाम के एक तेज़-तर्रार गुरु का, मगध के नंद राजा ने अपमान किया.", "[serious] चाणक्य ने क़सम खाई, कि वो उसे ख़त्म करके रहेंगे."],
   "cite": "Wikipedia (Chanakya; Trautmann's four versions)"},
  {"en": "He found a young man, Chandragupta, trained him, and helped him build an army.",
   "units": ["[curious] उन्होंने एक नौजवान, चंद्रगुप्त को ढूँढा, उसे सिखाया...", "[excited] और सेना बनाने में उसकी मदद की."],
   "cite": "World History Encyclopedia · Wikipedia"},
  {"en": "Around 321 BCE, Chandragupta overthrew the Nandas and founded the Maurya Empire, one of the biggest empires in Indian history! Kya baat hai!",
   "units": ["[curious] लगभग तीन सौ इक्कीस ईसा पूर्व, चंद्रगुप्त ने नंद वंश को हटाया...", "[amazed] और मौर्य साम्राज्य की नींव रखी, भारत के सबसे बड़े साम्राज्यों में से एक!", "क्या बात है!"],
   "cite": "World History Encyclopedia · Wikipedia", "reveal": True},
  {"en": "But honestly: the insult story comes from later Buddhist, Jain and Sanskrit tellings. Historians say very little about Chanakya is documented for certain.",
   "units": ["[serious] पर सच कहें तो: अपमान वाली कहानी, बाद की बौद्ध, जैन, और संस्कृत कथाओं से आती है.", "[serious] इतिहासकार कहते हैं, चाणक्य के बारे में पक्का दर्ज बहुत कम है."],
   "cite": "Wikipedia (Chanakya) · World History Encyclopedia"},
  {"en": "Still, the rise of Chandragupta Maurya is real history. And the legend of one insult... is still told 2,300 years later!",
   "units": ["[curious] फिर भी, चंद्रगुप्त मौर्य का उदय, असली इतिहास है.", "[excited] और एक अपमान की वो कहानी, तेईस सौ साल बाद भी सुनाई जाती है!"]},
  {"cta": True}],
 claims=[
  {"claim": "In all four main versions of the legend (Buddhist, Jain, Kashmiri, Mudrarakshasa), Chanakya is insulted by the Nanda king and vows to destroy him", "ref": "Wikipedia (Chanakya, citing Trautmann)", "sources": ["https://en.wikipedia.org/wiki/Chanakya"]},
  {"claim": "Chanakya helped Chandragupta rise to power; around 321 BCE Chandragupta overthrew the Nandas and founded the Maurya Empire", "ref": "World History Encyclopedia; Wikipedia", "sources": ["https://www.worldhistory.org/Chanakya/", "https://en.wikipedia.org/wiki/Chanakya"]},
  {"claim": "Little about Chanakya is historically documented; most comes from semi-legendary accounts", "ref": "Wikipedia; World History Encyclopedia", "sources": ["https://en.wikipedia.org/wiki/Chanakya", "https://www.worldhistory.org/Kautilya/"]}],
 research="""# R144 · Chanakya vs Nanda: one insult that changed history (Itihaas Ke Raaz)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Insult + vow in all four legend versions (Trautmann) | https://en.wikipedia.org/wiki/Chanakya |
| C2 | Helped Chandragupta; Nandas overthrown ~321 BCE; Maurya Empire | World History Encyclopedia ; Wikipedia |
| C3 | Semi-legendary; little documented | Wikipedia ; WHE |

Framed throughout as legend ("kahani kehti hai"). Skipped: untied-shikha vow detail, exact dates of Chanakya's life (sources differ), "2,300 years" ≈ 321 BCE → 2026.
## Proof photo: none (no authentic portraits exist); drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'sunset', hero: { emoji: '👑', anim: 'shake' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '😤', anim: 'shake' }, labels: [{ text: 'NAND RAJA · MAGADH', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'CHANAKYA KI KASAM!', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'sunset', hero: { emoji: '🧑‍🎓', anim: 'bob' }, labels: [{ text: 'CHANDRAGUPTA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SIKHAAYA + SENA', at: 's2+0.3', y: 560, size: 90 } },
  4: { bg: 'sunset', hero: { emoji: '🗺️', anim: 'pulse' }, labels: [{ text: '~321 BCE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'MAURYA SAAMRAAJYA!', at: 's2+0.3', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'BAAD KI KATHAAYEIN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PAKKA DARJ: BAHUT KAM', at: 's2+0.3', y: 560, size: 72 } },
  6: { bg: 'sunset', hero: { emoji: '🧠', anim: 'bob' }, labels: [{ text: 'CHANDRAGUPTA: ASLI ITIHAAS', at: 0.2, until: 's2' }],
       stamp: { text: '2,300 SAAL BAAD BHI!', at: 's2+0.3', size: 76 } },
  7: { cta: true },
};""",
 photos={}, avoid=["presenting the insult story as documented fact", "untied tuft detail", "portraits"],
 verify_note="Insult-and-vow legend in four traditions, Chandragupta founded Maurya ~321 BCE, Chanakya semi-legendary (Wikipedia/Trautmann, World History Encyclopedia).",
 caption="Kahaani kehti hai, ek raajdarbaar mein hue ek apmaan ne ek saamraajya khatam kar diya, aur Maurya saamraajya ko janm diya! 👑\n\nMagadh ke Nand raja ne Chanakya ka apmaan kiya, aur Chanakya ne use khatam karne ki kasam khaayi. Unhone Chandragupta ko sikhaaya, aur ~321 BCE mein Chandragupta ne Nand vansh ko hata kar Maurya saamraajya ki neev rakhi! Par sach: apmaan wali kahaani baad ki Bauddh, Jain aur Sanskrit kathaon se aati hai; Chanakya ke baare mein pakka darj bahut kam hai.\n\nSources: Wikipedia (Chanakya), World History Encyclopedia.\n\nComment karo: Chanakya ki kaunsi baat tumhe yaad hai? 👇",
 yt_title="Ek Apmaan Ne Itihaas Badal Diya? Chanakya vs Nand 👑 | Kya Baat Facts #Shorts",
 comment="Chanakya ki kaunsi baat yaad hai? 👇",
 tags=["#KyaBaatFacts", "#ItihaasKeRaaz", "#Chanakya", "#Maurya", "#Magadha", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "EK APMAAN NE", "stamp": "ITIHAAS BADAL DIYA?", "line": "Chanakya vs the Nandas", "badge": "ITIHAAS KE RAAZ", "art_shift": 0},
 score_prompt="Ancient royal drama underscore: tense court drums, a brooding sarangi, then a determined rising motif as Chanakya plots, building strategy-game momentum, a triumphant imperial lift at 'Maurya Empire' around 30 seconds, reflective honest dip, then grand and legendary for the loop. No vocals.",
 hooks=[{"hi": "[excited] एक अपमान ने, एक साम्राज्य ख़त्म कर दिया? चाणक्य की कहानी!", "en": "One insult that ended an empire?", "card": ["EK APMAAN NE", "ITIHAAS BADAL DIYA?"]},
        {"hi": "[curious] नंद राजा की एक ग़लती, जिसने मौर्य साम्राज्य को जन्म दिया!", "en": "The Nanda king's mistake that created the Maurya Empire!", "card": ["NAND RAJA KI", "EK GALTI!"]}])
