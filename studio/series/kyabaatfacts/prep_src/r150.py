import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R150", title="Seahorse: jahan papa bachche paida karte hain", category="Samundar Ke Raaz",
 shots=[
  {"en": "In the seahorse world, it's the dad who gets pregnant! And he gives birth too.",
   "units": ["[excited] सीहॉर्स की दुनिया में, प्रेग्नेंट होते हैं पापा!", "[amazed] और बच्चों को जन्म भी, पापा ही देते हैं!"],
   "card": [["SEAHORSE MEIN", None], ["PAPA PREGNANT!", "#FF4B3E"]]},
  {"en": "The male seahorse has a special pouch on the front of his tail, called a brood pouch.",
   "units": ["[curious] नर सीहॉर्स की पूँछ के आगे, एक ख़ास थैली होती है.", "[curious] इसे कहते हैं, ब्रूड पाउच."],
   "cite": "Wikipedia (Seahorse) · NOAA"},
  {"en": "After a courtship dance, the female puts her eggs into the male's pouch, and they are fertilised inside it.",
   "units": ["[warmly] एक प्यारे से डांस के बाद, मादा अपने अंडे, नर की थैली में डाल देती है.", "[curious] और अंडे, उसी थैली के अंदर फ़र्टिलाइज़ होते हैं."],
   "cite": "Wikipedia (Seahorse) · Britannica"},
  {"en": "Dad carries them for a few weeks, giving them oxygen and food. Then, with muscle contractions, he releases hundreds of tiny babies, sometimes about a thousand! Kya baat hai!",
   "units": ["[curious] पापा इन्हें कुछ हफ़्ते, अपने अंदर रखते हैं, ऑक्सीजन और खाना देते हैं.", "[amazed] फिर मसल्स दबाकर, सैकड़ों छोटे-छोटे बच्चे बाहर छोड़ते हैं, कभी-कभी लगभग एक हज़ार!", "क्या बात है!"],
   "cite": "Wikipedia (Seahorse) · NOAA", "reveal": True},
  {"en": "But the ocean is tough: fewer than 1 in 200 babies grow up. That's why dad has so many!",
   "units": ["[sadly] पर समुंदर मुश्किल है: दो सौ में से, एक बच्चा भी, बड़ा नहीं हो पाता.", "[serious] इसीलिए पापा, इतने सारे बच्चे पैदा करते हैं!"],
   "cite": "Wikipedia (Seahorse) · NOAA"},
  {"en": "And seahorses aren't alone! In their cousins, the pipefish and sea dragons, it's also the dad who carries the eggs.",
   "units": ["[excited] और सीहॉर्स अकेले नहीं हैं!", "[amazed] इनके रिश्तेदार, पाइपफ़िश और सी ड्रैगन में भी, अंडे पापा ही संभालते हैं!"],
   "cite": "Wikipedia (Syngnathidae) · Britannica"},
  {"en": "So on Father's Day... the seahorse dad really deserves the biggest card!",
   "units": ["[playfully] तो फ़ादर्स डे पर...", "[excited] सबसे बड़ा कार्ड, सीहॉर्स वाले पापा को मिलना चाहिए!"]},
  {"cta": True}],
 claims=[
  {"claim": "Male seahorses have a brood pouch on the front (ventral) side of the tail", "ref": "Wikipedia (Seahorse); NOAA", "sources": ["https://en.wikipedia.org/wiki/Seahorse", "https://oceanservice.noaa.gov/facts/seahorse.html"]},
  {"claim": "After courtship, the female deposits eggs into the male's pouch, where they are fertilised", "ref": "Wikipedia (Seahorse); Britannica", "sources": ["https://en.wikipedia.org/wiki/Seahorse", "https://www.britannica.com/story/do-male-seahorses-give-birth"]},
  {"claim": "The male carries the young for about 9-45 days depending on species (NOAA: usually 2-4 weeks), supplying oxygen and nutrients", "ref": "Wikipedia (Seahorse); NOAA", "sources": ["https://en.wikipedia.org/wiki/Seahorse", "https://oceanservice.noaa.gov/facts/seahorse.html"]},
  {"claim": "The male expels the young with muscular contractions; usually 100-1,000 young (as few as 5, up to 2,500)", "ref": "Wikipedia (Seahorse); NOAA", "sources": ["https://en.wikipedia.org/wiki/Seahorse", "https://oceanservice.noaa.gov/facts/seahorse.html"]},
  {"claim": "In the seahorse family (Syngnathidae), males carry the eggs: seadragons on the tail, pipefish in a pouch or on the body", "ref": "Wikipedia (Syngnathidae); Britannica", "sources": ["https://en.wikipedia.org/wiki/Syngnathidae", "https://www.britannica.com/story/do-male-seahorses-give-birth"]},
  {"claim": "Fewer than 0.5% of newborn seahorses survive to adulthood", "ref": "Wikipedia (Seahorse); NOAA", "sources": ["https://en.wikipedia.org/wiki/Seahorse", "https://oceanservice.noaa.gov/facts/seahorse.html"]}],
 research="""# R150 · Seahorse: jahan papa bachche paida karte hain (Samundar Ke Raaz)

Researched 4 Dec 2026. Network here reaches only Wikipedia/Commons/NCBI/Nature: other publishers are "snippet only" (web search result text).

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Male brood pouch on front of tail | https://en.wikipedia.org/wiki/Seahorse ; https://oceanservice.noaa.gov/facts/seahorse.html | Wikipedia page read; NOAA snippet only |
| C2 | Courtship, female deposits eggs in pouch, fertilised inside | Wikipedia ; Britannica "Do Male Seahorses Give Birth?" | Wikipedia page read; Britannica snippet only |
| C3 | Carries 9-45 days (NOAA: usually 2-4 weeks); pouch gives oxygen, nutrients | Wikipedia ; NOAA | Wikipedia page read; NOAA snippet only. Narration: "kuch hafte" |
| C4 | Muscular contractions; 100-1,000 young for most species (5 to 2,500) | Wikipedia ; NOAA ("few dozen to as many as 1,000") | Wikipedia page read; NOAA snippet only. Narration: "saikdon, kabhi lagbhag ek hazaar" |
| C5 | <0.5% survive to adulthood | Wikipedia ; NOAA | Wikipedia page read; NOAA snippet only. Narration: "200 mein se ek bhi nahi" (0.5% = 1 in 200) |

| C6 | Pipefish and seadragons (same family): males carry the eggs too | https://en.wikipedia.org/wiki/Syngnathidae ; Britannica | Wikipedia page read (\"the male then fertilizes and carries the eggs... male sea dragons attach the eggs to their tails, and male pipefish may do either\"); Britannica snippet only |

Skipped: "the only animal where males get pregnant" (pipefish and sea dragons do too), 2,000/2,500 maxima (sources differ), why it evolved (unknown).
## Proof photos: see script.json → media.
""",
 vis_js="""const VIS = {
  1: { bg: 'ocean', hero: { emoji: '🐴', anim: 'fly' }, hero2: { emoji: '🍼', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'ocean', proof: { key: 'seahorse', at: 0.3, len: 's2+1.2', label: 'ASLI · SEAHORSE', credit: 'Hans Hillewaert · Wikimedia · CC BY-SA 4.0', focus: [0.55, 0.7], zoom: 1.4, notes: [{ x: 0.6, y: 0.7, r: 0.09, at: 1.2, text: 'YAHAN HOTI HAI THAILI', tx: 0.5, ty: 0.32 }] },
       hero: { emoji: '🐴', anim: 'fly' }, stamp: { text: 'BROOD POUCH = THAILI', at: 's2+1.2', y: 560, size: 74 } },
  3: { bg: 'ocean', hero: { emoji: ['💃', '🕺'], anim: 'bob' }, hero2: { emoji: '🥚', at: 's2', anim: 'pulse' }, labels: [{ text: 'PEHLE DANCE...', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'ANDE PAPA KI THAILI MEIN!', at: 's2+0.3', y: 560, size: 62 } },
  4: { bg: 'ocean', proof: { key: 'pregnant', at: 0.3, len: 's2', label: 'ASLI · PREGNANT PAPA', credit: 'Sylke Rohrlach · Wikimedia · CC BY-SA 2.0', focus: [0.53, 0.6], zoom: 1.4, notes: [{ x: 0.53, y: 0.6, r: 0.13, at: 1.0, text: 'PHOOLI THAILI = BACHCHE!', tx: 0.5, ty: 0.9 }] },
       hero: { emoji: '🫧', anim: 'bob' }, counter: { from: 0, to: 1000, unit: 'BACHCHE TAK!', at: 's2+0.2', dur: 1.8, y: 620, col: KB.Y }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🌊', anim: 'shake' }, labels: [{ text: 'SAMUNDAR MUSHKIL HAI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '200 MEIN SE < 1 BADA HOTA', at: 's2-0.6', y: 560, size: 62 } },
  6: { bg: 'sea', hero: { emoji: ['🐉', '🐟'], anim: 'fly' }, labels: [{ text: 'AKELE NAHI!', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'PIPEFISH + SEA DRAGON PAPA BHI!', at: 's2+0.3', y: 560, size: 56 } },
  7: { bg: 'ocean', hero: { emoji: ['🐴', '🏆'], anim: 'bob' }, labels: [{ text: "FATHER'S DAY PAR...", at: 0.2, until: 's2' }],
       stamp: { text: 'SABSE BADA CARD PAPA KO!', at: 's2+0.3', size: 66 } },
  8: { cta: true },
};""",
 media=[{"file": "src/proof_seahorse.jpg", "what": "Short-snouted seahorse on seaweed", "source": "https://commons.wikimedia.org/w/index.php?curid=22106851", "license": "CC BY-SA 4.0", "credit": "Hans Hillewaert / Wikimedia Commons", "shot": 2}, {"file": "src/proof_pregnant.jpg", "what": "Pregnant male White's seahorse with swollen brood pouch", "source": "https://commons.wikimedia.org/w/index.php?curid=46827771", "license": "CC BY-SA 2.0", "credit": "Sylke Rohrlach / Wikimedia Commons", "shot": 4}],
 photos={"seahorse": "proof_seahorse.jpg", "pregnant": "proof_pregnant.jpg"},
 avoid=["'only animal with male pregnancy' (pipefish, sea dragons too)", "exact maximum brood size"],
 verify_note="Male brood pouch, female deposits eggs, fertilised in pouch, weeks of pregnancy with oxygen/nutrients, birth by contractions, 100-1000 young, <0.5% survive (Wikipedia, NOAA, Britannica).",
 caption="Seahorse ki duniya mein pregnant hote hain papa! Aur bachchon ko janm bhi papa hi dete hain 🐴\n\nNar seahorse ki poonchh ke aage ek khaas thaili hoti hai: brood pouch. Ek pyaare dance ke baad maada apne ande nar ki thaili mein daal deti hai aur wahi fertilise hote hain. Papa kuch hafte unhe andar rakhte hain, oxygen aur khaana dete hain, phir saikdon chhote bachche bahar chhodte hain, kabhi lagbhag 1000! Par 200 mein se ek bhi bachcha bada nahi ho paata. Aur pipefish, sea dragon mein bhi ande papa hi sambhaalte hain!\n\nSources: Wikipedia, NOAA, Britannica.\nPhotos: Hans Hillewaert (CC BY-SA 4.0), Sylke Rohrlach (CC BY-SA 2.0) / Wikimedia Commons.\n\nComment karo: Father's Day ka card kise doge? 👇",
 yt_title="Seahorse Mein Papa Pregnant Hote Hain! 🐴 | Kya Baat Facts #Shorts",
 comment="Father's Day card kise doge? 👇",
 tags=["#KyaBaatFacts", "#SamundarKeRaaz", "#Seahorse", "#Ocean", "#Animals", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SEAHORSE MEIN", "stamp": "PAPA PREGNANT!", "line": "Dad carries the babies", "badge": "SAMUNDAR KE RAAZ", "art_shift": 0},
 score_prompt="Gentle underwater underscore: bubbly marimba, soft harp and warm pads with a curious, floating tension under the setup, a sweet sparkling swell at the 'hundreds of babies' reveal around 25 seconds, a brief tender minor moment for the survival line, then a happy bouncy groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] सीहॉर्स की दुनिया में, प्रेग्नेंट होते हैं पापा!", "en": "Seahorse dads get pregnant!", "card": ["SEAHORSE MEIN", "PAPA PREGNANT!"]},
        {"hi": "[curious] एक पापा, जो एक बार में, सैकड़ों बच्चों को जन्म देता है!", "en": "A dad who gives birth to hundreds!", "card": ["EK PAPA", "SAIKDON BACHCHE!"]}])
