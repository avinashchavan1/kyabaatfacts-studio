import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R106", title="Chamgadad andhe hote hain?", category="Myth or Fact?", kind="M",
 shots=[
  {"en": "'Blind as a bat'? Wrong! Bats are not blind!",
   "units": ["[excited] 'चमगादड़ जैसा अंधा'? ग़लत! चमगादड़ अंधे नहीं होते!"],
   "card": [["CHAMGADAD ANDHE?", None], ["BILKUL NAHI!", "#FF4B3E"]]},
  {"en": "Every bat species has eyes, and they can see. The myth came from them flying at night and finding their way by sound.",
   "units": ["[curious] हर चमगादड़ की आँखें होती हैं, और वो देख सकते हैं.", "[curious] ये मिथक इसलिए बना, क्योंकि वो रात में उड़ते हैं, और आवाज़ से रास्ता ढूँढते हैं."],
   "cite": "Britannica · Live Science"},
  {"en": "That sound trick is called echolocation: they make clicks and listen for the echo bouncing back.",
   "units": ["[excited] इस आवाज़ वाली तरकीब को कहते हैं, इकोलोकेशन.", "[playfully] वो क्लिक करते हैं, और लौटती गूँज सुनते हैं!"],
   "cite": "Live Science"},
  {"en": "But many fruit bats don't echolocate at all. They find food with their eyes and nose, and some can even see ultraviolet light! Kya baat hai!",
   "units": ["[curious] पर कई फल खाने वाले चमगादड़, इकोलोकेशन करते ही नहीं.", "[amazed] वो आँख और नाक से खाना ढूँढते हैं, और कुछ तो अल्ट्रावायलेट रोशनी भी देख लेते हैं!", "क्या बात है!"],
   "cite": "Live Science · National Geographic Kids", "reveal": True},
  {"en": "And even bats that use echolocation keep using their eyes too. They mix both senses to get around.",
   "units": ["[curious] और जो इकोलोकेशन करते हैं, वो भी आँखों का इस्तेमाल करते हैं.", "[excited] दोनों को मिलाकर रास्ता पकड़ते हैं!"],
   "cite": "Live Science · Britannica"},
  {"en": "So next time someone says 'blind as a bat'... tell them: bats can see just fine!",
   "units": ["[playfully] तो अगली बार कोई बोले, 'चमगादड़ जैसा अंधा'...", "[excited] बताना, चमगादड़ अच्छे से देख सकते हैं!"]},
  {"cta": True}],
 claims=[
  {"claim": "Bats are not blind; all bat species can see. The myth comes from their nocturnal life and reliance on hearing", "ref": "Britannica; Live Science", "sources": ["https://www.britannica.com/story/are-bats-really-blind", "https://www.livescience.com/55986-are-bats-really-blind.html"]},
  {"claim": "Echolocation: bats emit calls and listen for echoes", "ref": "Live Science", "sources": ["https://www.livescience.com/55986-are-bats-really-blind.html"]},
  {"claim": "Many fruit bats don't echolocate and rely on sight and smell; some can see ultraviolet light", "ref": "Live Science; National Geographic Kids", "sources": ["https://www.livescience.com/55986-are-bats-really-blind.html", "https://kids.nationalgeographic.com/nature/article/bat-myths-busted"]},
  {"claim": "Echolocating bats also use vision (e.g. Egyptian fruit bat uses both)", "ref": "Live Science", "sources": ["https://www.livescience.com/55986-are-bats-really-blind.html"]}],
 research="""# R106 · Chamgadad andhe hote hain? (Myth or Fact?)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Bats aren't blind; myth from nocturnal life + hearing | https://www.britannica.com/story/are-bats-really-blind ; https://www.livescience.com/55986-are-bats-really-blind.html |
| C2 | Echolocation = calls + echoes | Live Science |
| C3 | Many fruit bats don't echolocate; sight + smell; some see UV | Live Science ; https://kids.nationalgeographic.com/nature/article/bat-myths-busted |
| C4 | Echolocators use vision too (Egyptian fruit bat both) | Live Science |

Skipped: "bats see better than humans" (sources disagree; varies by species).
## Proof photo: TODO `bat` (shot 4): a fruit bat with visible eyes (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '🦇', anim: 'shake' }, card: true, stamp: { text: 'MYTH!', at: 0.8, y: 560, size: 110 } },
  2: { bg: 'night', hero: { emoji: '👀', anim: 'bob' }, labels: [{ text: 'HAR CHAMGADAD KI AANKHEIN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'RAAT + AAWAAZ = MYTH', at: 's2+0.3', y: 560, size: 70 } },
  3: { bg: 'night', hero: { emoji: '🔊', anim: 'pulse' }, labels: [{ text: 'ECHOLOCATION', at: 0.2, fill: KB.Y }],
       stamp: { text: 'CLICK... GOONJ!', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'night', proof: { key: 'bat', at: 0.3, len: 's2+1', label: 'ASLI · FRUIT BAT', credit: '', focus: [0.5, 0.4], zoom: 1.3 },
       hero: { emoji: '🥭', anim: 'bob' }, stamp: { text: 'ULTRAVIOLET BHI DEKHTE!', at: 's2+1', y: 560, size: 64 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🦇', anim: 'bob' }, labels: [{ text: 'AANKH + AAWAAZ', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DONO KA COMBO!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'night', hero: { emoji: '🦇', anim: 'shake' }, labels: [{ text: '"BLIND AS A BAT"?', at: 0.2, until: 's2' }],
       stamp: { text: 'WOH DEKH SAKTE HAIN!', at: 's2+0.3', size: 72 } },
  7: { cta: true },
};""",
 photos={"bat": "proof_bat.jpg"},
 avoid=["'bats see better than humans' as a universal fact"],
 verify_note="Bats not blind, echolocation, fruit bats use sight/smell + some see UV, echolocators also use vision (Britannica, Live Science, NatGeo Kids).",
 caption="\"Chamgadad jaisa andha\"? Galat! Chamgadad andhe nahi hote 🦇\n\nHar chamgadad ki aankhein hoti hain. Myth isliye bana kyunki woh raat mein udte hain aur echolocation (click + goonj) se rasta dhoondhte hain. Par kai fruit bats echolocation karte hi nahi: aankh aur naak se khaana dhoondhte hain, aur kuch toh ultraviolet bhi dekhte hain!\n\nSources: Britannica, Live Science, National Geographic Kids.\n\nComment karo: yeh myth tumne bhi suna tha? 👇",
 yt_title="Kya Chamgadad Andhe Hote Hain? 🦇 Myth Busted | Kya Baat Facts #Shorts",
 comment="Yeh myth suna tha? 👇",
 tags=["#KyaBaatFacts", "#MythOrFact", "#Bats", "#Animals", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "CHAMGADAD ANDHE?", "stamp": "BILKUL NAHI!", "line": "Bats can see!", "badge": "MYTH OR FACT?", "art_shift": 0},
 score_prompt="Spooky-playful night underscore: pizzicato strings, soft sonar-like synth pings and fluttering percussion, curious tension under the myth, a bright magical lift at the 'they see ultraviolet' reveal around 25 seconds, bouncy and confident for the loop. No vocals.",
 hooks=[{"hi": "[excited] 'चमगादड़ जैसा अंधा'? ग़लत! चमगादड़ अंधे नहीं होते!", "en": "Bats are NOT blind!", "card": ["CHAMGADAD ANDHE?", "BILKUL NAHI!"]},
        {"hi": "[curious] कुछ चमगादड़, अल्ट्रावायलेट रोशनी तक देख लेते हैं!", "en": "Some bats can see ultraviolet light!", "card": ["CHAMGADAD DEKHTE HAIN", "ULTRAVIOLET BHI!"]}])
