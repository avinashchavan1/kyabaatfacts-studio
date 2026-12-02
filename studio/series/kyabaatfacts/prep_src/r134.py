import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R134", title="Rani ki Vav: Rs 100 ke note wali baori", category="Desh Ke Ajoobe",
 shots=[
  {"en": "Take out a lavender 100-rupee note and flip it over. That's a real place, and it was buried under mud for centuries!",
   "units": ["[excited] सौ रुपये का लैवेंडर नोट निकालो, और पलटो!", "[amazed] ये एक असली जगह है, जो सदियों तक, मिट्टी में दबी रही!"],
   "card": [["100 RUPAYE KE NOTE PE", None], ["YEH KAHAN HAI?", "#FF4B3E"]]},
  {"en": "It's Rani ki Vav, the Queen's Stepwell, in Patan, Gujarat, on the banks of the Saraswati river. It appeared on the new 100-rupee note in 2018.",
   "units": ["[curious] ये है, रानी की वाव, गुजरात के पाटन में, सरस्वती नदी के किनारे.", "[curious] दो हज़ार अठारह में, ये सौ रुपये के नए नोट पर आई."],
   "cite": "Wikipedia · Business Standard"},
  {"en": "It was built in the 11th century as a memorial to a king. Tradition credits Queen Udayamati with building it.",
   "units": ["[curious] ग्यारहवीं सदी में, एक राजा की याद में बनी.", "[curious] परंपरा के अनुसार, इसे रानी उदयमती ने बनवाया."],
   "cite": "UNESCO · Atlas Obscura"},
  {"en": "Later, the Saraswati flooded it and filled it with silt. It stayed hidden until excavations in the 1940s! Kya baat hai!",
   "units": ["[serious] बाद में, सरस्वती की बाढ़ ने इसे गाद से भर दिया.", "[amazed] और ये छुपी रही, उन्नीस सौ चालीस के दशक की खुदाई तक!", "क्या बात है!"],
   "cite": "UNESCO · Wikipedia", "reveal": True},
  {"en": "Inside are more than 500 main sculptures, and over a thousand smaller ones. Since 2014, it's a UNESCO World Heritage Site.",
   "units": ["[excited] अंदर, पाँच सौ से ज़्यादा बड़ी मूर्तियाँ, और हज़ार से ज़्यादा छोटी!", "[curious] दो हज़ार चौदह से, ये यूनेस्को वर्ल्ड हेरिटेज साइट है."],
   "cite": "Wikipedia · UNESCO"},
  {"en": "So that picture in your wallet... was once buried under mud!",
   "units": ["[playfully] तो तुम्हारे बटुए की वो तस्वीर...", "[excited] कभी मिट्टी में दबी थी!"]},
  {"cta": True}],
 claims=[
  {"claim": "Rani ki Vav is a stepwell in Patan, Gujarat, on the Saraswati; it is on the reverse of the lavender Rs 100 note (from 2018)", "ref": "Wikipedia; Business Standard", "sources": ["https://en.wikipedia.org/wiki/Rani_ki_Vav", "https://en.wikipedia.org/wiki/Indian_100-rupee_note", "https://business-standard.com/article/current-affairs/all-you-need-to-know-about-rani-ki-vav-photos-the-motif-of-new-rs-100-banknote-118072000441_1.html"]},
  {"claim": "Built in the 11th century as a memorial to a king; traditionally credited to Queen Udayamati", "ref": "UNESCO; Atlas Obscura", "sources": ["https://whc.unesco.org/en/list/922/", "https://www.atlasobscura.com/places/rani-ki-vav"]},
  {"claim": "Flooded and silted by the Saraswati; revealed by excavations in the 1940s; restored 1981-87", "ref": "UNESCO; Wikipedia", "sources": ["https://whc.unesco.org/en/list/922/", "https://en.wikipedia.org/wiki/Rani_ki_Vav"]},
  {"claim": "More than 500 principal and over 1,000 minor sculptures; UNESCO World Heritage Site since 2014", "ref": "Wikipedia; UNESCO", "sources": ["https://en.wikipedia.org/wiki/Rani_ki_Vav", "https://whc.unesco.org/en/list/922/"]}],
 research="""# R134 · Rani ki Vav: Rs 100 ke note wali baori (Desh Ke Ajoobe)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Patan, Saraswati; on lavender Rs 100 note (2018) | Wikipedia ; Business Standard |
| C2 | 11th c. memorial to a king; credited to Udayamati (tradition) | UNESCO ; Atlas Obscura |
| C3 | Flood + silt; 1940s excavation; 1981–87 restoration | UNESCO ; Wikipedia |
| C4 | 500+ main, 1,000+ minor sculptures; UNESCO 2014 | Wikipedia ; UNESCO |

On screen avoid the rupee symbol (renders blank): use "100 RUPAYE". Skipped: "seven levels" (unverified).
## Proof photo: TODO `vav` (shot 2): the stepwell's carved walls (no people).
""",
 vis_js="""function r134Note(c, u, t, at = 0.05, y = 980) {
  const q = backOut(map(u, at, at + 0.45)); if (q <= 0) return;
  c.save(); c.translate(540, y + Math.sin(t * 2.2) * 12); c.rotate(-0.06 + Math.sin(t * 1.7) * 0.03); c.scale(q, q);
  c.fillStyle = KB.INK; c.beginPath(); c.roundRect(-300 + 14, -150 + 18, 600, 300, 26); c.fill();
  c.fillStyle = '#C9B6E8'; c.strokeStyle = KB.INK; c.lineWidth = 12; c.beginPath(); c.roundRect(-300, -150, 600, 300, 26); c.fill(); c.stroke();
  c.strokeStyle = '#7E62B5'; c.lineWidth = 6; c.beginPath(); c.roundRect(-260, -112, 520, 224, 18); c.stroke();
  c.fillStyle = '#EFE7FA'; c.beginPath(); c.arc(150, 0, 80, 0, Math.PI * 2); c.fill();
  text(c, '100', -90, 50, { size: 150, font: 'Montserrat', weight: 900, color: KB.INK, shadow: 0 });
  c.restore();
}
const VIS = {
  1: { bg: 'sunset', draw: (c, u, t) => r134Note(c, u, t), card: true },
  2: { bg: 'sunset', proof: { key: 'vav', at: 0.3, len: 's2+1.5', label: 'ASLI · RANI KI VAV', credit: '', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🪜', anim: 'bob' }, stamp: { text: '100 RUPAYE · 2018', at: 's2+1.5', y: 560, size: 84 } },
  3: { bg: 'sunset', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: '11VI SADI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'RANI UDAYAMATI (PARAMPARA)', at: 's2+0.3', y: 560, size: 60 } },
  4: { bg: 'sunset', hero: { emoji: '🌊', anim: 'shake' }, labels: [{ text: 'BAADH + GAAD', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1940s TAK CHHUPI!', at: 's2+0.3', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🔍', anim: 'bob' }, labels: [{ text: '500+ BADI MOORTIYAN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'UNESCO · 2014', at: 's2+0.3', y: 560, size: 96 } },
  6: { bg: 'sunset', hero: { emoji: '👛', anim: 'bob' }, labels: [{ text: 'BATUE KI TASVEER...', at: 0.2, until: 's2' }],
       stamp: { text: 'KABHI MITTI MEIN THI!', at: 's2+0.3', size: 74 } },
  7: { cta: true },
};""",
 photos={"vav": "proof_vav.jpg"},
 avoid=["rupee symbol on screen", "'seven storeys' (unverified)", "banknote images"],
 verify_note="Patan, Rs 100 note 2018, 11th c. memorial, Udayamati (tradition), flood/silt, 1940s excavation, 500+ sculptures, UNESCO 2014 (Wikipedia, Business Standard, UNESCO, Atlas Obscura).",
 caption="100 rupaye ka lavender note nikaalo aur palto! Yeh ek asli jagah hai, jo sadiyon tak mitti mein dabi rahi 🪜\n\nYeh hai Rani ki Vav, Patan (Gujarat), Saraswati nadi ke kinaare. 11vi sadi mein ek raja ki yaad mein bani, parampara ke anusaar Rani Udayamati ne banwaayi. Baadh ne ise gaad se bhar diya, aur yeh 1940s ki khudaai tak chhupi rahi! Andar 500+ badi moortiyaan. 2014 se UNESCO World Heritage, aur 2018 se 100 rupaye ke note par.\n\nSources: Wikipedia, Business Standard, UNESCO, Atlas Obscura.\n\nComment karo: tumne apne note par yeh dekha tha? 👇",
 yt_title="100 Rupaye Ke Note Wali Baori! Rani Ki Vav 🪜 | Kya Baat Facts #Shorts",
 comment="Note par dekha tha? 👇",
 tags=["#KyaBaatFacts", "#DeshKeAjoobe", "#RaniKiVav", "#Gujarat", "#Patan", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "100 RUPAYE KE NOTE PE", "stamp": "YEH KAHAN HAI?", "line": "Rani ki Vav, Patan", "badge": "DESH KE AJOOBE", "art_shift": 0},
 score_prompt="Elegant Gujarati heritage underscore: santoor and soft dholak, echoing water drips like a deep well, a sense of discovery under the setup, a shimmering revelatory lift at the 'hidden until the 1940s' reveal around 28 seconds, graceful and proud for the loop. No vocals.",
 hooks=[{"hi": "[excited] सौ रुपये का नोट पलटो! ये असली जगह, सदियों तक मिट्टी में दबी रही!", "en": "The place on the Rs 100 note was buried for centuries!", "card": ["100 RUPAYE KE NOTE PE", "YEH KAHAN HAI?"]},
        {"hi": "[curious] एक बावड़ी, जो सदियों तक, पूरी मिट्टी में छुपी रही!", "en": "A stepwell hidden under mud for centuries!", "card": ["EK BAAVDI", "SADIYON TAK CHHUPI!"]}])
