import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R172", title="Bharat ka pehla Nobel: Rabindranath Tagore (1913)", category="Bharat Ka Pehla",
 shots=[
  {"en": "India's first Nobel Prize went to a poet! In 1913, to Rabindranath Tagore!",
   "units": ["[excited] भारत का पहला Nobel Prize, एक कवि को मिला था!", "[amazed] उन्नीस सौ तेरह में, रवीन्द्रनाथ टैगोर को!"],
   "card": [["BHARAT KA PEHLA NOBEL", None], ["EK KAVI KO!", "#FF4B3E"]]},
  {"en": "Tagore was born in this family home in Kolkata. In 1912, he translated his Bengali book Gitanjali into English, as 'Song Offerings'.",
   "units": ["[curious] टैगोर का जन्म, कोलकाता के इसी पुश्तैनी घर, जोड़ासाँको में हुआ था.", "[curious] उन्नीस सौ बारह में, उन्होंने अपनी बंगाली किताब गीतांजलि का, अंग्रेज़ी में अनुवाद किया, नाम रखा, Song Offerings."],
   "cite": "Wikipedia (Rabindranath Tagore)"},
  {"en": "In London, big poets loved these poems. And the very next year, in 1913, he won the Nobel Prize in Literature!",
   "units": ["[excited] London में, बड़े-बड़े कवियों को, ये कविताएँ बहुत पसंद आईं!", "[excited] और अगले ही साल, उन्नीस सौ तेरह में, उन्हें साहित्य का Nobel Prize मिला!"],
   "cite": "NobelPrize.org · Wikipedia"},
  {"en": "And it wasn't just India's first... Tagore was the first non-European ever to win a Nobel Prize, in any category! Kya baat hai!",
   "units": ["[curious] और ये, सिर्फ़ भारत का पहला नहीं था...", "[amazed] टैगोर, किसी भी category में, Nobel जीतने वाले, पहले non-European थे!", "क्या बात है!"],
   "cite": "Wikipedia · NobelPrize.org", "reveal": True},
  {"en": "Fun fact: India's anthem 'Jana Gana Mana' and Bangladesh's 'Amar Shonar Bangla' are both his! And after the Jallianwala Bagh massacre in 1919, he gave back his British knighthood.",
   "units": ["[excited] मज़ेदार बात: भारत का राष्ट्रगान, जन गण मन, और बांग्लादेश का, आमार शोनार बांग्ला, दोनों टैगोर के हैं!", "[serious] और उन्नीस सौ उन्नीस में, जलियाँवाला बाग़ के बाद, उन्होंने अंग्रेज़ों की दी हुई, 'Sir' की उपाधि लौटा दी."],
   "cite": "Wikipedia (Rabindranath Tagore)"},
  {"en": "So India's first Nobel... came from a poet's poems!",
   "units": ["[playfully] तो भारत का पहला Nobel...", "[warmly] एक कवि की कविताओं से आया!"]},
  {"cta": True}],
 claims=[
  {"claim": "In 1913 Rabindranath Tagore won the Nobel Prize in Literature, the first Indian and first non-European to win a Nobel Prize in any category", "ref": "Wikipedia (Rabindranath Tagore); NobelPrize.org", "sources": ["https://en.wikipedia.org/wiki/Rabindranath_Tagore", "https://www.nobelprize.org/prizes/literature/1913/summary/"]},
  {"claim": "Tagore was born at Jorasanko (Jorasanko Thakur Bari), Calcutta", "ref": "Wikipedia (Rabindranath Tagore; Jorasanko Thakur Bari)", "sources": ["https://en.wikipedia.org/wiki/Rabindranath_Tagore", "https://en.wikipedia.org/wiki/Jorasanko_Thakur_Bari"]},
  {"claim": "In 1912 Tagore translated his 1910 Gitanjali into English (Song Offerings); in London he shared it with admirers incl. W. B. Yeats and Ezra Pound", "ref": "Wikipedia (Rabindranath Tagore); NobelPrize.org", "sources": ["https://en.wikipedia.org/wiki/Rabindranath_Tagore", "https://www.nobelprize.org/prizes/literature/1913/tagore/biographical/"]},
  {"claim": "He wrote and composed the national anthems of India (Jana Gana Mana) and Bangladesh (Amar Shonar Bangla)", "ref": "Wikipedia (Rabindranath Tagore)", "sources": ["https://en.wikipedia.org/wiki/Rabindranath_Tagore", "https://en.wikipedia.org/wiki/Jana_Gana_Mana"]},
  {"claim": "Knighted in 1915, he renounced the knighthood after the 1919 Jallianwala Bagh massacre", "ref": "Wikipedia (Rabindranath Tagore)", "sources": ["https://en.wikipedia.org/wiki/Rabindranath_Tagore", "https://en.wikipedia.org/wiki/Jallianwala_Bagh_massacre"]}],
 research="""# R172 · Bharat ka pehla Nobel: Rabindranath Tagore (1913) (Bharat Ka Pehla)

Researched 4 Dec 2026. Wikipedia fetched with curl (page read); NobelPrize.org is blocked by this session's network ("snippet only").

| # | Claim | Sources | Checked |
|---|---|---|---|
| C1 | 1913 Literature Nobel; first Indian and first non-European Nobel laureate in any category | https://en.wikipedia.org/wiki/Rabindranath_Tagore ; NobelPrize.org 1913 summary | Wikipedia page read ; Nobel snippet only |
| C2 | Born at Jorasanko, Calcutta | Wikipedia (Tagore ; Jorasanko Thakur Bari) | page read (Tagore article: born at the Jorasanko mansion) |
| C3 | 1912 English Gitanjali (Song Offerings); Yeats, Pound admired it | Wikipedia Tagore ; NobelPrize.org biographical | page read ; snippet only |
| C4 | Anthems of India and Bangladesh | Wikipedia Tagore | page read |
| C5 | Knighted 1915; renounced after Jallianwala Bagh 1919 | Wikipedia Tagore | page read |

Notes: "first Asian" also true but "non-European" is the Wikipedia wording, used. Sri Lanka anthem link ("inspired by") skipped: weaker.
Nobel medal theft (2004) skipped for length. No portrait of Tagore (identifiable person rule): drawn art + his family home.
## Proof photo: Commons "Jorasanko Thakur Bari Complex - Kolkata 2015-08-11 2062.JPG" (Biswarup Ganguly, CC BY 3.0), shot 2, cropped to the buildings (tiny distant visitors cropped out).
""",
 vis_js="""const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🏅', anim: 'pulse' }, hero2: { emoji: '✍️', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sunset', proof: { key: 'jorasanko', at: 0.3, len: 's2+0.8', label: 'ASLI · JORASANKO, KOLKATA', credit: 'Biswarup Ganguly · Wikimedia · CC BY 3.0', focus: [0.5, 0.5], zoom: 1.35, notes: [{ x: 0.5, y: 0.55, r: 0.16, at: 1.2, text: 'TAGORE KA GHAR', tx: 0.5, ty: 0.9 }] },
       hero: { emoji: '📖', anim: 'bob' }, stamp: { text: 'GITANJALI · SONG OFFERINGS', at: 's2+0.9', y: 560, size: 60 } },
  3: { bg: 'sunset', hero: { emoji: '📜', anim: 'bob' }, hero2: { emoji: '🏅', at: 's2', anim: 'spin' }, labels: [{ text: 'LONDON MEIN TAAREEFEIN', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '1913 · NOBEL (SAHITYA)!', at: 's2+0.3', y: 560, size: 70 } },
  4: { bg: 'night', hero: { emoji: '🌏', anim: 'spin' }, labels: [{ text: 'SIRF BHARAT KA PEHLA NAHI...', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'PEHLE NON-EUROPEAN!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🎶', anim: 'bob' }, hero2: { emoji: '✋', at: 's2', anim: 'shake' }, labels: [{ text: 'JANA GANA MANA + AMAR SHONAR BANGLA', at: 0.2, until: 's2', fill: KB.W, size: 44 }],
       stamp: { text: "1919 · 'SIR' LAUTAAYA", at: 's2+0.3', y: 560, size: 78 } },
  6: { bg: 'sunset', hero: { emoji: '✍️', anim: 'bob' }, labels: [{ text: 'BHARAT KA PEHLA NOBEL...', at: 0.2, until: 's2' }],
       stamp: { text: 'KAVI KI KAVITAAON SE!', at: 's2+0.3', size: 76 } },
  7: { cta: true },
};""",
 photos={"jorasanko": "proof_jorasanko.jpg"},
 media=[{"file": "src/proof_jorasanko.jpg", "what": "Jorasanko Thakur Bari, Tagore's family home in Kolkata (cropped)", "source": "https://commons.wikimedia.org/w/index.php?curid=43510171", "license": "CC BY 3.0", "credit": "Biswarup Ganguly / Wikimedia Commons", "shot": 2}],
 avoid=["portrait photos of Tagore", "Sri Lanka anthem authorship", "'first Asian' wording mix-ups"],
 verify_note="1913 Literature Nobel, first Indian and first non-European laureate; born at Jorasanko; 1912 English Gitanjali; anthems of India and Bangladesh; knighthood renounced 1919 (Wikipedia, NobelPrize.org).",
 caption="Bhaarat ka pehla Nobel Prize ek kavi ko mila tha: 1913 mein Rabindranath Tagore ko! 🏅\n\n1912 mein Tagore ne apni Bangla kitaab Gitanjali ka English anuvaad kiya (Song Offerings). London mein bade kaviyon ko yeh bahut pasand aayi, aur agle hi saal Sahitya ka Nobel mila. Tagore kisi bhi category mein Nobel jeetne waale pehle non-European the! Jana Gana Mana aur Amar Shonar Bangla dono unke hain, aur 1919 mein Jallianwala Bagh ke baad unhone 'Sir' ki upaadhi lauta di.\n\nSources: Wikipedia (Rabindranath Tagore), NobelPrize.org.\nPhoto: Biswarup Ganguly, CC BY 3.0, Wikimedia Commons (Jorasanko Thakur Bari).\n\nComment karo: Tagore ki tumhari favourite rachna kaunsi hai? 👇",
 yt_title="Bhaarat Ka Pehla Nobel: Rabindranath Tagore 🏅 | Kya Baat Facts #Shorts",
 comment="Tagore ki favourite rachna? 👇",
 tags=["#KyaBaatFacts", "#BharatKaPehla", "#Tagore", "#NobelPrize", "#Gitanjali", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "BHARAT KA PEHLA NOBEL", "stamp": "EK KAVI KO!", "line": "Rabindranath Tagore, 1913", "badge": "BHARAT KA PEHLA", "art_shift": 0},
 score_prompt="Poetic, proud underscore: gentle esraj and harmonium with soft Bengali folk feel under the setup, a warm rising string build through the London and Nobel story, a grand golden lift at the 'first non-European Nobel ever' reveal around 28 seconds, then a heartfelt, uplifting, lightly rhythmic groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] भारत का पहला Nobel Prize, एक कवि को मिला था!", "en": "India's first Nobel went to a poet!", "card": ["BHARAT KA PEHLA NOBEL", "EK KAVI KO!"]},
        {"hi": "[curious] दो देशों के राष्ट्रगान, एक ही इंसान ने लिखे!", "en": "One man wrote two countries' anthems!", "card": ["DO DESHON KE ANTHEM", "EK HI KAVI!"]}])
