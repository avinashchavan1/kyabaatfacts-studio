import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R096", title="Duniya ki sabse thandi jagah: −89.2°C", category="Duniya Ke Record",
 shots=[
  {"en": "The coldest temperature ever recorded on Earth: minus 89.2 degrees Celsius!",
   "units": ["[excited] धरती पे अब तक का सबसे कम तापमान...", "[amazed] माइनस नवासी दशमलव दो डिग्री सेल्सियस!"],
   "card": [["SABSE THANDI JAGAH?", None], ["−89.2°C!", "#FF4B3E"]]},
  {"en": "It was recorded on 21 July 1983 at Vostok Station, a Russian research base in Antarctica, about 3,400 metres up on the ice.",
   "units": ["[curious] ये दर्ज हुआ, इक्कीस जुलाई उन्नीस सौ तिरासी को, अंटार्कटिका के वोस्तोक स्टेशन पे...", "[serious] एक रूसी रिसर्च बेस, बर्फ़ पे करीब तीन हज़ार चार सौ मीटर ऊँचाई पे."],
   "cite": "World Meteorological Organization (WMO)"},
  {"en": "Your home freezer is about minus 18. Vostok was over 70 degrees colder than that!",
   "units": ["[curious] तुम्हारे घर का फ़्रीज़र, करीब माइनस अठारह डिग्री का होता है.", "[amazed] वोस्तोक उससे भी, सत्तर डिग्री से ज़्यादा ठंडा था!"],
   "cite": "WMO · calculation"},
  {"en": "And satellites suggest some spots on the East Antarctic plateau get even colder at the surface: around minus 93! Kya baat hai!",
   "units": ["[curious] और सैटेलाइट बताते हैं, पूर्वी अंटार्कटिका के पठार पे, कुछ जगहों की ज़मीनी सतह और भी ठंडी होती है...", "[amazed] करीब माइनस तिरानवे!", "क्या बात है!"],
   "cite": "National Geographic (satellite study)", "reveal": True},
  {"en": "But that's the snow surface, measured from space. The official air-temperature record is still Vostok's minus 89.2, reviewed by the WMO.",
   "units": ["[serious] पर वो बर्फ़ की सतह है, स्पेस से नापी हुई.", "[curious] हवा के तापमान का सरकारी रिकॉर्ड, अभी भी वोस्तोक का माइनस नवासी दशमलव दो ही है, WMO की जाँच के बाद."],
   "cite": "WMO · National Geographic"},
  {"en": "So next time you feel winter in India... remember, Vostok was minus 89!",
   "units": ["[playfully] तो अगली बार भारत में सर्दी लगे...", "[excited] याद रखना, वोस्तोक में माइनस नवासी था!"]},
  {"cta": True}],
 claims=[
  {"claim": "The lowest temperature ever recorded on Earth is −89.2 °C, at Vostok Station, Antarctica (3,420 m), on 21 July 1983; WMO-verified", "ref": "World Meteorological Organization", "sources": ["https://wmo.int/asu-map?map=Temp_020", "https://www.guinnessworldrecords.com/world-records/66137-lowest-temperature-recorded-on-earth"]},
  {"claim": "A home freezer is about −18 °C; −89.2 is over 70 degrees colder", "ref": "Calculation", "sources": []},
  {"claim": "Satellite data indicate snow-surface temperatures of about −93 °C on the East Antarctic plateau; this is surface (not 2 m air) temperature and not the official record", "ref": "National Geographic", "sources": ["https://www.nationalgeographic.com/science/article/131210-coldest-place-on-earth-antarctica-science", "https://www.scientificamerican.com/blog/observations/found-the-coldest-place-on-earth/"]}],
 research="""# R096 · Duniya ki sabse thandi jagah: −89.2°C (Duniya Ke Record)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | −89.2 °C, Vostok, 3,420 m, 21 Jul 1983 (WMO review 2011) | https://wmo.int/asu-map?map=Temp_020 ; Guinness |
| C2 | Freezer −18 °C → 71 degrees warmer | calculation |
| C3 | Satellite ~−93 °C snow surface, East Antarctic plateau; not air temperature, not the official record | https://www.nationalgeographic.com/science/article/131210-coldest-place-on-earth-antarctica-science ; SciAm |

Skipped: "−98 °C" (not verified in this search).
## Proof photo: TODO `vostok` (shot 2): Antarctic ice plateau / Vostok area (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '🥶', anim: 'shake' }, hero2: { emoji: '🌡️', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'night', proof: { key: 'vostok', at: 's2', len: 4.0, label: 'ASLI · ANTARKTIKA KI BARF', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🧊', anim: 'bob' }, big: { text: '21 JULY 1983', at: 0.4, until: 's2', y: 520, size: 96, col: KB.Y, stroke: 10 } },
  3: { bg: 'night', hero: { emoji: '🧊', anim: 'pulse' }, compare: { a: ['GHAR KA FREEZER', 18], b: ['VOSTOK', 89.2], unit: '° MINUS', at: 0.6, y: 430, until: 's2' },
       stamp: { text: '70° SE ZYAADA THANDA!', at: 's2+0.3', y: 560, size: 72 } },
  4: { bg: 'space', hero: { emoji: '🛰️', anim: 'fly' }, labels: [{ text: 'SATELLITE SE NAAPA', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '~ −93°C', at: 's2', y: 540, size: 120, col: KB.Y, stroke: 10 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '📋', anim: 'bob' }, labels: [{ text: 'SATAH vs HAWA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SARKAARI RECORD: −89.2°C', at: 's2+0.3', y: 560, size: 66 } },
  6: { bg: 'night', hero: { emoji: '🧣', anim: 'bob' }, labels: [{ text: 'BHARAT MEIN SARDI?', at: 0.2, until: 's2' }],
       stamp: { text: 'VOSTOK: −89°C!', at: 's2+0.3', size: 80 } },
  7: { cta: true },
};""",
 photos={"vostok": "proof_vostok.jpg"},
 avoid=["claiming the satellite −93 is the official record", "unverified −98 figure"],
 verify_note="WMO record −89.2 °C Vostok 21 Jul 1983; satellite ~−93 °C surface (NatGeo) framed as surface, not official.",
 caption="Dharti pe ab tak ka sabse kam taapmaan: −89.2°C! 🥶\n\nYeh darj hua 21 July 1983 ko Antarctica ke Vostok Station pe, barf pe ~3,400 m oonchaai par. Ghar ka freezer ~−18°C hota hai, Vostok usse 70° se zyaada thanda tha! Satellite batate hain Poorvi Antarctica ki kuch jagahon ki barf ki satah ~−93°C tak jaati hai, par hawa ka sarkaari record abhi bhi −89.2°C hai (WMO).\n\nSources: World Meteorological Organization, Guinness, National Geographic.\n\nComment karo: tumhare shehar ka sabse kam taapmaan kitna gaya? 👇",
 yt_title="Duniya Ki Sabse Thandi Jagah: −89.2°C! 🥶 | Kya Baat Facts #Shorts",
 comment="Shehar ka sabse kam taapmaan? 👇",
 tags=["#KyaBaatFacts", "#DuniyaKeRecord", "#Antarctica", "#Coldest", "#Weather", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SABSE THANDI JAGAH?", "stamp": "−89.2°C!", "line": "The coldest temperature on Earth", "badge": "DUNIYA KE RECORD", "art_shift": 0},
 score_prompt="Icy, vast polar underscore: howling wind textures, crystalline chimes and slow deep strings, a shivering tremolo build, a breathtaking frozen lift at the 'satellites say even colder' reveal around 30 seconds, chilly and playful for the loop. No vocals.",
 hooks=[{"hi": "[excited] धरती पे अब तक का सबसे कम तापमान, माइनस नवासी दशमलव दो!", "en": "Earth's coldest ever: −89.2 °C!", "card": ["SABSE THANDI JAGAH?", "−89.2°C!"]},
        {"hi": "[amazed] एक जगह, जो तुम्हारे फ़्रीज़र से सत्तर डिग्री ज़्यादा ठंडी है!", "en": "A place 70 degrees colder than your freezer!", "card": ["FREEZER SE", "70° ZYAADA THANDA!"]}])
