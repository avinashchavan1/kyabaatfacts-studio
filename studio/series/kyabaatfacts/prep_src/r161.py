import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R161", title="Lohe ki cheez lakdi se zyada thandi kyun lagti hai?", category="Aisa Kyun?",
 shots=[
  {"en": "Metal isn't actually colder than wood! It just feels colder!",
   "units": ["[excited] लोहे की चीज़, असल में लकड़ी से ठंडी नहीं होती!", "[playfully] बस, ठंडी लगती है!"],
   "card": [["LOHA THANDA NAHI,", None], ["BAS THANDA LAGTA HAI!", "#FF4B3E"]]},
  {"en": "In the same room, an iron rod and a wooden plank are at the same temperature. But your hand is warmer than the room, so heat flows from your hand into whatever you touch.",
   "units": ["[curious] एक ही कमरे में, लोहे की रॉड और लकड़ी का तख़्ता, एक ही तापमान पर होते हैं.", "[curious] पर तुम्हारा हाथ, कमरे से ज़्यादा गरम है. तो जो भी छुओ, हाथ की गर्मी उसमें जाने लगती है."],
   "cite": "Univ. of Illinois Physics (Ask the Van) · HyperPhysics"},
  {"en": "And here's the trick: your skin doesn't measure temperature. It feels how fast heat is leaving it.",
   "units": ["[serious] और यहीं है खेल: तुम्हारी त्वचा, तापमान नहीं नापती.", "[excited] वो महसूस करती है, कि गर्मी कितनी तेज़ी से बाहर जा रही है!"],
   "cite": "Wikipedia (Thermal effusivity) · Univ. of Illinois Physics"},
  {"en": "Metal pulls heat out of your hand fast and spreads it inside. Wood barely does, so its surface quickly warms up to your hand. That's why metal feels cold! Kya baat hai!",
   "units": ["[curious] लोहा, हाथ की गर्मी को, तेज़ी से खींचकर अंदर फैला देता है. लकड़ी ऐसा मुश्किल से करती है, तो उसकी सतह, जल्दी हाथ जितनी गरम हो जाती है.", "[amazed] इसीलिए लोहा, ठंडा लगता है!", "क्या बात है!"],
   "cite": "HyperPhysics · Univ. of Illinois Physics", "reveal": True},
  {"en": "Scientists measure this 'heat-pulling power' as thermal effusivity. For iron, it's roughly 25 to 40 times that of pine wood!",
   "units": ["[curious] वैज्ञानिक इस, गर्मी खींचने की ताक़त को, थर्मल इफ्यूसिविटी कहते हैं.", "[amazed] लोहे की, पाइन लकड़ी से, लगभग पच्चीस से चालीस गुना!"],
   "cite": "Wikipedia (Thermal effusivity)"},
  {"en": "And it flips for hot things: if both are at 100 degrees, the metal feels hotter than the wood!",
   "units": ["[surprised] और गरम चीज़ों में, उल्टा हो जाता है: दोनों सौ डिग्री पर हों, तो लोहा, लकड़ी से ज़्यादा गरम लगेगा!"],
   "cite": "HyperPhysics"},
  {"en": "So next time metal feels cold... remember, it's not cold. It's just stealing your warmth!",
   "units": ["[playfully] तो अगली बार लोहा ठंडा लगे...", "[excited] याद रखना, वो ठंडा नहीं, बस तुम्हारी गर्मी चुरा रहा है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Objects in the same room are at the same temperature; the hand is warmer, so heat flows from the hand into the object", "ref": "Univ. of Illinois Physics (Ask the Van); HyperPhysics", "sources": ["https://van.physics.illinois.edu/ask/listing/1829", "https://hyperphysics.gsu.edu/hbase/thermo/woodmet.html"]},
  {"claim": "Skin thermoreceptors respond to the flow of heat rather than temperature, so a high-effusivity metal at room temperature feels cool", "ref": "Wikipedia (Thermal effusivity); Univ. of Illinois Physics", "sources": ["https://en.wikipedia.org/wiki/Thermal_effusivity", "https://van.physics.illinois.edu/ask/listing/1829"]},
  {"claim": "Metal conducts heat away from the finger quickly; wood conducts poorly so its surface warms to near skin temperature", "ref": "HyperPhysics; Univ. of Illinois Physics", "sources": ["https://hyperphysics.gsu.edu/hbase/thermo/woodmet.html", "https://van.physics.illinois.edu/ask/listing/1829"]},
  {"claim": "Thermal effusivity: iron 15.9 vs pine wood 0.36-0.66 (same units), i.e. roughly 25-40 times", "ref": "Wikipedia (Thermal effusivity)", "sources": ["https://en.wikipedia.org/wiki/Thermal_effusivity"]},
  {"claim": "At 100 degrees C (above body temperature) steel feels hotter than wood", "ref": "HyperPhysics", "sources": ["https://hyperphysics.gsu.edu/hbase/thermo/woodmet.html", "https://van.physics.illinois.edu/ask/listing/1829"]}],
 research="""# R161 · Lohe ki cheez lakdi se zyada thandi kyun lagti hai? (Aisa Kyun?)

Researched 6 Dec 2026. Wikipedia read through its API. University of Illinois "Ask the Van" and HyperPhysics (Georgia State)
are refused by this environment's network proxy: "snippet only" (search result text, both agree with each other and with Wikipedia).

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Same room = same temperature; hand warmer, heat flows out of the hand | Univ. of Illinois Physics (listing 1829) ; HyperPhysics "Steel and Wood at Zero Celsius" | snippet only |
| C2 | Skin senses heat flow, not temperature; high-effusivity metal feels cool | https://en.wikipedia.org/wiki/Thermal_effusivity ("Heat sensed by human skin") ; Illinois | page read (Wikipedia); Illinois snippet only |
| C3 | Metal conducts heat away fast; wood surface warms to skin | HyperPhysics ; Illinois | snippet only (standard physics, consistent with C2 page) |
| C4 | Effusivity table: iron 15.9, stainless steel 7.23, aluminium 23.7, pine wood 0.36-0.66, skin 1.0 → iron/pine ≈ 24-44 | Wikipedia (Thermal effusivity table) | page read; narration rounds to "25 to 40 times" |
| C5 | Reverses for hot objects (both at 100 C: steel feels hotter) | HyperPhysics ; Illinois | snippet only |

Kept "your hand is warmer than the room" instead of "37 C" (skin surface is usually cooler than core body temperature).
Did not claim "heat flows N times faster" (effusivity sets contact temperature/heat flux, not a simple speed ratio): narration calls it
"heat-pulling power".
## Proof photo: Commons "Wood and cast iron bench in Copped Hall Kitchen Garden, Epping, Essex, England.jpg" (Acabashi, CC BY-SA 4.0), shot 2: cast-iron frame + wooden slats in the same sun, same temperature.
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: ['🔩', '🪵'], card: true },
  2: { bg: 'kitchen', proof: { key: 'bench', at: 0.3, len: 's2', label: 'ASLI · LOHA + LAKDI, EK HI TAAPMAAN', credit: 'Acabashi · Wikimedia · CC BY-SA 4.0', focus: [0.65, 0.55], zoom: 1.3, notes: [{ x: 0.8, y: 0.66, r: 0.1, at: 1.0, text: 'LOHA', tx: 0.8, ty: 0.88 }, { x: 0.55, y: 0.45, r: 0.1, at: 2.0, text: 'LAKDI', tx: 0.35, ty: 0.75 }] },
       hero: { emoji: '✋', anim: 'bob' }, stamp: { text: 'HAATH ZYAADA GARAM!', at: 's2+0.4', y: 560, size: 76 } },
  3: { bg: 'kitchen', hero: { emoji: '🖐️', anim: 'pulse' }, hero2: { emoji: '💨', at: 's2', anim: 'shake' },
       labels: [{ text: 'TWACHA TAAPMAAN NAHI NAAPTI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GARMI KITNI TEZ GAYI?', at: 's2+0.3', y: 560, size: 70 } },
  4: { bg: 'kitchen', hero: { emoji: ['🔩', '🪵'], y: 1010, size: 110 }, list: { items: ['LOHA: GARMI KHEENCHE', 'LAKDI: MUSHKIL SE', 'LAKDI JALDI GARAM'], times: [0.6, 2.4, 3.6], y: 560 },
       stamp: { text: 'ISLIYE THANDA LAGTA HAI!', at: 's2+0.2', y: 450, size: 64 }, kya: 's3' },
  5: { bg: 'kitchen', hero: { emoji: '📏', anim: 'bob' }, labels: [{ text: 'THERMAL EFFUSIVITY', at: 0.2, until: 's2', fill: KB.Y }],
       compare: { a: ['LOHA', 15.9], b: ['PINE LAKDI', 0.5], at: 's2+0.2', y: 500 }, big: { text: '~25-40 GUNA!', at: 's2+1.4', y: 380, size: 76, col: KB.Y, stroke: 14 } },
  6: { bg: 'kitchen', hero: { emoji: '🔥', anim: 'shake' }, labels: [{ text: 'DONO 100°C PAR?', at: 0.2, fill: KB.Y }],
       stamp: { text: 'AB LOHA ZYAADA GARAM!', at: 2.2, y: 660, size: 72 } },
  7: { bg: 'kitchen', hero: { emoji: '🥶', anim: 'shake' }, hero2: { emoji: '😏', at: 's2', anim: 'bob' }, labels: [{ text: 'LOHA THANDA LAGE...', at: 0.2, until: 's2' }],
       stamp: { text: 'TUMHARI GARMI CHURA RAHA!', at: 's2+0.3', size: 66 } },
  8: { cta: true },
};""",
 photos={"bench": "proof_bench.jpg"},
 media=[{"file": "src/proof_bench.jpg", "what": "A bench with a cast-iron frame and wooden slats", "source": "https://commons.wikimedia.org/w/index.php?curid=81754924", "license": "CC BY-SA 4.0", "credit": "Acabashi / Wikimedia Commons", "shot": 2}],
 avoid=["'metal is colder'", "'heat flows N times faster' as a simple ratio", "exact skin temperature"],
 verify_note="Same temperature, hand warmer, skin senses heat flow, metal conducts away vs wood surface warms, effusivity iron 15.9 vs pine 0.36-0.66, reverses at 100 C (Wikipedia read; Illinois Physics, HyperPhysics snippets).",
 caption="Lohe ki cheez asal mein lakdi se thandi nahi hoti! Bas thandi lagti hai 🔩🪵\n\nEk hi kamre mein loha aur lakdi ek hi taapmaan par hote hain. Par haath zyaada garam hai, toh haath ki garmi usmein jaati hai. Twacha taapmaan nahi naapti, woh mehsoos karti hai ki garmi kitni tezi se ja rahi hai. Loha garmi tezi se kheench kar andar phaila deta hai, lakdi ki satah jaldi haath jitni garam ho jaati hai. Is 'garmi kheenchne ki taaqat' (thermal effusivity) mein loha pine lakdi se lagbhag 25-40 guna! Aur 100°C par ulta: loha zyaada garam lagega.\n\nSources: Wikipedia (Thermal effusivity), University of Illinois Physics (Ask the Van), HyperPhysics.\nPhoto credit on screen (Wikimedia Commons).\n\nComment karo: sardi mein kaunsi cheez sabse thandi lagti hai? 👇",
 yt_title="Loha Lakdi Se Thanda Kyun Lagta Hai? 🔩 | Kya Baat Facts #Shorts",
 comment="Sardi mein sabse thandi kya lagti hai? 👇",
 tags=["#KyaBaatFacts", "#AisaKyun", "#Physics", "#Science", "#Heat", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "LOHA THANDA NAHI,", "stamp": "BAS THANDA LAGTA HAI!", "line": "Metal vs wood: why?", "badge": "AISA KYUN?", "art_shift": 0},
 score_prompt="Curious science underscore: plucked strings and soft marimba with a light ticking pulse and a slightly mysterious feel under the setup, a bright 'aha' lift with shimmering bells at the 'that's why metal feels cold' reveal around 28 seconds, a quick warm-to-hot rising swell for the 100-degree twist, then a cheeky upbeat groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] लोहे की चीज़, असल में लकड़ी से ठंडी नहीं होती!", "en": "Metal isn't colder than wood!", "card": ["LOHA THANDA NAHI,", "BAS THANDA LAGTA HAI!"]},
        {"hi": "[curious] एक ही कमरे में, लोहा ठंडा और लकड़ी गरम क्यों लगती है?", "en": "Same room, why does metal feel colder?", "card": ["EK HI KAMRA,", "LOHA THANDA KYUN?"]}])
