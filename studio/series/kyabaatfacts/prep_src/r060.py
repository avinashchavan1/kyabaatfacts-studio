import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R060", title="Kalinga ki jung ne Ashoka ko kaise badal diya", category="Itihaas Ke Raaz",
 shots=[
  {"en": "A king won a war... and then regretted it so much that he gave up war itself!",
   "units": ["[excited] एक राजा ने जंग जीती...", "[amazed] और जीत के बाद इतना पछताया, कि उसने जंग ही छोड़ दी!"],
   "card": [["JUNG JEETI...", None], ["PHIR PACHHTAAYA!", "#FF4B3E"]]},
  {"en": "Around 260 BCE, the Mauryan emperor Ashoka attacked Kalinga, today's Odisha.",
   "units": ["[curious] लगभग दो हज़ार दो सौ अस्सी साल पहले...", "[serious] मौर्य सम्राट अशोक ने कलिंग पे हमला किया, जो आज का ओडिशा है."],
   "cite": "World History Encyclopedia"},
  {"en": "Ashoka himself had it carved in his Rock Edict 13: one lakh killed, and one and a half lakh people taken away as captives.",
   "units": ["[serious] अशोक ने ख़ुद अपने शिलालेख नंबर तेरह में खुदवाया...", "[curious] एक लाख लोग मारे गए, और डेढ़ लाख लोगों को बंदी बनाकर ले जाया गया."],
   "cite": "Ashoka's Rock Edict XIII (via World History Encyclopedia)"},
  {"en": "And in the same edict he wrote that he felt deep remorse for conquering Kalinga. An emperor carving his own regret in stone! Kya baat hai!",
   "units": ["[curious] और उसी शिलालेख में लिखवाया, कि उसे कलिंग जीतने का गहरा पछतावा है.", "[amazed] एक सम्राट, जिसने अपनी ग़लती पत्थर पे लिखवा दी!", "क्या बात है!"],
   "cite": "Ashoka's Rock Edict XIII", "reveal": True},
  {"en": "After that Ashoka took up 'dhamma', meaning good conduct and respect for all, and had his messages carved on rocks and pillars across the land.",
   "units": ["[curious] उसके बाद अशोक ने अपनाया 'धम्म'... यानी अच्छा व्यवहार, सबकी इज़्ज़त.", "[excited] और पूरे देश में चट्टानों और खंभों पे, अपने संदेश खुदवाए."],
   "cite": "World History Encyclopedia"},
  {"en": "And today his lion capital from Sarnath is India's national emblem! So next time you see those lions... remember the king who regretted his war.",
   "units": ["[excited] और आज, सारनाथ का उसका शेरों वाला स्तंभ, भारत का राष्ट्रीय चिन्ह है!", "[playfully] तो अगली बार वो शेर देखो... तो याद करना, वो राजा जो अपनी जीत पे पछताया."],
   "cite": "Know India (Govt of India)"},
  {"cta": True}],
 claims=[
  {"claim": "Ashoka conquered Kalinga (modern Odisha) around 261-260 BCE", "ref": "World History Encyclopedia", "sources": ["https://www.worldhistory.org/Ashoka_the_Great/", "https://www.worldhistory.org/Edicts_of_Ashoka/"]},
  {"claim": "Rock Edict XIII records 100,000 killed and 150,000 deported, and Ashoka's deep remorse for the conquest", "ref": "Ashoka's Rock Edict XIII (via World History Encyclopedia)", "sources": ["https://www.worldhistory.org/Edicts_of_Ashoka/"]},
  {"claim": "After the war Ashoka turned to Dhamma (good conduct, decency to others) and spread it through edicts on rocks and pillars", "ref": "World History Encyclopedia", "sources": ["https://www.worldhistory.org/Edicts_of_Ashoka/"]},
  {"claim": "The State Emblem of India is an adaptation of the Lion Capital of Ashoka at Sarnath", "ref": "Know India (Govt of India)", "sources": ["https://knowindia.india.gov.in/national-identity-elements/state-emblem.php"]}],
 research="""# R060 · Kalinga ki jung ne Ashoka ko kaise badal diya (Itihaas Ke Raaz)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Kalinga c. 262–260 BCE ("lagbhag 2,280 saal pehle") | https://www.worldhistory.org/Ashoka_the_Great/ |
| C2 | Edict XIII: 100,000 killed, 150,000 deported | https://www.worldhistory.org/Edicts_of_Ashoka/ |
| C3 | Edict XIII: deep remorse | WHE (translation) ; Lapham's Quarterly (edict text) |
| C4 | Dhamma; edicts on rocks/pillars | WHE |
| C5 | State Emblem = Sarnath Lion Capital | https://knowindia.india.gov.in/national-identity-elements/state-emblem.php |

Stays with the edict (primary source); skips legendary Buddhist-text stories (e.g. 'Chandashoka' tales).

## Proof photos: TODO `edict` (shot 3): Ashokan rock edict at Dhauli, Odisha (inscribed rock, no people); `capital` (shot 6): Lion Capital, Sarnath Museum.
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '⚔️', anim: 'shake' }, hero2: { emoji: '😔', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'night', hero: { emoji: '👑', anim: 'bob' }, big: { text: '~260 BCE', at: 0.4, until: 's2', y: 520, size: 110, col: KB.Y, stroke: 10 },
       labels: [{ text: 'KALINGA = AAJ KA ODISHA', at: 's2', fill: KB.Y }] },
  3: { bg: 'night', proof: { key: 'edict', at: 0.4, len: 4.0, label: 'ASLI · DHAULI KA SHILALEKH', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🪨', anim: 'bob' }, list: { items: ['1 LAAKH MAARE GAYE', '1.5 LAAKH BANDI'], at: 's2', gap: 1.6, y: 420 } },
  4: { bg: 'night', hero: { emoji: '💔', anim: 'pulse' }, labels: [{ text: 'SHILALEKH 13', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GALTI PATTHAR PE LIKHWAAI!', at: 's2+0.3', y: 560, size: 62 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '☸️', anim: 'pulse' }, labels: [{ text: "'DHAMMA' = ACHHA VYAVHAAR", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'POORE DESH MEIN SANDESH!', at: 's2+0.3', y: 560, size: 64 } },
  6: { bg: 'night', proof: { key: 'capital', at: 0.4, len: 's2', label: 'ASLI · SARNATH KA SHER-STAMBH', credit: '', focus: [0.5, 0.4], zoom: 1.3 },
       hero: { emoji: '🦁', anim: 'pulse' }, stamp: { text: 'PACHHTAAYE RAJA KI NISHAANI', at: 's2+0.3', size: 58 } },
  7: { cta: true },
};""",
 photos={"edict": "proof_edict.jpg", "capital": "proof_capital.jpg"},
 avoid=["legendary 'Chandashoka' stories from later texts", "claiming Ashoka stopped all violence/army"],
 verify_note="Kalinga c.261–260 BCE; Edict XIII: 100,000 killed, 150,000 deported, remorse; dhamma edicts (WHE); emblem from Sarnath capital (Know India).",
 caption="Ek raja ne jung jeeti... aur phir itna pachhtaaya ki jung hi chhod di! ⚔️😔\n\nLagbhag 260 BCE mein samrat Ashok ne Kalinga (aaj ka Odisha) pe hamla kiya. Unke apne Shilalekh 13 mein likha hai: 1 laakh maare gaye, 1.5 laakh bandi bane, aur Ashok ko gehra pachhtaawa hua. Uske baad unhone 'dhamma' apnaaya aur poore desh mein sandesh khudwaaye. Aaj Sarnath ka unka sher-stambh Bharat ka rashtriya chinh hai!\n\nSources: Ashok ka Shilalekh 13, World History Encyclopedia, Know India (Govt of India).\n\nComment karo: itihaas ka kaun sa raja tumhe sabse dilchasp lagta hai? 👇",
 yt_title="Jung Jeeti, Phir Pachhtaaya: Kalinga Ne Ashok Ko Badal Diya ⚔️ | Kya Baat Facts #Shorts",
 comment="Sabse dilchasp raja? 👇",
 tags=["#KyaBaatFacts", "#ItihaasKeRaaz", "#Ashoka", "#Kalinga", "#History", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "JUNG JEETI...", "stamp": "PHIR PACHHTAAYA!", "line": "How Kalinga changed Ashoka", "badge": "ITIHAAS KE RAAZ", "art_shift": 0},
 score_prompt="Epic-to-reflective Indian history underscore: war drums and low brass for the battle setup, falling into a sorrowful solo bansuri at the remorse reveal around 30 seconds, then a calm, hopeful sitar theme for dhamma and the loop. No vocals.",
 hooks=[{"hi": "[excited] एक राजा ने जंग जीती... और जीत के बाद इतना पछताया, कि जंग ही छोड़ दी!", "en": "A king won a war, then regretted it forever.", "card": ["JUNG JEETI...", "PHIR PACHHTAAYA!"]},
        {"hi": "[amazed] एक सम्राट ने अपनी ग़लती, पत्थर पे लिखवा दी!", "en": "An emperor carved his mistake in stone!", "card": ["APNI GALTI", "PATTHAR PE!"]}])
