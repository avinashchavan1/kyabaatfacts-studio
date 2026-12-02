import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R114", title="Sher ki dhaariyan skin pe bhi hoti hain", category="Jaanwaron Ki Duniya",
 shots=[
  {"en": "If you shaved a tiger, it would still have stripes! They're on its skin too.",
   "units": ["[excited] अगर बाघ के बाल हटा दो, तब भी उस पर धारियाँ दिखेंगी!", "[amazed] क्योंकि धारियाँ, उसकी चमड़ी पर भी होती हैं!"],
   "card": [["BAAGH KI DHAARIYAN", None], ["SKIN PE BHI!", "#FF4B3E"]]},
  {"en": "When vets shave a sedated tiger for treatment, its skin looks almost tattooed: the same striped pattern as the fur.",
   "units": ["[curious] जब डॉक्टर इलाज के लिए, बेहोश बाघ के बाल हटाते हैं...", "[amazed] तो उसकी चमड़ी, जैसे टैटू बनी हो! बिल्कुल फ़र जैसी धारियाँ."],
   "cite": "The Conversation"},
  {"en": "Why? The dark hairs grow from dark-coloured follicles in the skin. You see them through the skin, like a man's stubble shadow.",
   "units": ["[curious] क्यों? काले बाल, चमड़ी में काले रंग की जड़ों से उगते हैं.", "[playfully] वो चमड़ी में से दिखते हैं, जैसे शेव के बाद दाढ़ी की हल्की छाया!"],
   "cite": "National Geographic · The Conversation"},
  {"en": "And no two tigers have the same stripes. They're like fingerprints! Kya baat hai!",
   "units": ["[excited] और किन्हीं दो बाघों की धारियाँ, एक जैसी नहीं होतीं.", "[amazed] बिल्कुल फ़िंगरप्रिंट जैसी!", "क्या बात है!"],
   "cite": "Scientific American", "reveal": True},
  {"en": "Scientists use this to count tigers. Software matched camera-trap photos of tigers in Karnataka's Nagarhole and Bandipur with 95 percent accuracy.",
   "units": ["[curious] वैज्ञानिक इसी से बाघ गिनते हैं.", "[excited] कर्नाटक के नागरहोले और बांदीपुर में, सॉफ़्टवेयर ने कैमरा-ट्रैप फ़ोटो, पंचानवे प्रतिशत सही पहचाने!"],
   "cite": "National Geographic"},
  {"en": "So a tiger's stripes aren't just on its coat... they go skin deep!",
   "units": ["[playfully] तो बाघ की धारियाँ, सिर्फ़ फ़र पर नहीं...", "[excited] चमड़ी तक जाती हैं!"]},
  {"cta": True}],
 claims=[
  {"claim": "A tiger's skin carries the same striped pattern as its fur (seen when vets shave sedated tigers)", "ref": "The Conversation", "sources": ["https://theconversation.com/why-do-tigers-have-stripes-145223"]},
  {"claim": "The skin looks striped because pigmented hair follicles show through it", "ref": "National Geographic; The Conversation", "sources": ["https://www.nationalgeographic.com/news/2017/03/animals-skin-colors-zebras-big-cats/", "https://theconversation.com/why-do-tigers-have-stripes-145223"]},
  {"claim": "Each tiger's stripe pattern is unique, which lets researchers identify individuals in camera-trap photos", "ref": "Scientific American", "sources": ["https://www.scientificamerican.com/blog/expeditions/along-the-tiger-8217-s-trail-it-8217-s-all-in-the-stripes/"]},
  {"claim": "Stripe-matching software correctly matched 95% of same-animal images in tests on tigers in Nagarhole and Bandipur", "ref": "National Geographic", "sources": ["https://www.nationalgeographic.com/science/article/photo-recognition-software-catches-tigers-by-their-stripes"]}],
 research="""# R114 · Sher ki dhaariyan skin pe bhi hoti hain (Jaanwaron Ki Duniya)

Researched 2 Dec 2026 by web search (result text read). Note: the plan says "sher" (colloquially used for tiger too); on screen and in narration we say BAAGH / tiger, which is correct.

| # | Claim | Sources |
|---|---|---|
| C1 | Striped skin seen when shaved | https://theconversation.com/why-do-tigers-have-stripes-145223 |
| C2 | Pigmented follicles show through | NatGeo 2017 ; The Conversation |
| C3 | Unique patterns, camera traps | Scientific American blog |
| C4 | 95% matching, Nagarhole + Bandipur | https://www.nationalgeographic.com/science/article/photo-recognition-software-catches-tigers-by-their-stripes |

## Proof photo: TODO `tiger` (shot 4): a Bengal tiger showing its stripes (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'jungle', hero: { emoji: '🐅', anim: 'shake' }, card: true },
  2: { bg: 'jungle', hero: { emoji: '🩺', anim: 'bob' }, labels: [{ text: 'ILAAJ KE WAQT BAAL HATAAYE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'CHAMDI PE TATTOO JAISA!', at: 's2+0.3', y: 560, size: 66 } },
  3: { bg: 'jungle', hero: { emoji: '🔬', anim: 'bob' }, labels: [{ text: 'KAALI JADEIN = KAALI DHAARI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DAADHI KI CHHAAYA JAISA', at: 's2+0.3', y: 560, size: 66 } },
  4: { bg: 'jungle', proof: { key: 'tiger', at: 0.3, len: 's2+1', label: 'ASLI · BENGAL TIGER', credit: '', focus: [0.5, 0.45], zoom: 1.25 },
       hero: { emoji: '🫆', anim: 'pulse' }, stamp: { text: 'FINGERPRINT JAISI!', at: 's2+1', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'jungle', hero: { emoji: '📷', anim: 'shake' }, labels: [{ text: 'NAGARHOLE · BANDIPUR', at: 0.2, until: 's2+2.5', fill: KB.Y }],
       big: { text: '95% SAHI!', at: 's2+2.5', y: 560, size: 120, col: KB.RED, stroke: 10 } },
  6: { bg: 'jungle', hero: { emoji: '🐅', anim: 'bob' }, labels: [{ text: 'SIRF FUR PE NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'CHAMDI TAK!', at: 's2+0.3', size: 90 } },
  7: { cta: true },
};""",
 photos={"tiger": "proof_tiger.jpg"},
 avoid=["calling a tiger a lion (sher) on screen"],
 verify_note="Striped skin, follicle mechanism, unique stripes, 95% matching in Nagarhole/Bandipur (The Conversation, NatGeo, Scientific American).",
 caption="Agar baagh ke baal hata do, tab bhi us par dhaariyan dikhengi! Kyunki dhaariyan uski chamdi par bhi hoti hain 🐅\n\nJab doctor ilaaj ke liye baagh ke baal hataate hain, chamdi jaise tattoo bani ho! Kaale baal chamdi mein kaali jadon se ugte hain. Aur kinhi do baaghon ki dhaariyan ek jaisi nahi hoti, bilkul fingerprint jaisi. Karnataka (Nagarhole, Bandipur) mein software ne camera-trap photo 95% sahi pehchaane!\n\nSources: The Conversation, National Geographic, Scientific American.\n\nComment karo: tumne baagh jungle mein dekha hai? 👇",
 yt_title="Baagh Ki Dhaariyan Skin Pe Bhi! 🐅 | Kya Baat Facts #Shorts",
 comment="Baagh jungle mein dekha? 👇",
 tags=["#KyaBaatFacts", "#JaanwaronKiDuniya", "#Tiger", "#Wildlife", "#India", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "BAAGH KI DHAARIYAN", "stamp": "SKIN PE BHI!", "line": "Tiger stripes go skin deep", "badge": "JAANWARON KI DUNIYA", "art_shift": 0},
 score_prompt="Wild Indian jungle underscore: deep frame drums, low growling bass, bansuri calls and rustling percussion, prowling tension under the setup, a powerful majestic lift at the 'like fingerprints' reveal around 25 seconds, driving and proud for the loop. No vocals.",
 hooks=[{"hi": "[excited] अगर बाघ के बाल हटा दो, तब भी उस पर धारियाँ दिखेंगी!", "en": "A shaved tiger still has stripes!", "card": ["BAAGH KI DHAARIYAN", "SKIN PE BHI!"]},
        {"hi": "[curious] किन्हीं दो बाघों की धारियाँ, कभी एक जैसी नहीं होतीं!", "en": "No two tigers have the same stripes!", "card": ["BAAGH KI DHAARIYAN", "FINGERPRINT JAISI!"]}])
