import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R099", title="Chand pe footprints hazaaron saal tak rahenge - kyun?", category="Antriksh",
 shots=[
  {"en": "The footprints astronauts left on the Moon in 1969... are probably still there today!",
   "units": ["[excited] अंतरिक्ष यात्रियों ने उन्नीस सौ उनहत्तर में चाँद पे जो पैरों के निशान छोड़े...", "[amazed] वो शायद आज भी वैसे के वैसे हैं!"],
   "card": [["CHAAND PE PAIRON KE NISHAAN", None], ["AAJ BHI WAHIN!", "#FF4B3E"]]},
  {"en": "On Earth, wind and rain wipe footprints away in days. But the Moon has no air... so no wind, no rain!",
   "units": ["[curious] धरती पे हवा और बारिश, निशान कुछ ही दिनों में मिटा देते हैं.", "[playfully] पर चाँद पे हवा ही नहीं... तो ना आँधी, ना बारिश!"],
   "cite": "Space.com · NBC News"},
  {"en": "Scientists used to think the prints would last millions of years. But in 2016, NASA's Lunar Reconnaissance Orbiter found far more tiny meteoroids hitting the Moon than expected.",
   "units": ["[curious] पहले वैज्ञानिक सोचते थे, ये निशान लाखों साल रहेंगे.", "[serious] पर दो हज़ार सोलह में, NASA के LRO यान ने पाया, चाँद पे छोटे-छोटे उल्कापिंड, उम्मीद से कहीं ज़्यादा गिरते हैं."],
   "cite": "NASA (LRO, 2016)"},
  {"en": "Those tiny hits slowly churn the dust. NASA's estimate now: the Apollo footprints will fade in tens of thousands of years! Kya baat hai!",
   "units": ["[curious] ये छोटी-छोटी टक्करें, धूल को धीरे-धीरे उलटती-पलटती हैं.", "[amazed] अब NASA का अंदाज़ा: अपोलो के निशान, दसियों हज़ार साल में मिटेंगे!", "क्या बात है!"],
   "cite": "NASA (LRO, 2016) · Big Think", "reveal": True},
  {"en": "Still, that's far longer than all of human history with writing! Those footprints will outlast us for a very long time.",
   "units": ["[curious] फिर भी, ये लिखे हुए इंसानी इतिहास से भी कहीं लंबा समय है!", "[excited] ये निशान, बहुत लंबे वक़्त तक रहेंगे!"],
   "cite": "NASA · Big Think"},
  {"en": "So the first human footprints on the Moon... are still waiting there!",
   "units": ["[playfully] तो चाँद पे इंसान के पहले क़दम...", "[excited] आज भी वहीं इंतज़ार कर रहे हैं!"]},
  {"cta": True}],
 claims=[
  {"claim": "The Moon has no atmosphere, so no wind or water erosion", "ref": "Space.com; NBC News", "sources": ["https://www.space.com/12846-apollo-moon-landing-sites-flags-footprints.html", "https://www.nbcnews.com/id/wbna44429642"]},
  {"claim": "Older estimates said the footprints would last millions of years; a 2016 LRO study found more small impacts than predicted", "ref": "NASA (LRO, 2016)", "sources": ["https://www.nasa.gov/news-release/earths-moon-hit-by-surprising-number-of-meteoroids", "https://www.nasa.gov/press-release/goddard/2016/lro-lunar-cratering"]},
  {"claim": "Impact churning means the Apollo tracks will be gone in tens of thousands of years rather than millions (Mark Robinson, LRO camera PI)", "ref": "NASA (LRO, 2016); Big Think", "sources": ["https://www.nasa.gov/news-release/earths-moon-hit-by-surprising-number-of-meteoroids", "https://bigthink.com/starts-with-a-bang/astronaut-footprints-disappearing-moon/"]}],
 research="""# R099 · Chand pe footprints hazaaron saal tak rahenge - kyun? (Antriksh)

Researched 2 Dec 2026 by web search (result text read). Title corrected from "laakhon saal" (old estimate) to "hazaaron saal" per NASA 2016.

| # | Claim | Sources |
|---|---|---|
| C1 | No air → no wind/water erosion | Space.com ; NBC News |
| C2 | Old estimate millions of years; LRO 2016: more small impacts | https://www.nasa.gov/news-release/earths-moon-hit-by-surprising-number-of-meteoroids |
| C3 | Tracks gone in tens of thousands of years (Robinson) | NASA ; Big Think |
| C4 | Longer than written history (~5,000 years) | general knowledge, framed loosely |

## Proof photo (NASA, public domain): `boot` (shot 2): Buzz Aldrin's bootprint, Apollo 11, AS11-40-5878.
""",
 vis_js="""const VIS = {
  1: { bg: 'space', hero: { emoji: '👣', anim: 'pulse' }, hero2: { emoji: '🌕', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'space', proof: { key: 'boot', at: 0.3, len: 's2+1.2', label: 'ASLI · APOLLO 11 KA NISHAAN, 1969', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🌬️', anim: 'shake' }, stamp: { text: 'NA AANDHI, NA BAARISH!', at: 's2+1.3', y: 560, size: 70 } },
  3: { bg: 'space', hero: { emoji: '☄️', anim: 'fly' }, labels: [{ text: 'PEHLE SOCHA: LAAKHON SAAL', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NASA 2016: ZYAADA ULKAAPIND!', at: 's2+0.3', y: 560, size: 60 } },
  4: { bg: 'space', hero: { emoji: '⏳', anim: 'pulse' }, labels: [{ text: 'DHOOL ULAT-PALAT', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: 'DASIYON HAZAAR SAAL', at: 's2', y: 540, size: 76, col: KB.Y, stroke: 10 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'LIKHE ITIHAAS SE BHI LAMBA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'BAHUT LAMBE WAQT TAK!', at: 's2+0.3', y: 560, size: 74 } },
  6: { bg: 'space', hero: { emoji: '👣', anim: 'pulse' }, labels: [{ text: 'INSAAN KE PEHLE KADAM...', at: 0.2, until: 's2' }],
       stamp: { text: 'AAJ BHI WAHIN!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"boot": "proof_boot.jpg"},
 avoid=["'millions of years' as the current estimate", "flags (they've likely bleached; different topic)"],
 verify_note="No erosion (Space.com, NBC); 2016 LRO: more impacts → tens of thousands of years (NASA, Big Think).",
 caption="1969 mein chaand pe chhode gaye pairon ke nishaan shaayad aaj bhi waise ke waise hain! 👣🌕\n\nDharti pe hawa aur baarish nishaan kuch dinon mein mita dete hain, par chaand pe hawa hi nahi! Pehle vaigyanik sochte the yeh laakhon saal rahenge. Par 2016 mein NASA ke LRO yaan ne paaya ki chaand pe chhote ulkaapind ummeed se kahin zyaada girte hain, toh ab andaaza: dasiyon hazaar saal! Phir bhi likhe insaani itihaas se kahin lamba.\n\nSources: NASA (LRO), Space.com, NBC News, Big Think.\nPhoto: NASA (public domain).\n\nComment karo: tum chaand pe jaana chahoge? 👇",
 yt_title="Chaand Pe Pairon Ke Nishaan Aaj Bhi Wahin Hain! 👣 | Kya Baat Facts #Shorts",
 comment="Chaand pe jaoge? 👇",
 tags=["#KyaBaatFacts", "#Antriksh", "#Moon", "#Apollo11", "#NASA", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "CHAAND PE NISHAAN", "stamp": "AAJ BHI WAHIN!", "line": "Why Moon footprints last so long", "badge": "ANTRIKSH", "art_shift": 0},
 score_prompt="Quiet, awe-filled lunar underscore: silent-space pads, a soft heartbeat-like pulse and gentle piano, a sense of stillness, a wondrous swell at the 'tens of thousands of years' reveal around 30 seconds, reflective for the loop. No vocals.",
 hooks=[{"hi": "[excited] चाँद पे उन्नीस सौ उनहत्तर के पैरों के निशान, शायद आज भी वहीं हैं!", "en": "1969's Moon footprints are probably still there!", "card": ["CHAAND PE PAIRON KE NISHAAN", "AAJ BHI WAHIN!"]},
        {"hi": "[curious] चाँद पे निशान मिटते क्यों नहीं?", "en": "Why don't footprints fade on the Moon?", "card": ["CHAAND PE NISHAAN", "MITTE KYUN NAHI?"]}])
