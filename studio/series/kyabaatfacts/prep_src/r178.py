import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R178", title="Duniya ka sabse bada cricket stadium: Ahmedabad", category="Duniya Ke Record",
 shots=[
  {"en": "The world's biggest cricket stadium is in India! In Ahmedabad, where about 1,32,000 people can sit.",
   "units": ["[excited] दुनिया का सबसे बड़ा क्रिकेट स्टेडियम, भारत में है!", "[amazed] अहमदाबाद में, जहाँ करीब एक लाख बत्तीस हज़ार लोग बैठ सकते हैं!"],
   "card": [["DUNIYA KA SABSE BADA", None], ["CRICKET STADIUM: INDIA!", "#FF4B3E"]]},
  {"en": "This is the Narendra Modi Stadium in Motera, Ahmedabad. The old Motera stadium was knocked down in 2015, and the new one took five years to build.",
   "units": ["[curious] ये है, नरेंद्र मोदी स्टेडियम, अहमदाबाद के मोटेरा में.", "[excited] पुराना मोटेरा स्टेडियम, दो हज़ार पंद्रह में तोड़ा गया, और नया बनने में, पाँच साल लगे."],
   "cite": "Wikipedia · ICC"},
  {"en": "It spreads over 63 acres, with 11 centre pitches and four dressing rooms!",
   "units": ["[curious] ये तिरसठ एकड़ ज़मीन पर फैला है.", "[impressed] इसमें ग्यारह मेन पिचें हैं, और चार ड्रेसिंग रूम!"],
   "cite": "Wikipedia · Wisden"},
  {"en": "The record used to belong to Australia's Melbourne Cricket Ground, about 1 lakh seats. But Ahmedabad beat it: about 1,32,000! Kya baat hai!",
   "units": ["[curious] पहले ये रिकॉर्ड था, ऑस्ट्रेलिया के मेलबर्न क्रिकेट ग्राउंड के पास, करीब एक लाख सीटें.", "[amazed] पर अहमदाबाद ने उसे पीछे छोड़ दिया: करीब एक लाख बत्तीस हज़ार!", "क्या बात है!"],
   "cite": "Wikipedia (MCG · Narendra Modi Stadium)", "reveal": True},
  {"en": "One honest note: Guinness World Records lists its capacity as 1,10,000. Even so, by either count, it's the world's biggest cricket ground!",
   "units": ["[serious] एक बात ईमानदारी से: गिनीज़ वर्ल्ड रिकॉर्ड्स में, इसकी क्षमता एक लाख दस हज़ार लिखी है.", "[excited] फिर भी, दोनों गिनती में, ये दुनिया का सबसे बड़ा क्रिकेट ग्राउंड है!"],
   "cite": "Guinness World Records · Wikipedia"},
  {"en": "It hosted the 2023 Cricket World Cup final, and the 2026 T20 World Cup final too!",
   "units": ["[excited] यहाँ दो हज़ार तेईस वर्ल्ड कप का फ़ाइनल हुआ...", "[amazed] और दो हज़ार छब्बीस टी-ट्वेंटी वर्ल्ड कप का फ़ाइनल भी!"],
   "cite": "Wikipedia · ICC"},
  {"en": "So next time someone talks about the world's biggest cricket stadium... remember, it's in India, in Ahmedabad!",
   "units": ["[playfully] तो अगली बार, सबसे बड़े क्रिकेट स्टेडियम की बात हो...", "[excited] याद रखना, वो भारत में है, अहमदाबाद में!"]},
  {"cta": True}],
 claims=[
  {"claim": "Narendra Modi Stadium (Motera, Ahmedabad) is the world's largest cricket stadium, total capacity about 132,000", "ref": "Wikipedia (Narendra Modi Stadium, citing BCCI/ICC/Reuters/BBC); ICC venue page", "sources": ["https://en.wikipedia.org/wiki/Narendra_Modi_Stadium", "https://www.icc-cricket.com/tournaments/cricketworldcup/venues/narendra-modi-stadium"]},
  {"claim": "Guinness World Records lists the largest cricket ground (Narendra Modi Stadium) at 110,000 seats (entry dated 24 Feb 2021); architects also give 110,000", "ref": "Guinness World Records; Wikipedia", "sources": ["https://www.guinnessworldrecords.com/world-records/113983-largest-cricket-ground", "https://en.wikipedia.org/wiki/Narendra_Modi_Stadium"]},
  {"claim": "Old stadium demolished in 2015; new one built 2015-2020 (about five years), opened 24 Feb 2020; 63 acres; 11 centre pitches; four dressing rooms", "ref": "Wikipedia; Wisden", "sources": ["https://en.wikipedia.org/wiki/Narendra_Modi_Stadium", "https://www.wisden.com/amp/series/indian-premier-league-2023/cricket-news/ipl-2023-narendra-modi-stadium-venue-details-capacity-past-records-final"]},
  {"claim": "It replaced the Melbourne Cricket Ground (capacity 100,024) as the world's largest cricket stadium", "ref": "Wikipedia (Narendra Modi Stadium; Melbourne Cricket Ground)", "sources": ["https://en.wikipedia.org/wiki/Narendra_Modi_Stadium", "https://en.wikipedia.org/wiki/Melbourne_Cricket_Ground"]},
  {"claim": "Hosted the 2023 Cricket World Cup final and the 2026 Men's T20 World Cup final", "ref": "Wikipedia; ICC", "sources": ["https://en.wikipedia.org/wiki/Narendra_Modi_Stadium", "https://www.icc-cricket.com/tournaments/mens-t20-world-cup-2026/venues/icc-men-s-t20-world-cup-2026-narendra-modi-stadium"]}],
 research="""# R178 · Duniya ka sabse bada cricket stadium: Ahmedabad (Duniya Ke Record)

Researched 4 Dec 2026. Network note: Wikipedia pages could be read by curl; ICC, Guinness, Wisden, Populous pages could not be read here (blocked/empty), so those are "snippet only".

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | World's largest cricket stadium, total capacity ~132,000 | Wikipedia "Narendra Modi Stadium" (infobox cites BBC, Reuters, BCCI, ICC media guide) ; ICC venue page ; Evening Standard/Yahoo "132,000-seater" | Wikipedia page read; ICC/Standard snippet only |
| C2 | Guinness lists 110,000 (24 Feb 2021); architects say 110,000 | Guinness World Records "Largest cricket ground" ; Wikipedia footnote (architects' figure) | Guinness snippet only; Wikipedia page read |
| C3 | Demolished 2015, built 2015-2020 (5 years), opened 24 Feb 2020, 63 acres, 11 centre pitches, 4 dressing rooms | Wikipedia ; Wisden venue guide | Wikipedia page read; Wisden snippet only |
| C4 | Replaced MCG (100,024) as largest cricket stadium | Wikipedia (both pages) | page read |
| C5 | 2023 World Cup final + 2026 T20 World Cup final | Wikipedia ; ICC T20 WC 2026 venue page | Wikipedia page read; ICC snippet only |

Reframed: the capacity is not one agreed number. Narration says "about 1,32,000" (official/BCCI/ICC figure) and adds the honest note that Guinness lists 1,10,000; either way it beats the MCG (~1,00,024).
Dropped: "largest stadium of any kind" (Guinness says Rungrado 1st of May Stadium in Pyongyang is bigger), red/black soil pitch detail (low-authority source only), cost (₹800 crore, single source), record attendances (events conflict: Namaste Trump ~125,000 vs Coldplay 111,989), match results.
## Proof photos: see script.json → media (aerial view, view from the gallery). No crowds close up, no logos.
""",
 vis_js="""const VIS = {
  1: { bg: 'sky', hero: { emoji: '🏟️', anim: 'pulse' }, hero2: { emoji: '🏏', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'sky', proof: { key: 'aerial', at: 0.3, len: 's2+1.2', label: 'ASLI · NARENDRA MODI STADIUM', credit: 'Brihaspati · Wikimedia · CC BY-SA 4.0', focus: [0.62, 0.5], zoom: 1.35, notes: [{ x: 0.62, y: 0.5, r: 0.3, at: 1.2, text: 'MOTERA, AHMEDABAD', tx: 0.35, ty: 0.9 }] },
       hero: { emoji: '🏗️', anim: 'bob' }, labels: [{ text: '2015: PURAANA TOOTA', at: 's2+1.2', until: 's2+2.2', fill: KB.Y }], stamp: { text: '5 SAAL MEIN BANA!', at: 's2+2.2', y: 560, size: 84 } },
  3: { bg: 'sky', proof: { key: 'gallery', at: 0.3, len: 4.2, label: 'ASLI · ANDAR KA NAZAARA', credit: 'A Cricket Premi · Wikimedia · CC BY-SA 4.0', focus: [0.54, 0.5], zoom: 1.4, notes: [{ x: 0.54, y: 0.48, r: 0.08, at: 1.4, shape: 'box', text: 'YAHAN 11 PITCHES', tx: 0.5, ty: 0.82 }] },
       hero: { emoji: '🏏', anim: 'shake' }, counter: { from: 0, to: 63, unit: 'ACRE', at: 4.5, dur: 1.0, until: 'end-1.6', y: 560, col: KB.INK }, stamp: { text: '11 PITCH · 4 DRESSING ROOM', at: 'end-1.6', y: 600, size: 58 } },
  4: { bg: 'sky', hero: { emoji: '🏆', anim: 'pulse' }, compare: { a: ['MELBOURNE (MCG)', 100024], b: ['AHMEDABAD', 132000], at: 0.6, until: 's2+1.6', y: 480 },
       stamp: { text: 'AHMEDABAD AAGE!', at: 's2+1.6', y: 560, size: 90 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '📖', anim: 'bob' }, labels: [{ text: 'GUINNESS: 1,10,000 SEATS', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PHIR BHI NO. 1!', at: 's2+0.3', y: 560, size: 100 } },
  6: { bg: 'night', hero: { emoji: '🏆', anim: 'pulse' }, list: { items: ['2023 WORLD CUP FINAL', '2026 T20 WORLD CUP FINAL'], times: [0.6, 's2'], y: 480 } },
  7: { bg: 'sky', hero: { emoji: '🇮🇳', anim: 'bob' }, labels: [{ text: 'SABSE BADA STADIUM?', at: 0.2, until: 's2' }],
       stamp: { text: 'INDIA, AHMEDABAD!', at: 's2+0.3', size: 88 } },
  8: { cta: true },
};""",
 photos={"aerial": "proof_aerial.jpg", "gallery": "proof_gallery.jpg"},
 avoid=["'largest stadium of any kind' (Guinness: Pyongyang's Rungrado is bigger)", "red/black soil pitch claims", "match results", "political framing of the name"],
 verify_note="Largest cricket stadium, ~132,000 official capacity (Guinness lists 110,000), demolished 2015 and rebuilt in ~5 years, 63 acres, 11 centre pitches, replaced MCG (100,024), 2023 WC and 2026 T20 WC finals (Wikipedia, ICC, Guinness, Wisden).",
 caption="Duniya ka sabse bada cricket stadium Bhaarat mein hai! Ahmedabad mein, jahaan kareeb 1,32,000 log baith sakte hain 🏟️\n\nNarendra Modi Stadium, Motera: puraana stadium 2015 mein toda gaya aur naya banne mein 5 saal lage. 63 acre, 11 main pitches, 4 dressing room! Pehle record Melbourne Cricket Ground ke paas tha (kareeb 1 lakh seats). Imaandaari se: Guinness World Records mein capacity 1,10,000 likhi hai, phir bhi dono ginti mein yeh No. 1 cricket ground hai. Yahaan 2023 World Cup final aur 2026 T20 World Cup final hua.\n\nSources: Wikipedia, ICC, Guinness World Records, Wisden.\nPhotos: Wikimedia Commons (credits on screen).\n\nComment karo: tum yahaan match dekhne gaye ho? 👇",
 yt_title="Duniya Ka Sabse Bada Cricket Stadium: Ahmedabad! 🏟️ | Kya Baat Facts #Shorts",
 comment="Yahaan match dekhne gaye ho? 👇",
 tags=["#KyaBaatFacts", "#DuniyaKeRecord", "#Cricket", "#Ahmedabad", "#Stadium", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "DUNIYA KA SABSE BADA", "stamp": "CRICKET STADIUM: INDIA!", "line": "Narendra Modi Stadium, Ahmedabad", "badge": "DUNIYA KE RECORD", "art_shift": 0},
 score_prompt="Big stadium sports anthem underscore: distant crowd-like swells and tabla with stomping percussion, building anticipation under the setup, a huge triumphant brass-and-dhol lift at the 'Ahmedabad beat Melbourne' reveal around 30 seconds, then a pumping festive cricket-match groove for the loop ending. No vocals, no real crowd chants.",
 hooks=[{"hi": "[excited] दुनिया का सबसे बड़ा क्रिकेट स्टेडियम, भारत में है!", "en": "The world's biggest cricket stadium is in India!", "card": ["DUNIYA KA SABSE BADA", "CRICKET STADIUM: INDIA!"]},
        {"hi": "[curious] एक लाख बत्तीस हज़ार लोग, एक साथ, एक ही मैच देखें, कहाँ?", "en": "1,32,000 people watching one match. Where?", "card": ["1,32,000 LOG", "EK HI STADIUM MEIN!"]}])
