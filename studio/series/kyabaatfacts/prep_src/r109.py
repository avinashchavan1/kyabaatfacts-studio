import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R109", title="Nalanda: kya library sach mein 3 mahine jali?", category="Itihaas Ke Raaz", kind="M",
 shots=[
  {"en": "Nalanda's library burned for 3 months? You've heard it everywhere. But is it proven?",
   "units": ["[excited] नालंदा की लाइब्रेरी, तीन महीने तक जलती रही? ये हर जगह सुना होगा.", "[curious] पर क्या ये साबित है?"],
   "card": [["NALANDA KI LIBRARY", None], ["3 MAHINE JALI?", "#FF4B3E"]]},
  {"en": "First, what's certain: Nalanda in Bihar was a huge Buddhist centre of learning, founded around the 5th century. Today its ruins are a UNESCO World Heritage Site.",
   "units": ["[curious] पहले पक्की बात: बिहार का नालंदा, बौद्ध शिक्षा का बहुत बड़ा केंद्र था, लगभग पाँचवीं सदी से.", "[excited] आज इसके खंडहर, यूनेस्को वर्ल्ड हेरिटेज साइट हैं!"],
   "cite": "UNESCO (2016)"},
  {"en": "Around 1200, it was sacked and slowly abandoned. Bakhtiyar Khalji's raids are usually blamed.",
   "units": ["[serious] बारह सौ के आसपास, इस पर हमला हुआ, और धीरे-धीरे ये वीरान हो गया.", "[serious] आमतौर पर इसका दोष, बख़्तियार ख़िलजी के हमलों पर डाला जाता है."],
   "cite": "UNESCO nomination · Wikipedia"},
  {"en": "But the 'three months of fire' story comes from much later Tibetan tradition. The main Persian chronicle doesn't even name Nalanda! Kya baat hai!",
   "units": ["[curious] पर 'तीन महीने की आग' वाली कहानी, बहुत बाद की तिब्बती परंपरा से आती है.", "[amazed] और मुख्य फ़ारसी इतिहास-ग्रंथ में, नालंदा का नाम तक नहीं है!", "क्या बात है!"],
   "cite": "Tabaqat-i-Nasiri (1260) via EBSCO · The Wire", "reveal": True},
  {"en": "And around 1235, a Tibetan monk, Dharmasvamin, found Nalanda still running: a 90-year-old teacher and about 70 students.",
   "units": ["[curious] और लगभग बारह सौ पैंतीस में, तिब्बती भिक्षु धर्मस्वामिन ने नालंदा को चलता हुआ पाया...", "[excited] नब्बे साल के गुरु, और लगभग सत्तर विद्यार्थी!"],
   "cite": "Dharmasvamin (Wikipedia) · EBSCO"},
  {"en": "So Nalanda's fall is real... but the 3-month fire? Historians say: not proven.",
   "units": ["[serious] तो नालंदा का पतन सच है...", "[playfully] पर तीन महीने की आग? इतिहासकार कहते हैं, साबित नहीं!"]},
  {"cta": True}],
 claims=[
  {"claim": "Nalanda Mahavihara (Bihar) was a major Buddhist monastic-scholastic centre, established around the 5th century CE; inscribed as a UNESCO World Heritage Site in 2016", "ref": "UNESCO", "sources": ["https://whc.unesco.org/en/decisions/6798", "https://whc.unesco.org/document/217973"]},
  {"claim": "It was sacked and abandoned in the 13th century; Bakhtiyar Khalji's raids (c. 1200) are commonly blamed", "ref": "UNESCO nomination; Wikipedia", "sources": ["https://whc.unesco.org/document/217973", "https://en.wikipedia.org/wiki/Nalanda_mahavihara"]},
  {"claim": "The 'burned for three months' figure comes from later Tibetan accounts; the main Persian source, Minhaj's Tabaqat-i-Nasiri (1260), describes a fortified monastery without naming Nalanda and doesn't mention a library fire", "ref": "EBSCO Research Starters; The Wire; Wikipedia", "sources": ["https://www.ebsco.com/research-starters/history/turkish-raiders-destroy-buddhist-university-nalanda", "https://thewire.in/history/did-bakhtiyar-khilji-destroy-nalanda-university", "https://en.wikipedia.org/wiki/Nalanda_mahavihara"]},
  {"claim": "Dharmasvamin visited c. 1235 and found a reduced Nalanda with 90-year-old abbot Rahula Shribhadra and about 70 students", "ref": "Wikipedia (Dharmasvamin); EBSCO", "sources": ["https://en.wikipedia.org/wiki/Dharmasvamin", "https://www.ebsco.com/research-starters/history/turkish-raiders-destroy-buddhist-university-nalanda"]}],
 research="""# R109 · Nalanda: kya library sach mein 3 mahine jali? (Itihaas Ke Raaz)

Researched 2 Dec 2026 by web search (result text read). Sensitive topic: kept to what sources state; no blame on any community.

| # | Claim | Sources |
|---|---|---|
| C1 | Major Buddhist centre, est. ~5th c. CE; UNESCO 2016 | https://whc.unesco.org/en/decisions/6798 ; https://whc.unesco.org/document/217973 |
| C2 | Sacked/abandoned 13th c.; Khalji commonly blamed | UNESCO nomination ; Wikipedia |
| C3 | 3-month fire = later Tibetan tradition; Tabaqat-i-Nasiri (1260) doesn't name Nalanda or a library fire (fort identified by some as Odantapura) | EBSCO ; The Wire ; Wikipedia |
| C4 | Dharmasvamin c.1235: 90-yr-old Rahula Shribhadra + ~70 students | Wikipedia (Dharmasvamin) ; EBSCO |

Skipped: "9 million manuscripts", "Brahmins burnt it", Quran-search anecdote (late/low-reliability or contested).
## Proof photo: TODO `ruins` (shot 2): Nalanda ruins (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'sunset', hero: { emoji: '📚', anim: 'shake' }, card: true },
  2: { bg: 'sunset', proof: { key: 'ruins', at: 0.3, len: 's2+1', label: 'ASLI · NALANDA KE KHANDAHAR', credit: '', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🎓', anim: 'bob' }, labels: [{ text: 'UNESCO · 2016', at: 's2+1', fill: KB.Y }] },
  3: { bg: 'sunset', hero: { emoji: '⚔️', anim: 'shake' }, labels: [{ text: '~1200 · HAMLA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DHEERE-DHEERE VEERAAN', at: 's2+0.3', y: 560, size: 66 } },
  4: { bg: 'sunset', hero: { emoji: '📜', anim: 'pulse' }, labels: [{ text: '3 MAHINE AAG = BAAD KI KAHANI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NALANDA KA NAAM TAK NAHI!', at: 's2+0.3', y: 560, size: 60 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🧘', anim: 'bob' }, labels: [{ text: 'DHARMASVAMIN · ~1235', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '90 SAAL GURU + ~70 CHHAATR', at: 's2+0.3', y: 560, size: 62, col: KB.INK } },
  6: { bg: 'sunset', hero: { emoji: '🔍', anim: 'shake' }, labels: [{ text: 'PATAN: SACH', at: 0.2, until: 's2' }],
       stamp: { text: '3 MAHINE AAG? SAABIT NAHI', at: 's2+0.3', size: 62 } },
  7: { cta: true },
};""",
 photos={"ruins": "proof_ruins.jpg"},
 avoid=["'9 million books' as fact", "'burned 3 months' as fact", "blaming any religion or community", "Quran-search anecdote"],
 verify_note="UNESCO dates/inscription, 13th-c. sack, Tabaqat-i-Nasiri doesn't name Nalanda, Tibetan origin of 3-month claim, Dharmasvamin 1235 (UNESCO, EBSCO, The Wire, Wikipedia). Contested history framed honestly.",
 caption="Nalanda ki library 3 mahine tak jalti rahi? Yeh har jagah suna hoga. Par kya yeh saabit hai? 📚\n\nPakki baat: Nalanda (Bihar) bauddh shiksha ka bahut bada kendra tha, aaj UNESCO World Heritage Site. 1200 ke aaspaas hamla hua aur yeh dheere-dheere veeraan hua. Par \"3 mahine ki aag\" baad ki Tibetan parampara se aati hai, aur mukhya Faarsi granth (Tabaqat-i-Nasiri) mein Nalanda ka naam tak nahi! 1235 ke aaspaas Dharmasvamin ne ise 90 saal ke guru aur ~70 chhaatron ke saath chalta paaya.\n\nSources: UNESCO, EBSCO Research Starters, The Wire, Wikipedia.\n\nComment karo: tumne 3 mahine wali baat suni thi? 👇",
 yt_title="Nalanda Library 3 Mahine Jali? Sach Kya Hai 📚 | Kya Baat Facts #Shorts",
 comment="3 mahine wali baat suni thi? 👇",
 tags=["#KyaBaatFacts", "#ItihaasKeRaaz", "#Nalanda", "#Bihar", "#History", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "NALANDA KI LIBRARY", "stamp": "3 MAHINE JALI?", "line": "What historians say", "badge": "ITIHAAS KE RAAZ", "art_shift": 0},
 score_prompt="Ancient, reflective Indian underscore: low tanpura drone, slow sarod phrases and soft temple bells, a serious, investigative tension through the setup, a gentle revelatory lift at 'the chronicle doesn't even name Nalanda' around 30 seconds, warm and thoughtful for the loop. No vocals.",
 hooks=[{"hi": "[excited] नालंदा की लाइब्रेरी, तीन महीने तक जलती रही? ये हर जगह सुना होगा.", "en": "Did Nalanda's library really burn for 3 months?", "card": ["NALANDA KI LIBRARY", "3 MAHINE JALI?"]},
        {"hi": "[curious] नालंदा पर लिखे सबसे पुराने फ़ारसी ग्रंथ में, नालंदा का नाम तक नहीं!", "en": "The oldest chronicle doesn't even name Nalanda!", "card": ["NALANDA KA NAAM", "TAK NAHI!"]}])
