import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R098", title="Zero kisne diya? Brahmagupta ke niyam", category="Kisne Banaya?",
 shots=[
  {"en": "Zero as a real number... the world learnt it from India!",
   "units": ["[excited] ज़ीरो को एक असली नंबर की तरह...", "[amazed] दुनिया ने भारत से सीखा!"],
   "card": [["ZERO KISNE DIYA?", None], ["BHARAT NE!", "#FF4B3E"]]},
  {"en": "Other ancient cultures, like the Babylonians and the Maya, used a sign for an 'empty place'. But not as a number you could calculate with.",
   "units": ["[curious] बेबीलोन और माया जैसी पुरानी सभ्यताएँ, 'ख़ाली जगह' के लिए एक निशान लगाती थीं.", "[serious] पर उसे एक नंबर की तरह, हिसाब में नहीं लेती थीं."],
   "cite": "University of Oxford · National Geographic"},
  {"en": "In 628, mathematician Brahmagupta wrote the rules: a number plus zero stays the same, and any number times zero is zero.",
   "units": ["[curious] छह सौ अट्ठाईस में, गणितज्ञ ब्रह्मगुप्त ने नियम लिखे...", "[excited] किसी नंबर में ज़ीरो जोड़ो, वही रहता है... और किसी भी नंबर को ज़ीरो से गुणा करो, तो ज़ीरो!"],
   "cite": "MacTutor (St Andrews) · University of Oxford"},
  {"en": "And the oldest known written zero symbol, a small dot, is in India's Bakhshali manuscript, with some pages carbon-dated to around the 3rd or 4th century! Kya baat hai!",
   "units": ["[curious] और ज़ीरो का सबसे पुराना लिखा निशान, एक छोटा सा बिंदु, भारत की बख़्शाली पांडुलिपि में मिलता है...", "[amazed] जिसके कुछ पन्ने, कार्बन डेटिंग में, तीसरी-चौथी सदी के निकले!", "क्या बात है!"],
   "cite": "Bodleian Libraries, Oxford (2017)", "reveal": True},
  {"en": "That dating is debated by some scholars. But everyone agrees: that little dot grew into the zero we use today.",
   "units": ["[serious] इस तारीख़ पे कुछ विद्वान बहस करते हैं.", "[excited] पर सब मानते हैं: वही छोटा सा बिंदु, आज का ज़ीरो बना!"],
   "cite": "University of Oxford · Smithsonian"},
  {"en": "So every time you see a zero... remember, it's India's gift to the world!",
   "units": ["[playfully] तो जब भी ज़ीरो देखो...", "[excited] याद रखना, ये भारत का दुनिया को तोहफ़ा है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Babylonians and Maya used zero-like placeholders, not zero as a number in its own right", "ref": "University of Oxford; National Geographic", "sources": ["https://www.ox.ac.uk/node/1418850", "https://www.nationalgeographic.com/history/article/origin-zero-bakhshali-manuscript-video-spd"]},
  {"claim": "Brahmagupta (628 CE) first treated zero as a number with arithmetic rules", "ref": "MacTutor (St Andrews); University of Oxford", "sources": ["https://mathshistory.st-andrews.ac.uk/Biographies/Brahmagupta/", "https://www.ox.ac.uk/node/1418850"]},
  {"claim": "The Bakhshali manuscript's dot is the oldest recorded zero symbol; Bodleian radiocarbon dating (2017) placed some pages around the 3rd-4th century", "ref": "Bodleian Libraries, Oxford (2017)", "sources": ["https://www.glam.ox.ac.uk/node/218481", "https://www.smithsonianmag.com/smart-news/dating-ancient-indian-text-gives-new-timeline-history-zero-180964896/"]},
  {"claim": "The dating has been challenged by some scholars; the Indian dot evolved into the modern zero symbol", "ref": "University of Oxford; Smithsonian; Wikipedia", "sources": ["https://www.ox.ac.uk/node/1418850", "https://en.wikipedia.org/wiki/Bakhshali_manuscript"]}],
 research="""# R098 · Zero kisne diya? Brahmagupta ke niyam (Kisne Banaya?)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Babylonian/Maya placeholders, not a number | https://www.ox.ac.uk/node/1418850 ; National Geographic |
| C2 | Brahmagupta 628: zero as number + rules | MacTutor ; Oxford |
| C3 | Bakhshali dot; Bodleian 2017 radiocarbon: some leaves 3rd–4th c. (224–383 CE) | https://www.glam.ox.ac.uk/node/218481 ; Smithsonian |
| C4 | Dating disputed (Plofker et al. 2017; Houben 2018); dot → modern zero | Oxford ; Wikipedia |

Overlap note: R087 mentions Brahmagupta's 0/0 error; this reel is about zero's origin (no 0/0 repeat).
## Proof photo: TODO `bakhshali` (shot 4): a Bakhshali manuscript leaf (public domain image).
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', big: { text: '0', at: 0.1, y: 1000, size: 360, col: KB.INK }, hero2: { emoji: '🇮🇳', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '🏺', anim: 'bob' }, labels: [{ text: 'BABYLON · MAYA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: "SIRF 'KHAALI JAGAH'", at: 's2+0.3', y: 560, size: 76 } },
  3: { bg: 'yellow', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'BRAHMAGUPTA · 628', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['N + 0 = N', 'N × 0 = 0'], at: 's2', gap: 1.4, y: 420 } },
  4: { bg: 'yellow', proof: { key: 'bakhshali', at: 0.4, len: 's2+1', label: 'BAKHSHALI PAANDULIPI', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '•', anim: 'pulse' }, stamp: { text: '3RI-4THI SADI?', at: 's2+1', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '⚖️', anim: 'bob' }, labels: [{ text: 'TAAREEKH PE BAHAS', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '• → 0', at: 's2+0.2', y: 560, size: 150, col: KB.RED } },
  6: { bg: 'yellow', big: { text: '0', at: 0.1, y: 1000, size: 360, col: KB.INK }, labels: [{ text: 'JAB BHI ZERO DEKHO...', at: 0.2, until: 's2' }],
       stamp: { text: 'BHARAT KA TOHFA!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"bakhshali": "proof_bakhshali.jpg"},
 avoid=["'India invented counting'", "stating the Bakhshali date as settled"],
 verify_note="Placeholders elsewhere (Oxford, NatGeo); Brahmagupta 628 rules (MacTutor, Oxford); Bakhshali dot, 2017 radiocarbon, disputed (Bodleian, Smithsonian, Wikipedia).",
 caption="Zero ko ek asli number ki tarah duniya ne Bharat se seekha! 0️⃣🇮🇳\n\nBabylon aur Maya 'khaali jagah' ke liye nishaan lagaate the, par use number ki tarah hisaab mein nahi lete the. 628 mein Brahmagupta ne niyam likhe: N + 0 = N, N × 0 = 0. Aur zero ka sabse puraana likha nishaan, ek chhota sa bindu, Bakhshali paandulipi mein hai, jiske kuch panne carbon dating mein 3ri-4thi sadi ke nikle (taareekh pe bahas hai)!\n\nSources: University of Oxford / Bodleian, MacTutor, National Geographic, Smithsonian.\n\nComment karo: zero na hota toh kya hota? 👇",
 yt_title="Zero Kisne Diya? Bharat Ne! Brahmagupta Ke Niyam 0️⃣ | Kya Baat Facts #Shorts",
 comment="Zero na hota toh? 👇",
 tags=["#KyaBaatFacts", "#KisneBanaya", "#Zero", "#Brahmagupta", "#Maths", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "ZERO KISNE DIYA?", "stamp": "BHARAT NE!", "line": "How India gave the world zero", "badge": "KISNE BANAYA?", "art_shift": 0},
 score_prompt="Proud, cerebral Indian heritage underscore: tanpura and sitar with a ticking counting motif, a slowly building wonder, a radiant lift at the 'oldest written zero, a small dot' reveal around 30 seconds, proud for the loop. No vocals.",
 hooks=[{"hi": "[excited] ज़ीरो को एक असली नंबर की तरह, दुनिया ने भारत से सीखा!", "en": "The world learnt zero from India!", "card": ["ZERO KISNE DIYA?", "BHARAT NE!"]},
        {"hi": "[amazed] दुनिया का सबसे पुराना लिखा ज़ीरो, बस एक छोटा सा बिंदु था!", "en": "The oldest written zero was just a dot!", "card": ["PEHLA ZERO =", "EK BINDU!"]}])
