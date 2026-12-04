import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R155", title="Ek shabd baar-baar bolo, ajeeb lagne lagta hai (semantic satiation)", category="Dimaag Ka Khel",
 shots=[
  {"en": "Say one word again and again, and it starts to sound weird! Its meaning seems to vanish.",
   "units": ["[excited] एक शब्द बार-बार बोलो, और वो अजीब लगने लगता है!", "[amazed] उसका मतलब, जैसे ग़ायब हो जाता है!"],
   "card": [["EK SHABD BAAR-BAAR BOLO", None], ["MATLAB GAAYAB!", "#FF4B3E"]]},
  {"en": "Try it: spoon, spoon, spoon, spoon, spoon, spoon... Feels strange, right?",
   "units": ["[playfully] ट्राई करो: चम्मच, चम्मच, चम्मच, चम्मच, चम्मच, चम्मच...", "[laughs] अजीब लगा ना?"]},
  {"en": "This has a name: semantic satiation. Psychologist Leon Jakobovits James coined the term in 1962, at McGill University in Canada.",
   "units": ["[curious] इसका एक नाम है: सिमैंटिक सेटिएशन.", "[curious] ये नाम, साइकोलॉजिस्ट लियोन जैकोबोविट्स जेम्स ने, उन्नीस सौ बासठ में दिया, कनाडा की मैकगिल यूनिवर्सिटी में."],
   "cite": "Wikipedia (Semantic satiation) · The Scientist"},
  {"en": "Repeating a word makes it temporarily lose its meaning, and you hear just sounds. Even staring at a written word for long can do it! Kya baat hai!",
   "units": ["[curious] शब्द दोहराने से, वो थोड़ी देर के लिए, अपना मतलब खो देता है, और बस आवाज़ें सुनाई देती हैं.", "[amazed] किसी लिखे शब्द को, देर तक घूरने से भी, यही होता है!", "क्या बात है!"],
   "cite": "Wikipedia (Semantic satiation) · Discover", "reveal": True},
  {"en": "Why? One explanation: the brain cells linking the word's sound to its meaning get tired from firing again and again.",
   "units": ["[curious] क्यों होता है? एक एक्सप्लेनेशन ये है:", "[thoughtfully] दिमाग़ के जो सेल्स, शब्द की आवाज़ को उसके मतलब से जोड़ते हैं, बार-बार फ़ायर होकर, थक जाते हैं."],
   "cite": "Discover · The Scientist"},
  {"en": "Don't worry, it's temporary. Rest for a bit, and the meaning comes right back.",
   "units": ["[warmly] घबराओ मत, ये कुछ देर का है.", "[gently] थोड़ा रुको, और मतलब वापस आ जाता है."],
   "cite": "Wikipedia (Semantic satiation) · Discover"},
  {"en": "So next time a word sounds weird... check if you said it again and again!",
   "units": ["[playfully] तो अगली बार कोई शब्द अजीब लगे...", "[excited] देखना, कहीं तुमने उसे बार-बार तो नहीं बोला!"]},
  {"cta": True}],
 claims=[
  {"claim": "Semantic satiation: repetition causes a word or phrase to temporarily lose meaning so it is perceived as meaningless sounds; long staring at a word does the same", "ref": "Wikipedia (Semantic satiation); Discover", "sources": ["https://en.wikipedia.org/wiki/Semantic_satiation", "https://www.discovermagazine.com/words-seem-to-lose-their-meaning-when-we-repeat-them-over-and-over-why-42889"]},
  {"claim": "Leon Jakobovits James coined the term in his 1962 doctoral dissertation at McGill University", "ref": "Wikipedia (Semantic satiation); The Scientist", "sources": ["https://en.wikipedia.org/wiki/Semantic_satiation", "https://www.the-scientist.com/why-does-repeating-a-word-make-it-lose-its-meaning-74116"]},
  {"claim": "One explanation: neurons linking a word's sound to its meaning fatigue with repeated firing (reactive inhibition)", "ref": "Discover; The Scientist", "sources": ["https://www.discovermagazine.com/words-seem-to-lose-their-meaning-when-we-repeat-them-over-and-over-why-42889", "https://www.the-scientist.com/why-does-repeating-a-word-make-it-lose-its-meaning-74116"]},
  {"claim": "The effect is temporary", "ref": "Wikipedia (Semantic satiation); Discover", "sources": ["https://en.wikipedia.org/wiki/Semantic_satiation", "https://www.discovermagazine.com/words-seem-to-lose-their-meaning-when-we-repeat-them-over-and-over-why-42889"]}],
 research="""# R155 · Ek shabd baar-baar bolo, ajeeb lagne lagta hai (semantic satiation) (Dimaag Ka Khel)

Researched 4 Dec 2026. Network here reaches only Wikipedia/Commons/Nature (PMC redirects to a blocked host): Discover, The Scientist are "snippet only" (web search result text).

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Repetition makes a word temporarily lose meaning, heard as meaningless sounds; staring at it does the same | https://en.wikipedia.org/wiki/Semantic_satiation ; Discover | Wikipedia page read; Discover snippet only |
| C2 | Term coined by Leon Jakobovits James, 1962 PhD dissertation, McGill University | Wikipedia ; The Scientist | Wikipedia page read; The Scientist snippet only |
| C3 | One explanation: neural fatigue / reactive inhibition in the sound-to-meaning link | Discover ("after firing once it takes more energy to fire those brain cells a second time") ; The Scientist ; Wikipedia (reactive inhibition, marked citation needed) | snippet only; framed as "ek explanation" (a 2024 Communications Biology paper says both neural and network mechanisms play a role) |
| C4 | Temporary | Wikipedia ("temporarily") ; Discover | Wikipedia page read; snippet only |

Skipped: stuttering therapy use (single source), "emotional words resist it" and "frequent words satiate faster" (popular-science snippets only), Severance & Washburn 1907.
## Proof photos: none (abstract topic); drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'tech', hero: { emoji: '🗣️', anim: 'shake' }, hero2: { emoji: '😵', at: 's2', anim: 'spin' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '🥄', anim: 'shake', y: 1140, size: 140 },
       list: { items: ['CHAMMACH', 'CHAMMACH', 'CHAMMACH...'], at: 0.4, gap: 0.7, y: 520 }, stamp: { text: 'AJEEB LAGA NA?', at: 's2', y: 900, size: 84 } },
  3: { bg: 'tech', hero: { emoji: '🧠', anim: 'pulse' }, big: { text: 'SEMANTIC SATIATION', at: 0.6, y: 660, size: 72, col: KB.W, stroke: 14 },
       stamp: { text: '1962 · McGILL UNIVERSITY', at: 's2+0.6', y: 480, size: 70 } },
  4: { bg: 'tech', hero: { emoji: '🔊', anim: 'shake' }, hero2: { emoji: '👀', at: 's2', anim: 'pulse' }, labels: [{ text: 'MATLAB → SIRF AAWAAZ', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'GHOORNE SE BHI!', at: 's2+0.3', y: 560, size: 90 }, kya: 's3' },
  5: { bg: 'tech', hero: { emoji: '🧠', anim: 'bob' }, hero2: { emoji: '😴', at: 's2+1.2', anim: 'bob' }, labels: [{ text: 'EK EXPLANATION', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'BRAIN CELLS THAK GAYE!', at: 's2+1.2', y: 560, size: 70 } },
  6: { bg: 'sky', hero: { emoji: '⏳', anim: 'spin' }, hero2: { emoji: '😌', at: 's2', anim: 'bob' }, labels: [{ text: 'KUCH DER KA HAI', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'MATLAB WAAPAS!', at: 's2+0.3', y: 560, size: 90 } },
  7: { bg: 'yellow', hero: { emoji: '🗣️', anim: 'shake' }, labels: [{ text: 'SHABD AJEEB LAGE?', at: 0.2, until: 's2' }],
       stamp: { text: 'BAAR-BAAR TOH NAHI BOLA?', at: 's2+0.3', size: 66 } },
  8: { cta: true },
};""",
 photos={}, avoid=["presenting one mechanism as proven", "medical/therapy claims"],
 verify_note="Semantic satiation = temporary loss of meaning from repetition or staring; term coined by Leon Jakobovits James, 1962, McGill; neural-fatigue explanation framed as one explanation; temporary (Wikipedia, Discover, The Scientist).",
 caption="Ek shabd baar-baar bolo, aur woh ajeeb lagne lagta hai! Uska matlab jaise gaayab ho jaata hai 🧠\n\nTry karo: chammach, chammach, chammach... Ajeeb laga na? Iska naam hai semantic satiation. Yeh naam psychologist Leon Jakobovits James ne 1962 mein McGill University mein diya. Shabd dohraane se woh thodi der ke liye apna matlab kho deta hai aur bas aawaazein sunaai deti hain. Likhe shabd ko der tak ghoorne se bhi! Ek explanation: dimaag ke jo cells aawaaz ko matlab se jodte hain, woh thak jaate hain. Ghabraao mat, yeh kuch der ka hai.\n\nSources: Wikipedia, Discover, The Scientist.\n\nComment karo: tumne kaunsa shabd try kiya? 👇",
 yt_title="Ek Shabd Baar-Baar Bolo... Matlab Gaayab! 🧠 | Kya Baat Facts #Shorts",
 comment="Kaunsa shabd try kiya? 👇",
 tags=["#KyaBaatFacts", "#DimaagKaKhel", "#SemanticSatiation", "#Brain", "#Psychology", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "EK SHABD BAAR-BAAR BOLO", "stamp": "MATLAB GAAYAB!", "line": "Semantic satiation", "badge": "DIMAAG KA KHEL", "art_shift": 0},
 score_prompt="Quirky brain-game underscore: a looping, slightly hypnotic plucked motif that repeats and subtly detunes to feel strange under the setup, a bright 'aha' chime-and-synth lift at the 'it loses its meaning' reveal around 25 seconds, a soft sleepy dip for the tired brain cells, then a bouncy playful groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] एक शब्द बार-बार बोलो, और वो अजीब लगने लगता है!", "en": "Repeat a word and it sounds weird!", "card": ["EK SHABD BAAR-BAAR BOLO", "MATLAB GAAYAB!"]},
        {"hi": "[playfully] चम्मच, चम्मच, चम्मच... अजीब लगा? इसका एक नाम है!", "en": "Spoon, spoon, spoon... weird? It has a name!", "card": ["CHAMMACH x30", "AJEEB LAGA?"]}])
