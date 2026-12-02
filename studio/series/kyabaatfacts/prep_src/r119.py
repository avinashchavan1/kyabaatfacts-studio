import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R119", title="Duniya ka sabse purana zinda ped - 4,800 saal!", category="Duniya Ke Record",
 shots=[
  {"en": "There's a tree alive today that's over 4,800 years old! It's older than the Great Pyramid of Egypt.",
   "units": ["[excited] एक पेड़, जो आज भी ज़िंदा है, चार हज़ार आठ सौ साल से भी पुराना है!", "[amazed] मिस्र के महान पिरामिड से भी पुराना!"],
   "card": [["4,800 SAAL PURANA", None], ["ZINDA PED!", "#FF4B3E"]]},
  {"en": "Its name is Methuselah: a Great Basin bristlecone pine in the White Mountains of California, in the USA.",
   "units": ["[curious] इसका नाम है, मेथुसेलाह.", "[curious] अमेरिका के कैलिफ़ोर्निया के, व्हाइट माउंटेन्स में, एक ब्रिसलकोन पाइन."],
   "cite": "Wikipedia · Guinness World Records"},
  {"en": "Scientists dated it by counting its growth rings in a thin core sample, without cutting the tree down.",
   "units": ["[curious] वैज्ञानिकों ने, पेड़ काटे बिना, एक पतले नमूने में, उसके छल्ले गिनकर उम्र निकाली."],
   "cite": "Wikipedia · Live Science"},
  {"en": "And its exact location is kept secret, to protect it from vandals. Visitors walk through the grove without knowing which one it is! Kya baat hai!",
   "units": ["[curious] और इसकी असली जगह, गुप्त रखी जाती है, ताकि कोई नुक़सान न पहुँचाए.", "[amazed] लोग जंगल में घूमते हैं, पर पता नहीं होता, कौन सा पेड़ है!", "क्या बात है!"],
   "cite": "WorldAtlas · Wikipedia", "reveal": True},
  {"en": "Why the secrecy? In 1964, another ancient bristlecone, later called Prometheus, was cut down in Nevada. Only then did people learn it was nearly 4,900 years old.",
   "units": ["[serious] इतनी गोपनीयता क्यों? उन्नीस सौ चौंसठ में, नेवाडा में एक और प्राचीन पेड़ काट दिया गया.", "[serious] बाद में पता चला, वो लगभग चार हज़ार नौ सौ साल पुराना था."],
   "cite": "History.com · Wikipedia"},
  {"en": "So somewhere in California stands a tree older than the pyramids... and only a few people know which one!",
   "units": ["[playfully] तो कैलिफ़ोर्निया में कहीं, पिरामिड से पुराना पेड़ खड़ा है...", "[excited] और बहुत कम लोग जानते हैं, कौन सा!"]},
  {"cta": True}],
 claims=[
  {"claim": "Methuselah, a Great Basin bristlecone pine in California's White Mountains, is over 4,800 years old, the oldest confirmed non-clonal tree", "ref": "Wikipedia; Guinness World Records", "sources": ["https://en.wikipedia.org/wiki/Methuselah_(pine_tree)", "https://guinnessworldrecords.com/world-records/oldest-living-individual-tree"]},
  {"claim": "It is older than the Great Pyramid of Giza", "ref": "AOL; Wikipedia", "sources": ["https://www.aol.com/lifestyle/4-800-years-old-worlds-000700829.html", "https://en.wikipedia.org/wiki/Methuselah_(pine_tree)"]},
  {"claim": "Its age was found by counting rings in a core sample", "ref": "Wikipedia; Live Science", "sources": ["https://en.wikipedia.org/wiki/Methuselah_(pine_tree)", "https://www.livescience.com/planet-earth/plants/the-oldest-tree-in-the-world-and-the-7-runner-ups"]},
  {"claim": "Its exact location is kept secret to protect it from vandalism", "ref": "WorldAtlas; Wikipedia", "sources": ["https://www.worldatlas.com/forests/how-old-the-oldest-tree-in-america-really-is.html", "https://en.wikipedia.org/wiki/Methuselah_(pine_tree)"]},
  {"claim": "Prometheus, a bristlecone on Wheeler Peak, Nevada, was cut down in 1964; it was later found to be about 4,844-4,900 years old", "ref": "History.com; Wikipedia", "sources": ["https://www.history.com/articles/oldest-tree"]}],
 research="""# R119 · Duniya ka sabse purana zinda ped - 4,800 saal! (Duniya Ke Record)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Methuselah, bristlecone, White Mountains CA, 4,800+ yrs, oldest non-clonal | https://en.wikipedia.org/wiki/Methuselah_(pine_tree) ; Guinness |
| C2 | Older than the Great Pyramid | AOL ; Wikipedia |
| C3 | Ring count from core sample | Wikipedia ; Live Science |
| C4 | Location secret | WorldAtlas ; Wikipedia |
| C5 | Prometheus cut 1964, ~4,844–4,900 yrs | https://www.history.com/articles/oldest-tree |

Skipped: unnamed >5,000-yr bristlecones (unverified). "Non-clonal" matters: clonal colonies like Pando are older.
## Proof photo: TODO `bristlecone` (shot 2): an ancient bristlecone pine in the White Mountains (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🌲', anim: 'shake' }, card: true },
  2: { bg: 'sunset', proof: { key: 'bristlecone', at: 0.3, len: 's2+1', label: 'ASLI · BRISTLECONE PINE', credit: '', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🏔️', anim: 'bob' }, labels: [{ text: 'METHUSELAH · CALIFORNIA', at: 's2+1', fill: KB.Y }] },
  3: { bg: 'sunset', hero: { emoji: '🔍', anim: 'bob' }, labels: [{ text: 'CHHALLE GINO', at: 0.2, until: 1.7, fill: KB.Y }], stamp: { text: 'PED KAATE BINA!', at: 1.8, y: 560, size: 84 } },
  4: { bg: 'sunset', hero: { emoji: '🤫', anim: 'shake' }, labels: [{ text: 'JAGAH = GUPT', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KAUN SA? KOI NAHI JAANTA!', at: 's2+0.3', y: 560, size: 62 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🪓', anim: 'shake' }, labels: [{ text: 'NEVADA · 1964', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '~4,900 SAAL KA PED KATA', at: 's2+0.3', y: 560, size: 64 } },
  6: { bg: 'sunset', hero: { emoji: '🌲', anim: 'bob' }, labels: [{ text: 'PIRAMID SE PURANA...', at: 0.2, until: 's2' }],
       stamp: { text: 'KAHIN CHHUPA HAI!', at: 's2+0.3', size: 80 } },
  7: { cta: true },
};""",
 photos={"bristlecone": "proof_bristlecone.jpg"},
 avoid=["'oldest living thing' (clonal colonies are older)", "unverified 5,000+ year trees"],
 verify_note="Methuselah 4,800+ yrs, White Mountains, secret location, ring count, Prometheus 1964 (Wikipedia, Guinness, WorldAtlas, History.com, Live Science).",
 caption="Ek ped jo aaj bhi zinda hai, 4,800 saal se bhi purana hai! Misr ke mahaan pyramid se bhi purana 🌲\n\nNaam: Methuselah, California (USA) ke White Mountains mein ek bristlecone pine. Vaigyanikon ne ped kaate bina chhalle gin kar umr nikaali. Iski asli jagah gupt rakhi jaati hai, kyunki 1964 mein Nevada mein ek aur ~4,900 saal purana ped kaat diya gaya tha!\n\nSources: Wikipedia, Guinness World Records, WorldAtlas, History.com, Live Science.\n\nComment karo: tumhare shehar ka sabse purana ped kaunsa hai? 👇",
 yt_title="4,800 Saal Purana Zinda Ped! 🌲 | Kya Baat Facts #Shorts",
 comment="Tumhare shehar ka sabse purana ped? 👇",
 tags=["#KyaBaatFacts", "#DuniyaKeRecord", "#OldestTree", "#Nature", "#Trees", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "4,800 SAAL PURANA", "stamp": "ZINDA PED!", "line": "Methuselah, the bristlecone pine", "badge": "DUNIYA KE RECORD", "art_shift": 0},
 score_prompt="Ancient, windswept mountain underscore: slow wooden flute, deep cello drones and soft wind textures, timeless and mysterious under the setup, a hushed, magical lift at the 'location kept secret' reveal around 28 seconds, a sombre beat for the felled tree, then wondrous for the loop. No vocals.",
 hooks=[{"hi": "[excited] एक पेड़, जो आज भी ज़िंदा है, चार हज़ार आठ सौ साल से भी पुराना है!", "en": "A living tree older than 4,800 years!", "card": ["4,800 SAAL PURANA", "ZINDA PED!"]},
        {"hi": "[curious] दुनिया के सबसे पुराने पेड़ की जगह, गुप्त रखी जाती है!", "en": "The oldest tree's location is a secret!", "card": ["SABSE PURANA PED", "JAGAH GUPT!"]}])
