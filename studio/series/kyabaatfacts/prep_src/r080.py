import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R080", title="Machhar kuch logon ko zyada kyun kaatte hain?", category="Aisa Kyun?",
 shots=[
  {"en": "Do mosquitoes bite you more than everyone else? You're not imagining it... your skin's smell might be the reason!",
   "units": ["[excited] मच्छर तुम्हें बाक़ी सबसे ज़्यादा काटते हैं? ये तुम्हारा वहम नहीं...", "[amazed] वजह हो सकती है, तुम्हारी खाल की ख़ुशबू!"],
   "card": [["MACHHAR TUMHE HI KYUN?", None], ["KHAAL KI KHUSHBOO!", "#FF4B3E"]]},
  {"en": "In 2022, scientists at Rockefeller University tested how strongly mosquitoes were drawn to different people's skin odour.",
   "units": ["[curious] दो हज़ार बाईस में, रॉकफ़ेलर यूनिवर्सिटी के वैज्ञानिकों ने टेस्ट किया...", "[playfully] कि मच्छर, अलग-अलग लोगों की खाल की गंध की तरफ़ कितना खिंचते हैं."],
   "cite": "Rockefeller University · Cell (2022)"},
  {"en": "The most 'mosquito-magnet' people had much higher levels of carboxylic acids on their skin.",
   "units": ["[curious] जो लोग सबसे बड़े 'मच्छर मैग्नेट' थे...", "[excited] उनकी खाल पे, कार्बॉक्सिलिक एसिड नाम की चीज़ें, बहुत ज़्यादा थीं!"],
   "cite": "Cell (De Obaldia et al., 2022) · NIH"},
  {"en": "And the twist: these differences stayed the same for years! If you're a mosquito magnet... you stay one! Kya baat hai!",
   "units": ["[curious] और ट्विस्ट: ये फ़र्क़ सालों तक वैसा ही रहा!", "[amazed] यानी अगर तुम मच्छर मैग्नेट हो... तो हमेशा रहोगे!", "क्या बात है!"],
   "cite": "Cell (2022) · NIH", "reveal": True},
  {"en": "Those acids come from friendly skin bacteria feeding on the skin's natural oil. Scientists say it's a link, not yet proof of cause.",
   "units": ["[curious] ये एसिड बनाते हैं, खाल के अच्छे बैक्टीरिया, जो खाल का नैचुरल तेल खाते हैं.", "[serious] वैज्ञानिक कहते हैं, ये एक रिश्ता है... पक्का कारण अभी साबित नहीं."],
   "cite": "Rockefeller University · NIH"},
  {"en": "So if mosquitoes love you... it's not your fault, it's your skin's chemistry!",
   "units": ["[playfully] तो अगर मच्छर तुमसे प्यार करते हैं...", "[excited] तो तुम्हारी ग़लती नहीं, तुम्हारी खाल की केमिस्ट्री है!"]},
  {"cta": True}],
 claims=[
  {"claim": "A 2022 Cell study (Vosshall lab, Rockefeller University) tested Aedes aegypti attraction to volunteers' skin odour and found exceptionally attractive and unattractive people", "ref": "Rockefeller University; Cell (2022)", "sources": ["https://www.rockefeller.edu/news/33019-why-mosquitoes-bite-some-people-more/", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10069481"]},
  {"claim": "The most attractive people had much higher levels of skin carboxylic acids", "ref": "Cell (De Obaldia et al., 2022); NIH", "sources": ["https://pmc.ncbi.nlm.nih.gov/articles/PMC10069481", "https://nih.gov/news-events/nih-research-matters/skin-compounds-associated-attractiveness-mosquitoes"]},
  {"claim": "Attractiveness differences were stable over several years", "ref": "Cell (2022); NIH", "sources": ["https://pmc.ncbi.nlm.nih.gov/articles/PMC10069481", "https://nih.gov/news-events/nih-research-matters/skin-compounds-associated-attractiveness-mosquitoes"]},
  {"claim": "Skin bacteria produce carboxylic acids from sebum; the study showed association, not causation", "ref": "Rockefeller University; NIH", "sources": ["https://www.rockefeller.edu/news/33019-why-mosquitoes-bite-some-people-more/", "https://nih.gov/news-events/nih-research-matters/skin-compounds-associated-attractiveness-mosquitoes"]}],
 research="""# R080 · Machhar kuch logon ko zyada kyun kaatte hain? (Aisa Kyun?)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | 2022 Cell study, Rockefeller (Vosshall), Aedes aegypti, skin odour | https://www.rockefeller.edu/news/33019-why-mosquitoes-bite-some-people-more/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10069481 |
| C2 | Carboxylic acids enriched in most attractive people | Cell ; https://nih.gov/news-events/nih-research-matters/skin-compounds-associated-attractiveness-mosquitoes |
| C3 | Stable over several years | Cell ; NIH |
| C4 | Bacteria + sebum → acids; association not causation (said aloud) | Rockefeller ; NIH |

Skipped: "100× more attractive" figure, blood-type claims, CO2/heat (not verified in this search).
No photos (mosquito close-ups optional; emojis do the job).
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '🦟', anim: 'shake' }, hero2: { emoji: '👃', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'night', hero: { emoji: '🔬', anim: 'bob' }, labels: [{ text: 'ROCKEFELLER UNIVERSITY · 2022', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KHAAL KI GANDH KA TEST', at: 's2+0.3', y: 560, size: 70 } },
  3: { bg: 'night', hero: { emoji: '🧲', anim: 'shake' }, labels: [{ text: "'MACHHAR MAGNET' LOG", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'CARBOXYLIC ACID ZYAADA!', at: 's2+0.3', y: 560, size: 64 } },
  4: { bg: 'night', hero: { emoji: '📅', anim: 'pulse' }, labels: [{ text: 'SAALON TAK WAISA HI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'MAGNET HO, TOH MAGNET HI!', at: 's2+0.3', y: 560, size: 62 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🦠', anim: 'bob' }, labels: [{ text: 'BACTERIA + KHAAL KA TEL', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'RISHTA HAI, SABOOT ABHI NAHI', at: 's2+0.3', y: 560, size: 58 } },
  6: { bg: 'night', hero: { emoji: '🦟', anim: 'shake' }, labels: [{ text: 'MACHHAR TUMSE PYAAR KARTE?', at: 0.2, until: 's2' }],
       stamp: { text: 'KHAAL KI KEMISTRY!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 avoid=["blood-type claims", "stating carboxylic acids are proven to cause bites", "repellent product advice"],
 verify_note="Rockefeller/Cell 2022: carboxylic acids enriched in attractive people, stable for years, bacterial origin, association not causation (Rockefeller, Cell via PMC, NIH).",
 caption="Machhar tumhe baaki sabse zyada kaatte hain? Yeh vaham nahi, wajah ho sakti hai tumhari khaal ki khushboo! 🦟👃\n\n2022 mein Rockefeller University ki study mein sabse bade 'machhar magnet' logon ki khaal pe carboxylic acids bahut zyada mile. Aur yeh farq saalon tak waisa hi raha! Yeh acids khaal ke achhe bacteria banaate hain. (Vaigyanik kehte hain: yeh rishta hai, pakka kaaran abhi saabit nahi.)\n\nSources: Rockefeller University, Cell (2022), NIH.\n\nComment karo: tum 'machhar magnet' ho? 🙋👇",
 yt_title="Machhar Tumhe Hi Kyun Kaatte Hain? 🦟 | Kya Baat Facts #Shorts",
 comment="Tum machhar magnet ho? 👇",
 tags=["#KyaBaatFacts", "#AisaKyun", "#Mosquito", "#Science", "#Health", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "MACHHAR TUMHE HI KYUN?", "stamp": "KHAAL KI KHUSHBOO!", "line": "Why some people are mosquito magnets", "badge": "AISA KYUN?", "art_shift": 0},
 score_prompt="Buzzy, comedic science underscore: whining synth buzzes, pizzicato strings and lab-bubble blips, a curious investigative groove, a funny bright lift at the 'you stay a mosquito magnet for years' reveal around 30 seconds, playful for the loop. No vocals.",
 hooks=[{"hi": "[excited] मच्छर तुम्हें बाक़ी सबसे ज़्यादा काटते हैं? ये तुम्हारा वहम नहीं!", "en": "Mosquitoes really do bite you more!", "card": ["MACHHAR TUMHE HI KYUN?", "KHAAL KI KHUSHBOO!"]},
        {"hi": "[amazed] अगर तुम मच्छर मैग्नेट हो, तो सालों तक रहोगे!", "en": "Once a mosquito magnet, always one!", "card": ["MACHHAR MAGNET?", "SAALON TAK!"]}])
