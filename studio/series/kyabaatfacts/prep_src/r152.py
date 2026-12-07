import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R152", title="Scinde Dawk: Asia ka pehla postage stamp (1852)", category="Bharat Ka Pehla",
 shots=[
  {"en": "Asia's first postage stamp came from British India, in 1852! And it was made of red wax.",
   "units": ["[excited] एशिया का पहला पोस्टेज स्टैम्प, ब्रिटिश इंडिया से आया, अठारह सौ बावन में!", "[amazed] और वो बना था, लाल मोम से!"],
   "card": [["ASIA KA PEHLA STAMP", None], ["1852 · SINDH!", "#FF4B3E"]]},
  {"en": "The world's first stamp, Britain's Penny Black, came in 1840. Just twelve years later, the idea reached Sindh.",
   "units": ["[curious] दुनिया का पहला स्टैम्प, ब्रिटेन का पेनी ब्लैक, अठारह सौ चालीस में आया.", "[excited] और सिर्फ़ बारह साल बाद, ये आइडिया सिंध पहुँच गया."],
   "cite": "Wikipedia (Penny Black, Scinde Dawk)"},
  {"en": "Sir Bartle Frere ran Sindh for the East India Company. He swapped mail runners for horses and camels, and set one cheap rate, no matter the distance.",
   "units": ["[curious] सिंध को, ईस्ट इंडिया कंपनी के सर बार्टल फ़्रियर चला रहे थे.", "[excited] उन्होंने डाक ले जाने वाले धावकों की जगह, घोड़े और ऊँट लगाए, और दूरी कुछ भी हो, एक सस्ता रेट!"],
   "cite": "Wikipedia (Scinde Dawk, Postal history of India)"},
  {"en": "Then on 1 July 1852, the 'Scinde Dawk' stamps began: the first adhesive postage stamps in all of Asia! Kya baat hai!",
   "units": ["[curious] फिर एक जुलाई, अठारह सौ बावन को, शुरू हुए, 'सिंध डाक' स्टैम्प...", "[amazed] पूरे एशिया के, पहले चिपकने वाले पोस्टेज स्टैम्प!", "क्या बात है!"],
   "cite": "Wikipedia · India Post · Barcelona Postal Cabinet", "reveal": True},
  {"en": "Each was worth half an anna. The first ones were pressed into red sealing wax, but the wax cracked, so later ones were embossed on white paper, then in blue.",
   "units": ["[curious] हर स्टैम्प की क़ीमत, आधा आना.", "[playfully] पहले वाले, लाल सीलिंग मोम पर दबाकर बनते थे, पर मोम टूट जाता था!", "[curious] तो बाद में, सफ़ेद काग़ज़ पर, और फिर नीले रंग में छपे."],
   "cite": "Wikipedia (Scinde Dawk)"},
  {"en": "They were used only until 1854. Today they're rare treasures for stamp collectors. And Sindh is now in Pakistan.",
   "units": ["[serious] ये सिर्फ़, अठारह सौ चौवन तक चले.", "[impressed] आज ये, स्टैम्प जमा करने वालों के लिए, बहुत रेयर ख़ज़ाना हैं.", "[gently] और सिंध, आज पाकिस्तान में है."],
   "cite": "Wikipedia (Postal history of India) · Dawn"},
  {"en": "So Asia's very first stamp... was a little piece of red wax!",
   "units": ["[playfully] तो एशिया का सबसे पहला स्टैम्प...", "[excited] लाल मोम का, एक छोटा सा टुकड़ा था!"]},
  {"cta": True}],
 claims=[
  {"claim": "The Penny Black (UK, 1840) was the world's first adhesive postage stamp", "ref": "Wikipedia (Penny Black); Wikipedia (Scinde Dawk)", "sources": ["https://en.wikipedia.org/wiki/Penny_Black", "https://en.wikipedia.org/wiki/Scinde_Dawk"]},
  {"claim": "Bartle Frere, Chief Commissioner of Sindh from 1850, replaced runners with horses and camels (1851) and introduced a cheap uniform rate independent of distance", "ref": "Wikipedia (Scinde Dawk); Wikipedia (Postage stamps and postal history of India)", "sources": ["https://en.wikipedia.org/wiki/Scinde_Dawk", "https://en.wikipedia.org/wiki/Postage_stamps_and_postal_history_of_India"]},
  {"claim": "Scinde Dawk stamps, first issued 1 July 1852, were the first adhesive postage stamps in Asia", "ref": "Wikipedia (Scinde Dawk); India Post; Barcelona Gabinet Postal", "sources": ["https://en.wikipedia.org/wiki/Scinde_Dawk", "https://Indiapost.gov.in/Documents/PostalHistory/FIRST_POSTAGE_STAMP_1852.pdf", "https://ajuntament.barcelona.cat/gabinetpostal/the-scinde-dawk-el-primer-segell-asiatic/?lang=en"]},
  {"claim": "Value half anna; first embossed on red sealing wax wafers which cracked, then white paper, then blue embossing", "ref": "Wikipedia (Scinde Dawk); Wikipedia (Postage stamps and postal history of India)", "sources": ["https://en.wikipedia.org/wiki/Scinde_Dawk", "https://en.wikipedia.org/wiki/Postage_stamps_and_postal_history_of_India"]},
  {"claim": "Used until 1854; scarce today; Sindh is now in Pakistan", "ref": "Wikipedia (Postage stamps and postal history of India); Dawn", "sources": ["https://en.wikipedia.org/wiki/Postage_stamps_and_postal_history_of_India", "https://www.dawn.com/news/1672156"]}],
 research="""# R152 · Scinde Dawk: Asia ka pehla postage stamp (1852) (Bharat Ka Pehla)

Researched 4 Dec 2026. Network here reaches only Wikipedia/Commons/NCBI/Nature: India Post, Dawn and others are "snippet only" (web search result text).

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Penny Black, UK, 1840 = world's first adhesive stamp | https://en.wikipedia.org/wiki/Penny_Black | page read |
| C2 | Frere Chief Commissioner 1850; 1851 horses + camels; cheap uniform rate regardless of distance | https://en.wikipedia.org/wiki/Scinde_Dawk ; https://en.wikipedia.org/wiki/Postage_stamps_and_postal_history_of_India | both page read |
| C3 | First issued 1 July 1852; first adhesive stamps in Asia | Wikipedia (both pages) ; India Post PDF "FIRST POSTAGE STAMP 1852" ; Barcelona Gabinet Postal "The Scinde Dawk, el primer segell asiàtic" | Wikipedia page read ("Asia's first adhesive stamp"); India Post + Barcelona snippet only |
| C4 | ½ anna; red sealing-wax wafers cracked, then white paper, then blue | Wikipedia (Scinde Dawk) ; Wikipedia (Postal history of India) | both page read |
| C5 | Used until October 1854, then suppressed; scarce today | Wikipedia (Postal history of India) ; Dawn 1672156 (snippet: issued 1 July 1852 in Karachi) | Wikipedia page read; Dawn snippet only (one snippet source said withdrawn 30 Sep 1854, so the narration says just "1854 tak") |

PLAN note "'first in Asia' - verify": verified in Wikipedia (two pages) and India Post/Barcelona snippets; worded as "first adhesive postage stamps in Asia". Honest framing: it came from British India (East India Company) in Sindh, which is now in Pakistan; said on screen and in narration.
Skipped: "10th country in the world", "world's first circular stamp" (Dawn headline only), auction values.
## Proof photos: TODO. Planned (public domain, Commons was rate-limiting downloads): 'File:INDIA- Scinde Dawk- 1852 half-anna red wax.jpg' (shot 4) and 'File:Half anna red Scinde Dawk - White.jpg' (shot 5). Drawn art for now.
""",
 vis_js="""const VIS = {
  1: { bg: 'sunset', hero: { emoji: '✉️', anim: 'fly' }, hero2: { emoji: '🔴', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '📜', anim: 'bob' }, hero2: { emoji: '🐫', at: 's2', anim: 'bob' }, labels: [{ text: '1840 · PENNY BLACK (DUNIYA KA PEHLA)', at: 0.2, until: 's2', fill: KB.W, size: 46 }],
       stamp: { text: '+12 SAAL · SINDH!', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'sunset', hero: { emoji: ['🐎', '🐫'], anim: 'fly' }, labels: [{ text: 'SINDH · 1850s', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'DOORI KUCH BHI · EK RATE!', at: 's2+1.2', y: 560, size: 62 } },
  4: { bg: 'sunset', hero: { emoji: '📮', anim: 'pulse' }, labels: [{ text: '1 JULY 1852', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'ASIA KA PEHLA STAMP!', at: 's2+0.2', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🕯️', anim: 'shake' }, labels: [{ text: 'KEEMAT: ½ ANNA', at: 0.2, until: 's2', fill: KB.W }],
       hero2: { emoji: '📄', at: 's3', anim: 'bob' },
       stamp: [{ text: 'LAAL MOM TOOT-TA THA!', at: 's2+0.1', until: 's3', y: 560, size: 68 }, { text: 'PHIR SAFED · PHIR NEELA', at: 's3+0.2', y: 560, size: 68 }] },
  6: { bg: 'night', hero: { emoji: '💎', anim: 'pulse' }, hero2: { emoji: '🗺️', at: 's3', anim: 'bob' }, labels: [{ text: 'SIRF 1854 TAK', at: 0.2, until: 's2', fill: KB.W }],
       stamp: [{ text: 'AAJ BAHUT RARE!', at: 's2+0.2', until: 's3', y: 560, size: 84 }, { text: 'SINDH AAJ PAKISTAN MEIN', at: 's3+0.2', y: 560, size: 62 }] },
  7: { bg: 'sunset', hero: { emoji: '🔴', anim: 'pulse' }, labels: [{ text: 'ASIA KA PEHLA STAMP...', at: 0.2, until: 's2' }],
       stamp: { text: 'LAAL MOM KA TUKDA!', at: 's2+0.3', size: 80 } },
  8: { cta: true },
};""",
 photos={},
 avoid=["calling it a stamp of today's India without context", "'world's first circular stamp'", "auction prices"],
 verify_note="Penny Black 1840; Frere's Sindh postal reform; Scinde Dawk 1 July 1852 = Asia's first adhesive stamps; ½ anna; red wax then white/blue paper; used to 1854; Sindh now in Pakistan (Wikipedia, India Post, Barcelona Gabinet Postal, Dawn).",
 caption="Asia ka pehla postage stamp British India se aaya, 1852 mein! Aur woh bana tha laal mom se ✉️\n\nDuniya ka pehla stamp, Britain ka Penny Black, 1840 mein aaya. Sirf 12 saal baad Sindh mein Sir Bartle Frere ne daak ke dhaavakon ki jagah ghode aur oont lagaaye aur ek sasta rate rakha. 1 July 1852 ko shuru hue 'Scinde Dawk' stamps: poore Asia ke pehle chipakne waale stamp! Keemat aadha aana. Pehle laal sealing mom par bane, par mom toot-ta tha, toh baad mein safed kaagaz par. Yeh 1854 tak chale. Sindh aaj Pakistan mein hai.\n\nSources: Wikipedia (Scinde Dawk, Penny Black, Postal history of India), India Post, Barcelona Gabinet Postal, Dawn.\nPhotos: Wikimedia Commons, public domain.\n\nComment karo: tumne kabhi stamp collect kiye hain? 👇",
 yt_title="Asia Ka Pehla Stamp: Laal Mom Ka! Scinde Dawk 1852 ✉️ | Kya Baat Facts #Shorts",
 comment="Kabhi stamp collect kiye? 👇",
 tags=["#KyaBaatFacts", "#BharatKaPehla", "#ScindeDawk", "#Stamps", "#History", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "ASIA KA PEHLA STAMP", "stamp": "1852 · SINDH!", "line": "Made of red wax", "badge": "BHARAT KA PEHLA", "art_shift": 0},
 score_prompt="Victorian-era postal underscore: plucked strings, a trotting horse-and-camel rhythm with soft tabla and harmonium, curious tension under the setup, a warm triumphant lift at the '1 July 1852, Asia's first stamp' reveal around 25 seconds, a light comic touch for the cracking wax, then a jaunty upbeat groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] एशिया का पहला पोस्टेज स्टैम्प, अठारह सौ बावन में, ब्रिटिश इंडिया के सिंध से आया!", "en": "Asia's first stamp: Sindh, 1852!", "card": ["ASIA KA PEHLA STAMP", "1852 · SINDH!"]},
        {"hi": "[curious] एशिया का पहला स्टैम्प, काग़ज़ का नहीं, लाल मोम का था!", "en": "Asia's first stamp was made of red wax!", "card": ["PEHLA STAMP", "LAAL MOM KA!"]}])
