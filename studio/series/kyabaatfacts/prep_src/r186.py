import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R186", title="Bhikaji Cama: 1907 mein videsh mein lehraya Bharat ka jhanda", category="Itihaas Ke Raaz",
 shots=[
  {"en": "Forty years before India's independence, an Indian woman raised India's flag abroad! Her name: Madam Bhikaji Cama.",
   "units": ["[excited] भारत की आज़ादी से चालीस साल पहले, एक भारतीय महिला ने, विदेश में भारत का झंडा लहराया!", "[amazed] नाम है, मैडम भीकाजी कामा!"],
   "card": [["1907: VIDESH MEIN", None], ["BHAARAT KA JHANDA!", "#FF4B3E"]]},
  {"en": "22 August 1907, Stuttgart in Germany, where socialist leaders from around the world had gathered. There, Bhikaji Cama spoke about the famine in India and British rule.",
   "units": ["[curious] बाईस अगस्त, उन्नीस सौ सात, जर्मनी का शहर स्टुटगार्ट, जहाँ दुनिया भर के समाजवादी नेता जुटे थे.", "[intense] वहाँ भीकाजी कामा ने, भारत में पड़े अकाल, और अंग्रेज़ी राज के बारे में, खुलकर बात की."],
   "cite": "Wikipedia · Britannica"},
  {"en": "Then she unfurled a flag she called the 'Flag of Indian Independence'! She is described as the first person to raise an Indian flag on foreign soil. Kya baat hai!",
   "units": ["[excited] और फिर, उन्होंने एक झंडा फहराया, जिसे उन्होंने नाम दिया, भारत की आज़ादी का झंडा!", "[amazed] उन्हें, विदेश की धरती पर, भारत का झंडा लहराने वाली, पहली इंसान माना जाता है!", "क्या बात है!"],
   "cite": "Wikipedia · Open University", "reveal": True},
  {"en": "The flag had green, yellow and red stripes, with 'Vande Mataram' written in the middle. It was one of the early flags before today's tricolour.",
   "units": ["[curious] इस झंडे में, हरी, पीली, और लाल पट्टियाँ थीं, और बीच में लिखा था: वंदे मातरम्!", "[impressed] ये आज के तिरंगे से पहले के, शुरुआती झंडों में से एक था."],
   "cite": "Wikipedia · Open University"},
  {"en": "That original flag is now kept in Pune, at the Maratha and Kesari Library!",
   "units": ["[excited] और वो असली झंडा, आज पुणे में, मराठा और केसरी लाइब्रेरी में रखा है!"],
   "cite": "Wikipedia · The Better India"},
  {"en": "Because she spoke up for freedom, she lived in exile in Europe until 1935. She came back to India gravely ill, and died the next year, in 1936.",
   "units": ["[sadly] आज़ादी की आवाज़ उठाने की वजह से, वो उन्नीस सौ पैंतीस तक, यूरोप में निर्वासन में रहीं.", "[softly] बहुत बीमार होकर, वो भारत लौटीं, और अगले साल, उन्नीस सौ छत्तीस में, उनका निधन हो गया."],
   "cite": "Wikipedia · Britannica"},
  {"en": "So next time you see the tricolour, remember... back in 1907, Bhikaji Cama raised India's flag abroad!",
   "units": ["[playfully] तो अगली बार तिरंगा देखो, तो याद रखना...", "[excited] उन्नीस सौ सात में, विदेश में, भीकाजी कामा ने, भारत का झंडा लहराया था!"]},
  {"cta": True}],
 claims=[
  {"claim": "On 22 August 1907, at the International Socialist Congress in Stuttgart, Germany, Bhikaji Cama spoke about the famine in India and British rule", "ref": "Wikipedia (Bhikaiji Cama); Britannica", "sources": ["https://en.wikipedia.org/wiki/Bhikaiji_Cama", "https://www.britannica.com/biography/Bhikaiji-Cama"]},
  {"claim": "She unfurled what she called the 'Flag of Indian Independence' and is described as the first person to hoist an Indian flag in a foreign nation", "ref": "Wikipedia; Open University (Making Britain)", "sources": ["https://en.wikipedia.org/wiki/Bhikaiji_Cama", "https://university.open.ac.uk/research-projects/making-britain/content/madame-cama"]},
  {"claim": "The flag had green, yellow and red bands with 'Vande Mataram' in the middle; one of the early versions of the flag of independent India", "ref": "Wikipedia; Open University", "sources": ["https://en.wikipedia.org/wiki/Bhikaiji_Cama", "https://university.open.ac.uk/research-projects/making-britain/content/madame-cama"]},
  {"claim": "The original flag is displayed at the Maratha and Kesari Library in Pune", "ref": "Wikipedia; The Better India", "sources": ["https://en.wikipedia.org/wiki/Bhikaiji_Cama", "https://thebetterindia.com/69290/madam-bhikaji-cama-flag-stuttgart-india"]},
  {"claim": "She remained in exile in Europe until 1935, returned to Bombay gravely ill in November 1935 and died on 13 August 1936", "ref": "Wikipedia; Britannica", "sources": ["https://en.wikipedia.org/wiki/Bhikaiji_Cama", "https://www.britannica.com/biography/Bhikaiji-Cama"]}],
 research="""# R186 · Bhikaji Cama: 1907 mein videsh mein lehraya Bharat ka jhanda (Itihaas Ke Raaz)

Researched 7 Dec 2026. Network note: only Wikipedia was readable by curl here; Britannica, Open University, The Better India are "snippet only".

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | 22 Aug 1907, Stuttgart Socialist Congress; spoke on famine + British rule | Wikipedia "Bhikaiji Cama" ; Britannica | Wikipedia page read; Britannica snippet only |
| C2 | Unfurled "Flag of Indian Independence"; first to hoist an Indian flag abroad | Wikipedia ; Open University "Madame Cama" | Wikipedia page read; OU snippet only |
| C3 | Green/yellow/red bands, "Vande Mataram" in the middle; early version of India's flag | Wikipedia (image caption + text) ; Open University | Wikipedia page read; OU snippet only |
| C4 | Original flag at Maratha and Kesari Library, Pune | Wikipedia (caption) ; The Better India | Wikipedia page read; TBI snippet only |
| C5 | Exile until 1935; returned Nov 1935; died 13 Aug 1936 | Wikipedia (Exile and death; section flagged "needs more citations") ; Britannica | Wikipedia page read; Britannica snippet only |

"First person abroad" framed as "maana jaata hai" (is described as). Skipped: who designed the flag (sources disagree: Cama + Shyamji Krishna Varma vs Savarkar), the meaning of each colour/symbol, revolvers-in-toys story, Du Bois link (speculative).
## Proof photos: none (people topic; no portraits; the flag itself carries Devanagari text) — drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🚩', anim: 'fly' }, hero2: { emoji: '🇮🇳', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '🇩🇪', anim: 'bob' }, hero2: { emoji: '🎤', at: 's2', anim: 'pulse' }, labels: [{ text: '22 AUG 1907 · STUTTGART', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'AKAAL + ANGREZI RAAJ', at: 's2+0.4', y: 560, size: 72 } },
  3: { bg: 'sunset', hero: { emoji: '🚩', anim: 'fly' }, labels: [{ text: '"FLAG OF INDIAN INDEPENDENCE"', at: 0.4, until: 's2', fill: KB.Y }],
       stamp: { text: 'VIDESH MEIN PEHLI BAAR!', at: 's2+0.3', y: 560, size: 70 }, kya: 's3' },
  4: { bg: 'sunset', hero: ['🟩', '🟨', '🟥'], hero2: { emoji: '🇮🇳', at: 's2', anim: 'pulse' }, labels: [{ text: 'HARA · PEELA · LAAL', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'TIRANGE SE PEHLE!', at: 's2+0.3', y: 560, size: 84 } },
  5: { bg: 'sunset', hero: { emoji: '🏛️', anim: 'bob' }, hero2: { emoji: '📍', at: 'end-1.6', anim: 'pulse' }, stamp: { text: 'ASLI JHANDA: PUNE MEIN!', at: 1.0, y: 560, size: 70 } },
  6: { bg: 'night', hero: { emoji: '🧳', anim: 'bob' }, hero2: { emoji: '🕯️', at: 's2', anim: 'pulse' }, labels: [{ text: 'EUROPE MEIN NIRVAASAN · 1935 TAK', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '1861 - 1936', at: 's2+0.4', y: 560, size: 96, col: KB.W } },
  7: { bg: 'sunset', hero: { emoji: '🇮🇳', anim: 'bob' }, labels: [{ text: 'TIRANGA DEKHO TOH...', at: 0.2, until: 's2' }],
       stamp: { text: '1907 · BHIKAJI CAMA!', at: 's2+0.3', size: 84 } },
  8: { cta: true },
};""",
 photos={}, avoid=["who designed the flag (disputed)", "portraits of Bhikaji Cama", "showing the flag's Devanagari text on screen"],
 verify_note="22 Aug 1907 Stuttgart Socialist Congress, 'Flag of Indian Independence', first Indian flag hoisted abroad, green/yellow/red with Vande Mataram, original in Maratha and Kesari Library Pune, exile till 1935, died 1936 (Wikipedia, Britannica, Open University, The Better India).",
 caption="Bhaarat ki aazaadi se 40 saal pehle, ek Bhaarateeya mahila ne videsh mein Bhaarat ka jhanda lehraaya: Madam Bhikaji Cama! 🇮🇳\n\n22 August 1907, Stuttgart (Germany) mein duniya bhar ke samaajwaadi neta jute the. Wahaan Bhikaji Cama ne Bhaarat ke akaal aur Angrezi raaj par khulkar baat ki, aur ek jhanda phehraaya jise unhone kaha 'Flag of Indian Independence'! Unhe videsh mein Bhaarat ka jhanda lehraane waali pehli insaan maana jaata hai. Jhande mein hari, peeli aur laal pattiyaan thin aur beech mein Vande Mataram. Asli jhanda aaj Pune ki Maratha aur Kesari Library mein hai. Aazaadi ki awaaz uthaane ki wajah se woh 1935 tak Europe mein nirvaasan mein rahin.\n\nSources: Wikipedia, Britannica, Open University, The Better India.\n\nComment karo: Bhikaji Cama ke baare mein pehle suna tha? 👇",
 yt_title="1907 Mein Videsh Mein Bhaarat Ka Jhanda! Bhikaji Cama 🇮🇳 | Kya Baat Facts #Shorts",
 comment="Pehle suna tha? 👇",
 tags=["#KyaBaatFacts", "#ItihaasKeRaaz", "#BhikajiCama", "#IndianFlag", "#FreedomStruggle", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "1907: VIDESH MEIN", "stamp": "BHAARAT KA JHANDA!", "line": "Madam Bhikaji Cama", "badge": "ITIHAAS KE RAAZ", "art_shift": 0},
 score_prompt="Stirring historical underscore: early-1900s European chamber strings with a soft shehnai-like lead and snare rolls, tense and dignified under the setup in Stuttgart, a proud soaring patriotic swell at the 'first Indian flag abroad' reveal around 25 seconds, a tender sad passage for the exile, then a rousing hopeful march for the loop ending. No vocals.",
 hooks=[{"hi": "[excited] भारत की आज़ादी से चालीस साल पहले, एक भारतीय महिला ने, विदेश में भारत का झंडा लहराया!", "en": "1907: India's flag raised abroad!", "card": ["1907: VIDESH MEIN", "BHAARAT KA JHANDA!"]},
        {"hi": "[curious] भारत का एक पुराना झंडा, जर्मनी में फहराया गया था! किसने?", "en": "An Indian flag raised in Germany in 1907. By whom?", "card": ["GERMANY MEIN", "BHAARAT KA JHANDA?"]}])
