import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R173", title="Ek shehar jahan 2 mahine suraj nahi ugta (Utqiagvik)", category="Ajeeb Duniya",
 shots=[
  {"en": "There's a town where the sun doesn't rise for about two months! It's called Utqiagvik!",
   "units": ["[excited] एक शहर है, जहाँ क़रीब दो महीने, सूरज उगता ही नहीं!", "[amazed] नाम है, उत्कियाग्विक!"],
   "card": [["2 MAHINE TAK", None], ["SURAJ NAHI UGTA!", "#FF4B3E"]]},
  {"en": "This is Utqiagvik in Alaska, the northernmost city in the United States. Until 2016, it was called Barrow.",
   "units": ["[curious] ये है उत्कियाग्विक, Alaska में, America का सबसे उत्तर वाला शहर.", "[curious] दो हज़ार सोलह तक, इसका नाम Barrow था."],
   "cite": "Wikipedia (Utqiagvik, Alaska)"},
  {"en": "Every year, the sun sets here around November 18... and doesn't come back up until around January 23!",
   "units": ["[curious] हर साल, क़रीब अठारह नवंबर को, यहाँ सूरज डूबता है...", "[amazed] और फिर, क़रीब तेईस जनवरी तक, ऊपर ही नहीं आता!"],
   "cite": "Wikipedia · The Washington Post"},
  {"en": "That's about 66 days without a single sunrise! It's called the polar night. Kya baat hai!",
   "units": ["[curious] यानी, क़रीब छियासठ दिन, एक भी sunrise नहीं!", "[amazed] इसे कहते हैं, polar night!", "क्या बात है!"],
   "cite": "Wikipedia · The Washington Post", "reveal": True},
  {"en": "But it isn't pitch dark all day: the sun stays just below the horizon, so at first there are about 6 hours of twilight a day, and around 3 hours in late December.",
   "units": ["[serious] पर पूरे दिन घुप अंधेरा नहीं होता: सूरज horizon के ठीक नीचे रहता है.", "[curious] तो शुरू में, रोज़ क़रीब छह घंटे हल्की रोशनी रहती है, और दिसंबर के आख़िर में, क़रीब तीन घंटे."],
   "cite": "Wikipedia (Utqiagvik, Alaska)"},
  {"en": "And in summer it flips! From around May 10 to early August, for about 83 days, the sun doesn't set at all!",
   "units": ["[excited] और गर्मियों में, सब उल्टा!", "[amazed] मई से अगस्त की शुरुआत तक, क़रीब तिरासी दिन, सूरज डूबता ही नहीं!"],
   "cite": "Wikipedia (Utqiagvik, Alaska)"},
  {"en": "So say good morning there in winter... but the sun will rise two months later!",
   "units": ["[playfully] तो सर्दियों में वहाँ, good morning बोलो...", "[laughs] पर सूरज, दो महीने बाद उगेगा!"]},
  {"cta": True}],
 claims=[
  {"claim": "Utqiagvik, Alaska is the northernmost city in the United States; it was renamed from Barrow in 2016 (effective 1 Dec 2016)", "ref": "Wikipedia (Utqiagvik, Alaska); Anchorage Daily News", "sources": ["https://en.wikipedia.org/wiki/Utqia%C4%A1vik,_Alaska", "https://www.adn.com/alaska-news/rural-alaska/2016/10/29/barrows-new-name-is-its-old-one-utqiagvik-local-inupiaq-leaders-hope-its-use-heals-as-it-teaches/"]},
  {"claim": "The sun sets around 18 November and stays below the horizon until around 23 January: a polar night of about 66 days", "ref": "Wikipedia (Utqiagvik, Alaska); The Washington Post", "sources": ["https://en.wikipedia.org/wiki/Utqia%C4%A1vik,_Alaska", "https://www.washingtonpost.com/weather/2020/11/18/polar-night-utqiagvik-darkness/"]},
  {"claim": "At the start of the polar night there are about 6 hours of civil twilight, about 3 hours at the winter solstice", "ref": "Wikipedia (Utqiagvik, Alaska)", "sources": ["https://en.wikipedia.org/wiki/Utqia%C4%A1vik,_Alaska", "https://www.washingtonpost.com/weather/2020/11/18/polar-night-utqiagvik-darkness/"]},
  {"claim": "Midnight sun from around 10-11 May to 1-2 August: the sun does not set for about 83 days", "ref": "Wikipedia (Utqiagvik, Alaska)", "sources": ["https://en.wikipedia.org/wiki/Utqia%C4%A1vik,_Alaska", "https://en.wikipedia.org/wiki/Midnight_sun"]}],
 research="""# R173 · Ek shehar jahan 2 mahine suraj nahi ugta (Utqiagvik) (Ajeeb Duniya)

Researched 4-6 Dec 2026. Wikipedia read via curl (rendered page + raw wikitext); Washington Post and Anchorage Daily News are blocked by
this session's network (cited by Wikipedia; "snippet only").

| # | Claim | Sources | Checked |
|---|---|---|---|
| C1 | Northernmost US city ("The Northernmost American City"); renamed from Barrow 1 Dec 2016 | https://en.wikipedia.org/wiki/Utqia%C4%A1vik,_Alaska ; Anchorage Daily News (2016) | page read ; ADN snippet only |
| C2 | Sun sets 18 Nov, below horizon until 23 Jan, ~66 days | Wikipedia ; Washington Post (Cappucci, 18 Nov 2020, "66 days of darkness") | page read ; WaPo snippet only |
| C3 | ~6 h civil twilight at start, ~3 h at solstice | Wikipedia | page read |
| C4 | Midnight sun 10/11 May to 1/2 Aug, 83 days | Wikipedia | page read |

Notes: dates shift by a day with leap years, so the narration says "kareeb" (around). Title "2 mahine" ≈ 66 days: fine. Twilight twist added
so nobody thinks it's pitch dark 24 hours. Population (4,927, 2020) skipped.
## Proof photo: Commons "Barrow Alaska.jpg" (Andrei from New York City/Juneau, CC BY 2.0), shot 2: a street in Utqiagvik (no people). A NOAA/CIRA
midnight-sun satellite image was planned for shot 6 but Commons rate-limited the download; drawn art there.
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '🌑', anim: 'pulse' }, hero2: { emoji: '🏘️', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'night', proof: { key: 'utq', at: 0.3, len: 's2+1.2', label: 'ASLI · UTQIAGVIK, ALASKA', credit: 'Andrei from New York City/Juneau · Wikimedia · CC BY 2.0', focus: [0.5, 0.55], zoom: 1.35, notes: [{ x: 0.62, y: 0.55, r: 0.1, at: 1.3, text: 'USA KA SABSE UTTARI SHEHAR', tx: 0.5, ty: 0.85 }] },
       hero: { emoji: '🧭', anim: 'spin' }, stamp: { text: '2016 TAK: BARROW', at: 's2+1.3', y: 560, size: 84 } },
  3: { bg: 'sunset', hero: { emoji: '🌅', anim: 'bob' }, hero2: { emoji: '🌑', at: 's2', anim: 'pulse' }, labels: [{ text: '~18 NOVEMBER · SURAJ DOOBA', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '~23 JANUARY TAK NAHI!', at: 's2+0.3', y: 560, size: 76 } },
  4: { bg: 'night', hero: { emoji: '🌌', anim: 'pulse' },
       counter: { from: 0, to: 66, unit: 'DIN', at: 0.4, dur: 1.4, y: 700, col: KB.Y, size: 120 },
       stamp: { text: 'POLAR NIGHT!', at: 's2+0.1', y: 470, size: 96 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🌆', anim: 'bob' }, labels: [{ text: 'SURAJ HORIZON KE THEEK NEECHE', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '~6 GHANTE HALKI ROSHNI', at: 's2+0.3', y: 560, size: 70 } },
  6: { bg: 'sky', hero: { emoji: '☀️', anim: 'spin' }, labels: [{ text: 'GARMIYON MEIN ULTA!', at: 0.2, until: 's2', fill: KB.W }],
       counter: { from: 0, to: 83, unit: 'DIN', at: 's2', dur: 1.2, y: 700, col: KB.Y, size: 110 },
       stamp: { text: 'SURAJ DOOBTA HI NAHI!', at: 's2+1.4', y: 520, size: 70 } },
  7: { bg: 'night', hero: { emoji: '🌙', anim: 'bob' }, hero2: { emoji: '😴', at: 's2', anim: 'bob' }, labels: [{ text: 'GOOD MORNING...?', at: 0.2, until: 's2' }],
       stamp: { text: '2 MAHINE BAAD SUNRISE!', at: 's2+0.3', size: 74 } },
  8: { cta: true },
};""",
 photos={"utq": "proof_utq.jpg"},
 media=[{"file": "src/proof_utq.jpg", "what": "A street in Utqiagvik (Barrow), Alaska", "source": "https://commons.wikimedia.org/w/index.php?curid=4338654", "license": "CC BY 2.0", "credit": "Andrei from New York City/Juneau, U.S.A. / Wikimedia Commons", "shot": 2}],
 avoid=["'pitch dark for 2 months' (there is twilight)", "exact dates without 'around'", "population figures"],
 verify_note="Northernmost US city, renamed from Barrow 2016; sun sets ~18 Nov, returns ~23 Jan, ~66-day polar night; ~6 h twilight at start, ~3 h at solstice; 83-day midnight sun (Wikipedia Utqiagvik, Washington Post).",
 caption="Ek shehar hai jahan kareeb 2 mahine suraj ugta hi nahi: Utqiagvik, Alaska! 🌑\n\nYeh America ka sabse uttar waala shehar hai (2016 tak naam Barrow tha). Har saal kareeb 18 November ko suraj doobta hai aur kareeb 23 January tak upar nahi aata: lagbhag 66 din ki polar night! Par ghup andhera nahi: suraj horizon ke theek neeche rehta hai, toh roz kuch ghante halki roshni rehti hai. Aur garmiyon mein ulta: kareeb 83 din suraj doobta hi nahi!\n\nSources: Wikipedia (Utqiagvik, Alaska), The Washington Post.\nPhoto: Andrei from New York City/Juneau, CC BY 2.0, Wikimedia Commons.\n\nComment karo: tum 66 din bina sunrise reh paoge? 👇",
 yt_title="Yahan 2 Mahine Suraj Nahi Ugta! 🌑 Utqiagvik, Alaska | Kya Baat Facts #Shorts",
 comment="Tum 66 din bina sunrise reh paoge? 👇",
 tags=["#KyaBaatFacts", "#AjeebDuniya", "#Utqiagvik", "#Alaska", "#PolarNight", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "2 MAHINE TAK", "stamp": "SURAJ NAHI UGTA!", "line": "Utqiagvik, Alaska", "badge": "AJEEB DUNIYA", "art_shift": 0},
 score_prompt="Arctic night underscore: cold airy pads, soft wind and a slow music-box motif under the setup, a deepening, icy tension as the sun sets for good, a shimmering aurora-like lift at the '66 days without sunrise' reveal around 25 seconds, a warm sunny flip for the midnight-sun part, then a cosy playful groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] एक शहर है, जहाँ क़रीब दो महीने, सूरज उगता ही नहीं!", "en": "A town where the sun doesn't rise for 2 months!", "card": ["2 MAHINE TAK", "SURAJ NAHI UGTA!"]},
        {"hi": "[curious] छियासठ दिन, एक भी sunrise नहीं! ऐसा शहर सच में है!", "en": "66 days, not one sunrise!", "card": ["66 DIN", "EK BHI SUNRISE NAHI!"]}])
