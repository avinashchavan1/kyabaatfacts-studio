import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R185", title="Gaajar khaane se andhere mein dikhne lagta hai?", category="Myth or Fact?", kind="M",
 shots=[
  {"en": "Eating carrots lets you see in the dark? That's a myth! And its story goes back to World War Two.",
   "units": ["[excited] गाजर खाने से, अँधेरे में दिखने लगता है? ये एक मिथ है!", "[playfully] और इसकी कहानी, दूसरे विश्व युद्ध से जुड़ी है!"],
   "card": [["GAAJAR = NIGHT VISION?", None], ["MYTH!", "#FF4B3E"]]},
  {"en": "Carrots have beta-carotene, which the body turns into vitamin A. Vitamin A matters for the eyes: too little of it can cause night blindness.",
   "units": ["[curious] गाजर में होता है बीटा-कैरोटीन, जिसे हमारा शरीर, विटामिन ए में बदलता है.", "[curious] और विटामिन ए, आँखों के लिए ज़रूरी है: इसकी कमी से, रतौंधी हो सकती है, यानी कम रोशनी में, ठीक से न दिखना."],
   "cite": "Wikipedia (Carrot) · Smithsonian"},
  {"en": "But if your body already has enough vitamin A... piles of carrots won't give you any night-vision superpower! Kya baat hai!",
   "units": ["[serious] पर अगर आपके शरीर में, विटामिन ए पहले से पूरा है...", "[amazed] तो ढेर सारी गाजर खाकर भी, अँधेरे में देखने की, कोई सुपर-पावर नहीं मिलती!", "क्या बात है!"],
   "cite": "Wikipedia · Smithsonian · Live Science", "reveal": True},
  {"en": "So how did the myth spread? In World War Two, British night-fighter pilots were shooting down enemy planes in the dark. The real secret was new radar in their planes, and the press nicknamed ace pilot John Cunningham 'Cat's Eyes'!",
   "units": ["[curious] तो ये मिथ फैला कैसे? दूसरे विश्व युद्ध में, ब्रिटेन के रात वाले फ़ाइटर पायलट, अँधेरे में, दुश्मन के प्लेन गिरा रहे थे.", "[excited] असली राज़ था, प्लेन में लगा नया रडार! और अख़बारों ने, पायलट जॉन कनिंघम को नाम दिया, कैट्स आइज़, यानी बिल्ली जैसी आँखें!"],
   "cite": "Wikipedia (John Cunningham · Carrot) · Smithsonian"},
  {"en": "British posters even said carrots help you see in the blackout. It's often said the story was spread to hide radar, but historians say there's no solid proof of that plan.",
   "units": ["[curious] ब्रिटेन के पोस्टर तक कहते थे: गाजर, ब्लैकआउट में देखने में मदद करती है!", "[thoughtfully] कहा जाता है, ये कहानी रडार को छुपाने के लिए फैलाई गई, पर इस प्लान का, पक्का सबूत नहीं मिलता."],
   "cite": "Smithsonian · Today I Found Out"},
  {"en": "Carrots are still great for your health though!",
   "units": ["[warmly] हाँ, गाजर फिर भी, सेहत के लिए बढ़िया है!"],
   "cite": "Wikipedia (Carrot)"},
  {"en": "So eat your carrots... but to see in the dark, keep a torch handy!",
   "units": ["[playfully] तो गाजर खाओ...", "[excited] पर अँधेरे में देखने के लिए, टॉर्च साथ रखो!"]},
  {"cta": True}],
 claims=[
  {"claim": "Carrots are rich in beta-carotene, converted to vitamin A; vitamin A deficiency can cause night blindness", "ref": "Wikipedia (Carrot, citing NIH ODS); Smithsonian", "sources": ["https://en.wikipedia.org/wiki/Carrot", "https://www.smithsonianmag.com/arts-culture/a-wwii-propaganda-campaign-popularized-the-myth-that-carrots-help-you-see-in-the-dark-28812484/"]},
  {"claim": "Beta-carotene from carrots does not help people see in the dark unless they are vitamin A deficient", "ref": "Wikipedia (Carrot); Smithsonian; Live Science", "sources": ["https://en.wikipedia.org/wiki/Carrot", "https://www.smithsonianmag.com/arts-culture/a-wwii-propaganda-campaign-popularized-the-myth-that-carrots-help-you-see-in-the-dark-28812484/", "https://www.livescience.com/38861-carrots-eyesight-myth-origins.html"]},
  {"claim": "RAF night fighters' success came from airborne interception radar; the press nicknamed John Cunningham 'Cat's Eyes', avoiding mention of radar", "ref": "Wikipedia (John Cunningham; Carrot); Smithsonian", "sources": ["https://en.wikipedia.org/wiki/John_Cunningham_(RAF_officer)", "https://en.wikipedia.org/wiki/Carrot", "https://www.smithsonianmag.com/arts-culture/a-wwii-propaganda-campaign-popularized-the-myth-that-carrots-help-you-see-in-the-dark-28812484/"]},
  {"claim": "UK wartime posters said carrots help you see in the blackout; the idea that it was a deliberate cover for radar is popular but not firmly proven", "ref": "Smithsonian; Today I Found Out", "sources": ["https://www.smithsonianmag.com/arts-culture/a-wwii-propaganda-campaign-popularized-the-myth-that-carrots-help-you-see-in-the-dark-28812484/", "https://www.todayifoundout.com/index.php/2021/06/how-wwii-made-everybody-think-carrots-were-good-for-eyes-and-why-it-didnt-really-have-to-do-with-tricking-the-germans/"]}],
 research="""# R185 · Gaajar khaane se andhere mein dikhne lagta hai? (Myth or Fact?)

Researched 6 Dec 2026. Network note: only Wikipedia was readable by curl here; Smithsonian, Live Science, Today I Found Out are "snippet only".

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Beta-carotene → vitamin A; deficiency → night blindness | Wikipedia "Carrot" (nutrition; cites NIH ODS) ; Smithsonian | Wikipedia page read; Smithsonian snippet only |
| C2 | No night-vision boost unless deficient | Wikipedia "Carrot" (In culture) ; Smithsonian ; Live Science | Wikipedia page read; others snippet only |
| C3 | Radar was the real reason; press nickname "Cat's Eyes" for John Cunningham | Wikipedia "John Cunningham (RAF officer)" ; Wikipedia "Carrot" ; Smithsonian | Wikipedia pages read; Smithsonian snippet only |
| C4 | Posters ("help you see in the blackout"); deliberate radar cover-up unproven | Smithsonian (curator John Stolarczyk: "I have no evidence they fell for it") ; Today I Found Out | snippet only |

Myth framing per PLAN note: myth busted, WWII story told with "kaha jaata hai" and an honest "no solid proof" line. No portrait of Cunningham.
Skipped: carotenemia, exact Ministry of Information wording beyond the poster line, claims that Germans fed carrots to pilots.
## Proof photos: see script.json → media (carrots; no people, no text).
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '🥕', anim: 'shake' }, hero2: { emoji: '✈️', at: 's2', anim: 'fly' }, card: true },
  2: { bg: 'kitchen', proof: { key: 'carrots', at: 0.3, len: 's2', label: 'ASLI · GAAJAR', credit: 'Evan-Amos · Wikimedia · Public domain', focus: [0.3, 0.6], zoom: 1.3, notes: [{ x: 0.22, y: 0.65, r: 0.14, at: 1.2, text: 'ORANGE = BETA-CAROTENE', tx: 0.6, ty: 0.85 }] },
       hero: { emoji: '🥕', anim: 'bob' }, hero2: { emoji: '👁️', at: 's2', anim: 'pulse' }, labels: [{ text: 'BETA-CAROTENE → VITAMIN A', at: 's2', until: 's2+2', fill: KB.Y }],
       stamp: { text: 'KAMI = RATAUNDHI', at: 's2+2', y: 560, size: 84 } },
  3: { bg: 'night', hero: { emoji: '🥕', anim: 'bob' }, hero2: { emoji: '🙅', at: 's2', anim: 'shake' }, labels: [{ text: 'VITAMIN A POORA HAI?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KOI SUPER-POWER NAHI!', at: 's2+0.3', y: 560, size: 74 }, kya: 's3' },
  4: { bg: 'night', hero: { emoji: '✈️', anim: 'fly' }, hero2: { emoji: '📡', at: 's2', anim: 'pulse' }, labels: [{ text: 'WWII · RAAT KI LADAAI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: [{ text: 'ASLI RAAZ: RADAR!', at: 's2+0.3', until: 'end-2.2', y: 560, size: 84 }, { text: '"CAT\\'S EYES"', at: 'end-2.2', y: 560, size: 96 }] },
  5: { bg: 'night', hero: { emoji: '📜', anim: 'bob' }, hero2: { emoji: '🤔', at: 's2', anim: 'pulse' }, labels: [{ text: 'POSTER: GAAJAR = BLACKOUT MEIN NAZAR', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PAKKA SABOOT? NAHI', at: 's2+0.3', y: 560, size: 80 } },
  6: { bg: 'kitchen', proof: { key: 'field', at: 0.2, len: 3.8, label: 'ASLI · TAAZA GAAJAR', credit: 'domdomegg · Wikimedia · CC BY 4.0', focus: [0.5, 0.5], zoom: 1.3, notes: [] },
       hero: { emoji: '💪', anim: 'pulse' }, stamp: { text: 'SEHAT KE LIYE BADHIYA!', at: 'end-0.8', y: 560, size: 70 } },
  7: { bg: 'night', hero: { emoji: '🥕', anim: 'bob' }, hero2: { emoji: '🔦', at: 's2', anim: 'shake' }, labels: [{ text: 'GAAJAR KHAAO...', at: 0.2, until: 's2' }],
       stamp: { text: 'ANDHERE MEIN? TORCH!', at: 's2+0.3', size: 80 } },
  8: { cta: true },
};""",
 photos={"carrots": "proof_carrots.jpg", "field": "proof_field.jpg"},
 avoid=["'carrots are useless for eyes'", "stating the radar cover-up as proven", "portrait of John Cunningham"],
 verify_note="Beta-carotene→vitamin A, deficiency→night blindness, no boost if not deficient, radar + 'Cat's Eyes' nickname, posters, cover-up theory unproven (Wikipedia, Smithsonian, Live Science, Today I Found Out).",
 caption="Gaajar khaane se andhere mein dikhne lagta hai? Yeh ek myth hai! Aur iski kahaani WWII se judi hai 🥕\n\nGaajar ka beta-carotene shareer mein vitamin A banta hai, aur vitamin A ki kami se rataundhi ho sakti hai. Par agar vitamin A pehle se poora hai, toh dher saari gaajar se bhi night-vision super-power nahi milti! WWII mein British raat ke fighter pilots ka asli raaz naya radar tha, aur akhbaaron ne pilot John Cunningham ko 'Cat's Eyes' naam diya. Kaha jaata hai yeh kahaani radar chhupaane ke liye phailaayi gayi, par iska pakka saboot nahi milta. Haan, gaajar sehat ke liye phir bhi badhiya hai!\n\nSources: Wikipedia, Smithsonian, Live Science, Today I Found Out.\nPhotos: Wikimedia Commons (credits on screen).\n\nComment karo: tumhe bhi yeh bataaya gaya tha? 👇",
 yt_title="Gaajar Se Andhere Mein Dikhta Hai? 🥕 Myth Busted | Kya Baat Facts #Shorts",
 comment="Tumhe bhi yeh bataaya gaya tha? 👇",
 tags=["#KyaBaatFacts", "#MythOrFact", "#Carrots", "#WW2", "#Radar", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "GAAJAR = NIGHT VISION?", "stamp": "MYTH!", "line": "The WWII radar story", "badge": "MYTH OR FACT?", "art_shift": 0},
 score_prompt="Playful myth-buster underscore with a 1940s twist: bouncy pizzicato and a sly clarinet under the setup, a comic 'busted!' brass hit at the 'no superpower' reveal around 20 seconds, then a swinging big-band wartime-radio groove with radar-ping blips for the WWII story, ending in a cheeky upbeat swing for the loop. No vocals.",
 hooks=[{"hi": "[excited] गाजर खाने से, अँधेरे में दिखने लगता है? ये एक मिथ है!", "en": "Carrots give night vision? Myth!", "card": ["GAAJAR = NIGHT VISION?", "MYTH!"]},
        {"hi": "[curious] एक युद्ध की वजह से, पूरी दुनिया गाजर के बारे में, ग़लत मानने लगी!", "en": "A war made the world believe a carrot myth!", "card": ["EK YUDDH NE", "GAAJAR KA MYTH PHAILAAYA!"]}])
