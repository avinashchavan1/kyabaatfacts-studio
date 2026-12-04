import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R180", title="Nilgiri tahr: sirf Western Ghats mein milne waala jaanwar", category="Jaanwaron Ki Duniya",
 shots=[
  {"en": "This animal lives nowhere else in the world, only in India's Western Ghats! It's the Nilgiri tahr.",
   "units": ["[excited] ये जानवर, पूरी दुनिया में, सिर्फ़ भारत के वेस्टर्न घाट्स में मिलता है!", "[amazed] नाम है, नीलगिरि तहर!"],
   "card": [["DUNIYA MEIN SIRF", None], ["WESTERN GHATS MEIN!", "#FF4B3E"]]},
  {"en": "It's a stocky mountain goat that lives on the high hills of Tamil Nadu and Kerala. It's also Tamil Nadu's state animal!",
   "units": ["[curious] ये एक मज़बूत, पहाड़ी बकरी जैसा जानवर है, जो तमिलनाडु और केरल की ऊँची पहाड़ियों पर रहता है.", "[excited] और ये, तमिलनाडु का राज्य पशु भी है!"],
   "cite": "Wikipedia · IUCN Red List"},
  {"en": "It lives about 1,200 to 2,600 metres up, on grasslands and steep cliffs, and it's a brilliant climber!",
   "units": ["[curious] ये करीब बारह सौ से छब्बीस सौ मीटर की ऊँचाई पर, घास के मैदानों और खड़ी चट्टानों पर रहता है.", "[impressed] और चट्टानों पर, कमाल का चढ़ता है!"],
   "cite": "Wikipedia · IUCN Red List"},
  {"en": "Here's the twist: it's called a tahr, but DNA tests showed it's closer to sheep than to the Himalayan tahr! So scientists gave it a group of its own. Kya baat hai!",
   "units": ["[curious] और ट्विस्ट सुनो: नाम में तहर है, पर डीएनए जाँच में पता चला...", "[amazed] ये हिमालय वाले तहर से ज़्यादा, भेड़ का रिश्तेदार है! इसलिए वैज्ञानिकों ने इसे, अलग ही ग्रुप में रखा!", "क्या बात है!"],
   "cite": "Wikipedia · Ultimate Ungulate", "reveal": True},
  {"en": "Hunting left only a few hundred in the wild by the late 1900s. Protection brought them back: a 2025 survey counted over 2,600, the most in Kerala's Eravikulam National Park.",
   "units": ["[sadly] शिकार की वजह से, उन्नीस सौ के आख़िर तक, जंगल में बस कुछ सौ बचे थे.", "[excited] बचाव से ये लौटे: दो हज़ार पच्चीस के सर्वे में, छब्बीस सौ से ज़्यादा गिने गए, सबसे ज़्यादा केरल के एराविकुलम नेशनल पार्क में!"],
   "cite": "Wikipedia · Down To Earth · DT Next"},
  {"en": "Still, it's listed as Endangered on the IUCN Red List.",
   "units": ["[serious] फिर भी, आईयूसीएन की लिस्ट में, ये आज भी एंडेंजर्ड है, यानी ख़तरे में."],
   "cite": "IUCN Red List · Wikipedia"},
  {"en": "So if you want to see one, don't search anywhere else in the world... come to the Western Ghats!",
   "units": ["[playfully] तो इसे देखना है, तो दुनिया में कहीं और मत ढूँढना...", "[excited] सीधे वेस्टर्न घाट्स आना!"]},
  {"cta": True}],
 claims=[
  {"claim": "The Nilgiri tahr is endemic to the Nilgiri Hills and the southern Western Ghats (Tamil Nadu and Kerala) and is Tamil Nadu's state animal", "ref": "Wikipedia (Nilgiri tahr); IUCN Red List", "sources": ["https://en.wikipedia.org/wiki/Nilgiri_tahr", "https://www.iucnredlist.org/species/9917/13026736"]},
  {"claim": "Lives at about 1,200-2,600 m on grasslands and rocky cliffs; agile climber", "ref": "Wikipedia (citing IUCN); IUCN Red List", "sources": ["https://en.wikipedia.org/wiki/Nilgiri_tahr", "https://www.iucnredlist.org/species/9917/13026736"]},
  {"claim": "A 2005 genetic study placed it in its own genus Nilgiritragus; it is a sister of Ovis (sheep), while Himalayan and Arabian tahrs are closer to Capra", "ref": "Wikipedia; Ultimate Ungulate", "sources": ["https://en.wikipedia.org/wiki/Nilgiri_tahr", "https://ultimateungulate.com/Artiodactyla/Nilgiritragus_hylocriusFull.html"]},
  {"claim": "Only a few hundred remained by the late 20th century; the April 2025 synchronized Kerala-Tamil Nadu survey counted about 2,655-2,668, the largest population (841) in Eravikulam National Park", "ref": "Wikipedia; Down To Earth; DT Next", "sources": ["https://en.wikipedia.org/wiki/Nilgiri_tahr", "https://www.downtoearth.org.in/amp/story/wildlife-biodiversity/the-mountain-monarch-western-ghats-grassland-guardian-has-emerged-from-the-shadows-but-may-not-stay-for-long", "https://www.dtnext.in/news/tamilnadu/tn-nilgiri-tahr-population-pegged-at-1303-in-latest-survey-842353"]},
  {"claim": "Classified as Endangered on the IUCN Red List", "ref": "IUCN Red List; Wikipedia", "sources": ["https://www.iucnredlist.org/species/9917/13026736", "https://en.wikipedia.org/wiki/Nilgiri_tahr"]}],
 research="""# R180 · Nilgiri tahr: sirf Western Ghats mein milne waala jaanwar (Jaanwaron Ki Duniya)

Researched 4 Dec 2026. Network note: only Wikipedia was readable by curl here; IUCN, Down To Earth, DT Next, Ultimate Ungulate are "snippet only".

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Endemic to Nilgiris + southern Western Ghats (TN, Kerala); TN state animal | Wikipedia "Nilgiri tahr" ; IUCN Red List (Alempath & Rice 2008) | Wikipedia page read; IUCN snippet only |
| C2 | 1,200-2,600 m, grasslands + cliffs, agile climber | Wikipedia (cites IUCN) ; IUCN | Wikipedia page read; IUCN snippet only |
| C3 | Own genus Nilgiritragus (2005 study); sister of Ovis, not of Himalayan tahr | Wikipedia (Taxonomy) ; Ultimate Ungulate | Wikipedia page read; UU snippet only |
| C4 | Few hundred by late 20th c.; 2025 survey ~2,655 (Wikipedia) / ~2,668 (Down To Earth); 841 in Eravikulam | Wikipedia ; Down To Earth ; DT Next (TN 1,303) | Wikipedia page read; DTE/DT Next snippet only |
| C5 | IUCN Endangered | IUCN ; Wikipedia | Wikipedia page read; IUCN snippet only |

Narration says "over 2,600" because the two 2025 totals differ slightly (2,655 vs 2,668). Did not claim "numbers rising": the 2015 estimate (3,122) was higher than 2025, with different methods; narration only says protection brought them back from a few hundred.
Skipped: Nilgiri Tahr Day (7 Oct; single source), Sangam-literature story, captive numbers abroad, weight/height.
## Proof photos: see script.json → media (tahr close-up, courting male in Eravikulam, Eravikulam grassland landscape). No people.
""",
 vis_js="""const VIS = {
  1: { bg: 'jungle', hero: { emoji: '🐐', anim: 'bob' }, hero2: { emoji: '⛰️', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'jungle', proof: { key: 'tahr', at: 0.3, len: 4.4, label: 'ASLI · NILGIRI TAHR', credit: 'Shino jacob koottanad · Wikimedia · CC BY-SA 4.0', focus: [0.62, 0.42], zoom: 1.4, notes: [{ x: 0.73, y: 0.36, r: 0.07, at: 1.3, text: 'PEECHHE MUDE SEENG', tx: 0.45, ty: 0.85 }] },
       hero: { emoji: '🐐', anim: 'bob' }, stamp: { text: 'TAMIL NADU KA RAAJYA PASHU!', at: 'end-1.8', y: 560, size: 60 } },
  3: { bg: 'jungle', proof: { key: 'eravikulam', at: 0.3, len: 4.2, label: 'ASLI · ERAVIKULAM KE PAHAAD', credit: 'Mike Prince · Wikimedia · CC BY 2.0', focus: [0.35, 0.3], zoom: 1.3, notes: [{ x: 0.36, y: 0.25, r: 0.12, at: 1.3, text: 'KHADI CHATTAANEIN', tx: 0.62, ty: 0.8 }] },
       hero: { emoji: '🧗', anim: 'bob' }, big: { text: '1,200 - 2,600 M', at: 4.6, until: 'end-1.4', y: 560, size: 88, col: KB.W }, stamp: { text: 'CHATTAAN KA KHILAADI!', at: 'end-1.4', y: 560, size: 70 } },
  4: { bg: 'jungle', hero: { emoji: '🧬', anim: 'spin' }, hero2: { emoji: '🐑', at: 's2', anim: 'pulse' }, labels: [{ text: 'NAAM: TAHR... DNA: ?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'BHED KA RISHTEDAAR!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'jungle', proof: { key: 'male', at: 's2', len: 4.2, label: 'ASLI · ERAVIKULAM MEIN TAHR', credit: 'A. J. T. Johnsingh, WWF-India and NCF · Wikimedia · CC BY-SA 4.0', focus: [0.4, 0.45], zoom: 1.3, notes: [{ x: 0.36, y: 0.42, r: 0.11, at: 1.3, text: 'NAR TAHR · SADDLEBACK', tx: 0.3, ty: 0.2 }] },
       hero: { emoji: '📉', anim: 'shake' }, hero2: { emoji: '📈', at: 's2', anim: 'pulse' }, labels: [{ text: '1900s KE AAKHIR: KUCHH SAU', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '2025: 2,600+ !', at: 'end-1.4', y: 560, size: 96 } },
  6: { bg: 'night', hero: { emoji: '⚠️', anim: 'pulse' }, stamp: { text: 'ENDANGERED', at: 0.6, y: 560, size: 104 } },
  7: { bg: 'jungle', hero: { emoji: '🐐', anim: 'bob' }, labels: [{ text: 'DUNIYA MEIN KAHIN AUR? NAHI!', at: 0.2, until: 's2' }],
       stamp: { text: 'SIRF WESTERN GHATS!', at: 's2+0.3', size: 80 } },
  8: { cta: true },
};""",
 photos={"tahr": "proof_tahr.jpg", "eravikulam": "proof_eravikulam.jpg", "male": "proof_male.jpg"},
 avoid=["'population is rising' vs 2015 (methods differ)", "exact 2025 total (sources differ by ~13)", "Himalayan tahr photos"],
 verify_note="Endemic to Nilgiris/southern Western Ghats, TN state animal, 1,200-2,600 m, own genus and sister of sheep, few hundred by late 1900s, 2025 survey ~2,655-2,668 with 841 in Eravikulam, IUCN Endangered (Wikipedia, IUCN, Down To Earth, DT Next, Ultimate Ungulate).",
 caption="Yeh jaanwar poori duniya mein sirf Bhaarat ke Western Ghats mein milta hai: Nilgiri tahr! 🐐\n\nTamil Nadu aur Kerala ki oonchi pahaadiyon par (1,200 se 2,600 metre), ghaas ke maidaanon aur khadi chattaanon par rehta hai, aur Tamil Nadu ka raajya pashu hai. Twist: naam mein tahr hai, par DNA ke hisaab se yeh Himalayan tahr se zyaada bhed ka rishtedaar hai! Shikaar se 1900s ke aakhir tak bas kuchh sau bache the; 2025 ke survey mein 2,600 se zyaada gine gaye, sabse zyaada Eravikulam National Park mein. Phir bhi IUCN list mein Endangered.\n\nSources: Wikipedia, IUCN Red List, Down To Earth, DT Next, Ultimate Ungulate.\nPhotos: Wikimedia Commons (credits on screen).\n\nComment karo: tumne Nilgiri tahr dekha hai? 👇",
 yt_title="Duniya Mein Sirf Western Ghats Mein! Nilgiri Tahr 🐐 | Kya Baat Facts #Shorts",
 comment="Tumne Nilgiri tahr dekha hai? 👇",
 tags=["#KyaBaatFacts", "#JaanwaronKiDuniya", "#NilgiriTahr", "#WesternGhats", "#Munnar", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "DUNIYA MEIN SIRF", "stamp": "WESTERN GHATS MEIN!", "line": "The Nilgiri tahr", "badge": "JAANWARON KI DUNIYA", "art_shift": 0},
 score_prompt="Misty mountain nature underscore: airy flutes, soft hand percussion and birdsong-like plucks over cool pads in a curious mood under the setup, a bright uplifting strings-and-flute lift at the 'related to sheep' reveal around 30 seconds, a gentle hopeful turn for the comeback, then a bouncy adventurous groove for the loop ending. No vocals.",
 hooks=[{"hi": "[excited] ये जानवर, पूरी दुनिया में, सिर्फ़ भारत के वेस्टर्न घाट्स में मिलता है!", "en": "This animal lives only in the Western Ghats!", "card": ["DUNIYA MEIN SIRF", "WESTERN GHATS MEIN!"]},
        {"hi": "[curious] नाम है तहर, पर रिश्तेदार निकला भेड़ का!", "en": "Called a tahr, but related to sheep!", "card": ["NAAM TAHR...", "RISHTEDAAR BHED!"]}])
