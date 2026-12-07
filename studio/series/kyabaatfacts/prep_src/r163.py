import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R163", title="Chheenk kyun aati hai?", category="Sharir Ka Sach",
 shots=[
  {"en": "A sneeze is your nose's security guard! And it can't work while you sleep!",
   "units": ["[excited] छींक, तुम्हारी नाक का, सिक्योरिटी गार्ड है!", "[playfully] और ये गार्ड, नींद में काम नहीं करता!"],
   "card": [["CHHEENK = NAAK KA", None], ["SECURITY GUARD!", "#FF4B3E"]]},
  {"en": "When dust, pollen or pepper irritates the inside of your nose, a nerve sends an alarm to your brainstem.",
   "units": ["[curious] जब धूल, पराग, या काली मिर्च, नाक के अंदर की परत को चुभती है...", "[excited] तो एक नस, दिमाग़ के निचले हिस्से को, अलार्म भेजती है!"],
   "cite": "Wikipedia (Sneeze) · Songu & Cingi, PubMed 2009"},
  {"en": "The brain orders: take a big breath in! Then your chest and belly muscles squeeze hard, and air bursts out through the nose and mouth, throwing the troublemaker out.",
   "units": ["[curious] दिमाग़ हुक्म देता है: लंबी साँस अंदर!", "[energetic] फिर छाती और पेट की मांसपेशियाँ, ज़ोर से दबाती हैं, और हवा, नाक और मुँह से धमाके से बाहर, साथ में घुसपैठिया भी!"],
   "cite": "Wikipedia (Sneeze)"},
  {"en": "Your eyelids shut by reflex during a sneeze. And in deep sleep you can't sneeze at all, because the body's reflex signals are switched off. You'd have to wake up first! Kya baat hai!",
   "units": ["[curious] छींकते वक़्त, आँखें अपने-आप बंद हो जाती हैं.", "[amazed] और नींद में, छींक आ ही नहीं सकती! शरीर के ये सिग्नल बंद रहते हैं. पहले, जागना पड़ता है!", "क्या बात है!"],
   "cite": "Wikipedia (Sneeze)", "reveal": True},
  {"en": "Some people sneeze when they step into bright sunlight! It's called the photic sneeze reflex. Estimates range from about 10 to 35 percent of people, and the exact reason is still not proven.",
   "units": ["[surprised] कुछ लोग, तेज़ धूप में निकलते ही छींकते हैं! इसे कहते हैं, फ़ोटिक स्नीज़ रिफ़्लेक्स.", "[thoughtfully] अंदाज़े हैं, दस से पैंतीस परसेंट लोग. और असली वजह, अब तक पक्की नहीं!"],
   "cite": "Wikipedia (Photic sneeze reflex) · PBS NewsHour"},
  {"en": "One sneeze can release around 40,000 droplets, and a 2020 study filmed sneeze clouds travelling up to about 8 metres! So sneeze into your elbow.",
   "units": ["[amazed] एक छींक से, करीब चालीस हज़ार बूँदें निकल सकती हैं!", "[serious] और दो हज़ार बीस की एक स्टडी में, छींक का बादल, लगभग आठ मीटर तक जाता दिखा! तो कोहनी में छींको."],
   "cite": "Wikipedia (Sneeze) · Bourouiba, JAMA 2020"},
  {"en": "So next time you sneeze... your security guard is on duty! Just keep your elbow ready!",
   "units": ["[playfully] तो अगली बार छींक आए...", "[excited] समझना, तुम्हारा सिक्योरिटी गार्ड, ड्यूटी पर है! बस, कोहनी तैयार रखना!"]},
  {"cta": True}],
 claims=[
  {"claim": "A sneeze is usually caused by irritants of the nasal mucosa; signals travel via the trigeminal nerve to the brainstem", "ref": "Wikipedia (Sneeze); Songu & Cingi 2009, PubMed 19617285", "sources": ["https://en.wikipedia.org/wiki/Sneeze", "https://pubmed.ncbi.nlm.nih.gov/19617285/"]},
  {"claim": "Motor phase: deep inhalation, then chest and abdominal muscles compress the lungs, forcing air out through nose and mouth", "ref": "Wikipedia (Sneeze); PubMed 19617285", "sources": ["https://en.wikipedia.org/wiki/Sneeze", "https://pubmed.ncbi.nlm.nih.gov/19617285/"]},
  {"claim": "Eyelids close reflexively during a sneeze (sneezing with eyes open is possible); sneezing cannot occur during sleep due to REM atonia, a person must wake first", "ref": "Wikipedia (Sneeze); PubMed 19617285", "sources": ["https://en.wikipedia.org/wiki/Sneeze", "https://pubmed.ncbi.nlm.nih.gov/19617285/"]},
  {"claim": "Photic sneeze reflex: sneezing on exposure to bright light; estimates range from about 10% to 35% of people; mechanism not proven", "ref": "Wikipedia (Photic sneeze reflex); PBS NewsHour", "sources": ["https://en.wikipedia.org/wiki/Photic_sneeze_reflex", "https://www.pbs.org/newshour/science/does-the-sun-make-you-sneeze"]},
  {"claim": "A sneeze can produce about 40,000 droplets; in 2020 sneeze plumes were recorded travelling up to about 8 m", "ref": "Wikipedia (Sneeze); Bourouiba, JAMA 2020", "sources": ["https://en.wikipedia.org/wiki/Sneeze", "https://jamanetwork.com/journals/jama/fullarticle/2763852"]}],
 research="""# R163 · Chheenk kyun aati hai? (Sharir Ka Sach)

Researched 7 Dec 2026. Wikipedia "Sneeze" read through its API. PubMed (Songu & Cingi 2009, "Sneeze reflex: facts and fiction"),
PBS NewsHour, Scientific American and JAMA (Bourouiba 2020) are refused by this environment's network proxy: "snippet only".

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Irritants of the nasal mucosa; trigeminal nerve to brainstem | https://en.wikipedia.org/wiki/Sneeze ; PubMed 19617285 | page read (Wikipedia); PubMed snippet only |
| C2 | Deep breath in, chest/abdomen squeeze, air out of nose + mouth | Wikipedia (Sneeze, "motor phase") | page read |
| C3 | Eyelids close by reflex (open-eye sneeze possible); no sneezing in sleep (REM atonia), must wake | Wikipedia (Sneeze) | page read |
| C4 | Photic sneeze reflex; 18-35% (Wikipedia), 10-35% (PBS), "maybe a quarter" (PopSci); mechanism unproven | Wikipedia ; PBS NewsHour ; Popular Science | page read (Wikipedia); others snippet only → narration says "estimates 10 to 35 percent" |
| C5 | ~40,000 droplets; 2020: plumes up to ~8 m | Wikipedia (Sneeze) ; Bourouiba, JAMA 2020 | page read (Wikipedia); JAMA snippet only |

Skipped: "sneezes travel at 100 mph" (myth; Wikipedia gives 4.5 m/s from older studies), "heart stops when you sneeze" (Renaissance
superstition), "eyes pop out" (myth). Narration says "deep sleep" / "neend mein" as Wikipedia states.
## Proof photo: Commons "Misc pollen.jpg" (Dartmouth College Electron Microscope Facility, public domain), shot 2: pollen grains under an electron microscope.
""",
 vis_js="""const VIS = {
  1: { bg: 'sky', hero: { emoji: '🤧', anim: 'shake' }, hero2: { emoji: '💂', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sky', proof: { key: 'pollen', at: 0.3, len: 's2+0.3', label: 'ASLI · PARAAG KE DAANE (MICROSCOPE)', credit: 'Dartmouth College Electron Microscope Fa · Wikimedia · Public domain', focus: [0.5, 0.32], zoom: 1.5, notes: [{ x: 0.5, y: 0.31, r: 0.13, at: 1.3, text: 'KAANTEDAAR PARAAG!', tx: 0.5, ty: 0.7 }] },
       hero: { emoji: '👃', anim: 'pulse' }, stamp: { text: 'ALARM → DIMAAG!', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'sky', hero: { emoji: '🫁', anim: 'pulse' }, hero2: { emoji: '💨', at: 's2', anim: 'shake' },
       labels: [{ text: 'LAMBI SAANS ANDAR!', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DHAMAAKA! BAHAR!', at: 's2+0.4', y: 560, size: 90 } },
  4: { bg: 'night', hero: { emoji: '😣', anim: 'shake' }, hero2: { emoji: '😴', at: 's2', anim: 'bob' },
       labels: [{ text: 'AANKHEN APNE-AAP BAND', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NEEND MEIN CHHEENK NAHI!', at: 's2+0.3', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '☀️', anim: 'spin' }, hero2: { emoji: '🤧', at: 's2', anim: 'shake' },
       labels: [{ text: 'PHOTIC SNEEZE REFLEX', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '~10-35% LOG', at: 's2+0.2', y: 640, size: 100, col: KB.W, stroke: 14 } },
  6: { bg: 'sky', hero: { emoji: '💦', anim: 'shake' }, hero2: { emoji: '💪', at: 's2+1.5', anim: 'bob' },
       counter: { from: 0, to: 40000, unit: 'BOONDEN', at: 0.6, until: 's2', y: 640, size: 96, col: KB.W },
       stamp: { text: '~8 METRE TAK!', at: 's2+0.3', y: 560, size: 100 } },
  7: { bg: 'sky', hero: { emoji: '💂', anim: 'bob' }, labels: [{ text: 'AGLI BAAR CHHEENK...', at: 0.2, until: 's2' }],
       stamp: { text: 'GUARD DUTY PAR! KOHNI READY!', at: 's2+0.3', size: 60 } },
  8: { cta: true },
};""",
 photos={"pollen": "proof_pollen.jpg"},
 media=[{"file": "src/proof_pollen.jpg", "what": "Pollen grains from common plants, scanning electron microscope (Dartmouth EM Facility)", "source": "https://commons.wikimedia.org/w/index.php?curid=24407", "license": "Public domain", "credit": "Dartmouth College Electron Microscope Fa / Wikimedia Commons", "shot": 2}],
 avoid=["'sneezes travel at 100 mph'", "'heart stops when you sneeze'", "'eyes pop out if open'"],
 verify_note="Nasal irritant + trigeminal/brainstem, breath-in then squeeze, eyelids close by reflex, no sneezing in sleep (REM atonia), photic sneeze 10-35% unproven mechanism, 40,000 droplets, ~8 m plume 2020 (Wikipedia read; PubMed, PBS, JAMA snippets).",
 caption="Chheenk tumhaari naak ka security guard hai! Aur yeh guard neend mein kaam nahi karta 🤧\n\nDhool, paraag ya kaali mirch naak ki andar ki parat ko chubhe, toh ek nas dimaag ko alarm bhejti hai. Dimaag kehta hai: lambi saans andar, phir chhaati aur pet zor se dabaate hain aur hawa dhamaake se bahar! Chheenkte waqt aankhen apne-aap band hoti hain, aur neend mein chheenk aa hi nahi sakti, pehle jaagna padta hai. Kuch log tez dhoop mein chheenkte hain (photic sneeze reflex, andaaze 10-35% log). Ek chheenk se ~40,000 boondein, aur 2020 ki study mein badal ~8 metre tak gaya. Kohni mein chheenko!\n\nSources: Wikipedia (Sneeze, Photic sneeze reflex), Songu & Cingi 2009 (PubMed), PBS NewsHour, Bourouiba (JAMA 2020).\nPhoto credit on screen (Wikimedia Commons).\n\nComment karo: kya tumhe dhoop mein chheenk aati hai? 👇",
 yt_title="Chheenk Kyun Aati Hai? 🤧 Naak Ka Security Guard | Kya Baat Facts #Shorts",
 comment="Dhoop mein chheenk aati hai? 👇",
 tags=["#KyaBaatFacts", "#SharirKaSach", "#Sneeze", "#HumanBody", "#Health", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "CHHEENK = NAAK KA", "stamp": "SECURITY GUARD!", "line": "Why do we sneeze?", "badge": "SHARIR KA SACH", "art_shift": 0},
 score_prompt="Quirky body-science underscore: tickly pizzicato and a building snare roll with a comic 'ah... ah...' tension under the setup, a big cartoonish 'achoo' hit then a bright magical lift at the 'you can't sneeze in your sleep' reveal around 25 seconds, a sunny shimmer for the sunlight-sneeze line, then a bouncy upbeat groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] छींक, तुम्हारी नाक का, सिक्योरिटी गार्ड है!", "en": "A sneeze is your nose's security guard!", "card": ["CHHEENK = NAAK KA", "SECURITY GUARD!"]},
        {"hi": "[curious] पता है, नींद में छींक आ ही नहीं सकती?", "en": "You can't sneeze in your sleep!", "card": ["NEEND MEIN", "CHHEENK NAHI AATI!"]}])
