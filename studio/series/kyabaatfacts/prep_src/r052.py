import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R052", title="Kaagaz ko 42 baar modo toh chand tak pahunch jaaye!", category="Numbers Ka Jaadu",
 shots=[
  {"en": "Fold a sheet of paper in half just 42 times... and it would reach the Moon!",
   "units": ["[excited] एक काग़ज़ को बस बयालीस बार आधा मोड़ो...", "[amazed] तो वो चाँद तक पहुँच जाएगा!"],
   "card": [["42 BAAR MODO", None], ["CHAAND TAK!", "#FF4B3E"]]},
  {"en": "A sheet of paper is about 0.1 millimetre thick. And every fold doubles the thickness.",
   "units": ["[curious] एक काग़ज़ लगभग ज़ीरो पॉइंट एक मिलीमीटर मोटा होता है.", "[playfully] और हर बार मोड़ने पे, मोटाई डबल हो जाती है."],
   "cite": "Maths: 0.1 mm × 2ⁿ"},
  {"en": "10 folds: about 10 centimetres. 20 folds: about 105 metres, taller than Qutub Minar! 30 folds: 107 kilometres, past the edge of space!",
   "units": ["[curious] दस बार: करीब दस सेंटीमीटर. बीस बार: करीब एक सौ पाँच मीटर, क़ुतुब मीनार से ऊँचा!", "[amazed] तीस बार: एक सौ सात किलोमीटर... space की सीमा के पार!"],
   "cite": "Maths · UNESCO (Qutub Minar 72.5 m) · FAI (Kármán line, 100 km)"},
  {"en": "And 42 folds: about 4 lakh 40 thousand kilometres! The Moon is only about 3 lakh 84 thousand kilometres away! Kya baat hai!",
   "units": ["[excited] और बयालीस बार: करीब चार लाख चालीस हज़ार किलोमीटर!", "[amazed] चाँद तो बस तीन लाख चौरासी हज़ार किलोमीटर दूर है!", "क्या बात है!"],
   "cite": "Maths · NASA Space Place", "reveal": True},
  {"en": "But in real life? The record is just 12 folds! In 2002, student Britney Gallivan did it with toilet paper about 1.2 km long!",
   "units": ["[curious] पर असल में? रिकॉर्ड है बस बारह बार!", "[playfully] दो हज़ार दो में, स्टूडेंट ब्रिटनी गैलिवन ने, करीब एक किलोमीटर से लंबे टॉयलेट पेपर से किया!"],
   "cite": "Guinness World Records"},
  {"en": "That's the magic of doubling: double it again and again... and 42 steps take you to the Moon!",
   "units": ["[playfully] यही है डबलिंग का जादू...", "[excited] बार-बार डबल करो... और बयालीस क़दम में चाँद!"]},
  {"cta": True}],
 claims=[
  {"claim": "Paper is ~0.1 mm thick; n folds give 0.1 mm × 2^n: 10 → 10.2 cm, 20 → 104.9 m, 30 → 107.4 km, 42 → ~439,800 km", "ref": "Maths (calculation)", "sources": ["https://www.mathscareers.org.uk/?p=7609"]},
  {"claim": "Qutub Minar is 72.5 m tall", "ref": "UNESCO", "sources": ["https://whc.unesco.org/en/list/233/"]},
  {"claim": "The Kármán line at 100 km is the commonly used boundary of space", "ref": "FAI", "sources": ["https://www.fai.org/page/icare-boundary"]},
  {"claim": "The Moon's average distance is 384,400 km", "ref": "NASA Space Place", "sources": ["https://spaceplace.nasa.gov/moon-distance/en/"]},
  {"claim": "Britney Gallivan folded a single piece of paper in half 12 times on 27 Jan 2002, using a ~4,000 ft (1.2 km) roll of toilet paper", "ref": "Guinness World Records", "sources": ["https://guinnessworldrecords.com/world-records/494571-most-times-to-fold-a-piece-of-paper", "https://www.guinnessworldrecords.com/news/2025/10/how-many-times-can-you-actually-fold-a-piece-of-paper-student-busts-myth"]}],
 research="""# R052 · Kaagaz ko 42 baar modo toh chand tak pahunch jaaye! (Numbers Ka Jaadu)

Researched 1 Dec 2026 by web search (result text read) + calculation.

| # | Claim | Sources |
|---|---|---|
| C1 | 0.1 mm × 2ⁿ: 10 → 10.24 cm; 20 → 104.86 m; 30 → 107.37 km; 42 → 439,805 km | calculation (python) |
| C2 | Qutub Minar 72.5 m | https://whc.unesco.org/en/list/233/ |
| C3 | Kármán line 100 km (commonly used edge of space) | https://www.fai.org/page/icare-boundary |
| C4 | Moon average 384,400 km | https://spaceplace.nasa.gov/moon-distance/en/ |
| C5 | Gallivan, 12 folds, 27 Jan 2002, ~1.2 km toilet-paper roll | https://guinnessworldrecords.com/world-records/494571-most-times-to-fold-a-piece-of-paper |

Framed as a thought experiment ("modo toh"), with the real-life record as the honesty beat. No photos: the maths is the visual.
""",
 vis_js="""const VIS = {
  1: { bg: 'space', hero: { emoji: '📄', anim: 'shake' }, hero2: { emoji: '🌕', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '📄', anim: 'bob' }, big: { text: '0.1 MM', at: 0.4, until: 's2', y: 520, size: 120, col: KB.RED },
       stamp: { text: 'HAR FOLD = DOUBLE!', at: 's2+0.2', y: 560, size: 80 } },
  3: { bg: 'sky', hero: { emoji: '🚀', anim: 'fly' },
       list: { items: ['10 FOLD → ~10 CM', '20 FOLD → ~105 M (QUTUB SE UNCHA)', '30 FOLD → ~107 KM (SPACE!)'], at: 0.3, gap: 2.2, y: 380 } },
  4: { bg: 'space', hero: { emoji: '🌕', anim: 'pulse' }, counter: { to: 439805, unit: 'KM · 42 FOLD', at: 0.4, dur: 2.0, y: 470, col: KB.Y },
       big: { text: 'CHAAND: 3,84,400 KM', at: 's2', y: 600, size: 64, col: '#fff', stroke: 10 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🧻', anim: 'bob' }, labels: [{ text: 'ASLI RECORD · 2002', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { to: 12, unit: 'FOLD!', at: 0.6, dur: 1.0, y: 620, until: 's2', col: KB.RED },
       stamp: { text: '1.2 KM LAMBA TOILET PAPER!', at: 's2+0.3', y: 560, size: 60 } },
  6: { bg: 'space', hero: { emoji: '✖️', anim: 'pulse' }, hero2: { emoji: '🌕', at: 's2', anim: 'pulse' }, labels: [{ text: 'DOUBLING KA JAADU', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '42 KADAM = CHAAND!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 avoid=["implying it can actually be done", "imprecise 'lakhs of km' without the numbers"],
 verify_note="0.1 mm × 2⁴² ≈ 439,805 km > Moon's 384,400 km (NASA); Qutub 72.5 m (UNESCO); Kármán 100 km (FAI); Gallivan 12 folds 2002 (Guinness).",
 caption="Ek kaagaz ko bas 42 baar aadha modo, toh woh chaand tak pahunch jaaye! 📄🌕\n\nKaagaz ~0.1 mm mota, har fold pe double: 10 fold = ~10 cm, 20 fold = ~105 m (Qutub Minar se ooncha!), 30 fold = ~107 km (space ke paar!), aur 42 fold = ~4,39,800 km. Chaand bas 3,84,400 km door hai! Asli record? Sirf 12 fold, 2002 mein Britney Gallivan ne 1.2 km lambe toilet paper se.\n\nSources: NASA Space Place, Guinness World Records, UNESCO, FAI + simple maths.\n\nComment karo: tum kitni baar mod paaye? 👇",
 yt_title="Kaagaz 42 Baar Modo, Chaand Tak Pahunch Jaaye! 📄🌕 | Kya Baat Facts #Shorts",
 comment="Tum kitni baar mod paaye? 👇",
 tags=["#KyaBaatFacts", "#NumbersKaJaadu", "#Maths", "#Moon", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "42 BAAR MODO", "stamp": "CHAAND TAK!", "line": "Fold paper 42 times to reach the Moon", "badge": "NUMBERS KA JAADU", "art_shift": 0},
 score_prompt="Building, clever maths underscore: a ticking pizzicato motif that doubles in tempo and layers with each step, rising synth arpeggios, a huge cosmic lift at the '42 folds reach the Moon' reveal around 30 seconds, playful bounce for the loop. No vocals.",
 hooks=[{"hi": "[excited] एक काग़ज़ को बस बयालीस बार आधा मोड़ो... तो वो चाँद तक पहुँच जाएगा!", "en": "Fold paper 42 times and it reaches the Moon!", "card": ["42 BAAR MODO", "CHAAND TAK!"]},
        {"hi": "[curious] काग़ज़ को तीस बार मोड़ो, तो वो space तक पहुँच जाए!", "en": "Fold paper 30 times and it reaches space!", "card": ["30 BAAR MODO", "SPACE TAK!"]}])
