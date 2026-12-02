import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R128", title="Railway patri ke beech pathar kyun bichhe hote hain?", category="Aisa Kyun?",
 shots=[
  {"en": "Ever noticed the stones under railway tracks? They're not there by accident. They have a big job!",
   "units": ["[excited] रेलवे पटरी के नीचे, ये पत्थर कभी ध्यान से देखे?", "[curious] ये ऐसे ही नहीं पड़े. इनका बड़ा काम है!"],
   "card": [["PATRI KE PATTHAR", None], ["KYUN?", "#FF4B3E"]]},
  {"en": "These stones are called ballast. First job: a train is incredibly heavy, and the stones spread that weight over a wide area of ground.",
   "units": ["[curious] इन पत्थरों को कहते हैं, बैलास्ट.", "[excited] पहला काम: ट्रेन बहुत भारी होती है, और ये पत्थर उस वज़न को ज़मीन पर फैला देते हैं!"],
   "cite": "Wikipedia (Track ballast) · Designing Buildings"},
  {"en": "Second: they hold the sleepers, the beams under the rails, firmly in place, so the track doesn't slide sideways.",
   "units": ["[curious] दूसरा: ये स्लीपर्स को, यानी पटरी के नीचे की बीमों को, कसकर पकड़े रखते हैं...", "[playfully] ताकि पटरी इधर-उधर न खिसके."],
   "cite": "Wikipedia · Futura Sciences"},
  {"en": "And they're crushed, sharp-edged stones on purpose. Sharp edges lock into each other, round pebbles would just roll! Kya baat hai!",
   "units": ["[curious] और ये जानबूझकर, नुकीले टूटे पत्थर होते हैं.", "[amazed] नुकीले किनारे एक-दूसरे में फँस जाते हैं, गोल कंकड़ तो लुढ़क जाते!", "क्या बात है!"],
   "cite": "US patent text · Wikipedia", "reveal": True},
  {"en": "Third: rainwater drains straight through the gaps. And plants struggle to grow there, so roots don't damage the track.",
   "units": ["[curious] तीसरा: बारिश का पानी, बीच की जगह से तुरंत निकल जाता है.", "[excited] और वहाँ पौधे मुश्किल से उगते हैं, तो जड़ें पटरी को नुक़सान नहीं पहुँचातीं!"],
   "cite": "Wikipedia · Futura Sciences"},
  {"en": "So those plain-looking stones... carry the weight, hold the track, and drain the rain!",
   "units": ["[playfully] तो ये मामूली दिखने वाले पत्थर...", "[excited] वज़न उठाते हैं, पटरी पकड़ते हैं, और पानी बहाते हैं!"]},
  {"cta": True}],
 claims=[
  {"claim": "Track ballast spreads the load from sleepers over the trackbed", "ref": "Wikipedia (Track ballast); Designing Buildings Wiki", "sources": ["https://en.wikipedia.org/wiki/Track_ballast", "https://www.designingbuildings.co.uk/wiki/Ballast"]},
  {"claim": "Ballast holds sleepers in position against lateral movement", "ref": "Wikipedia; Futura Sciences", "sources": ["https://en.wikipedia.org/wiki/Track_ballast", "https://www.futura-sciences.com/en/why-are-railroad-tracks-covered-in-crushed-stone-the-answer-is-smarter-than-it-looks_35457/"]},
  {"claim": "Angular crushed stone is preferred because it interlocks; rounded stones don't", "ref": "US patent 6216958 text; Wikipedia", "sources": ["https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6216958", "https://en.wikipedia.org/wiki/Track_ballast"]},
  {"claim": "Ballast allows drainage and discourages vegetation", "ref": "Wikipedia; Futura Sciences", "sources": ["https://en.wikipedia.org/wiki/Track_ballast", "https://www.futura-sciences.com/en/why-are-railroad-tracks-covered-in-crushed-stone-the-answer-is-smarter-than-it-looks_35457/"]}],
 research="""# R128 · Railway patri ke beech pathar kyun bichhe hote hain? (Aisa Kyun?)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Load distribution | https://en.wikipedia.org/wiki/Track_ballast ; Designing Buildings |
| C2 | Holds sleepers against lateral movement | Wikipedia ; Futura Sciences |
| C3 | Angular stones interlock | US patent 6216958 ; Wikipedia |
| C4 | Drainage; weeds | Wikipedia ; Futura Sciences |

Skipped: noise/vibration claims (only loosely supported).
## Proof photo: TODO `ballast` (shot 4): close-up of track ballast and sleepers (no people, no logos).
""",
 vis_js="""const VIS = {
  1: { bg: 'sky', hero: { emoji: '🚆', anim: 'shake' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🏋️', anim: 'bob' }, labels: [{ text: 'BALLAST', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1: VAZAN PHAILAAO', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'sky', hero: { emoji: '🛤️', anim: 'bob' }, labels: [{ text: 'SLEEPERS KO PAKDO', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '2: KHISAKNE NA DO', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'sky', proof: { key: 'ballast', at: 0.3, len: 's2+1', label: 'ASLI · BALLAST', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🪨', anim: 'shake' }, stamp: { text: 'NUKEELE = LOCK!', at: 's2+1', y: 560, size: 90 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🌧️', anim: 'bob' }, labels: [{ text: '3: PAANI NIKLE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PAUDHE NAHI UGTE', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'sky', hero: { emoji: '🚆', anim: 'bob' }, labels: [{ text: 'MAAMOOLI PATTHAR...', at: 0.2, until: 's2' }],
       stamp: { text: 'BADA KAAM!', at: 's2+0.3', size: 100 } },
  7: { cta: true },
};""",
 photos={"ballast": "proof_ballast.jpg"},
 avoid=["noise-reduction claims"],
 verify_note="Ballast: load spreading, holds sleepers, angular interlock, drainage, weeds (Wikipedia, Designing Buildings, Futura Sciences, US patent).",
 caption="Railway patri ke neeche yeh patthar kabhi dhyaan se dekhe? Yeh aise hi nahi pade, inka bada kaam hai! 🚆\n\nInhe kehte hain ballast. Yeh train ka bhaari vazan zameen par phailaate hain, sleepers ko kaskar pakde rakhte hain, aur jaanboojhkar nukeele hote hain taaki ek-doosre mein phans jaayein (gol kankad toh ludhak jaate!). Baarish ka paani turant nikal jaata hai aur paudhe mushkil se ugte hain.\n\nSources: Wikipedia (Track ballast), Designing Buildings Wiki, Futura Sciences.\n\nComment karo: tumhe yeh pata tha? 👇",
 yt_title="Railway Patri Ke Neeche Patthar Kyun? 🚆 | Kya Baat Facts #Shorts",
 comment="Yeh pata tha? 👇",
 tags=["#KyaBaatFacts", "#AisaKyun", "#IndianRailways", "#Trains", "#Engineering", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "PATRI KE PATTHAR", "stamp": "KYUN?", "line": "The job of track ballast", "badge": "AISA KYUN?", "art_shift": 0},
 score_prompt="Rhythmic railway underscore: chugging train-like percussion, clacking rhythm on the rails, a cheerful harmonica-style melody, curious build, a bright locking 'click' lift at the 'sharp edges lock together' reveal around 27 seconds, driving and fun for the loop. No vocals.",
 hooks=[{"hi": "[excited] रेलवे पटरी के नीचे, ये पत्थर ऐसे ही नहीं पड़े!", "en": "Those stones under the tracks have a big job!", "card": ["PATRI KE PATTHAR", "KYUN?"]},
        {"hi": "[curious] रेलवे के पत्थर, जानबूझकर नुकीले होते हैं! क्यों?", "en": "Why are railway stones sharp on purpose?", "card": ["RAILWAY KE PATTHAR", "NUKEELE KYUN?"]}])
