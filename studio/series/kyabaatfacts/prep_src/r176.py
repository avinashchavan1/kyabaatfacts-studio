import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R176", title="Agar tumhe achanak Everest ki choti par pahuncha diya jaaye toh?", category="Agar Aisa Ho Toh?",
 shots=[
  {"en": "If you were suddenly dropped on top of Everest, your brain would have only about 2 to 3 minutes of clear thinking! Here's why!",
   "units": ["[excited] अगर तुम्हें अचानक, Everest की चोटी पर पहुँचा दिया जाए...", "[intense] तो तुम्हारे दिमाग़ के पास, साफ़ सोचने के लिए, बस दो-तीन मिनट होंगे! जानो क्यों!"],
   "card": [["ACHANAK EVEREST PAR?", None], ["SIRF 2-3 MINUTE KA HOSH!", "#FF4B3E"]]},
  {"en": "Everest is 8,849 metres high. Up there the air is so thin that the oxygen pressure is less than a third of what it is at sea level!",
   "units": ["[curious] Everest की ऊँचाई है, क़रीब आठ हज़ार आठ सौ उनचास मीटर.", "[serious] वहाँ हवा इतनी पतली है, कि oxygen का दबाव, समुंदर किनारे के, एक तिहाई से भी कम है!"],
   "cite": "Wikipedia (Mount Everest · Death zone)"},
  {"en": "Aviation medicine tables say that at about this height, a person who arrives without getting used to it has only about two and a half to three minutes of useful consciousness! Kya baat hai!",
   "units": ["[curious] Aviation medicine की tables के मुताबिक़, क़रीब इतनी ऊँचाई पर, बिना आदत के पहुँचे इंसान के पास...", "[amazed] होश में, सही फ़ैसले लेने के लिए, सिर्फ़ क़रीब ढाई से तीन मिनट होते हैं!", "क्या बात है!"],
   "cite": "Wikipedia (Time of useful consciousness)", "reveal": True},
  {"en": "After that comes confusion, and then you can pass out. So how do climbers make it? Slowly, over weeks! The body makes more red blood cells and the heart beats faster. That's acclimatization.",
   "units": ["[serious] उसके बाद, उलझन, और फिर बेहोशी. [curious] तो climbers कैसे पहुँचते हैं? हफ़्तों में, धीरे-धीरे!", "[excited] शरीर, ज़्यादा red blood cells बनाता है, और दिल तेज़ धड़कता है. इसे कहते हैं, acclimatization."],
   "cite": "Wikipedia (Death zone · Time of useful consciousness)"},
  {"en": "Even then, above 8,000 metres is the Death Zone: stay too long without bottled oxygen and the body starts shutting down.",
   "units": ["[serious] फिर भी, आठ हज़ार मीटर के ऊपर, Death Zone है.", "[serious] वहाँ बिना oxygen cylinder के, ज़्यादा देर रुको, तो शरीर, धीरे-धीरे जवाब देने लगता है."],
   "cite": "Wikipedia (Death zone)"},
  {"en": "So don't reach Everest's top suddenly... climb it slowly, over weeks!",
   "units": ["[playfully] तो Everest की चोटी पर, अचानक नहीं...", "[excited] हफ़्तों में, धीरे-धीरे पहुँचो!"]},
  {"cta": True}],
 claims=[
  {"claim": "Mount Everest's height is 8,848.86 m (2020 Nepal-China survey)", "ref": "Wikipedia (Mount Everest)", "sources": ["https://en.wikipedia.org/wiki/Mount_Everest", "https://en.wikipedia.org/wiki/Death_zone"]},
  {"claim": "The partial pressure of oxygen at Everest's summit (8,849 m) is less than a third of its sea-level value", "ref": "Wikipedia (Death zone)", "sources": ["https://en.wikipedia.org/wiki/Death_zone", "https://en.wikipedia.org/wiki/Mount_Everest"]},
  {"claim": "Time of useful consciousness at 28,000 ft (8,550 m), normal ascent: 2.5 to 3 minutes (aviation physiology table)", "ref": "Wikipedia (Time of useful consciousness)", "sources": ["https://en.wikipedia.org/wiki/Time_of_useful_consciousness", "https://en.wikipedia.org/wiki/Death_zone"]},
  {"claim": "Acclimatization (more red blood cells, faster heartbeat, deeper breathing) takes days or even weeks", "ref": "Wikipedia (Death zone)", "sources": ["https://en.wikipedia.org/wiki/Death_zone", "https://en.wikipedia.org/wiki/Altitude_sickness"]},
  {"claim": "The death zone starts around 8,000 m; an extended stay there without bottled oxygen leads to deterioration of bodily functions and death", "ref": "Wikipedia (Death zone)", "sources": ["https://en.wikipedia.org/wiki/Death_zone", "https://en.wikipedia.org/wiki/Mount_Everest"]}],
 research="""# R176 · Agar tumhe achanak Everest ki choti par pahuncha diya jaaye toh? (Agar Aisa Ho Toh? · medical sources)

Researched 6 Dec 2026. Answered only from published physiology: the aviation-medicine "time of useful consciousness" table and the
death-zone physiology, both read on Wikipedia (curl). Medical sites (NIH, Cleveland Clinic) are blocked by this session's network.

| # | Claim | Sources | Checked |
|---|---|---|---|
| C1 | Everest 8,848.86 m (2020) | https://en.wikipedia.org/wiki/Mount_Everest | page read |
| C2 | Summit PO2 < 1/3 of sea level (base camp ~1/2) | https://en.wikipedia.org/wiki/Death_zone | page read |
| C3 | TUC at 28,000 ft / 8,550 m (normal ascent): 2.5-3 min; 30,000 ft: 1-2 min | https://en.wikipedia.org/wiki/Time_of_useful_consciousness | page read |
| C4 | Acclimatization: more red cells, faster heart, deeper breathing; takes days or weeks | Wikipedia Death zone | page read |
| C5 | Death zone ~8,000 m; extended stay without bottled oxygen → deterioration and death | Wikipedia Death zone | page read |

Framing: "kareeb" (the table's 28,000 ft row is just below the summit's 29,032 ft, so the real figure at the top is likely a bit shorter);
the reel says "useful consciousness / sahi faisle", then "uljhan, phir behoshi", not instant death. TUC varies by person (fitness, exertion).
Skipped: summit temperatures, Messner/Habeler no-oxygen ascent (year not confirmed on the page read), HAPE/HACE details.
## Proof photo: Commons "Panoramique mont Everest.jpg" (Fabien1309, public domain), shot 2, cropped: Everest's dark summit pyramid with Nuptse.
""",
 vis_js="""const VIS = {
  1: { bg: 'sky', hero: { emoji: '🏔️', anim: 'bob' }, hero2: { emoji: '⏱️', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'sky', proof: { key: 'everest', at: 0.3, len: 's2+1.0', label: 'ASLI · MOUNT EVEREST', credit: 'Fabien1309 · Wikimedia · Public domain', focus: [0.49, 0.3], zoom: 1.5, notes: [{ x: 0.49, y: 0.16, r: 0.08, at: 1.2, text: 'YE HAI CHOTI · 8,849 m', tx: 0.42, ty: 0.75 }] },
       hero: { emoji: '🫁', anim: 'pulse' }, stamp: { text: 'OXYGEN DABAAV < 1/3!', at: 's2+1.1', y: 560, size: 76 } },
  3: { bg: 'night', hero: { emoji: '🧠', anim: 'pulse' }, labels: [{ text: 'TIME OF USEFUL CONSCIOUSNESS', at: 0.2, until: 's2', fill: KB.W, size: 46 }],
       big: { text: '~2.5 - 3 MINUTE!', at: 's2+0.2', y: 725, size: 84, col: KB.Y, stroke: 12 },
       stamp: { text: 'BAS ITNA HOSH!', at: 's2+1.4', y: 500, size: 72 }, kya: 's3' },
  4: { bg: 'sky', hero: { emoji: '😵‍💫', anim: 'shake' }, hero2: { emoji: '🧗', at: 's2', anim: 'bob' }, labels: [{ text: 'ULJHAN... PHIR BEHOSHI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'HAFTON KI ACCLIMATIZATION', at: 's2+0.3', y: 560, size: 64 } },
  5: { bg: 'night', hero: { emoji: '☠️', anim: 'pulse' }, hero2: { emoji: '🫁', at: 's2', anim: 'pulse' }, labels: [{ text: '8,000 m KE UPAR', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'DEATH ZONE!', at: 's2', y: 560, size: 100 } },
  6: { bg: 'sky', hero: { emoji: '🏔️', anim: 'bob' }, hero2: { emoji: '🐢', at: 's2', anim: 'bob' }, labels: [{ text: 'ACHANAK NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'DHEERE-DHEERE PAHUNCHO!', at: 's2+0.3', size: 74 } },
  7: { cta: true },
};""",
 photos={"everest": "proof_everest.jpg"},
 media=[{"file": "src/proof_everest.jpg", "what": "Mount Everest's summit pyramid with Nuptse, from the Khumbu side (cropped)", "source": "https://commons.wikimedia.org/w/index.php?curid=432756", "license": "Public domain", "credit": "Fabien1309 / Wikimedia Commons", "shot": 2}],
 avoid=["'you'd die instantly'", "exact seconds as if precise for everyone", "advice to climb without oxygen"],
 verify_note="Everest 8,848.86 m; summit oxygen pressure < 1/3 of sea level; TUC 2.5-3 min at 28,000 ft; acclimatization takes days-weeks; death zone above 8,000 m (Wikipedia: Mount Everest, Death zone, Time of useful consciousness).",
 caption="Agar tumhe achanak Everest ki choti par pahuncha diya jaaye, toh saaf sochne ke liye bas 2-3 minute! 🏔️\n\nEverest kareeb 8,849 metre ooncha hai, aur wahaan oxygen ka dabaav samundar kinaare ke ek tihaai se bhi kam hai. Aviation medicine ki tables ke mutaabik itni oonchaai par bina aadat ke pahunche insaan ke paas sirf kareeb 2.5 se 3 minute ka 'useful consciousness' hota hai, phir uljhan aur behoshi. Climbers hafton mein dheere-dheere acclimatize hote hain, aur 8,000 m ke upar Death Zone hai.\n\nSources: Wikipedia (Mount Everest, Death zone, Time of useful consciousness).\nPhoto: Fabien1309, public domain, Wikimedia Commons.\n\nComment karo: tum Everest chadhna chahoge? 👇",
 yt_title="Achanak Everest Ki Choti Par Pahunch Gaye Toh? 🏔️ | Kya Baat Facts #Shorts",
 comment="Tum Everest chadhna chahoge? 👇",
 tags=["#KyaBaatFacts", "#AgarAisaHoToh", "#Everest", "#Science", "#WhatIf", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "ACHANAK EVEREST PAR?", "stamp": "SIRF 2-3 MINUTE KA HOSH!", "line": "What science says", "badge": "AGAR AISA HO TOH?", "art_shift": 0},
 score_prompt="High-altitude thriller underscore: howling wind, thin icy pads and a ticking clock under the setup, tense breathless pulses as the oxygen drops, a dramatic stark hit at the 'only two and a half to three minutes' reveal around 25 seconds, a determined climbing rhythm for the acclimatization part, then an adventurous uplifting groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] अगर तुम्हें अचानक, Everest की चोटी पर पहुँचा दिया जाए, तो बस दो-तीन मिनट का होश!", "en": "Dropped on Everest? 2-3 minutes of clear thinking!", "card": ["ACHANAK EVEREST PAR?", "SIRF 2-3 MINUTE KA HOSH!"]},
        {"hi": "[curious] Everest की चोटी पर, oxygen, एक तिहाई से भी कम!", "en": "Less than a third of the oxygen on Everest!", "card": ["EVEREST PAR OXYGEN", "1/3 SE BHI KAM!"]}])
