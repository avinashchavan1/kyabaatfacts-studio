import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R187", title="Pahadon par paani 100°C se pehle ubal jaata hai", category="Science Wala Sach",
 shots=[
  {"en": "Up in the mountains, water boils before it reaches 100°C! And that changes your whole kitchen.",
   "units": ["[excited] पहाड़ों पर, पानी सौ डिग्री से पहले ही उबल जाता है!", "[playfully] और इससे, पूरी रसोई का खेल बदल जाता है!"],
   "card": [["PAHAAD PAR PAANI", None], ["100°C SE PEHLE UBLE!", "#FF4B3E"]]},
  {"en": "At sea level, water boils at about 100°C. Water boils when its vapour pushes as hard as the air pressing down on it. Higher up, the air is thinner, so it presses less.",
   "units": ["[curious] समुंदर के लेवल पर, पानी लगभग सौ डिग्री पर उबलता है.", "[curious] पानी तब उबलता है, जब उसकी भाप का ज़ोर, ऊपर की हवा के दबाव जितना हो जाए.", "[excited] और ऊपर जाओ, तो हवा पतली, दबाव कम!"],
   "cite": "Wikipedia: Boiling point · High-altitude cooking"},
  {"en": "So in a city like Leh, about 3,500 metres up, water boils at only around 88°C.",
   "units": ["[curious] तो लेह जैसे शहर में, जो लगभग साढ़े तीन हज़ार मीटर ऊपर है...", "[amazed] पानी सिर्फ़ अठासी डिग्री के आसपास उबल जाता है!"],
   "cite": "Wikipedia: Boiling point (table) · Leh"},
  {"en": "And on top of Mount Everest? Water boils at only about 70°C! Kya baat hai!",
   "units": ["[curious] और माउंट एवरेस्ट की चोटी पर?", "[amazed] पानी, सिर्फ़ लगभग सत्तर डिग्री पर उबलने लगता है!", "क्या बात है!"],
   "cite": "Wikipedia: Boiling point · LibreTexts Chemistry", "reveal": True},
  {"en": "Cooler boiling water means slower cooking. Charles Darwin wrote that high in the Andes, his potatoes boiled all night and were still hard!",
   "units": ["[curious] कम गरम उबलता पानी, मतलब खाना धीरे पकता है.", "[laughs] चार्ल्स डार्विन ने लिखा, ऊँचे एंडीज़ पहाड़ों पर, उनके आलू रात भर उबले, फिर भी कड़क रहे!"],
   "cite": "Darwin, Voyage of the Beagle (via Wikipedia) · Irish Times"},
  {"en": "That's why the pressure cooker is a hero in the hills: it traps steam, raises the pressure, and the water gets hotter, up to around 120°C.",
   "units": ["[excited] इसीलिए पहाड़ों पर, प्रेशर कुकर हीरो है!", "[curious] वो भाप को अंदर रोकता है, दबाव बढ़ाता है, और पानी, लगभग एक सौ बीस डिग्री तक गरम हो जाता है."],
   "cite": "Wikipedia: Pressure cooking"},
  {"en": "So up in the mountains, water boils sooner... but your food cooks later!",
   "units": ["[playfully] तो पहाड़ों पर, पानी जल्दी उबलता है...", "[excited] पर खाना, देर से पकता है!"]},
  {"cta": True}],
 claims=[
  {"claim": "At sea level water boils at about 100 °C; the boiling point falls with altitude because atmospheric pressure is lower", "ref": "Wikipedia: Boiling point; Wikipedia: High-altitude cooking", "sources": ["https://en.wikipedia.org/wiki/Boiling_point", "https://en.wikipedia.org/wiki/High-altitude_cooking"]},
  {"claim": "At 3,500 m water boils at about 88 °C; Leh is at about 3,500 m", "ref": "Wikipedia: Boiling point (elevation table); Wikipedia: Leh", "sources": ["https://en.wikipedia.org/wiki/Boiling_point", "https://en.wikipedia.org/wiki/Leh"]},
  {"claim": "On the summit of Mount Everest water boils at roughly 70 °C (published values about 68-72 °C)", "ref": "Wikipedia: Boiling point; LibreTexts Chemistry", "sources": ["https://en.wikipedia.org/wiki/Boiling_point", "https://chem.libretexts.org/Bookshelves/Introductory_Chemistry/Introductory_Chemistry_(CK-12)/13%3A_States_of_Matter/13.09%3A_Boiling"]},
  {"claim": "Food takes longer to cook at altitude; Darwin wrote in The Voyage of the Beagle that potatoes boiled for hours and overnight high in the Andes were still not cooked", "ref": "Wikipedia: High-altitude cooking; Irish Times", "sources": ["https://en.wikipedia.org/wiki/High-altitude_cooking", "https://www.irishtimes.com/news/darwin-s-spuds-wouldn-t-cook-in-the-andes-1.258093"]},
  {"claim": "A pressure cooker raises the internal pressure, giving cooking temperatures up to about 121 °C, and is used at high altitude", "ref": "Wikipedia: Pressure cooking; Wikipedia: High-altitude cooking", "sources": ["https://en.wikipedia.org/wiki/Pressure_cooking", "https://en.wikipedia.org/wiki/High-altitude_cooking"]}],
 research="""# R187 · Pahadon par paani 100°C se pehle ubal jaata hai (Science Wala Sach)

Researched 4 Dec 2026. Network note: in this session only Wikipedia/Wikimedia and NCBI pages could be opened with curl; other sites were checked through web-search result text ("snippet only").

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | ~100 °C at sea level; lower at altitude because of lower air pressure | https://en.wikipedia.org/wiki/Boiling_point ; https://en.wikipedia.org/wiki/High-altitude_cooking | page read (both) |
| C2 | 3,500 m → 88.2 °C (Wikipedia elevation table); Leh elevation 3,500 m (3,524 m in text) | https://en.wikipedia.org/wiki/Boiling_point ; https://en.wikipedia.org/wiki/Leh | page read (both) |
| C3 | Everest summit ~70 °C (table: 8,000 m 71.4 °C, 9,000 m 67.4 °C; search results: LibreTexts/Lumen ~70 °C, LPI 68 °C, Engineering Toolbox ~72 °C) | Wikipedia Boiling point ; LibreTexts | Wikipedia page read; LibreTexts snippet only |
| C4 | Slower cooking; Darwin's Andes potatoes boiled overnight, still not cooked (quote from The Voyage of the Beagle) | https://en.wikipedia.org/wiki/High-altitude_cooking ; Irish Times | Wikipedia page read (quote on page); Irish Times snippet only |
| C5 | Pressure cooker: one atmosphere above ambient, 100-121 °C; Everest climbers took one in 1935 | https://en.wikipedia.org/wiki/Pressure_cooking | page read |

Framing: "about 70 °C" because sources give 68-72 °C (depends on the day's air pressure). Leh value is the table value for 3,500 m, said as "around 88".
Skipped: the exact Andes pass name (sources differ), USDA "°F per 500 ft" rule (site not reachable).
## Proof photos: `everest` (shot 4): Mount Everest north face, Wikimedia Commons; `boil` (shot 2): a pot of boiling water, Wikimedia Commons.
""",
 vis_js="""const VIS = {
  1: { bg: 'sky', hero: { emoji: '🏔️', anim: 'bob' }, hero2: { emoji: '♨️', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'sky', proof: { key: 'boil', at: 0.3, len: 4.3, label: 'ASLI · UBALTA PAANI', credit: 'Markus Schweiss · Wikimedia · CC BY-SA 3.0', focus: [0.45, 0.5], zoom: 1.4, notes: [{ x: 0.45, y: 0.5, r: 0.16, at: 1.4, text: 'BULBULE = BHAAP!', tx: 0.5, ty: 0.86 }] },
       hero: { emoji: '🌊', anim: 'bob' }, labels: [{ text: 'SAMUNDAR LEVEL · 100°C', at: 4.7, until: 's3', fill: KB.Y }],
       stamp: { text: 'UPAR: HAWA PATLI, DABAAV KAM!', at: 's3+0.2', y: 560, size: 56 } },
  3: { bg: 'sky', hero: { emoji: '🏘️', anim: 'bob' }, labels: [{ text: 'LEH · ~3,500 M', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { from: 100, to: 88, unit: '°C', at: 's2', dur: 1.4, y: 640, col: KB.Y, size: 130 } },
  4: { bg: 'night', proof: { key: 'everest', at: 0.2, len: 4.4, label: 'ASLI · MOUNT EVEREST', credit: 'Carsten.nebel · Wikimedia · CC BY-SA 3.0', focus: [0.48, 0.3], zoom: 1.5, notes: [{ x: 0.48, y: 0.19, r: 0.08, at: 1.4, text: 'CHOTI · 8,849 M', tx: 0.72, ty: 0.6 }] },
       hero: { emoji: '🏔️', anim: 'bob' }, counter: { from: 100, to: 70, unit: '°C', at: 4.7, dur: 1.2, y: 520, col: KB.Y, size: 120 }, stamp: { text: 'SIRF ~70°C!', at: 'end-2.2', y: 680, size: 96 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🥔', anim: 'shake' }, labels: [{ text: 'KHAANA DHEERE PAKTA HAI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'RAAT BHAR UBLE, PHIR BHI KADAK!', at: 's2+1.2', y: 560, size: 54 } },
  6: { bg: 'kitchen', hero: { emoji: '🍲', anim: 'pulse' }, labels: [{ text: 'PRESSURE COOKER = HERO', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { from: 100, to: 120, unit: '°C', at: 's2+1.0', dur: 1.4, y: 640, col: KB.INK, size: 130 } },
  7: { bg: 'sky', hero: { emoji: '🏔️', anim: 'bob' }, labels: [{ text: 'PAANI JALDI UBLE...', at: 0.2, until: 's2' }],
       stamp: { text: 'KHAANA DER SE PAKE!', at: 's2+0.3', size: 84 } },
  8: { cta: true },
};""",
 media=[{"file": "src/proof_boil.jpg", "what": "Water boiling in a pot", "source": "https://commons.wikimedia.org/w/index.php?curid=69290", "license": "CC BY-SA 3.0", "credit": "Markus Schweiss / Wikimedia Commons", "shot": 2}, {"file": "src/proof_everest.jpg", "what": "Mount Everest north face", "source": "https://commons.wikimedia.org/w/index.php?curid=3494027", "license": "CC BY-SA 3.0", "credit": "Carsten.nebel / Wikimedia Commons", "shot": 4}],
 photos={"boil": "proof_boil.jpg", "everest": "proof_everest.jpg"},
 avoid=["an exact Everest figure as fixed (it varies 68-72 °C)", "'water boils faster' (it boils at a lower temperature)"],
 verify_note="100 °C at sea level, lower at altitude from lower air pressure, 3,500 m ~88 °C (Leh ~3,500 m), Everest ~70 °C, Darwin's Andes potatoes, pressure cooker up to ~121 °C (Wikipedia Boiling point / High-altitude cooking / Pressure cooking / Leh, LibreTexts, Irish Times).",
 caption="Pahaadon par paani 100°C se pehle hi ubal jaata hai! ♨️ Aur isse poori rasoi ka khel badal jaata hai.\n\nPaani tab ubalta hai jab uski bhaap ka zor upar ki hawa ke dabaav jitna ho jaaye. Upar hawa patli, dabaav kam. Leh jaise shehar (~3,500 m) mein paani ~88°C par ubal jaata hai, aur Mount Everest ki choti par sirf ~70°C par! Isliye khaana dheere pakta hai: Charles Darwin ne likha ki Andes mein unke aaloo raat bhar uble, phir bhi kadak rahe. Pressure cooker dabaav badha ke paani ko ~120°C tak garam karta hai.\n\nSources: Wikipedia (Boiling point, High-altitude cooking, Pressure cooking), LibreTexts Chemistry, Irish Times.\nPhotos: Wikimedia Commons (credits on screen).\n\nComment karo: tum kabhi pahaadon par khaana banaaye ho? 👇",
 yt_title="Pahaad Par Paani 100°C Se Pehle Ubalta Hai! ♨️ | Kya Baat Facts #Shorts",
 comment="Pahaad par khaana banaaya hai kabhi? 👇",
 tags=["#KyaBaatFacts", "#ScienceWalaSach", "#Science", "#Everest", "#PressureCooker", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "PAHAAD PAR PAANI", "stamp": "100°C SE PEHLE UBLE!", "line": "Everest par sirf ~70°C", "badge": "SCIENCE WALA SACH", "art_shift": 0},
 score_prompt="Mountain-air science underscore: airy flute and soft plucked strings with a gentle bubbling-pot texture under the setup, rising tension as the altitude climbs, a bright soaring lift at the 'only 70 degrees on Everest' reveal around 25 seconds, a playful comic beat for Darwin's hard potatoes, then a bouncy pressure-cooker-whistle groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] पहाड़ों पर, पानी सौ डिग्री से पहले ही उबल जाता है!", "en": "In the mountains, water boils before 100°C!", "card": ["PAHAAD PAR PAANI", "100°C SE PEHLE UBLE!"]},
        {"hi": "[curious] एवरेस्ट पर पानी, सिर्फ़ सत्तर डिग्री पर उबलता है!", "en": "On Everest, water boils at just about 70°C!", "card": ["EVEREST PAR PAANI", "SIRF ~70°C!"]}])
