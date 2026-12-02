import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R135", title="Shuturmurg ret mein sar chhupata hai?", category="Myth or Fact?", kind="M",
 shots=[
  {"en": "Ostriches bury their heads in the sand when scared? No! If they did, they couldn't even breathe.",
   "units": ["[excited] शुतुरमुर्ग डर के, रेत में सिर छुपाता है? नहीं!", "[playfully] ऐसा करे, तो साँस ही न ले पाए!"],
   "card": [["SHUTURMURG RET MEIN", None], ["SIR CHHUPAATA? MYTH!", "#FF4B3E"]]},
  {"en": "So where did the idea come from? Ostriches don't nest in trees. They dig a shallow hole in the ground for their eggs.",
   "units": ["[curious] तो ये बात आई कहाँ से? शुतुरमुर्ग पेड़ों पर घोंसला नहीं बनाते.", "[curious] वो अंडों के लिए, ज़मीन में एक हल्का गड्ढा खोदते हैं."],
   "cite": "Live Science · Discover Wildlife"},
  {"en": "Several times a day, they lean their head down into the hole to turn the eggs with their beak.",
   "units": ["[curious] दिन में कई बार, वो सिर नीचे गड्ढे में डालकर...", "[excited] चोंच से अंडे पलटते हैं!"],
   "cite": "Live Science · HowStuffWorks"},
  {"en": "From far away, that looks exactly like a head buried in the sand! Kya baat hai!",
   "units": ["[amazed] दूर से देखो, तो बिल्कुल ऐसा लगता है, जैसे सिर रेत में घुसा है!", "क्या बात है!"],
   "cite": "Live Science · Discover Wildlife", "reveal": True},
  {"en": "And when in danger, an ostrich may lie flat with its neck on the ground. Its head blends in with the sand. Or it simply runs: ostriches are very fast!",
   "units": ["[curious] और ख़तरे में, शुतुरमुर्ग गर्दन ज़मीन पर रखकर लेट सकता है. सिर रेत में घुल-मिल जाता है.", "[excited] या फिर भाग जाता है! शुतुरमुर्ग बहुत तेज़ दौड़ते हैं!"],
   "cite": "ScienceABC · McGill OSS"},
  {"en": "So ostriches don't hide their heads in the sand... they're just busy with their eggs!",
   "units": ["[playfully] तो शुतुरमुर्ग रेत में सिर नहीं छुपाता...", "[excited] बस अपने अंडों में बिज़ी होता है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Ostriches don't bury their heads in sand (they would suffocate)", "ref": "Live Science; McGill OSS", "sources": ["https://livescience.com/animals/birds/do-ostriches-really-bury-their-heads-in-the-sand", "https://www.mcgill.ca/oss/article/did-you-know/ostriches-their-heads-sand"]},
  {"claim": "They nest in a scraped hollow in the ground and turn their eggs with their beaks several times a day", "ref": "Live Science; Discover Wildlife; HowStuffWorks", "sources": ["https://livescience.com/animals/birds/do-ostriches-really-bury-their-heads-in-the-sand", "https://www.discoverwildlife.com/animal-facts/birds/do-ostriches-really-bury-their-heads-in-the-sand", "https://animals.howstuffworks.com/birds/do-ostriches-really-bury-heads-in-sand.htm"]},
  {"claim": "From a distance this looks like head-burying", "ref": "Live Science; Discover Wildlife", "sources": ["https://livescience.com/animals/birds/do-ostriches-really-bury-their-heads-in-the-sand"]},
  {"claim": "When threatened they may lie flat with neck on the ground, the head blending with sand, or run", "ref": "ScienceABC; McGill OSS", "sources": ["https://www.scienceabc.com/nature/animals/ostriches-really-bury-heads-sand.html", "https://www.mcgill.ca/oss/article/did-you-know/ostriches-their-heads-sand"]}],
 research="""# R135 · Shuturmurg ret mein sar chhupata hai? (Myth or Fact?)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Myth; would suffocate | Live Science ; McGill OSS |
| C2 | Ground nest; turn eggs with beak | Live Science ; Discover Wildlife ; HowStuffWorks |
| C3 | Looks like head-burying from afar | Live Science ; Discover Wildlife |
| C4 | Lie flat / camouflage, or run | ScienceABC ; McGill |

Skipped: Pliny origin (sources disagree), exact running speed (not verified here).
## Proof photo: TODO `ostrich` (shot 3): an ostrich with its head down near the ground (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🪶', anim: 'shake' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '🥚', anim: 'bob' }, labels: [{ text: 'PED PE GHONSLA? NAHI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ZAMEEN MEIN GADDHA', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'sunset', proof: { key: 'ostrich', at: 0.3, len: 's2+1.5', label: 'ASLI · SHUTURMURG', credit: '', focus: [0.5, 0.6], zoom: 1.2 },
       hero: { emoji: '🔄', anim: 'shake' }, stamp: { text: 'ANDE PALATNA!', at: 's2+1.2', y: 560, size: 96 } },
  4: { bg: 'sunset', hero: { emoji: '🔭', anim: 'bob' }, stamp: { text: 'DOOR SE: "SIR RET MEIN!"', at: 0.8, y: 560, size: 70 }, kya: 's2' },
  5: { bg: 'sunset', hero: { emoji: '🏃', anim: 'shake' }, labels: [{ text: 'LET KAR CHHUPNA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'YA TEZ DAUD!', at: 's2+0.3', y: 560, size: 96 } },
  6: { bg: 'sunset', hero: { emoji: '🥚', anim: 'bob' }, labels: [{ text: 'SIR CHHUPAANA? NAHI', at: 0.2, until: 's2' }],
       stamp: { text: 'ANDON MEIN BUSY!', at: 's2+0.3', size: 86 } },
  7: { cta: true },
};""",
 photos={"ostrich": "proof_ostrich.jpg"},
 avoid=["exact speed numbers", "Pliny as certain origin"],
 verify_note="Myth, ground nest + egg turning, looks like burying from afar, lie flat or run (Live Science, Discover Wildlife, HowStuffWorks, ScienceABC, McGill).",
 caption="Shuturmurg darr ke ret mein sir chhupaata hai? Nahi! Aisa kare toh saans hi na le paaye 🪶\n\nShuturmurg ped par ghonsla nahi banaate, zameen mein halka gaddha khodte hain. Din mein kai baar sir neeche daalkar chonch se ande palat-te hain, aur door se lagta hai jaise sir ret mein ghusa hai! Khatre mein woh let jaate hain ya tez bhaag jaate hain.\n\nSources: Live Science, Discover Wildlife, HowStuffWorks, ScienceABC, McGill OSS.\n\nComment karo: tumne yeh myth suna tha? 👇",
 yt_title="Shuturmurg Ret Mein Sir Chhupaata Hai? 🪶 Myth Busted | Kya Baat Facts #Shorts",
 comment="Yeh myth suna tha? 👇",
 tags=["#KyaBaatFacts", "#MythOrFact", "#Ostrich", "#Animals", "#Birds", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SHUTURMURG RET MEIN", "stamp": "SIR CHHUPAATA? MYTH!", "line": "What ostriches really do", "badge": "MYTH OR FACT?", "art_shift": 0},
 score_prompt="Comic savanna underscore: bouncy marimba, plucky kalimba and light African-style hand percussion, playful suspicion under the myth, a funny 'aha' lift at the 'looks like a buried head from far away' reveal around 22 seconds, quick running rhythm and upbeat for the loop. No vocals.",
 hooks=[{"hi": "[excited] शुतुरमुर्ग डर के, रेत में सिर छुपाता है? नहीं!", "en": "Ostriches don't bury their heads in sand!", "card": ["SHUTURMURG RET MEIN", "SIR CHHUPAATA? MYTH!"]},
        {"hi": "[curious] शुतुरमुर्ग, सिर नीचे करके असल में क्या करता है?", "en": "What is an ostrich really doing, head down?", "card": ["SIR NEECHE KARKE", "ASAL MEIN KYA?"]}])
