import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R110", title="Insaan ka khoda sabse gehra gaddha: 12 km (Kola)", category="Duniya Ke Record",
 shots=[
  {"en": "The deepest hole humans have ever dug is over 12 kilometres deep! And it's only as wide as a dinner plate.",
   "units": ["[excited] इंसान का खोदा सबसे गहरा गड्ढा, बारह किलोमीटर से भी गहरा है!", "[playfully] और चौड़ाई? बस एक प्लेट जितनी!"],
   "card": [["SABSE GEHRA GADDHA", None], ["12 KM+!", "#FF4B3E"]]},
  {"en": "It's the Kola Superdeep Borehole in northern Russia. Soviet scientists started drilling it in 1970 to study the Earth's crust.",
   "units": ["[curious] ये है, उत्तर रूस का कोला सुपरडीप बोरहोल.", "[curious] सोवियत वैज्ञानिकों ने, धरती की परत को समझने के लिए, इसे खोदना शुरू किया."],
   "cite": "Wikipedia · Atlas Obscura"},
  {"en": "In 1989, it reached 12,262 metres. The hole is just 23 centimetres across.",
   "units": ["[excited] उन्नीस सौ नवासी में, ये पहुँचा, बारह हज़ार दो सौ बासठ मीटर!", "[curious] और छेद सिर्फ़ तेईस सेंटीमीटर चौड़ा है."],
   "cite": "Wikipedia · Guinness World Records"},
  {"en": "Down there, they found tiny plankton fossils about 6 kilometres deep, still holding their organic material! Kya baat hai!",
   "units": ["[curious] और वहाँ, लगभग छह किलोमीटर नीचे, छोटे-छोटे प्लैंकटन के फ़ॉसिल मिले...", "[amazed] जिनमें उनका ऑर्गैनिक पदार्थ अब तक बचा था!", "क्या बात है!"],
   "cite": "Atlas Obscura · ZME Science", "reveal": True},
  {"en": "But the heat was the problem. At the bottom it was about 180 °C, much hotter than they expected. So they had to stop.",
   "units": ["[serious] पर गर्मी ने रोक दिया. नीचे लगभग एक सौ अस्सी डिग्री सेल्सियस था...", "[serious] उम्मीद से बहुत ज़्यादा. तो खुदाई रोकनी पड़ी."],
   "cite": "Smithsonian via Snopes · Atlas Obscura"},
  {"en": "And no, it didn't reach hell, that's a hoax! Today it's sealed with a rusty metal cap.",
   "units": ["[playfully] और नहीं, ये नरक तक नहीं पहुँचा, वो एक झूठी कहानी है!", "[excited] आज इस पर, एक जंग लगा लोहे का ढक्कन है!"],
   "cite": "Nautilus · ZME Science"},
  {"cta": True}],
 claims=[
  {"claim": "The Kola Superdeep Borehole (northern Russia), drilled by the Soviet Union from 1970, is the deepest human-made hole", "ref": "Wikipedia; Atlas Obscura", "sources": ["https://en.wikipedia.org/wiki/Kola_Superdeep_Borehole", "https://www.atlasobscura.com/places/kola-superdeep-borehole"]},
  {"claim": "It reached 12,262 m in 1989; boreholes 23 cm in diameter", "ref": "Wikipedia; Guinness World Records", "sources": ["https://en.wikipedia.org/wiki/Kola_Superdeep_Borehole", "https://www.guinnessworldrecords.com/world-records/66177-deepest-penetration-into-the-earths-crust"]},
  {"claim": "Microscopic plankton fossils found about 6 km (4 miles) down, encased in organic compounds", "ref": "Atlas Obscura; ZME Science", "sources": ["https://www.atlasobscura.com/places/kola-superdeep-borehole", "https://www.zmescience.com/science/geology/worlds-deepest-hole-lies-beneath-rusty-metal-cap-kola-superdeep-borehole"]},
  {"claim": "Bottom temperature ~180 °C, higher than expected (~100 °C), which ended drilling", "ref": "Smithsonian via Snopes; Atlas Obscura", "sources": ["https://www.snopes.com/fact-check/deepest-hole-earth-fossil/", "https://www.atlasobscura.com/places/kola-superdeep-borehole"]},
  {"claim": "The 'Well to Hell' story is a hoax; the hole is capped with a rusty metal cap", "ref": "Nautilus; ZME Science; Wikipedia", "sources": ["https://nautil.us/the-soviets-drilled-the-deepest-hole-ever-1283561", "https://www.zmescience.com/science/geology/worlds-deepest-hole-lies-beneath-rusty-metal-cap-kola-superdeep-borehole"]}],
 research="""# R110 · Insaan ka khoda sabse gehra gaddha: 12 km (Kola) (Duniya Ke Record)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Kola Superdeep Borehole, Soviet, started 1970 | https://en.wikipedia.org/wiki/Kola_Superdeep_Borehole ; Atlas Obscura |
| C2 | 12,262 m (1989), 23 cm wide | Wikipedia ; Guinness |
| C3 | Plankton microfossils ~6 km (4 mi), organic compounds | Atlas Obscura ; ZME Science |
| C4 | ~180 °C vs ~100 °C expected → stopped | Snopes (Smithsonian quote) ; Atlas Obscura |
| C5 | "Well to Hell" hoax; rusty cap | Nautilus ; ZME ; Wikipedia |

Skipped: exact stop year (sources disagree: 1992/1994/2005); "deepest by length" (a 2008 Qatar well is longer, Kola is deepest by vertical depth). "Plate-wide" = 23 cm.
## Proof photo: TODO `cap` (shot 6): the welded cap of the borehole (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'space', hero: { emoji: '🕳️', anim: 'shake' }, card: true },
  2: { bg: 'space', hero: { emoji: '🇷🇺', anim: 'bob' }, labels: [{ text: 'KOLA · RUSSIA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DHARTI KI PARAT SAMJHO!', at: 's2+0.3', y: 560, size: 64 } },
  3: { bg: 'space', hero: { emoji: '⛏️', anim: 'shake' }, counter: { from: 0, to: 12262, unit: 'M', at: 0.4, dur: 1.6, until: 's2', y: 560, col: KB.Y, size: 120 },
       stamp: { text: 'SIRF 23 CM CHAUDA', at: 's2+0.3', y: 560, size: 80 } },
  4: { bg: 'space', hero: { emoji: '🦠', anim: 'pulse' }, labels: [{ text: '~6 KM NEECHE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PLANKTON FOSSIL!', at: 's2+0.3', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🌡️', anim: 'shake' }, big: { text: '~180 °C', at: 0.3, until: 's2', y: 560, size: 130, col: KB.RED, stroke: 10 },
       stamp: { text: 'KHUDAI BAND!', at: 's2+0.3', y: 560, size: 90 } },
  6: { bg: 'space', proof: { key: 'cap', at: 0.3, len: 's2+1', label: 'ASLI · KOLA KA DHAKKAN', credit: '', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🔩', anim: 'bob' }, stamp: { text: '"WELL TO HELL" = JHOOTH', at: 's2+1', y: 560, size: 62 } },
  7: { cta: true },
};""",
 photos={"cap": "proof_cap.jpg"},
 avoid=["'well to hell' as real", "a single stop year", "'longest hole' (Kola is deepest by vertical depth)"],
 verify_note="12,262 m 1989, 23 cm, plankton fossils ~6 km, ~180 °C, hoax, cap (Wikipedia, Guinness, Atlas Obscura, ZME, Snopes, Nautilus).",
 caption="Insaan ka khoda sabse gehra gaddha 12 km se bhi gehra hai! Aur chaudai? Bas ek plate jitni 🕳️\n\nRussia ka Kola Superdeep Borehole 1989 mein 12,262 metre tak pahuncha, sirf 23 cm chauda. ~6 km neeche plankton ke fossil mile! Par neeche ~180 °C garmi thi, umeed se bahut zyada, toh khudai rokni padi. Aur nahi, yeh narak tak nahi pahuncha: woh hoax hai!\n\nSources: Wikipedia, Guinness World Records, Atlas Obscura, ZME Science, Snopes, Nautilus.\n\nComment karo: tum 12 km neeche jaana chahoge? 👇",
 yt_title="Duniya Ka Sabse Gehra Gaddha: 12 KM! 🕳️ | Kya Baat Facts #Shorts",
 comment="12 km neeche jaoge? 👇",
 tags=["#KyaBaatFacts", "#DuniyaKeRecord", "#KolaBorehole", "#Earth", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SABSE GEHRA GADDHA", "stamp": "12 KM+!", "line": "The Kola Superdeep Borehole", "badge": "DUNIYA KE RECORD", "art_shift": 0},
 score_prompt="Deep, rumbling descent underscore: low drilling-like synth pulses, metallic percussion and an ever-deepening bass, suspense through the dig, a wondrous lift at the 'fossils 6 km down' reveal around 28 seconds, heavy heat-tension, then playful energy for the loop. No vocals.",
 hooks=[{"hi": "[excited] इंसान का खोदा सबसे गहरा गड्ढा, बारह किलोमीटर से भी गहरा है!", "en": "The deepest hole ever dug: 12+ km!", "card": ["SABSE GEHRA GADDHA", "12 KM+!"]},
        {"hi": "[curious] बारह किलोमीटर गहरा गड्ढा, पर चौड़ाई सिर्फ़ एक प्लेट जितनी!", "en": "12 km deep, but only plate-wide!", "card": ["12 KM GEHRA", "PLATE JITNA CHAUDA!"]}])
