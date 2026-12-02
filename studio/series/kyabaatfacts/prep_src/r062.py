import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R062", title="Barf paani pe kyun tairti hai?", category="Aisa Kyun?",
 shots=[
  {"en": "Almost everything gets heavier when it turns solid... but water does the opposite! That's why ice floats!",
   "units": ["[excited] लगभग हर चीज़ ठोस बनके भारी हो जाती है...", "[amazed] पर पानी उल्टा करता है! इसीलिए बर्फ़ तैरती है!"],
   "card": [["BARF KYUN TAIRTI HAI?", None], ["PAANI ULTA HAI!", "#FF4B3E"]]},
  {"en": "Water molecules hold hands through hydrogen bonds. In liquid water these bonds keep breaking and the molecules stay packed close.",
   "units": ["[curious] पानी के अणु, हाइड्रोजन बॉन्ड से एक-दूसरे का हाथ पकड़ते हैं.", "[playfully] तरल पानी में ये हाथ बार-बार छूटते हैं, और अणु पास-पास भीड़ में रहते हैं."],
   "cite": "Live Science · LibreTexts Chemistry"},
  {"en": "But when water freezes, each molecule locks hands with four others, in an open honeycomb pattern with empty space inside.",
   "units": ["[curious] पर जमते वक़्त, हर अणु चार और अणुओं का हाथ पक्का पकड़ लेता है...", "[amazed] और बनता है एक खुला, मधुमक्खी के छत्ते जैसा जाल, जिसमें बीच में खाली जगह!"],
   "cite": "LibreTexts Chemistry · Penn State"},
  {"en": "So ice is about 9 percent lighter than the same amount of water... and it floats! Kya baat hai!",
   "units": ["[curious] तो बर्फ़, उतने ही पानी से करीब नौ प्रतिशत हल्की होती है...", "[amazed] और तैरने लगती है!", "क्या बात है!"],
   "cite": "Live Science · WorldAtlas", "reveal": True},
  {"en": "That's why lakes freeze from the top, and liquid water stays underneath the ice. Water is actually densest at about 4 degrees!",
   "units": ["[serious] इसीलिए झीलें ऊपर से जमती हैं, और बर्फ़ के नीचे पानी बना रहता है.", "[excited] पानी असल में सबसे भारी होता है, करीब चार डिग्री पे!"],
   "cite": "Live Science · WorldAtlas"},
  {"en": "So next time ice floats in your glass... remember, water is the rebel that breaks the rule!",
   "units": ["[playfully] तो अगली बार गिलास में बर्फ़ तैरती दिखे...", "[excited] याद रखना, पानी वो बाग़ी है जो नियम तोड़ता है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Most substances are denser as solids; water is unusual: ice is less dense than liquid water", "ref": "Live Science", "sources": ["https://www.livescience.com/chemistry/why-does-ice-float"]},
  {"claim": "In ice, hydrogen bonds hold each molecule to four neighbours in an open hexagonal lattice; liquid water's bonds constantly break and re-form, packing molecules closer", "ref": "LibreTexts Chemistry; Penn State", "sources": ["https://chem.libretexts.org/Courses/University_of_North_Texas/UNT%3A_CHEM_1410_-_General_Chemistry_for_Science_Majors_I/Text/08%3A_Properties_of_Organic_Compounds/8.12%3A_Ice_and_Water", "https://courses.ems.psu.edu/matse81/node/2119"]},
  {"claim": "Ice is about 9% less dense than water (~917 vs ~1,000 kg/m³)", "ref": "Live Science; WorldAtlas", "sources": ["https://www.livescience.com/chemistry/why-does-ice-float", "https://www.worldatlas.com/articles/why-does-ice-float.html"]},
  {"claim": "Water is densest at about 4 °C; lakes freeze from the top with liquid water beneath", "ref": "Live Science; WorldAtlas", "sources": ["https://www.livescience.com/chemistry/why-does-ice-float", "https://www.worldatlas.com/articles/why-does-ice-float.html"]}],
 research="""# R062 · Barf paani pe kyun tairti hai? (Aisa Kyun?)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Water is unusual: solid less dense than liquid | https://www.livescience.com/chemistry/why-does-ice-float |
| C2 | Ice: 4 H-bonds, open hexagonal lattice; liquid packs closer | LibreTexts (UNT CHEM 1410 §8.12) ; https://courses.ems.psu.edu/matse81/node/2119 |
| C3 | ~9% less dense (917 vs 1000 kg/m³) | Live Science ; WorldAtlas |
| C4 | Densest ~4 °C; lakes freeze top-down | Live Science ; WorldAtlas |

Skipped: "fish survive because of it" (no source read for that line).

## Proof photo (NASA, public domain): `berg` (shot 4): an iceberg in North Star Bay, Greenland (Operation IceBridge).
""",
 vis_js="""const VIS = {
  1: { bg: 'sea', hero: { emoji: '🧊', anim: 'bob' }, hero2: { emoji: '🙃', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'sea', hero: { emoji: '💧', anim: 'bob' }, labels: [{ text: 'HYDROGEN BOND = HAATH PAKADNA', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '👫', at: 's2', anim: 'shake' }, stamp: { text: 'PAAS-PAAS BHEED!', at: 's2+0.4', y: 560, size: 78 } },
  3: { bg: 'sea', hero: { emoji: '❄️', anim: 'pulse' }, labels: [{ text: 'JAMTE WAQT: 4 HAATH PAKKE', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🐝', at: 's2', anim: 'bob' }, stamp: { text: 'CHHATTE JAISA KHULA JAAL!', at: 's2+0.6', y: 560, size: 62 } },
  4: { bg: 'sea', proof: { key: 'berg', at: 0.3, len: 's2+0.6', label: 'ASLI · TAIRTA ICEBERG', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🧊', anim: 'bob' }, counter: { to: 9, unit: '% HALKI!', at: 0.4, dur: 1.0, y: 470, col: KB.Y }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🏞️', anim: 'bob' }, labels: [{ text: 'JHEEL UPAR SE JAMTI', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '4°C = SABSE BHAARI', at: 's2+0.3', y: 600, size: 76, col: KB.Y, stroke: 10 } },
  6: { bg: 'sea', hero: { emoji: '🥤', anim: 'bob' }, labels: [{ text: 'GILAAS MEIN BARF...', at: 0.2, until: 's2' }],
       stamp: { text: 'PAANI = BAAGI!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"berg": "proof_berg.jpg"},
 avoid=["'ice is lighter because of air bubbles'", "unsourced fish-survival line"],
 verify_note="Ice ~9% less dense (Live Science, WorldAtlas); open H-bond lattice (LibreTexts, Penn State); densest ~4 °C, lakes freeze from top (Live Science, WorldAtlas).",
 caption="Lagbhag har cheez thos bankar bhaari ho jaati hai, par paani ulta karta hai! Isiliye barf tairti hai 🧊💧\n\nPaani ke anu hydrogen bond se haath pakadte hain. Jamte waqt har anu chaar aur ka haath pakka pakad leta hai aur banta hai madhumakkhi ke chhatte jaisa khula jaal, beech mein khaali jagah! Isliye barf ~9% halki hoti hai. Isiliye jheelein upar se jamti hain, aur paani ~4°C pe sabse bhaari hota hai.\n\nSources: Live Science, LibreTexts Chemistry, Penn State, WorldAtlas.\nPhoto: NASA (public domain).\n\nComment karo: aur kaun sa 'aisa kyun?' jaanna hai? 👇",
 yt_title="Barf Paani Pe Kyun Tairti Hai? Paani Ulta Hai! 🧊 | Kya Baat Facts #Shorts",
 comment="Agla 'aisa kyun?' 👇",
 tags=["#KyaBaatFacts", "#AisaKyun", "#Ice", "#Water", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "BARF KYUN TAIRTI HAI?", "stamp": "PAANI ULTA HAI!", "line": "Why ice floats on water", "badge": "AISA KYUN?", "art_shift": 0},
 score_prompt="Cool, crystalline science underscore: glassy chimes and ice-clink percussion, a gentle curious pulse, a sparkling lift at the '9 percent lighter, it floats' reveal around 30 seconds, playful for the loop. No vocals.",
 hooks=[{"hi": "[excited] लगभग हर चीज़ ठोस बनके भारी हो जाती है... पर पानी उल्टा करता है!", "en": "Water does the opposite of almost everything!", "card": ["BARF KYUN TAIRTI HAI?", "PAANI ULTA HAI!"]},
        {"hi": "[curious] बर्फ़ पानी से ही बनती है... फिर उसपे तैरती क्यों है?", "en": "Ice is made of water, so why does it float?", "card": ["PAANI SE BANI...", "PHIR TAIRTI KYUN?"]}])
