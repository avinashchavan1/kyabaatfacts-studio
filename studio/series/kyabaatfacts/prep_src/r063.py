import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R063", title="Snakes & Ladders aur Ludo: dono India ke khel!", category="Kisne Banaya?",
 shots=[
  {"en": "Snakes & Ladders and Ludo... both games were India's gift to the world!",
   "units": ["[excited] साँप-सीढ़ी और लूडो...", "[amazed] दोनों खेल, भारत ने दुनिया को दिए!"],
   "card": [["SAANP-SEEDHI + LUDO", None], ["DONO INDIA KE!", "#FF4B3E"]]},
  {"en": "The old form of Snakes & Ladders was called Gyan Chaupar, or Moksha Patam.",
   "units": ["[curious] साँप-सीढ़ी का पुराना नाम था...", "[playfully] ज्ञान चौपड़, या मोक्ष पटम!"],
   "cite": "Indian Culture portal (Govt of India) · Scroll"},
  {"en": "It taught a lesson of karma: ladders were good deeds, snakes were vices, and the last square was moksha.",
   "units": ["[curious] ये कर्म का सबक सिखाता था...", "[excited] सीढ़ी यानी अच्छे काम, साँप यानी बुराइयाँ... और आख़िरी ख़ाना, मोक्ष!"],
   "cite": "Scroll · Deccan Herald"},
  {"en": "In the 19th century the British took it to England... and a lesson about the soul became a kids' game! Kya baat hai!",
   "units": ["[curious] उन्नीसवीं सदी में अंग्रेज़ इसे इंग्लैंड ले गए...", "[amazed] और आत्मा का सबक, बन गया बच्चों का खेल!", "क्या बात है!"],
   "cite": "Scroll · Country Life", "reveal": True},
  {"en": "And Ludo comes from India's Pachisi. At Fatehpur Sikri there's even a courtyard called the 'Pachisi Court', a giant board in stone!",
   "units": ["[curious] और लूडो आया है भारत के पचीसी से.", "[excited] फ़तेहपुर सीकरी में तो एक आँगन है, जिसे 'पचीसी कोर्ट' कहते हैं... पत्थर पे बना विशाल बोर्ड!"],
   "cite": "PBS · Archnet · Lonely Planet"},
  {"en": "So next time a snake bites you or your piece gets cut... remember, these games are from India!",
   "units": ["[playfully] तो अगली बार साँप काटे, या गोटी कटे...", "[excited] याद रखना, ये खेल भारत के हैं!"]},
  {"cta": True}],
 claims=[
  {"claim": "Snakes and Ladders descends from the Indian game Gyan Chaupar / Moksha Patam (exact origins debated)", "ref": "Indian Culture portal (Govt of India); Scroll", "sources": ["https://indianculture.gov.in/timeless-trends/games/title=Gyan-Chaupar/nid=3000412", "https://scroll.in/article/972864/gyan-chaupar-to-snakes-and-ladders-how-a-game-about-a-karmic-journey-became-a-plaything-for-kids"]},
  {"claim": "The board taught karma: ladders as virtues, snakes as vices, the final square as moksha", "ref": "Scroll; Deccan Herald", "sources": ["https://scroll.in/article/972864/gyan-chaupar-to-snakes-and-ladders-how-a-game-about-a-karmic-journey-became-a-plaything-for-kids", "https://www.deccanherald.com/features/an-indian-game-that-transfixed-victorian-england-1230460.html"]},
  {"claim": "British officers brought it to England in the 19th century, where it became a children's game", "ref": "Scroll; Country Life", "sources": ["https://www.countrylife.co.uk/luxury/art-and-antiques/curious-questions-where-did-the-snakes-and-ladders-board-game-come-from"]},
  {"claim": "Ludo/Parcheesi derive from the Indian game Pachisi; Fatehpur Sikri has a courtyard laid out as a Pachisi board ('Pachisi Court')", "ref": "PBS; Archnet; Lonely Planet", "sources": ["https://www.pbs.org/thestoryofindia/gallery/photos/15.html", "https://next.archnet.org/sites/6438", "https://www.lonelyplanet.com/pois/1294056"]}],
 research="""# R063 · Snakes & Ladders aur Ludo: dono India ke khel! (Kisne Banaya?)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Gyan Chaupar / Moksha Patam → Snakes & Ladders (origins debated) | https://indianculture.gov.in/timeless-trends/games/title=Gyan-Chaupar/nid=3000412 ; Scroll |
| C2 | Ladders = virtues, snakes = vices, last square = moksha | Scroll ; Deccan Herald |
| C3 | 19th c. British took it to England → kids' game | Scroll ; https://www.countrylife.co.uk/luxury/art-and-antiques/curious-questions-where-did-the-snakes-and-ladders-board-game-come-from |
| C4 | Pachisi → Ludo/Parcheesi; Pachisi Court at Fatehpur Sikri | https://www.pbs.org/thestoryofindia/gallery/photos/15.html ; https://next.archnet.org/sites/6438 |

Skipped (disputed): Dnyaneshwar inventing it in the 13th c.; Akbar playing with living pawns (historians doubt it); 1896 Ludo patent (not verified).

## Proof photos: TODO `board` (shot 3): an old Gyan Chaupar board (museum, public domain); `court` (shot 5): the Pachisi Court, Fatehpur Sikri (no crowds).
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🐍', anim: 'shake' }, hero2: { emoji: '🎲', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '🪜', anim: 'bob' }, list: { items: ['GYAN CHAUPAR', 'MOKSHA PATAM'], at: 0.6, gap: 1.6, y: 420 } },
  3: { bg: 'yellow', proof: { key: 'board', at: 0.4, len: 's2+0.3', label: 'ASLI · PURAANA GYAN CHAUPAR', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🕉️', anim: 'pulse' }, list: { items: ['SEEDHI = ACHHE KAAM', 'SAANP = BURAIYAN', 'AAKHRI KHAANA = MOKSHA'], at: 's2+0.3', gap: 0.9, y: 380 } },
  4: { bg: 'yellow', hero: { emoji: '🚢', anim: 'fly' }, labels: [{ text: '1800s · INGLAND', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🧒', at: 's2', anim: 'bob' }, stamp: { text: 'SABAK → BACHCHON KA KHEL!', at: 's2+0.3', y: 560, size: 64 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🎲', anim: 'shake' }, labels: [{ text: 'PACHISI → LUDO', at: 0.2, until: 's2', fill: KB.Y }],
       proof: { key: 'court', at: 's2', len: 4.0, label: 'ASLI · PACHISI COURT, FATEHPUR SIKRI', credit: '', focus: [0.5, 0.5], zoom: 1.3 } },
  6: { bg: 'yellow', hero: { emoji: '🐍', anim: 'shake' }, labels: [{ text: 'SAANP KAATE YA GOTI KATE...', at: 0.2, until: 's2' }],
       stamp: { text: 'KHEL INDIA KE HAIN!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"board": "proof_board.jpg", "court": "proof_court.jpg"},
 avoid=["Akbar's living-pawn story as fact", "a named inventor or exact century for Gyan Chaupar"],
 verify_note="Gyan Chaupar/Moksha Patam → Snakes & Ladders, karma lesson, taken to England (Indian Culture portal, Scroll, Deccan Herald, Country Life); Pachisi → Ludo, Pachisi Court (PBS, Archnet).",
 caption="Saanp-seedhi aur Ludo, dono khel Bharat ne duniya ko diye! 🐍🪜🎲\n\nSaanp-seedhi ka puraana roop tha Gyan Chaupar ya Moksha Patam: seedhi = achhe kaam, saanp = buraiyan, aakhri khaana = moksha! 1800s mein angrez ise England le gaye aur yeh bachchon ka khel ban gaya. Aur Ludo aaya Pachisi se; Fatehpur Sikri mein to 'Pachisi Court' naam ka patthar ka bada board hai!\n\nSources: Indian Culture portal (Govt of India), Scroll, Deccan Herald, Country Life, PBS, Archnet.\n\nComment karo: Ludo mein tumhara favourite rang? 👇",
 yt_title="Saanp-Seedhi Aur Ludo: Dono India Ke Khel! 🐍🎲 | Kya Baat Facts #Shorts",
 comment="Ludo ka favourite rang? 👇",
 tags=["#KyaBaatFacts", "#KisneBanaya", "#SnakesAndLadders", "#Ludo", "#History", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SAANP-SEEDHI + LUDO", "stamp": "DONO INDIA KE!", "line": "Board games India gave the world", "badge": "KISNE BANAYA?", "art_shift": 0},
 score_prompt="Playful, folk-flavoured game-night underscore: dholak, rolling-dice percussion and a bouncy sarangi melody, a rising-ladder motif and a slithery snake slide, a cheeky lift at the 'became a kids' game' reveal around 30 seconds, fun for the loop. No vocals.",
 hooks=[{"hi": "[excited] साँप-सीढ़ी और लूडो... दोनों खेल, भारत ने दुनिया को दिए!", "en": "Snakes & Ladders and Ludo: both from India!", "card": ["SAANP-SEEDHI + LUDO", "DONO INDIA KE!"]},
        {"hi": "[curious] साँप-सीढ़ी असल में बच्चों का खेल नहीं, कर्म का सबक था!", "en": "Snakes & Ladders was a lesson in karma!", "card": ["SAANP-SEEDHI =", "KARMA KA SABAK!"]}])
