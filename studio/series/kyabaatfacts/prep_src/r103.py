import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R103", title="Agar dharti ke aar-paar surang khod ke koodo toh?", category="Agar Aisa Ho Toh?",
 shots=[
  {"en": "Dig a tunnel straight through the Earth and jump in... you'd pop out on the other side in about 38 minutes!",
   "units": ["[excited] धरती के आर-पार सुरंग खोदकर कूद जाओ...", "[amazed] तो करीब अड़तीस मिनट में, दूसरी तरफ़ निकल आओगे!"],
   "card": [["DHARTI KE AAR-PAAR KOODO?", None], ["38 MINUTE MEIN PAAR!", "#FF4B3E"]]},
  {"en": "It's a famous physics thought experiment: imagine no air, no heat, and a perfect straight tunnel.",
   "units": ["[curious] ये फ़िज़िक्स का एक मशहूर ख़्याली प्रयोग है:", "[playfully] सोचो, ना हवा, ना गर्मी, और एकदम सीधी सुरंग!"],
   "cite": "American Journal of Physics (Klotz, 2015)"},
  {"en": "Gravity would pull you faster and faster towards the centre... then, past the centre, it would start slowing you down.",
   "units": ["[curious] गुरुत्वाकर्षण तुम्हें केंद्र की ओर, तेज़ और तेज़ खींचेगा...", "[amazed] फिर केंद्र पार करते ही, धीमा करने लगेगा!"],
   "cite": "American Journal of Physics · Wikipedia (Gravity train)"},
  {"en": "The old textbook answer was 42 minutes. But a 2015 study using the real Earth's density found about 38 minutes! Kya baat hai!",
   "units": ["[curious] पुरानी किताबों का जवाब था, बयालीस मिनट.", "[amazed] पर दो हज़ार पंद्रह की एक स्टडी ने, धरती के असली घनत्व से हिसाब लगाया: करीब अड़तीस मिनट!", "क्या बात है!"],
   "cite": "American Journal of Physics (Klotz, 2015)", "reveal": True},
  {"en": "And you'd stop exactly at the other surface... then fall back again, swinging up and down forever like a pendulum, if nothing stopped you!",
   "units": ["[curious] और दूसरी सतह पे पहुँचकर तुम रुकोगे... फिर वापस गिरोगे!", "[playfully] अगर कुछ ना रोके, तो झूले की तरह, हमेशा ऊपर-नीचे!"],
   "cite": "American Journal of Physics · Wikipedia (Gravity train)"},
  {"en": "Of course, the Earth's hot core makes this impossible. But on paper... 38 minutes to the other side of the world!",
   "units": ["[serious] बेशक, धरती का गरम केंद्र, ये नामुमकिन बना देता है.", "[excited] पर काग़ज़ पे... दुनिया के दूसरे छोर तक, अड़तीस मिनट!"]},
  {"cta": True}],
 claims=[
  {"claim": "The gravity tunnel is a classic thought experiment (no air resistance, straight tunnel through the centre)", "ref": "American Journal of Physics (Klotz, 2015); Wikipedia", "sources": ["https://arxiv.org/pdf/1308.1342", "https://en.wikipedia.org/wiki/Gravity_train"]},
  {"claim": "A uniform-density Earth gives simple harmonic motion and a ~42-minute fall; using the real Earth's density profile (PREM) gives ~38 minutes", "ref": "American Journal of Physics (Klotz, 2015)", "sources": ["https://arxiv.org/pdf/1308.1342"]},
  {"claim": "Without losses, the faller would oscillate back and forth indefinitely", "ref": "American Journal of Physics; Wikipedia (Gravity train)", "sources": ["https://arxiv.org/pdf/1308.1342", "https://en.wikipedia.org/wiki/Gravity_train"]}],
 research="""# R103 · Agar dharti ke aar-paar surang khod ke koodo toh? (Agar Aisa Ho Toh?)

Researched 2 Dec 2026 by web search (result text read). Plan note said "~42 min"; the 2015 paper refines this to ~38 min for the real Earth, so the reel leads with 38 and mentions 42 as the textbook answer.

| # | Claim | Sources |
|---|---|---|
| C1 | Thought experiment (no air, straight tunnel) | https://arxiv.org/pdf/1308.1342 ; Wikipedia (Gravity train) |
| C2 | Uniform density → SHM, 42 min 12 s; PREM → 38 min 11 s | Klotz, Am. J. Phys. 2015 (arXiv 1308.1342) |
| C3 | Oscillates if no losses | Klotz ; Wikipedia |
| C4 | Impossible in practice (hot core) | general |

No photos.
""",
 vis_js="""const VIS = {
  1: { bg: 'space', hero: { emoji: '🌍', anim: 'pulse' }, hero2: { emoji: '⏱️', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'space', hero: { emoji: '🧪', anim: 'bob' }, labels: [{ text: 'KHAYAALI PRAYOG', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['NA HAWA', 'NA GARMI', 'SEEDHI SURANG'], at: 's2', gap: 0.8, y: 380 } },
  3: { bg: 'space', hero: { emoji: '⬇️', anim: 'shake' }, labels: [{ text: 'KENDRA TAK: TEZ!', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '⬆️', at: 's2', anim: 'bob' }, stamp: { text: 'KENDRA KE BAAD: DHEEMA', at: 's2+0.3', y: 560, size: 66 } },
  4: { bg: 'space', hero: { emoji: '📚', anim: 'bob' }, big: { text: '42 MIN?', at: 0.4, until: 's2', y: 520, size: 110, col: KB.Y, stroke: 10 },
       stamp: { text: 'ASLI DHARTI: ~38 MIN!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🎢', anim: 'bob' }, labels: [{ text: 'UPAR... NEECHE... UPAR...', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'JHOOLE KI TARAH, HAMESHA!', at: 's2+0.3', y: 560, size: 66 } },
  6: { bg: 'space', hero: { emoji: '🔥', anim: 'shake' }, labels: [{ text: 'GARAM KENDRA = NAAMUMKIN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KAAGAZ PE: 38 MINUTE!', at: 's2+0.3', size: 70 } },
  7: { cta: true },
};""",
 avoid=["implying it is possible", "only quoting 42 min (outdated for the real Earth)"],
 verify_note="Thought experiment; 42 min uniform vs ~38 min real Earth (Klotz, Am. J. Phys. 2015); oscillation (Klotz, Wikipedia).",
 caption="Dharti ke aar-paar surang khodkar kood jao, toh karib 38 minute mein doosri taraf nikal aaoge! 🌍⏱️\n\nYeh physics ka mashhoor khayaali prayog hai: na hawa, na garmi, seedhi surang. Gurutvaakarshan kendra tak tezi se kheenchega, phir dheema karega. Puraani kitaabon ka jawaab 42 minute tha, par 2015 ki study (American Journal of Physics) ne dharti ke asli ghanatva se hisaab lagaaya: ~38 minute! Aur kuch na roke toh jhoole ki tarah hamesha upar-neeche!\n\nSources: American Journal of Physics (Klotz, 2015), Wikipedia (Gravity train).\n\nComment karo: dharti ke us paar kaunsa desh hai, pata hai? 👇",
 yt_title="Dharti Ke Aar-Paar Koodo Toh 38 Minute Mein Paar! 🌍 | Kya Baat Facts #Shorts",
 comment="Us paar kaunsa desh? 👇",
 tags=["#KyaBaatFacts", "#AgarAisaHoToh", "#Physics", "#Gravity", "#WhatIf", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "DHARTI KE AAR-PAAR KOODO?", "stamp": "38 MINUTE MEIN PAAR!", "line": "The gravity tunnel thought experiment", "badge": "AGAR AISA HO TOH?", "art_shift": 0},
 score_prompt="Thrilling, falling-sensation underscore: a rising-then-falling synth sweep, whooshing wind turning to silence, a pendulum-like swinging rhythm, a big 'aha' lift at the 'real Earth: about 38 minutes' reveal around 30 seconds, playful oscillating motif for the loop. No vocals.",
 hooks=[{"hi": "[excited] धरती के आर-पार कूदो, तो अड़तीस मिनट में दूसरी तरफ़!", "en": "Jump through the Earth: 38 minutes to the other side!", "card": ["DHARTI KE AAR-PAAR KOODO?", "38 MINUTE MEIN PAAR!"]},
        {"hi": "[curious] धरती के बीच से सुरंग खोदकर कूदें, तो क्या होगा?", "en": "What if you jumped into a tunnel through Earth?", "card": ["SURANG MEIN KOODE?", "PHIR KYA?"]}])
