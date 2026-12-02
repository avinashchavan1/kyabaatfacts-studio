import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R132", title="Tumhara dil roz lagbhag 1 lakh baar dhadakta hai", category="Sharir Ka Sach",
 shots=[
  {"en": "Your heart beats about 100,000 times every single day, without you ever telling it to!",
   "units": ["[excited] तुम्हारा दिल, हर दिन लगभग एक लाख बार धड़कता है!", "[amazed] और तुम्हें उसे कहना भी नहीं पड़ता!"],
   "card": [["TUMHAARA DIL", None], ["ROZ ~1 LAAKH BAAR!", "#FF4B3E"]]},
  {"en": "A resting adult heart beats about 60 to 100 times a minute. At around 72 a minute, that adds up to roughly 100,000 beats a day.",
   "units": ["[curious] आराम में, बड़ों का दिल, एक मिनट में साठ से सौ बार धड़कता है.", "[excited] लगभग बहत्तर प्रति मिनट से, दिन भर में, क़रीब एक लाख धड़कनें!"],
   "cite": "Live Science · Cleveland Clinic"},
  {"en": "And every day, it pumps around 7,000 litres of blood around your body!",
   "units": ["[amazed] और हर दिन, ये लगभग सात हज़ार लीटर ख़ून, पूरे शरीर में पंप करता है!"],
   "cite": "Cleveland Clinic · Inova"},
  {"en": "Over a lifetime, that's more than 2.5 billion heartbeats! Kya baat hai!",
   "units": ["[curious] पूरी ज़िंदगी में...", "[amazed] ये ढाई सौ करोड़ से भी ज़्यादा धड़कनें!", "क्या बात है!"],
   "cite": "Cleveland Clinic · Guthrie", "reveal": True},
  {"en": "That's a muscle that never takes a holiday. So exercise, good food and good sleep help keep it strong.",
   "units": ["[curious] एक ऐसी मांसपेशी, जो कभी छुट्टी नहीं लेती.", "[playfully] तो कसरत, अच्छा खाना, और अच्छी नींद, इसे मज़बूत रखते हैं!"],
   "cite": "Cleveland Clinic"},
  {"en": "So while you watched this reel... your heart beat dozens of times!",
   "units": ["[playfully] तो ये रील देखते-देखते...", "[excited] तुम्हारा दिल, दर्जनों बार धड़क गया!"]},
  {"cta": True}],
 claims=[
  {"claim": "Adult resting heart rate is 60-100 bpm; the heart beats about 100,000 times a day (~72 bpm average)", "ref": "Live Science; Cleveland Clinic", "sources": ["https://www.livescience.com/34655-human-heart.html", "https://health.clevelandclinic.org/facts-about-the-heart"]},
  {"claim": "It pumps roughly 1.5 gallons (5.7 L) a minute, about 2,000 gallons (~7,000+ litres) a day", "ref": "Cleveland Clinic; Inova", "sources": ["https://health.clevelandclinic.org/facts-about-the-heart", "https://WWW.INOVA.ORG/sites/default/files/Services/ihvi/pdfs/fast-facts-about-the-heart.pdf"]},
  {"claim": "Over a lifetime, more than 2.5 billion beats", "ref": "Cleveland Clinic; Guthrie", "sources": ["https://health.clevelandclinic.org/facts-about-the-heart", "https://www.guthrie.org/blog/10-interesting-facts-about-heart-you-may-not-know"]},
  {"claim": "Exercise, diet and sleep support heart health", "ref": "Cleveland Clinic", "sources": ["https://health.clevelandclinic.org/facts-about-the-heart"]}],
 research="""# R132 · Tumhara dil roz lagbhag 1 lakh baar dhadakta hai (Sharir Ka Sach)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | 60–100 bpm; ~100,000/day (~72 bpm) | Live Science ; Cleveland Clinic |
| C2 | ~5.7 L/min ≈ 7,000+ L/day (Inova: ~7,200 L) | Cleveland Clinic ; Inova |
| C3 | >2.5 billion lifetime beats (Cleveland: 2.6 bn) | Cleveland Clinic ; Guthrie |
| C4 | Lifestyle supports heart | Cleveland Clinic |

Loop line says "dozens" (a ~50 s reel at ~72 bpm ≈ 60 beats).
## Proof photo: none; drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '❤️', anim: 'pulse' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '💓', anim: 'pulse' }, labels: [{ text: '60–100 / MINUTE', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { from: 0, to: 100000, at: 's2+0.3', dur: 1.6, y: 560, col: KB.RED, size: 120 } },
  3: { bg: 'yellow', hero: { emoji: '🩸', anim: 'shake' }, big: { text: '~7,000 LITRE / DIN', at: 0.6, y: 560, size: 90, col: KB.RED, stroke: 10 } },
  4: { bg: 'yellow', hero: { emoji: '⏳', anim: 'bob' }, labels: [{ text: 'POORI ZINDAGI', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '250 CRORE+!', at: 's2+0.2', y: 560, size: 120, col: KB.RED, stroke: 10 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '💪', anim: 'shake' }, labels: [{ text: 'KABHI CHHUTTI NAHI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KASRAT · KHAANA · NEEND', at: 's2+0.3', y: 560, size: 66 } },
  6: { bg: 'yellow', hero: { emoji: '❤️', anim: 'pulse' }, labels: [{ text: 'YEH REEL DEKHTE-DEKHTE...', at: 0.2, until: 's2' }],
       stamp: { text: 'DARJANON DHADKANEIN!', at: 's2+0.3', size: 90 } },
  7: { cta: true },
};""",
 photos={}, avoid=["exact lifetime numbers beyond '2.5 billion+'"],
 verify_note="60–100 bpm, ~100,000/day, ~7,000 L/day, >2.5 bn lifetime (Live Science, Cleveland Clinic, Inova, Guthrie).",
 caption="Tumhaara dil har din lagbhag 1 laakh baar dhadakta hai! Aur tumhe use kehna bhi nahi padta ❤️\n\nAaraam mein dil ek minute mein 60–100 baar dhadakta hai. Har din yeh lagbhag 7,000 litre khoon pump karta hai! Poori zindagi mein 250 crore se bhi zyaada dhadkanein. Kasrat, achha khaana aur achhi neend ise mazboot rakhte hain.\n\nSources: Live Science, Cleveland Clinic, Inova, Guthrie.\n\nComment karo: abhi apni dhadkan gino! 👇",
 yt_title="Dil Roz 1 Laakh Baar Dhadakta Hai! ❤️ | Kya Baat Facts #Shorts",
 comment="Apni dhadkan gino! 👇",
 tags=["#KyaBaatFacts", "#SharirKaSach", "#Heart", "#HumanBody", "#Health", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "TUMHAARA DIL", "stamp": "ROZ ~1 LAAKH BAAR!", "line": "Your hardest-working muscle", "badge": "SHARIR KA SACH", "art_shift": 0},
 score_prompt="Heartbeat-driven underscore: a steady kick-drum heartbeat pulse at about 72 bpm, warm pads and a hopeful piano line, building wonder through the numbers, a soaring emotional lift at the '2.5 billion beats' reveal around 25 seconds, energetic and uplifting for the loop. No vocals.",
 hooks=[{"hi": "[excited] तुम्हारा दिल, हर दिन लगभग एक लाख बार धड़कता है!", "en": "Your heart beats ~100,000 times a day!", "card": ["TUMHAARA DIL", "ROZ ~1 LAAKH BAAR!"]},
        {"hi": "[curious] तुम्हारा दिल, रोज़ सात हज़ार लीटर ख़ून पंप करता है!", "en": "Your heart pumps 7,000 litres a day!", "card": ["ROZ 7,000 LITRE", "KHOON PUMP!"]}])
