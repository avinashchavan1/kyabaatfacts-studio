import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R136", title="Takshashila: duniya ki sabse purani universities mein se ek", category="Itihaas Ke Raaz",
 shots=[
  {"en": "Long before Oxford, there was Takshashila. Students travelled from far away to study there. But was it really a university?",
   "units": ["[excited] ऑक्सफ़र्ड से बहुत पहले, तक्षशिला था! दूर-दूर से विद्यार्थी, यहाँ पढ़ने आते थे.", "[curious] पर क्या ये सच में, यूनिवर्सिटी था?"],
   "card": [["TAKSHASHILA", None], ["SABSE PURAANI UNIVERSITY?", "#FF4B3E"]]},
  {"en": "Takshashila, or Taxila, was an ancient city of the Gandhara kingdom. Today its ruins are near Islamabad, in Pakistan.",
   "units": ["[curious] तक्षशिला, यानी टैक्सिला, गांधार राज्य का एक प्राचीन शहर था.", "[curious] आज इसके खंडहर, पाकिस्तान में, इस्लामाबाद के पास हैं."],
   "cite": "Wikipedia · Britannica (via Wikipedia)"},
  {"en": "Ancient Buddhist stories, the Jatakas, describe it as a great centre of learning, with world-famous teachers.",
   "units": ["[curious] प्राचीन बौद्ध कहानियाँ, जातक कथाएँ, इसे शिक्षा का बड़ा केंद्र बताती हैं...", "[excited] जहाँ दुनिया भर में मशहूर गुरु थे!"],
   "cite": "Wikipedia (Taxila)"},
  {"en": "Even Chanakya, the strategist behind the Maurya Empire, is said to have studied and taught there! Kya baat hai!",
   "units": ["[curious] कहा जाता है, मौर्य साम्राज्य के रणनीतिकार चाणक्य ने भी...", "[amazed] यहीं पढ़ाई की, और पढ़ाया भी!", "क्या बात है!"],
   "cite": "Wikipedia (University of ancient Taxila)", "reveal": True},
  {"en": "But honestly, historians debate the word 'university'. Teachers seem to have taught students on their own, not in one organised campus like Nalanda.",
   "units": ["[serious] पर सच कहें तो, इतिहासकार 'यूनिवर्सिटी' शब्द पर बहस करते हैं.", "[curious] लगता है, गुरु अपने-अपने शिष्यों को पढ़ाते थे, नालंदा जैसे एक संगठित कैंपस में नहीं."],
   "cite": "Wikipedia (University of ancient Taxila)"},
  {"en": "Since 1980, Taxila is a UNESCO World Heritage Site. University or not... it was one of the world's great places of learning!",
   "units": ["[curious] उन्नीस सौ अस्सी से, टैक्सिला यूनेस्को वर्ल्ड हेरिटेज साइट है.", "[excited] यूनिवर्सिटी हो या नहीं, ये दुनिया की बड़ी शिक्षा-भूमियों में से एक था!"],
   "cite": "Wikipedia · UNESCO"},
  {"cta": True}],
 claims=[
  {"claim": "Taxila (Takshashila) was an ancient city of Gandhara; its ruins are near Islamabad, Pakistan", "ref": "Wikipedia", "sources": ["https://en.wikipedia.org/wiki/Taxila"]},
  {"claim": "The Jatakas describe it as a great centre of learning with world-famous teachers", "ref": "Wikipedia (Taxila)", "sources": ["https://en.wikipedia.org/wiki/Taxila"]},
  {"claim": "Chanakya is said to have studied and taught at Taxila", "ref": "Wikipedia (University of ancient Taxila)", "sources": ["https://en.wikipedia.org/wiki/University_of_Taxila"]},
  {"claim": "Scholars disagree whether it was a 'university' in the modern sense", "ref": "Wikipedia (University of ancient Taxila)", "sources": ["https://en.wikipedia.org/wiki/University_of_Taxila"]},
  {"claim": "UNESCO World Heritage Site since 1980", "ref": "Wikipedia; UNESCO", "sources": ["https://en.wikipedia.org/wiki/Taxila", "https://whc.unesco.org/en/list/139"]}],
 research="""# R136 · Takshashila: duniya ki sabse purani universities mein se ek (Itihaas Ke Raaz)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Gandhara city; ruins near Islamabad | https://en.wikipedia.org/wiki/Taxila |
| C2 | Jatakas: great centre of learning | Wikipedia (Taxila) |
| C3 | Chanakya "said to have" studied/taught | https://en.wikipedia.org/wiki/University_of_Taxila |
| C4 | "University" label debated | Wikipedia (University of ancient Taxila) |
| C5 | UNESCO 1980 | Wikipedia ; UNESCO |

Skipped: Panini link (weak source), student counts, founding dates.
## Proof photo: TODO `taxila` (shot 2): ruins at Taxila, e.g. Dharmarajika or Jaulian (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🎓', anim: 'shake' }, card: true },
  2: { bg: 'sunset', proof: { key: 'taxila', at: 0.3, len: 's2+1.5', label: 'ASLI · TAXILA', credit: '', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🗺️', anim: 'bob' }, stamp: { text: 'GANDHARA', at: 's2+1.5', y: 560, size: 100 } },
  3: { bg: 'sunset', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'JAATAK KATHAAYEIN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'MASHHOOR GURU!', at: 's2+0.3', y: 560, size: 96 } },
  4: { bg: 'sunset', hero: { emoji: '🧠', anim: 'shake' }, labels: [{ text: 'CHANAKYA (KAHA JAATA HAI)', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PADHA BHI, PADHAAYA BHI!', at: 's2+0.3', y: 560, size: 68 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🤔', anim: 'bob' }, labels: [{ text: '"UNIVERSITY"? BAHAS HAI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GURU + SHISHYA', at: 's2+0.3', y: 560, size: 90 } },
  6: { bg: 'sunset', hero: { emoji: '🏅', anim: 'bob' }, labels: [{ text: 'UNESCO · 1980', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SHIKSHA KI BHOOMI!', at: 's2+0.3', size: 80 } },
  7: { cta: true },
};""",
 photos={"taxila": "proof_taxila.jpg"},
 avoid=["'world's first university' as fact", "student counts", "Panini claims"],
 verify_note="Gandhara city near Islamabad, Jataka centre of learning, Chanakya (said to), 'university' debate, UNESCO 1980 (Wikipedia, UNESCO).",
 caption="Oxford se bahut pehle Takshashila tha! Door-door se vidyaarthi yahan padhne aate the. Par kya yeh sach mein university tha? 🎓\n\nTakshashila (Taxila) Gandhara ka praacheen shehar tha; aaj iske khandahar Pakistan mein Islamabad ke paas hain. Jaatak kathaayein ise shiksha ka bada kendra bataati hain, aur kaha jaata hai Chanakya ne bhi yahan padhaai ki aur padhaaya! Par itihaaskaar \"university\" shabd par bahas karte hain: guru apne-apne shishyon ko padhaate the. 1980 se UNESCO World Heritage Site.\n\nSources: Wikipedia, UNESCO.\n\nComment karo: Takshashila ya Nalanda, pehle kaunsa suna tha? 👇",
 yt_title="Takshashila: Sabse Puraani University? 🎓 | Kya Baat Facts #Shorts",
 comment="Takshashila ya Nalanda? 👇",
 tags=["#KyaBaatFacts", "#ItihaasKeRaaz", "#Takshashila", "#Taxila", "#Chanakya", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "TAKSHASHILA", "stamp": "SABSE PURAANI UNIVERSITY?", "line": "What historians say", "badge": "ITIHAAS KE RAAZ", "art_shift": 0},
 score_prompt="Ancient scholarly underscore: soft sitar and tanpura, gentle chanting-like pads (no words), wise and curious under the setup, a bright lift at the 'Chanakya studied here' reveal around 25 seconds, a thoughtful dip for the debate, then warm and proud for the loop. No vocals.",
 hooks=[{"hi": "[excited] ऑक्सफ़र्ड से बहुत पहले, तक्षशिला था! पर क्या ये यूनिवर्सिटी था?", "en": "Long before Oxford, there was Takshashila!", "card": ["TAKSHASHILA", "SABSE PURAANI UNIVERSITY?"]},
        {"hi": "[curious] चाणक्य ने कहाँ पढ़ाई की थी? जवाब है, तक्षशिला!", "en": "Where did Chanakya study? Takshashila!", "card": ["CHANAKYA KAHAN", "PADHE THE?"]}])
