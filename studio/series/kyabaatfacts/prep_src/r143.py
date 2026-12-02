import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R143", title="Dinosaurs aur insaan saath rehte the?", category="Myth or Fact?", kind="M",
 shots=[
  {"en": "Humans and dinosaurs lived at the same time, like in the movies? No! There's a gap of about 65 million years!",
   "units": ["[excited] इंसान और डायनासोर, फ़िल्मों की तरह, साथ रहते थे? नहीं!", "[amazed] बीच में, लगभग साढ़े छह करोड़ साल का फ़ासला है!"],
   "card": [["DINOSAUR + INSAAN", None], ["SAATH? MYTH!", "#FF4B3E"]]},
  {"en": "The non-bird dinosaurs died out about 66 million years ago, most likely after a giant asteroid hit Earth.",
   "units": ["[curious] पक्षी छोड़कर बाक़ी डायनासोर, लगभग छह करोड़ साठ लाख साल पहले ख़त्म हुए...", "[serious] शायद एक विशाल एस्टेरॉयड के धरती से टकराने के बाद."],
   "cite": "USGS · National Geographic"},
  {"en": "Modern humans appeared only about 300,000 years ago.",
   "units": ["[curious] और आधुनिक इंसान? सिर्फ़ लगभग तीन लाख साल पहले आए."],
   "cite": "Discover Magazine"},
  {"en": "If Earth's whole story since the dinosaurs died were one day, humans would show up only in the last few minutes! Kya baat hai!",
   "units": ["[curious] अगर डायनासोर के जाने से आज तक का समय, एक दिन होता...", "[amazed] तो इंसान, आख़िरी कुछ मिनटों में आते!", "क्या बात है!"],
   "cite": "Calculation: 0.3 / 66 million years × 24 h ≈ 6.5 min", "reveal": True},
  {"en": "But here's a twist: birds are living dinosaurs! And tiny early mammals, our distant ancestors, did live alongside the dinosaurs.",
   "units": ["[excited] पर एक ट्विस्ट: पक्षी, ज़िंदा डायनासोर हैं!", "[curious] और छोटे-छोटे शुरुआती स्तनधारी, यानी हमारे बहुत दूर के पूर्वज, डायनासोर के साथ रहते थे."],
   "cite": "Discover Magazine · Discover Wildlife"},
  {"en": "So you never met a T-rex... but you might see a dinosaur's relative on your balcony every day!",
   "units": ["[playfully] तो तुम टी-रेक्स से कभी नहीं मिले...", "[excited] पर डायनासोर के रिश्तेदार, रोज़ बालकनी पर दिख जाते हैं!"]},
  {"cta": True}],
 claims=[
  {"claim": "Non-avian dinosaurs went extinct about 66 million years ago, most likely after an asteroid impact", "ref": "USGS; National Geographic", "sources": ["https://www.usgs.gov/faqs/when-did-dinosaurs-become-extinct", "https://www.nationalgeographic.com/science/article/dinosaur-extinction"]},
  {"claim": "Modern humans appeared around 300,000 years ago; humans and non-avian dinosaurs never coexisted", "ref": "Discover Magazine", "sources": ["https://www.discovermagazine.com/did-humans-and-dinosaurs-ever-live-together-41491"]},
  {"claim": "Scaled to one day since the extinction, humans appear in the last ~6-7 minutes (300,000 / 66,000,000 × 1,440 min ≈ 6.5)", "ref": "Calculation from the figures above", "sources": ["https://www.usgs.gov/faqs/when-did-dinosaurs-become-extinct", "https://www.discovermagazine.com/did-humans-and-dinosaurs-ever-live-together-41491"]},
  {"claim": "Birds descend from dinosaurs; early mammals (human ancestors) lived alongside dinosaurs", "ref": "Discover Magazine; Discover Wildlife", "sources": ["https://www.discovermagazine.com/did-humans-and-dinosaurs-ever-live-together-41491", "https://www.discoverwildlife.com/dinosaurs/animal-facts/reptiles/facts-about-fifth-mass-extinction"]}],
 research="""# R143 · Dinosaurs aur insaan saath rehte the? (Myth or Fact?)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Non-avian dinosaurs extinct ~66 Ma, asteroid | https://www.usgs.gov/faqs/when-did-dinosaurs-become-extinct ; NatGeo |
| C2 | Humans ~300,000 yrs; no coexistence | Discover Magazine |
| C3 | One-day scale ≈ last 6.5 minutes | Calculation |
| C4 | Birds = dinosaurs; early mammals coexisted | Discover Magazine ; Discover Wildlife |

## Proof photo: none needed; drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'jungle', hero: { emoji: '🦖', anim: 'shake' }, card: true },
  2: { bg: 'jungle', hero: { emoji: '☄️', anim: 'shake' }, labels: [{ text: '~6.6 KAROD SAAL PEHLE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ASTEROID!', at: 's2+0.3', y: 560, size: 110 } },
  3: { bg: 'jungle', hero: { emoji: '🧍', anim: 'bob' }, big: { text: '~3 LAAKH SAAL', at: 0.6, y: 560, size: 110, col: KB.RED, stroke: 10 } },
  4: { bg: 'jungle', hero: { emoji: '🕛', anim: 'pulse' }, labels: [{ text: 'POORA SAMAY = 1 DIN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'INSAAN: AAKHRI ~6 MINUTE!', at: 's2+0.3', y: 560, size: 64 }, kya: 's3' },
  5: { bg: 'jungle', hero: { emoji: '🐦', anim: 'shake' }, labels: [{ text: 'PAKSHI = ZINDA DINOSAUR!', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'HAMAARE POORVAJ BHI THE', at: 's2+0.3', y: 560, size: 66 } },
  6: { bg: 'jungle', hero: { emoji: '🐦', anim: 'bob' }, labels: [{ text: 'T-REX SE MULAAKAAT? NAHI', at: 0.2, until: 's2' }],
       stamp: { text: 'BALCONY PE RISHTEDAAR!', at: 's2+0.3', size: 70 } },
  7: { cta: true },
};""",
 photos={}, avoid=["'humans' ancestors never met dinosaurs'"],
 verify_note="66 Ma extinction (asteroid), humans ~300,000 yrs, one-day scale calculation, birds as dinosaurs, early mammals coexisted (USGS, NatGeo, Discover Magazine, Discover Wildlife).",
 caption="Insaan aur dinosaur filmon ki tarah saath rehte the? Nahi! Beech mein lagbhag 6.5 karod saal ka faasla hai 🦖\n\nPakshi chhodkar baaki dinosaur ~6.6 karod saal pehle khatam hue, shaayad ek vishaal asteroid ke takraane ke baad. Aadhunik insaan sirf ~3 laakh saal pehle aaye. Agar tab se aaj tak ka samay ek din hota, toh insaan aakhri ~6 minute mein aate! Twist: pakshi zinda dinosaur hain, aur hamaare door ke poorvaj (chhote stanadhaari) dinosaur ke saath rehte the.\n\nSources: USGS, National Geographic, Discover Magazine, Discover Wildlife.\n\nComment karo: tumhara favourite dinosaur kaunsa hai? 👇",
 yt_title="Dinosaur Aur Insaan Saath The? 🦖 Myth Busted | Kya Baat Facts #Shorts",
 comment="Favourite dinosaur? 👇",
 tags=["#KyaBaatFacts", "#MythOrFact", "#Dinosaurs", "#Evolution", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "DINOSAUR + INSAAN", "stamp": "SAATH? MYTH!", "line": "A 65-million-year gap", "badge": "MYTH OR FACT?", "art_shift": 0},
 score_prompt="Prehistoric adventure underscore: big tribal drums, deep roaring brass and jungle textures, an asteroid-impact boom, curious ticking-clock motif during the timeline, a wondrous lift at 'humans arrive in the last few minutes' around 25 seconds, playful birdsong-flavoured melody for the loop. No vocals.",
 hooks=[{"hi": "[excited] इंसान और डायनासोर, साथ रहते थे? नहीं!", "en": "Humans and dinosaurs never lived together!", "card": ["DINOSAUR + INSAAN", "SAATH? MYTH!"]},
        {"hi": "[curious] तुम्हारी बालकनी पर, रोज़ एक डायनासोर आता है!", "en": "A dinosaur visits your balcony every day!", "card": ["BALCONY PE", "DINOSAUR!"]}])
