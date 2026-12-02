import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R126", title="Ek cell mein 2 meter lamba DNA!", category="Sharir Ka Sach",
 shots=[
  {"en": "Each tiny cell in your body holds about 2 metres of DNA! Taller than you!",
   "units": ["[excited] तुम्हारे शरीर की हर छोटी सी कोशिका में, लगभग दो मीटर लंबा डीएनए है!", "[playfully] तुमसे भी लंबा!"],
   "card": [["EK CELL MEIN", None], ["2 METRE DNA!", "#FF4B3E"]]},
  {"en": "DNA is the instruction book for your body. Each cell carries about 6 billion letters of it, called base pairs.",
   "units": ["[curious] डीएनए, तुम्हारे शरीर की निर्देश-किताब है.", "[excited] हर कोशिका में, इसके लगभग छह अरब अक्षर होते हैं, जिन्हें बेस पेयर कहते हैं!"],
   "cite": "Physics Factbook (hypertextbook) · KQED"},
  {"en": "Stretched out, that's about 2 metres. But it's packed into a nucleus just 5 to 10 micrometres wide, far smaller than a grain of sand!",
   "units": ["[curious] खींचो, तो लगभग दो मीटर.", "[amazed] पर ये भरा होता है, सिर्फ़ पाँच से दस माइक्रोमीटर के केंद्रक में! रेत के दाने से भी बहुत छोटा!"],
   "cite": "Origins (SWAU) · KQED"},
  {"en": "How? It's folded, coiled, and coiled again, like thread wound tightly on tiny spools! Kya baat hai!",
   "units": ["[curious] कैसे? ये मुड़ता है, लिपटता है, और फिर से लिपटता है...", "[amazed] जैसे धागा, छोटी-छोटी रीलों पर कसकर लपेटा हो!", "क्या बात है!"],
   "cite": "KQED · Origins (SWAU)", "reveal": True},
  {"en": "And all the DNA in your body, joined end to end, would stretch to the Sun and back many times over. Estimates range from dozens to hundreds of trips!",
   "units": ["[curious] और तुम्हारे पूरे शरीर का डीएनए, एक लाइन में जोड़ो...", "[excited] तो सूरज तक जाकर वापस, कई बार! अंदाज़े दर्जनों से सैकड़ों चक्करों तक हैं!"],
   "cite": "Physics Factbook · I'm a Scientist"},
  {"en": "So inside every tiny cell... there's 2 metres of you!",
   "units": ["[playfully] तो हर छोटी सी कोशिका के अंदर...", "[excited] दो मीटर का तुम हो!"]},
  {"cta": True}],
 claims=[
  {"claim": "A human cell contains about 6 billion base pairs; stretched out, about 2 metres of DNA", "ref": "Physics Factbook (hypertextbook); KQED", "sources": ["https://hypertextbook.com/facts/1998/StevenChen.shtml", "https://www.kqed.org/quest/1219/a-long-and-winding-dna"]},
  {"claim": "It is folded, coiled and supercoiled into a nucleus about 5-10 micrometres across", "ref": "Origins (SWAU); KQED", "sources": ["https://origins.swau.edu/papers/complexity/trilo/gifs/dnasize.html", "https://www.kqed.org/quest/1219/a-long-and-winding-dna"]},
  {"claim": "All the body's DNA end to end would reach the Sun and back many times (estimates vary from ~70 to hundreds of round trips)", "ref": "Physics Factbook; I'm a Scientist", "sources": ["https://hypertextbook.com/facts/1998/StevenChen.shtml", "https://archive.imascientist.org.uk/toxicm16-zone/question/how-long-is-all-your-dna-put-togetherness/index.html"]}],
 research="""# R126 · Ek cell mein 2 meter lamba DNA! (Sharir Ka Sach)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | ~6 billion bp, ~2 m per cell | https://hypertextbook.com/facts/1998/StevenChen.shtml ; KQED |
| C2 | Folded/supercoiled into 5–10 µm nucleus | https://origins.swau.edu/papers/complexity/trilo/gifs/dnasize.html ; KQED |
| C3 | Body total: Sun and back many times (70–600 depending on assumptions) | Physics Factbook ; I'm a Scientist |

Framed the body total as a range. Note: red blood cells have no nucleus; "each cell" means cells with a nucleus.
## Proof photo: none; drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'tech', hero: { emoji: '🧬', anim: 'shake' }, card: true },
  2: { bg: 'tech', hero: { emoji: '📖', anim: 'bob' }, labels: [{ text: 'SHAREER KI KITAAB', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '~6 ARAB AKSHAR', at: 's2+0.3', y: 560, size: 100, col: KB.RED, stroke: 10 } },
  3: { bg: 'tech', hero: { emoji: '🔬', anim: 'bob' }, labels: [{ text: 'KHEENCHO = ~2 METRE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '5–10 MICROMETRE MEIN!', at: 's2+0.3', y: 560, size: 70 } },
  4: { bg: 'tech', hero: { emoji: '🧵', anim: 'shake' }, labels: [{ text: 'MODO, LAPETO, PHIR LAPETO', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'CHHOTI REELON PAR!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'tech', hero: { emoji: '☀️', anim: 'pulse' }, labels: [{ text: 'POORE SHAREER KA DNA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SURAJ TAK, KAI BAAR!', at: 's2+0.3', y: 560, size: 76 } },
  6: { bg: 'tech', hero: { emoji: '🧬', anim: 'bob' }, labels: [{ text: 'HAR CHHOTI KOSHIKA MEIN...', at: 0.2, until: 's2' }],
       stamp: { text: '2 METRE KA TUM!', at: 's2+0.3', size: 90 } },
  7: { cta: true },
};""",
 photos={}, avoid=["one exact number of Sun trips"],
 verify_note="~6 billion bp ≈ 2 m per cell, packed into 5–10 µm nucleus, body total = many Sun round trips (range) (Physics Factbook, KQED, SWAU, I'm a Scientist).",
 caption="Tumhaare shareer ki har chhoti si koshika mein lagbhag 2 metre lamba DNA hai! Tumse bhi lamba 🧬\n\nHar koshika mein DNA ke ~6 arab akshar (base pairs) hote hain. Kheencho toh ~2 metre, par yeh 5–10 micrometre ke kendrak mein bhara hota hai: mudta hai, lipat-ta hai, phir lipat-ta hai! Aur poore shareer ka DNA jodo toh Suraj tak jaakar waapas, kai baar!\n\nSources: Physics Factbook, KQED, Origins (SWAU), I'm a Scientist.\n\nComment karo: yeh pata tha? 👇",
 yt_title="Ek Cell Mein 2 Metre DNA! 🧬 | Kya Baat Facts #Shorts",
 comment="Yeh pata tha? 👇",
 tags=["#KyaBaatFacts", "#SharirKaSach", "#DNA", "#HumanBody", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "EK CELL MEIN", "stamp": "2 METRE DNA!", "line": "How DNA fits in a cell", "badge": "SHARIR KA SACH", "art_shift": 0},
 score_prompt="Microscopic wonder underscore: twinkling celesta and spiralling synth arpeggios like a double helix, soft pulsing bass, curious build, a dazzling lift at the 'coiled on tiny spools' reveal around 27 seconds, cosmic swell for 'to the Sun and back', upbeat for the loop. No vocals.",
 hooks=[{"hi": "[excited] तुम्हारी हर कोशिका में, लगभग दो मीटर लंबा डीएनए है!", "en": "Each cell holds 2 metres of DNA!", "card": ["EK CELL MEIN", "2 METRE DNA!"]},
        {"hi": "[curious] तुम्हारे शरीर का डीएनए जोड़ो, तो सूरज तक कई बार जाकर वापस!", "en": "Your DNA could reach the Sun and back!", "card": ["TUMHAARA DNA", "SURAJ TAK!"]}])
