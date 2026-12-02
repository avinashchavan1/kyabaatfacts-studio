import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R089", title="Agar tum bina spacesuit ke space mein chale jao toh?", category="Agar Aisa Ho Toh?",
 shots=[
  {"en": "In films, a person in space without a suit explodes! The truth? You wouldn't explode... but you'd have just seconds.",
   "units": ["[excited] फ़िल्मों में, बिना स्पेससूट के इंसान फट जाता है!", "[curious] सच? तुम फटोगे नहीं... पर तुम्हारे पास बस कुछ सेकंड होंगे."],
   "card": [["BINA SPACESUIT SPACE MEIN?", None], ["FATOGE NAHI... PAR!", "#FF4B3E"]]},
  {"en": "Space is a vacuum: there's no air at all. Without oxygen, your blood can't reach the brain with any.",
   "units": ["[curious] स्पेस में बिल्कुल हवा नहीं, वहाँ वैक्यूम है.", "[serious] ऑक्सीजन के बिना, दिमाग़ तक ऑक्सीजन वाला ख़ून पहुँच ही नहीं पाता."],
   "cite": "Live Science · Scientific American"},
  {"en": "Within about 10 to 15 seconds, you'd pass out.",
   "units": ["[serious] करीब दस से पंद्रह सेकंड में...", "[amazed] तुम बेहोश हो जाओगे!"],
   "cite": "Scientific American · Live Science"},
  {"en": "And no, you wouldn't explode. Your skin is strong enough. Your body would swell up, but it wouldn't burst! Kya baat hai!",
   "units": ["[curious] और नहीं, तुम फटोगे नहीं. तुम्हारी खाल इतनी मज़बूत है.", "[amazed] शरीर फूल जाएगा, पर फटेगा नहीं!", "क्या बात है!"],
   "cite": "Live Science · NASA technical report (Roth, 1968)", "reveal": True},
  {"en": "In the 1960s, NASA engineer Jim LeBlanc's suit lost pressure in a vacuum chamber. He passed out... but air was restored in about 30 seconds, and he recovered!",
   "units": ["[curious] उन्नीस सौ साठ के दशक में, NASA इंजीनियर जिम लेब्लांक का सूट, वैक्यूम चैंबर में हवा खो बैठा. वो बेहोश हो गए...", "[excited] पर करीब तीस सेकंड में हवा वापस आई, और वो ठीक हो गए!"],
   "cite": "Live Science · Space.com · University of Houston"},
  {"en": "So the real danger in space isn't exploding... it's running out of air in seconds!",
   "units": ["[playfully] तो स्पेस में असली ख़तरा फटना नहीं...", "[serious] बल्कि कुछ ही सेकंड में हवा ख़त्म होना है!"]},
  {"cta": True}],
 claims=[
  {"claim": "In a vacuum, without oxygen, deoxygenated blood reaches the brain and a person loses consciousness in roughly 9-15 seconds", "ref": "Scientific American; Live Science", "sources": ["https://scientificamerican.com/article/survival-in-space-unprotected-possible", "https://www.livescience.com/human-body-no-spacesuit"]},
  {"claim": "The body would not explode: water vapour pressure at body temperature can't rupture skin; tissues swell (ebullism)", "ref": "Live Science; NASA technical report (Roth, 1968)", "sources": ["https://www.livescience.com/human-body-no-spacesuit", "https://ntrs.nasa.gov/api/citations/19690003264/downloads/19690003264.pdf"]},
  {"claim": "In a 1960s NASA vacuum-chamber accident (Jim LeBlanc), the suit lost pressure; he lost consciousness and recovered after pressure was restored in about 30 seconds", "ref": "Live Science; Space.com; University of Houston", "sources": ["https://www.livescience.com/human-body-no-spacesuit", "https://www.space.com/30066-what-happens-to-unprotected-body-in-outer-space.html", "https://engines.egr.uh.edu/episode/2691"]}],
 research="""# R089 · Agar tum bina spacesuit ke space mein chale jao toh? (Agar Aisa Ho Toh?)

Researched 2 Dec 2026 by web search (result text read). Plan note: NASA/medical sources only → NASA NTRS (Roth CR-1223, 1968), Scientific American, Live Science, Space.com.

| # | Claim | Sources |
|---|---|---|
| C1 | Unconscious in ~9–15 s ("10-15 seconds") | https://scientificamerican.com/article/survival-in-space-unprotected-possible ; Live Science |
| C2 | No explosion; swelling (ebullism) | Live Science ; https://ntrs.nasa.gov/api/citations/19690003264/downloads/19690003264.pdf |
| C3 | LeBlanc accident (1965/1966: sources differ → "1960s"), ~30 s, recovered | Live Science ; Space.com ; https://engines.egr.uh.edu/episode/2691 |

Skipped: exact maximum survival time, freezing claims, saliva-boiling anecdote (not verified here).
No photos.
""",
 vis_js="""const VIS = {
  1: { bg: 'space', hero: { emoji: '👨‍🚀', anim: 'bob' }, hero2: { emoji: '💥', at: 's2-0.4', anim: 'shake' }, card: true },
  2: { bg: 'space', hero: { emoji: '🫥', anim: 'pulse' }, labels: [{ text: 'SPACE = VACUUM, HAWA NAHI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DIMAAG TAK OXYGEN NAHI!', at: 's2+0.3', y: 560, size: 66 } },
  3: { bg: 'space', hero: { emoji: '⏱️', anim: 'shake' }, counter: { to: 15, unit: 'SECOND', at: 0.4, dur: 1.4, y: 470, until: 's2', col: KB.Y },
       hero2: { emoji: '😵', at: 's2', anim: 'shake' }, stamp: { text: 'BEHOSH!', at: 's2+0.2', y: 560, size: 100 } },
  4: { bg: 'space', hero: { emoji: '🎈', anim: 'pulse' }, labels: [{ text: 'KHAAL MAZBOOT HAI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'FOOLEGA, FATEGA NAHI!', at: 's2+0.3', y: 560, size: 74 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🧪', anim: 'bob' }, labels: [{ text: 'NASA · 1960s · VACUUM CHAMBER', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '~30 SEC MEIN HAWA WAPAS: THEEK!', at: 's2+0.3', y: 560, size: 54 } },
  6: { bg: 'space', hero: { emoji: '🫁', anim: 'pulse' }, labels: [{ text: 'ASLI KHATRA...', at: 0.2, until: 's2' }],
       stamp: { text: 'HAWA KHATAM, SECONDS MEIN!', at: 's2+0.3', size: 62 } },
  7: { cta: true },
};""",
 avoid=["'you'd explode' or 'instantly freeze' film myths", "precise survival-time claims"],
 verify_note="~9–15 s to unconsciousness (SciAm, Live Science); no explosion, ebullism swelling (Live Science, NASA CR-1223); LeBlanc 1960s accident, recovered (Live Science, Space.com, UH).",
 caption="Filmon mein bina spacesuit insaan phat jaata hai! Sach? Tum phatoge nahi, par tumhaare paas bas kuch second honge 👨‍🚀\n\nSpace mein hawa bilkul nahi, toh dimaag tak oxygen nahi pahunchti: ~10-15 second mein behoshi! Par khaal itni mazboot hai ki shareer phoolega, phatega nahi. 1960s mein NASA engineer Jim LeBlanc ka suit vacuum chamber mein hawa kho baitha; woh behosh hue, par ~30 second mein hawa waapas aayi aur woh theek ho gaye!\n\nSources: Scientific American, Live Science, Space.com, NASA technical report (Roth, 1968).\n\nComment karo: kaun si space movie sabse zyaada pasand hai? 👇",
 yt_title="Bina Spacesuit Space Mein Gaye Toh Phatoge? Nahi! 👨‍🚀 | Kya Baat Facts #Shorts",
 comment="Favourite space movie? 👇",
 tags=["#KyaBaatFacts", "#AgarAisaHoToh", "#Space", "#NASA", "#WhatIf", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "BINA SPACESUIT SPACE MEIN?", "stamp": "FATOGE NAHI... PAR!", "line": "What really happens without a spacesuit", "badge": "AGAR AISA HO TOH?", "art_shift": 0},
 score_prompt="Tense, cinematic space-thriller underscore: an eerie silent-vacuum drone, a heartbeat pulse and a ticking countdown, rising dread, a sudden myth-busting release at the 'you wouldn't explode' reveal around 30 seconds, then a hopeful rescue swell and a sober close for the loop. No vocals.",
 hooks=[{"hi": "[excited] बिना स्पेससूट के स्पेस में गए, तो फटोगे? नहीं!", "en": "Space without a suit: you won't explode!", "card": ["BINA SPACESUIT SPACE MEIN?", "FATOGE NAHI... PAR!"]},
        {"hi": "[serious] स्पेस में बिना सूट, तुम्हारे पास बस पंद्रह सेकंड हैं!", "en": "Without a suit in space, you have 15 seconds!", "card": ["SPACE MEIN BINA SUIT", "SIRF 15 SECOND!"]}])
