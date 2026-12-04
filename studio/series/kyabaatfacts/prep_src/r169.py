import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R169", title="'India' aur 'Hindustan': dono naam ek nadi se", category="Shabdon Ki Kahani",
 shots=[
  {"en": "India and Hindustan: both names come from one river! And that river is the Sindhu!",
   "units": ["[excited] India और हिंदुस्तान, दोनों नाम, एक ही नदी से आए हैं!", "[amazed] और वो नदी है, सिंधु!"],
   "card": [["INDIA + HINDUSTAN", None], ["EK HI NADI SE!", "#FF4B3E"]]},
  {"en": "In Sanskrit, the river and the land around it were called Sindhu. In English today, it's the Indus River! It starts in Tibet and flows through Ladakh and Pakistan to the Arabian Sea.",
   "units": ["[curious] संस्कृत में, इस नदी को, और इसके आसपास के इलाक़े को, सिंधु कहा जाता था.", "[excited] आज अंग्रेज़ी में, इसे Indus River कहते हैं!", "[curious] ये Tibet से निकलकर, Ladakh और Pakistan से होती हुई, अरब सागर तक जाती है."],
   "cite": "Wikipedia (Names for India · Indus River)"},
  {"en": "More than 2,500 years ago, in Old Persian, Sindhu became 'Hindu'. Add '-stan', meaning land, and you get Hindustan!",
   "units": ["[curious] ढाई हज़ार साल से भी पहले, पुरानी Persian में, सिंधु बन गया, हिंदु!", "[playfully] फिर उसमें जुड़ा स्तान, मतलब ज़मीन, और बना, हिंदुस्तान!"],
   "cite": "Wikipedia (Names for India) · Etymonline"},
  {"en": "Then the Greeks dropped the 'H' too, and the river became 'Indos'... it's even written in the Greek historian Herodotus's book. And from Indos came India! Kya baat hai!",
   "units": ["[curious] फिर Greek लोगों ने, ह भी हटा दिया, और नदी बन गई, Indos...", "[curious] Greek इतिहासकार Herodotus की किताब में भी, Indos लिखा मिलता है.", "[amazed] और Indos से बना, India!", "क्या बात है!"],
   "cite": "Wikipedia (Names for India) · Etymonline", "reveal": True},
  {"en": "By the way, in 1949 the Constituent Assembly picked Bharat, alongside India, as the country's official names. Hindustan isn't official, but it's still loved in everyday talk!",
   "units": ["[curious] वैसे, उन्नीस सौ उनचास में, संविधान सभा ने, India के साथ, भारत को भी, देश का official नाम चुना.", "[playfully] हिंदुस्तान official नहीं बना, पर बोलचाल में, आज भी हिट है!"],
   "cite": "Wikipedia (Names for India)"},
  {"en": "So say India or Hindustan... the same river flows through both!",
   "units": ["[playfully] तो India बोलो, या हिंदुस्तान...", "[excited] दोनों में, एक ही नदी बहती है!"]},
  {"cta": True}],
 claims=[
  {"claim": "'India' derives (via Greek Indos/India and Latin) from Sanskrit Sindhu, the name of the Indus River and the lower Indus basin", "ref": "Wikipedia (Names for India); Etymonline", "sources": ["https://en.wikipedia.org/wiki/Names_for_India", "https://www.etymonline.com/word/india"]},
  {"claim": "The Old Persian equivalent of Sindhu was Hindu/Hindush, attested from the 6th century BCE (Darius I, c. 516 BCE)", "ref": "Wikipedia (Names for India); World History Encyclopedia", "sources": ["https://en.wikipedia.org/wiki/Names_for_India", "https://www.worldhistory.org/article/203/etymology-of-the-name-india/"]},
  {"claim": "'Hindustan' combines Hindu (Indus) with the Persian suffix -stan (land)", "ref": "Wikipedia (Names for India); World History Encyclopedia", "sources": ["https://en.wikipedia.org/wiki/Names_for_India", "https://www.worldhistory.org/article/203/etymology-of-the-name-india/"]},
  {"claim": "Greek dropped the aspirate h: Indos (Indus River) in Herodotus; English 'India' via Greek and Latin", "ref": "Wikipedia (Names for India); Etymonline", "sources": ["https://en.wikipedia.org/wiki/Names_for_India", "https://www.etymonline.com/word/india"]},
  {"claim": "The Indus rises in Tibet, flows through Ladakh and Pakistan and empties into the Arabian Sea", "ref": "Wikipedia (Indus River); World History Encyclopedia", "sources": ["https://en.wikipedia.org/wiki/Indus_River", "https://www.worldhistory.org/article/203/etymology-of-the-name-india/"]},
  {"claim": "In 1949 the Constituent Assembly adopted 'Bharat' alongside 'India' as official short names, not 'Hindustan'; Hindustan still common in Hindustani", "ref": "Wikipedia (Names for India)", "sources": ["https://en.wikipedia.org/wiki/Names_for_India", "https://en.wikipedia.org/wiki/Indus_River"]}],
 research="""# R169 · 'India' aur 'Hindustan': dono naam ek nadi se (Shabdon Ki Kahani)

Researched 4 Dec 2026. Wikipedia fetched with curl (page read); etymonline.com and worldhistory.org are blocked by this session's
network, so they are "snippet only" (search-result text).

| # | Claim | Sources | Checked |
|---|---|---|---|
| C1 | India ← Greek Indía/Indos ← Sanskrit Sindhu (river + lower Indus basin) | https://en.wikipedia.org/wiki/Names_for_India ; Etymonline "India" | Wikipedia page read ; Etymonline snippet only |
| C2 | Old Persian Hindu / Hinduš, 6th c. BCE, Darius I c. 516 BCE | Wikipedia Names for India ; World History Encyclopedia | page read ; WHE snippet only |
| C3 | Hindustan = Hindu + Persian -stan (land) | Wikipedia Names for India ; WHE | page read ; snippet only |
| C4 | Greek lost the h (Asia Minor dialects): Indos in Herodotus | Wikipedia Names for India ; Etymonline | page read ; snippet only |
| C6 | Indus rises in Tibet, flows through Ladakh and Pakistan, empties into the Arabian Sea | https://en.wikipedia.org/wiki/Indus_River | page read (raw wikitext) |
| C5 | 1949: Bharat adopted alongside India; Hindustan rejected as official, still common | Wikipedia Names for India | page read |

Notes: Southworth's Dravidian 'Cintu' (date palm) idea for Sindhu is a minority hypothesis: skipped. "More than 2,500 years ago" = 6th c. BCE.
Hindu Kush / religion meaning of "Hindu" not discussed (out of scope).
## Proof photos: Commons "Indus River in Ladakh 01.jpg" (Bernard Gagnon, CC BY-SA 4.0), shot 2; "Indus River, Ladakh, India.jpg" (Vyacheslav Argenberg, CC BY 4.0), shot 6.
""",
 vis_js="""const VIS = {
  1: { bg: 'sky', hero: { emoji: '🌊', anim: 'bob' }, card: true },
  2: { bg: 'sky', proof: { key: 'indus', at: 0.3, len: 's2+1.4', label: 'ASLI · SINDHU NADI, LADAKH', credit: 'Bernard Gagnon · Wikimedia · CC BY-SA 4.0', focus: [0.45, 0.72], zoom: 1.45, notes: [{ x: 0.42, y: 0.75, r: 0.09, at: 1.3, text: 'YE HAI SINDHU!', tx: 0.62, ty: 0.42 }] },
       hero: { emoji: '📜', anim: 'bob' }, hero2: { emoji: '🏔️', at: 's3', anim: 'bob' }, stamp: [{ text: 'SINDHU = INDUS', at: 's2+1.5', until: 's3', y: 560, size: 88 }, { text: 'TIBET → ARAB SAAGAR', at: 's3+0.2', y: 560, size: 76 }] },
  3: { bg: 'sunset', hero: { emoji: '🏺', anim: 'bob' }, labels: [{ text: 'PURAANI PERSIAN · 2500+ SAAL PEHLE', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: 'SINDHU → HINDU', at: 0.9, until: 's2', y: 700, size: 84, col: KB.Y, stroke: 12 },
       stamp: { text: 'HINDU + STAN = HINDUSTAN!', at: 's2+0.3', y: 560, size: 62 } },
  4: { bg: 'night', hero: { emoji: '🏛️', anim: 'bob' }, labels: [{ text: 'GREEK: "H" BHI HATAAYA', at: 0.2, until: 's2', fill: KB.W }, { text: 'HERODOTUS KI KITAAB', at: 's2', until: 's3', fill: KB.W }],
       big: { text: 'HINDU → INDOS', at: 0.9, until: 's3', y: 700, size: 84, col: KB.Y, stroke: 12 },
       stamp: { text: 'INDOS → INDIA!', at: 's3+0.2', y: 560, size: 100 }, kya: 's4' },
  5: { bg: 'yellow', hero: { emoji: '📖', anim: 'bob' }, labels: [{ text: '1949 · INDIA + BHARAT OFFICIAL', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'HINDUSTAN: BOLCHAAL MEIN HIT!', at: 's2+0.3', y: 560, size: 58 } },
  6: { bg: 'sky', proof: { key: 'indus2', at: 0.1, len: 3.8, label: 'ASLI · SINDHU NADI', credit: 'Vyacheslav Argenberg · Wikimedia · CC BY 4.0', focus: [0.35, 0.65], zoom: 1.35, notes: [{ x: 0.3, y: 0.66, r: 0.08, at: 0.9, text: 'EK HI NADI!', tx: 0.6, ty: 0.85 }] },
       hero: { emoji: '🌊', anim: 'bob' }, stamp: { text: 'EK HI NADI!', at: 3.9, size: 96 } },
  7: { cta: true },
};""",
 photos={"indus": "proof_indus.jpg", "indus2": "proof_indus2.jpg"},
 media=[{"file": "src/proof_indus.jpg", "what": "The Indus (Sindhu) river in Ladakh", "source": "https://commons.wikimedia.org/w/index.php?curid=76480084", "license": "CC BY-SA 4.0", "credit": "Bernard Gagnon / Wikimedia Commons", "shot": 2}, {"file": "src/proof_indus2.jpg", "what": "The Indus (Sindhu) river, Ladakh", "source": "https://commons.wikimedia.org/w/index.php?curid=129348450", "license": "CC BY 4.0", "credit": "Vyacheslav Argenberg / Wikimedia Commons", "shot": 6}],
 avoid=["Dravidian 'Cintu' origin as fact", "religious meaning of 'Hindu'", "saying Hindustan is an official name"],
 verify_note="India ← Greek Indos ← Old Persian Hindu ← Sanskrit Sindhu; Hindustan = Hindu + -stan; Darius I c. 516 BCE; 1949 Bharat adopted with India (Wikipedia Names for India, Etymonline, World History Encyclopedia).",
 caption="India aur Hindustan, dono naam ek hi nadi se aaye hain: Sindhu! 🌊\n\nSanskrit mein is nadi aur iske ilaake ko Sindhu kehte the. 2500 saal se bhi pehle puraani Persian mein Sindhu bana 'Hindu', aur 'stan' (zameen) judkar bana Hindustan. Phir Greek logon ne 'H' bhi hata diya: Indos, aur Indos se bana India! 1949 mein Samvidhaan Sabha ne India ke saath Bharat ko official naam chuna.\n\nSources: Wikipedia (Names for India, Indus River), Etymonline, World History Encyclopedia.\nPhotos: Bernard Gagnon (CC BY-SA 4.0), Vyacheslav Argenberg (CC BY 4.0), Wikimedia Commons.\n\nComment karo: tum kaunsa naam zyaada bolte ho? 👇",
 yt_title="India Aur Hindustan: Dono Naam Ek Nadi Se! 🌊 | Kya Baat Facts #Shorts",
 comment="Tum kaunsa naam zyaada bolte ho? 👇",
 tags=["#KyaBaatFacts", "#ShabdonKiKahani", "#India", "#Hindustan", "#Etymology", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "INDIA + HINDUSTAN", "stamp": "EK HI NADI SE!", "line": "The Sindhu river", "badge": "SHABDON KI KAHANI", "art_shift": 0},
 score_prompt="Flowing river-journey underscore: gentle santoor and flute with soft water textures under the setup, a travelling rhythm with Persian-style daf and then a hint of Greek lyre as the name moves west, a bright proud lift at the 'from Indos came India' reveal around 25 seconds, then an upbeat celebratory groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] India और हिंदुस्तान, दोनों नाम, एक ही नदी से आए हैं!", "en": "India and Hindustan come from one river!", "card": ["INDIA + HINDUSTAN", "EK HI NADI SE!"]},
        {"hi": "[curious] India नाम में, एक नदी छुपी है! पता है कौन सी?", "en": "A river is hidden in the name India!", "card": ["INDIA NAAM MEIN", "EK NADI CHHUPI HAI!"]}])
