import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R137", title="Barren Island: India ka ikloota active jwalamukhi", category="Desh Ke Ajoobe",
 shots=[
  {"en": "India has an active volcano! It's on an island in the Andaman Sea, and it's still erupting.",
   "units": ["[excited] भारत में एक ज़िंदा ज्वालामुखी है!", "[amazed] अंडमान सागर के एक द्वीप पर, और ये आज भी फटता है!"],
   "card": [["BHAARAT KA", None], ["ZINDA JWAALAAMUKHI!", "#FF4B3E"]]},
  {"en": "It's Barren Island, part of the Andaman and Nicobar Islands. It's described as the only confirmed active volcano in South Asia.",
   "units": ["[curious] ये है, बैरन आइलैंड, अंडमान-निकोबार द्वीपों का हिस्सा.", "[excited] इसे दक्षिण एशिया का, अकेला पक्का सक्रिय ज्वालामुखी कहा जाता है!"],
   "cite": "Wikipedia · Free Press Journal"},
  {"en": "Its first recorded eruption was in 1787. Then it went quiet for a very long time.",
   "units": ["[curious] इसका पहला दर्ज विस्फोट, सत्रह सौ सत्तासी में हुआ.", "[curious] फिर ये बहुत लंबे समय तक शांत रहा."],
   "cite": "Wikipedia · Nature India"},
  {"en": "Then in 1991, it woke up again, with an eruption lasting about six months! Kya baat hai!",
   "units": ["[curious] फिर उन्नीस सौ इक्यानवे में, ये फिर से जागा...", "[amazed] और विस्फोट, लगभग छह महीने चला!", "क्या बात है!"],
   "cite": "Wikipedia · NASA Earth Observatory", "reveal": True},
  {"en": "Since then it has erupted again and again, including in 2017, 2022, and small eruptions in 2025. No people live on the island.",
   "units": ["[curious] तब से, ये बार-बार फटा है: दो हज़ार सत्रह, दो हज़ार बाईस, और दो हज़ार पच्चीस में छोटे विस्फोट.", "[serious] इस द्वीप पर, कोई इंसान नहीं रहता."],
   "cite": "Wikipedia · The Print · VolcanoDiscovery"},
  {"en": "So India's only active volcano... is quietly smoking in the middle of the sea!",
   "units": ["[playfully] तो भारत का अकेला ज़िंदा ज्वालामुखी...", "[excited] समुंदर के बीच, चुपचाप धुआँ छोड़ रहा है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Barren Island (Andaman and Nicobar Islands) is the only confirmed active volcano in South Asia / the Indian subcontinent", "ref": "Wikipedia; Free Press Journal", "sources": ["https://en.wikipedia.org/wiki/Barren_Island_(Andaman_Islands)", "https://www.freepressjournal.in/lifestyle/active-volcano-in-andaman-nicobar-islands-erupts-twice-in-eight-days-why-it-matters"]},
  {"claim": "First recorded eruption in 1787, followed by a long dormancy", "ref": "Wikipedia; Nature India", "sources": ["https://en.wikipedia.org/wiki/Barren_Island_(Andaman_Islands)", "https://www.nature.com/articles/nindia.2009.131"]},
  {"claim": "Erupted in 1991 for about six months", "ref": "Wikipedia; NASA Earth Observatory", "sources": ["https://en.wikipedia.org/wiki/Barren_Island_(Andaman_Islands)", "https://science.nasa.gov/earth/earth-observatory/eruption-on-barren-island-15448/"]},
  {"claim": "Further eruptions including 2017, 2022 and minor eruptions in September 2025; island uninhabited", "ref": "Wikipedia; The Print; VolcanoDiscovery", "sources": ["https://en.wikipedia.org/wiki/Barren_Island_(Andaman_Islands)", "https://theprint.in/india/minor-volcanic-eruptions-noticed-in-andamans-barren-island/2748550", "https://www.volcanodiscovery.com/barren-island.html"]}],
 research="""# R137 · Barren Island: India ka ikloota active jwalamukhi (Desh Ke Ajoobe)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Only confirmed active volcano in South Asia | Wikipedia ; Free Press Journal |
| C2 | First recorded eruption 1787; long quiet | Wikipedia ; Nature India |
| C3 | 1991, ~6 months | Wikipedia ; NASA Earth Observatory |
| C4 | 2017, 2022, minor Sep 2025; uninhabited | Wikipedia ; The Print ; VolcanoDiscovery |

Skipped: feral goats (not confirmed), distance from Port Blair.
## Proof photo: NASA `sts067-721a-052` (shot 2): Barren Island seen from Space Shuttle Endeavour.
""",
 vis_js="""const VIS = {
  1: { bg: 'ocean', hero: { emoji: '🌋', anim: 'shake' }, card: true },
  2: { bg: 'ocean', proof: { key: 'barren', at: 0.3, len: 's2+1.5', label: 'ASLI · BARREN ISLAND (NASA)', credit: 'NASA · public domain', focus: [0.45, 0.22], zoom: 1.5, notes: [{ x: 0.45, y: 0.14, r: 0.06, at: 1.2, text: 'JWAALAAMUKHI + RAAKH!', tx: 0.55, ty: 0.45 }] },
       hero: { emoji: '🏝️', anim: 'bob' }, stamp: { text: 'DAKSHIN ASIA KA AKELA!', at: 's2+1.5', y: 560, size: 68 } },
  3: { bg: 'ocean', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'PEHLA VISFOT · 1787', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PHIR LAMBI NEEND', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'ocean', hero: { emoji: '🔥', anim: 'shake' }, labels: [{ text: '1991 · PHIR JAAGA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '~6 MAHINE!', at: 's2+0.3', y: 560, size: 110 }, kya: 's3' },
  5: { bg: 'ocean', hero: { emoji: '💨', anim: 'bob' }, labels: [{ text: '2017 · 2022 · 2025', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KOI INSAAN NAHI RAHTA', at: 's2+0.3', y: 560, size: 70 } },
  6: { bg: 'ocean', hero: { emoji: '🌋', anim: 'bob' }, labels: [{ text: 'SAMUNDAR KE BEECH...', at: 0.2, until: 's2' }],
       stamp: { text: 'CHUPCHAAP DHUAAN!', at: 's2+0.3', size: 84 } },
  7: { cta: true },
};""",
 photos={"barren": "proof_barren.jpg"},
 avoid=["feral goats (unverified)", "exact number of eruptions"],
 verify_note="Only confirmed active volcano in South Asia, 1787 first recorded, 1991 six months, 2017/2022/2025 activity, uninhabited (Wikipedia, Nature India, NASA, The Print, VolcanoDiscovery).",
 caption="Bhaarat mein ek zinda jwaalaamukhi hai! Andaman saagar ke ek dweep par, aur yeh aaj bhi phat-ta hai 🌋\n\nBarren Island ko Dakshin Asia ka akela pakka sakriya jwaalaamukhi kaha jaata hai. Pehla darj visphot 1787 mein hua, phir lambi neend. 1991 mein yeh phir jaaga aur visphot lagbhag 6 mahine chala! Tab se 2017, 2022 aur 2025 mein bhi activity hui. Is dweep par koi insaan nahi rehta.\n\nSources: Wikipedia, Nature India, NASA Earth Observatory, The Print, VolcanoDiscovery.\n\nComment karo: tum yeh jwaalaamukhi dekhna chahoge? 👇",
 yt_title="Bhaarat Ka Zinda Jwaalaamukhi! Barren Island 🌋 | Kya Baat Facts #Shorts",
 comment="Dekhna chahoge? 👇",
 tags=["#KyaBaatFacts", "#DeshKeAjoobe", "#BarrenIsland", "#Andaman", "#Volcano", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "BHAARAT KA", "stamp": "ZINDA JWAALAAMUKHI!", "line": "Barren Island, Andaman", "badge": "DESH KE AJOOBE", "art_shift": 0},
 score_prompt="Volcanic island underscore: deep rumbling bass, crackling fire textures, ocean waves and tribal-style drums, smouldering tension under the setup, an explosive powerful lift at the '1991 six-month eruption' reveal around 25 seconds, brooding then energetic for the loop. No vocals.",
 hooks=[{"hi": "[excited] भारत में एक ज़िंदा ज्वालामुखी है, जो आज भी फटता है!", "en": "India has an active volcano!", "card": ["BHAARAT KA", "ZINDA JWAALAAMUKHI!"]},
        {"hi": "[curious] अंडमान का एक द्वीप, जहाँ कोई नहीं रहता, पर आग निकलती है!", "en": "An uninhabited Andaman island that breathes fire!", "card": ["ANDAMAN KA DWEEP", "AAG UGALTA HAI!"]}])
