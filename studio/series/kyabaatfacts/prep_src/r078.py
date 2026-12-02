import sys, json, shutil; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
SER = "/home/user/kyabaatfacts-studio/studio/series/kyabaatfacts"
coin = [m for m in json.load(open(f"{SER}/reels/R047/src/script.json"))["media"] if m["file"] == "src/proof_coin.jpg"][0]
reel(code="R078", title="Sher Shah Suri: 5 saal ka raja, sadiyon ki virasat", category="Itihaas Ke Raaz",
 shots=[
  {"en": "He ruled for only about 5 years... yet we still travel on his road and spend money named by him!",
   "units": ["[excited] सिर्फ़ करीब पाँच साल राज किया...", "[amazed] पर आज भी हम उनकी सँवारी सड़क पे चलते हैं, और उनके दिए नाम वाला पैसा ख़र्च करते हैं!"],
   "card": [["SIRF 5 SAAL KA RAJA", None], ["AAJ TAK VIRAASAT!", "#FF4B3E"]]},
  {"en": "Sher Shah Suri, an Afghan ruler, defeated the Mughal emperor Humayun twice and took Delhi in 1540.",
   "units": ["[curious] शेरशाह सूरी, एक अफ़ग़ान शासक...", "[serious] उन्होंने मुग़ल बादशाह हुमायूँ को दो बार हराया, और पंद्रह सौ चालीस में दिल्ली पे क़ब्ज़ा किया."],
   "cite": "Britannica"},
  {"en": "He rebuilt and extended an ancient road and called it 'Sadak-e-Azam'... today we know it as the Grand Trunk Road!",
   "units": ["[curious] उन्होंने एक बहुत पुरानी सड़क को फिर से बनाया और आगे बढ़ाया... नाम दिया, 'सड़क-ए-आज़म'.", "[excited] आज हम उसे जानते हैं, ग्रैंड ट्रंक रोड के नाम से!"],
   "cite": "Banglapedia · Dawn"},
  {"en": "Along it, sarais at regular intervals: shelter for travellers, and horses kept ready so news could race from one sarai to the next! Kya baat hai!",
   "units": ["[curious] सड़क के किनारे, थोड़ी-थोड़ी दूरी पे सराय... मुसाफ़िरों के लिए ठिकाना.", "[amazed] और वहाँ घोड़े तैयार रहते, ताकि ख़बर एक सराय से अगली तक दौड़ती रहे!", "क्या बात है!"],
   "cite": "India Post (postal history) · Banglapedia", "reveal": True},
  {"en": "And his silver 'Rupiya' became the forerunner of today's rupee. All this in about five years: he died at Kalinjar in 1545.",
   "units": ["[curious] और उनका चाँदी का 'रुपिया', आज के रुपये का पूर्वज बना.", "[serious] ये सब, करीब पाँच साल में... पंद्रह सौ पैंतालीस में कालिंजर में उनकी मौत हो गई."],
   "cite": "RBI · Britannica"},
  {"en": "So next time you travel on the GT Road... remember the king who shaped it in just five years!",
   "units": ["[playfully] तो अगली बार GT रोड पे सफ़र करो...", "[excited] याद करना उस राजा को, जिसने इसे पाँच साल में सँवारा!"]},
  {"cta": True}],
 claims=[
  {"claim": "Sher Shah Suri ruled c. 1540-1545; he defeated Humayun twice and captured Delhi; died at Kalinjar on 22 May 1545; tomb at Sasaram", "ref": "Britannica", "sources": ["https://www.britannica.com/biography/Sher-Shah-of-Sur"]},
  {"claim": "He restored and extended an ancient road, called Sadak-e-Azam, today's Grand Trunk Road", "ref": "Banglapedia; Dawn", "sources": ["https://en.banglapedia.org/index.php/Grand_Trunk_Road", "https://www.dawn.com/news/596994"]},
  {"claim": "Sarais at regular intervals served travellers and as dak-chowkis where post horses were kept ready for carrying news", "ref": "India Post (postal history); Banglapedia", "sources": ["https://Indiapost.gov.in/Documents/PostalHistory/POSTAL_SYSTEM_DURING_MUGHAL_PERIOD_1504-30.pdf", "https://en.banglapedia.org/index.php/Sher_Shah"]},
  {"claim": "His silver Rupiya (178 grains) was the precursor of the modern rupee", "ref": "RBI", "sources": ["https://rbi.org.in/commonman/english/Currency/Scripts/Mughal.aspx"]}],
 research="""# R078 · Sher Shah Suri: 5 saal ka raja, sadiyon ki virasat (Itihaas Ke Raaz)

Researched 1 Dec 2026 by web search (result text read). Planned title "the man who gave us the Rupiya" broadened, since R047 already tells the rupiya story; this reel is about the road + sarais + post.

| # | Claim | Sources |
|---|---|---|
| C1 | Reign c.1540–45; beat Humayun twice; died Kalinjar 1545; tomb Sasaram | https://www.britannica.com/biography/Sher-Shah-of-Sur |
| C2 | Restored/extended ancient road → Sadak-e-Azam → GT Road ("phir se banaya", not built from scratch) | https://en.banglapedia.org/index.php/Grand_Trunk_Road ; https://www.dawn.com/news/596994 |
| C3 | Sarais at intervals; post horses for news (dak-chowki) | https://Indiapost.gov.in/Documents/PostalHistory/POSTAL_SYSTEM_DURING_MUGHAL_PERIOD_1504-30.pdf ; Banglapedia |
| C4 | Rupiya → modern rupee | https://rbi.org.in/commonman/english/Currency/Scripts/Mughal.aspx |

Skipped: "1,700 sarais / 3,400 horses" (blog-level), Kalinjar explosion details.

## Proof photos
- `coin` (shot 5): Sher Shah's silver rupiya (reused from R047; Drnsreedhar, CC BY-SA 3.0).
- TODO `tomb` (shot 6): Sher Shah Suri's tomb, Sasaram (no crowds).
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '👑', anim: 'pulse' }, hero2: { emoji: '🛣️', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '⚔️', anim: 'shake' }, labels: [{ text: 'SHER SHAH SURI', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '1540 · DILLI', at: 's2+0.3', y: 560, size: 104, col: KB.RED } },
  3: { bg: 'yellow', hero: { emoji: '🛣️', anim: 'bob' }, labels: [{ text: "'SADAK-E-AZAM'", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '= GRAND TRUNK ROAD!', at: 's2+0.3', y: 560, size: 78 } },
  4: { bg: 'yellow', hero: { emoji: '🏨', anim: 'bob' }, labels: [{ text: 'HAR KUCH DOORI PE SARAI', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🐎', at: 's2', anim: 'fly' }, stamp: { text: 'GHODON SE DAUDTI KHABAR!', at: 's2+0.3', y: 560, size: 64 }, kya: 's3' },
  5: { bg: 'yellow', proof: { key: 'coin', at: 0.3, len: 's2', label: 'ASLI · SHER SHAH KA RUPIYA', credit: 'COIN_CREDIT', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🕯️', anim: 'bob' }, big: { text: '1545 · KALINJAR', at: 's2', y: 520, size: 96, col: KB.RED } },
  6: { bg: 'yellow', proof: { key: 'tomb', at: 0.2, len: 's2+1', label: 'ASLI · SHER SHAH KA MAQBARA, SASARAM', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🛣️', anim: 'bob' }, stamp: { text: '5 SAAL, SADIYON KI VIRAASAT!', at: 's2+1', size: 58 } },
  7: { cta: true },
};""",
 photos={"coin": "proof_coin.jpg", "tomb": "proof_tomb.jpg"},
 media=[{**coin, "shot": 5, "what": coin["what"] + " (reused from R047)"}],
 avoid=["'he built the GT Road from scratch'", "unsourced sarai/horse counts"],
 verify_note="Reign, Humayun, death 1545, tomb (Britannica); Sadak-e-Azam restored/extended (Banglapedia, Dawn); sarais + dak horses (India Post, Banglapedia); rupiya (RBI).",
 caption="Sirf ~5 saal raaj kiya, par aaj bhi hum unki sanwaari sadak pe chalte hain! 👑🛣️\n\nSher Shah Suri ne Humayun ko do baar haraaya aur 1540 mein Dilli li. Unhone ek bahut puraani sadak ko phir se banaaya aur badhaaya: 'Sadak-e-Azam', aaj ki Grand Trunk Road! Kinaare har kuch doori pe sarai, jahaan ghode taiyaar rehte aur khabar daudti rehti. Unka chaandi ka 'Rupiya' aaj ke rupee ka poorvaj bana. Aur yeh sab ~5 saal mein: 1545 mein Kalinjar mein unki maut ho gayi.\n\nSources: Britannica, Banglapedia, Dawn, India Post, RBI.\n\nComment karo: GT Road pe kabhi safar kiya? 👇",
 yt_title="Sirf 5 Saal Ka Raja, Aaj Tak Uski Sadak! Sher Shah Suri 👑 | Kya Baat Facts #Shorts",
 comment="GT Road pe safar kiya? 👇",
 tags=["#KyaBaatFacts", "#ItihaasKeRaaz", "#SherShahSuri", "#GTRoad", "#History", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SIRF 5 SAAL KA RAJA", "stamp": "AAJ TAK VIRAASAT!", "line": "Sher Shah Suri and the GT Road", "badge": "ITIHAAS KE RAAZ", "art_shift": 0},
 score_prompt="Epic, galloping medieval India underscore: driving dhol and nagara drums, a heroic shehnai theme, hoofbeat rhythms for the horse post, a soaring lift at the 'news raced from sarai to sarai' reveal around 30 seconds, then a reflective close and proud loop. No vocals.",
 hooks=[{"hi": "[excited] सिर्फ़ पाँच साल राज किया... पर आज भी हम उनकी सड़क पे चलते हैं!", "en": "Ruled 5 years; we still use his road!", "card": ["SIRF 5 SAAL KA RAJA", "AAJ TAK VIRAASAT!"]},
        {"hi": "[curious] ग्रैंड ट्रंक रोड को सँवारने वाला राजा, सिर्फ़ पाँच साल रहा!", "en": "The king who shaped the GT Road ruled just 5 years!", "card": ["GT ROAD KA RAJA", "SIRF 5 SAAL!"]}])
shutil.copy(f"{SER}/reels/R047/src/proof_coin.jpg", f"{SER}/reels/R078/src/proof_coin.jpg")
js = open(f"{SER}/reels/R078/src/shots.js").read().replace("COIN_CREDIT", "Drnsreedhar · Wikimedia · CC BY-SA 3.0")
open(f"{SER}/reels/R078/src/shots.js", "w").write(js)
