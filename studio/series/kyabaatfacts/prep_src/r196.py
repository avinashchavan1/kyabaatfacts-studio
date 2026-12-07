import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R196", title="Agar tum black hole mein gir jao toh? (spaghettification)", category="Agar Aisa Ho Toh?",
 shots=[
  {"en": "If you fell into a black hole, you'd be stretched like a noodle! Scientists actually call it 'spaghettification'.",
   "units": ["[excited] अगर तुम ब्लैक होल में गिर जाओ, तो नूडल की तरह खिंच जाओगे!", "[playfully] वैज्ञानिक इसे सच में कहते हैं, spaghettification!"],
   "card": [["BLACK HOLE MEIN GIRE?", None], ["NOODLE BAN JAOGE!", "#FF4B3E"]]},
  {"en": "Here's what physicists and NASA say. Say you fall feet first: gravity pulls your feet much harder than your head, because they're closer.",
   "units": ["[curious] फ़िज़िसिस्ट्स और NASA यही बताते हैं.", "[curious] मान लो तुम पैरों के बल गिरो: पैर पास हैं, तो ग्रैविटी, पैरों को सिर से कहीं ज़्यादा खींचती है."],
   "cite": "Wikipedia: Spaghettification · NASA"},
  {"en": "That difference, called a tidal force, stretches you long from top to bottom and squeezes you thin from the sides.",
   "units": ["[curious] इस फ़र्क़ को, टाइडल फ़ोर्स कहते हैं.", "[intense] ये तुम्हें ऊपर-नीचे लंबा खींचता है, और साइड से पतला दबाता है."],
   "cite": "Wikipedia: Spaghettification"},
  {"en": "And the twist: a small black hole would stretch you apart before you even reach its edge. But a giant one? You could cross the edge without noticing anything! Kya baat hai!",
   "units": ["[curious] और ट्विस्ट ये: छोटा ब्लैक होल, तुम्हें उसके किनारे तक पहुँचने से पहले ही, खींच डालेगा.", "[amazed] पर एक विशाल ब्लैक होल? उसका किनारा, तुम बिना कुछ महसूस किए, पार कर सकते हो!", "क्या बात है!"],
   "cite": "Wikipedia: Spaghettification · NASA Goddard", "reveal": True},
  {"en": "In NASA's 2024 supercomputer simulation of a black hole 4.3 million times our Sun's mass, the camera crosses the edge, and spaghettification comes only about 12.8 seconds later.",
   "units": ["[curious] NASA के दो हज़ार चौबीस के सुपरकंप्यूटर सिमुलेशन में, सूरज से तैंतालीस लाख गुना भारी ब्लैक होल...", "[intense] कैमरा किनारा पार करता है, और लगभग बारह दशमलव आठ सेकंड बाद, spaghettification!"],
   "cite": "NASA Goddard (2024)"},
  {"en": "And a friend watching from far away? They'd see you slow down, turn redder, and never quite cross the edge.",
   "units": ["[curious] और दूर से देखता दोस्त?", "[whispers] उसे तुम धीमे होते, लाल पड़ते दिखोगे, और किनारा पार करते, कभी दिखोगे ही नहीं."],
   "cite": "Wikipedia: Event horizon"},
  {"en": "So, black hole: better to just watch it from far away... than become a noodle!",
   "units": ["[playfully] तो ब्लैक होल को, दूर से ही देखो...", "[laughs] वरना, नूडल बन जाओगे!"]},
  {"cta": True}],
 claims=[
  {"claim": "Spaghettification ('noodle effect') is the vertical stretching and horizontal compression of objects in a very strong non-uniform gravitational field; the term was popularised by Stephen Hawking", "ref": "Wikipedia: Spaghettification; NASA", "sources": ["https://en.wikipedia.org/wiki/Spaghettification", "https://science.nasa.gov/universe/black-holes/supermassive-black-holes/new-nasa-black-hole-visualization-takes-viewers-beyond-the-brink/"]},
  {"claim": "Tidal forces arise because the nearer part of a body is pulled harder than the farther part", "ref": "Wikipedia: Spaghettification", "sources": ["https://en.wikipedia.org/wiki/Spaghettification", "https://science.nasa.gov/universe/black-holes/supermassive-black-holes/new-nasa-black-hole-visualization-takes-viewers-beyond-the-brink/"]},
  {"claim": "Stellar-mass black holes have smaller horizons and stronger tidal forces; for a supermassive black hole the destructive point lies inside the horizon, so an astronaut could cross the horizon without noticing significant tidal forces", "ref": "Wikipedia: Spaghettification; NASA Goddard", "sources": ["https://en.wikipedia.org/wiki/Spaghettification", "https://science.nasa.gov/universe/black-holes/supermassive-black-holes/new-nasa-black-hole-visualization-takes-viewers-beyond-the-brink/"]},
  {"claim": "NASA Goddard's 2024 simulation of a 4.3-million-solar-mass black hole: after crossing the horizon, spaghettification is about 12.8 seconds away", "ref": "NASA Goddard (2024); NASA SVS", "sources": ["https://science.nasa.gov/universe/black-holes/supermassive-black-holes/new-nasa-black-hole-visualization-takes-viewers-beyond-the-brink/", "https://svs.gsfc.nasa.gov/14576"]},
  {"claim": "To a distant observer an infalling object appears to slow down, redden and never quite cross the horizon", "ref": "Wikipedia: Event horizon", "sources": ["https://en.wikipedia.org/wiki/Event_horizon", "https://science.nasa.gov/universe/black-holes/supermassive-black-holes/new-nasa-black-hole-visualization-takes-viewers-beyond-the-brink/"]}],
 research="""# R196 · Agar tum black hole mein gir jao toh? (spaghettification) (Agar Aisa Ho Toh?)

Researched 6 Dec 2026. PLAN note: "NASA/physicists" — the answer comes only from published science and is said to come from physicists and NASA. Network note: only Wikipedia/Wikimedia pages could be opened with curl in this session; NASA pages were checked through web-search result text ("snippet only").

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Spaghettification / noodle effect: stretch + squeeze; popularised by Hawking (A Brief History of Time, 1988) | https://en.wikipedia.org/wiki/Spaghettification ; NASA Goddard 2024 article | Wikipedia page read; NASA snippet only |
| C2 | Tidal force = nearer part pulled harder (inverse-square) | Wikipedia Spaghettification | page read |
| C3 | Stellar-mass: smaller horizon, stronger tides (destroyed before horizon); supermassive: destruction point inside the horizon, cross unnoticed | Wikipedia Spaghettification ; NASA Goddard (Schnittman: stellar-mass holes have smaller horizons and stronger tidal forces) | Wikipedia page read; NASA snippet only |
| C4 | NASA 2024 simulation, 4.3 million solar masses, spaghettification ~12.8 s after crossing | NASA Goddard article ; NASA SVS 14576 | snippet only (both NASA) |
| C5 | Distant observer: object slows, reddens, never appears to cross | https://en.wikipedia.org/wiki/Event_horizon | page read |

Framing: "physicists and NASA say" on screen and in narration. "Small black hole" = stellar-mass (up to ~30 Suns per NASA). Kept "feet first" as the textbook example.
Skipped: survival time inside, Hawking radiation, the star-shredding event AT2019qiz.
## Proof photos: TODO (Wikimedia downloads were throttled for two days; drawn art for now). Candidates: `bh` (shot 5): File:Black hole - Messier 87 crop max res.jpg (EHT, CC BY 4.0)
""",
 vis_js="""const VIS = {
  1: { bg: 'space', hero: { emoji: '🕳️', anim: 'spin' }, hero2: { emoji: '🍜', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'space', hero: { emoji: '🧑‍🚀', anim: 'fly' }, labels: [{ text: 'PHYSICISTS + NASA KEHTE HAIN', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['PAIR: ZYAADA KHINCHAAV', 'SIR: KAM KHINCHAAV'], times: ['s2+1.2', 's2+2.4'], y: 470 } },
  3: { bg: 'space', hero: { emoji: '🍝', anim: 'pulse' }, labels: [{ text: 'TIDAL FORCE', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['UPAR-NEECHE: LAMBA', 'SIDE SE: PATLA'], times: ['s2+0.4', 's2+1.8'], y: 470 } },
  4: { bg: 'space', hero: { emoji: '⚫', anim: 'pulse' }, hero2: { emoji: '🌌', at: 's2', anim: 'spin' }, labels: [{ text: 'CHHOTA: KINAARE SE PEHLE!', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'VISHAAL: PATA BHI NAHI CHALEGA!', at: 's2+1.2', y: 560, size: 58 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '💻', anim: 'bob' }, labels: [{ text: 'NASA 2024 · 43 LAAKH SURAJ', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '~12.8 SEC!', at: 's2+2.2', y: 560, size: 120, col: KB.Y } },
  6: { bg: 'space', hero: { emoji: '🔭', anim: 'bob' }, labels: [{ text: 'DOOR SE DOST DEKHE...', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['DHEEMA', 'LAAL', 'KINAARA? KABHI NAHI'], times: ['s2+0.6', 's2+1.4', 's2+2.4'], y: 470 } },
  7: { bg: 'space', hero: { emoji: '🍜', anim: 'bob' }, labels: [{ text: 'DOOR SE HI DEKHO...', at: 0.2, until: 's2' }],
       stamp: { text: 'VARNA NOODLE!', at: 's2+0.3', size: 96 } },
  8: { cta: true },
};""",
 photos={},
 avoid=["'you would die instantly at the horizon' (not for supermassive holes)", "invented survival times", "'black holes suck things in like a vacuum'"],
 verify_note="Spaghettification by tidal forces (Hawking's term), small vs giant black holes, NASA 2024 simulation (4.3 million Suns, ~12.8 s after the horizon), distant-observer view (Wikipedia Spaghettification / Event horizon, NASA Goddard).",
 caption="Agar tum black hole mein gir jao, toh noodle ki tarah khinch jaoge! 🕳️ Vaigyanik ise sach mein kehte hain spaghettification.\n\nPhysicists aur NASA ke hisaab se: pair paas hain toh gravity pairon ko sir se kahin zyaada kheenchti hai. Yeh tidal force tumhe lamba kheenchta hai aur side se patla dabaata hai. Twist: chhota black hole tumhe kinaare tak pahunchne se pehle hi kheench dega, par vishaal black hole ka kinaara tum bina kuchh mehsoos kiye paar kar sakte ho! NASA ke 2024 simulation (Sooraj se 43 laakh guna bhaari) mein kinaara paar karne ke ~12.8 second baad spaghettification hota hai. Aur door se dekhta dost? Use tum dheeme aur laal hote dikhoge, kinaara paar karte kabhi nahi!\n\nSources: NASA Goddard (2024), Wikipedia (Spaghettification, Event horizon).\n\nComment karo: tum black hole ke paas jaana chahoge? 👇",
 yt_title="Black Hole Mein Gire Toh Noodle Ban Jaoge! 🕳️ | Kya Baat Facts #Shorts",
 comment="Black hole ke paas jaoge? 👇",
 tags=["#KyaBaatFacts", "#AgarAisaHoToh", "#BlackHole", "#NASA", "#Space", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "BLACK HOLE MEIN GIRE?", "stamp": "NOODLE BAN JAOGE!", "line": "What physicists and NASA say", "badge": "AGAR AISA HO TOH?", "art_shift": 0},
 score_prompt="Deep-space suspense underscore: low droning synths, distant cosmic hum and a slow heartbeat pulse under the setup, a stretching rising tone for the tidal force, a vast awe-filled orchestral lift at the 'cross the edge without noticing' reveal around 30 seconds, an eerie slowed-time shimmer for the distant-friend view, then a playful spacey groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] अगर तुम ब्लैक होल में गिर जाओ, तो नूडल की तरह खिंच जाओगे!", "en": "Fall into a black hole and you become a noodle!", "card": ["BLACK HOLE MEIN GIRE?", "NOODLE BAN JAOGE!"]},
        {"hi": "[curious] विशाल ब्लैक होल का किनारा, तुम बिना कुछ महसूस किए, पार कर सकते हो!", "en": "You could cross a giant black hole's edge without noticing!", "card": ["VISHAAL BLACK HOLE?", "PATA BHI NAHI CHALEGA!"]}])
