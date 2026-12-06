import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R175", title="Sapne zyaadatar bhool kyun jaate hain?", category="Dimaag Ka Khel",
 shots=[
  {"en": "We dream several times every night, but forget most of it! Why?",
   "units": ["[excited] हम रात में, कई बार सपने देखते हैं!", "[curious] पर ज़्यादातर भूल जाते हैं! आख़िर क्यों?"],
   "card": [["ROZ RAAT SAPNE", None], ["PAR BHOOL KYUN?", "#FF4B3E"]]},
  {"en": "Sleep runs in cycles of about 90 minutes, and each cycle has REM sleep, when vivid dreams happen. Yet adults remember only about two dreams a week!",
   "units": ["[curious] नींद, क़रीब नब्बे मिनट के चक्करों में चलती है, और हर चक्कर में, REM नींद आती है, जब सबसे ज़्यादा सपने आते हैं.", "[playfully] फिर भी, बड़े लोग, हफ़्ते में औसतन, सिर्फ़ दो सपने याद रख पाते हैं!"],
   "cite": "Wikipedia (REM sleep · Dream)"},
  {"en": "Part of the reason is a brain chemical, norepinephrine, also called noradrenaline. During REM sleep, it almost completely disappears.",
   "units": ["[curious] इसकी एक वजह है, दिमाग़ का एक केमिकल, norepinephrine, जिसे noradrenaline भी कहते हैं.", "[serious] REM नींद में, ये लगभग पूरी तरह, ग़ायब हो जाता है."],
   "cite": "Wikipedia (REM sleep) · Live Science"},
  {"en": "Scientists think that without it, dreams don't get saved into long-term memory. Your brain plays the dream, but doesn't hit record! Kya baat hai!",
   "units": ["[curious] scientists मानते हैं, इसके बिना, सपने, पक्की memory में, save ही नहीं होते...", "[amazed] यानी दिमाग़ सपना दिखाता है, पर record का button, दबाता ही नहीं!", "क्या बात है!"],
   "cite": "Wikipedia (REM sleep) · Live Science", "reveal": True},
  {"en": "That's why you usually remember a dream only if you wake up during it or right after. And strange, intense dreams, or ones you write down, stick better!",
   "units": ["[curious] इसलिए सपना, अक्सर तभी याद रहता है, जब तुम उसके बीच में, या ठीक बाद जाग जाओ.", "[excited] और जो सपना अजीब हो, बहुत तेज़ हो, या जिसे तुम लिख लो, वो ज़्यादा याद रहता है!"],
   "cite": "Wikipedia (Dream)"},
  {"en": "So want to remember tomorrow's dream? Write it down the moment you wake up, or you'll forget it!",
   "units": ["[playfully] तो कल का सपना याद रखना है?", "[excited] जागते ही लिख डालो, वरना भूल जाओगे!"]},
  {"cta": True}],
 claims=[
  {"claim": "Sleep cycles (REM and non-REM) last about 90 minutes in adults; dreams are linked to REM sleep", "ref": "Wikipedia (Rapid eye movement sleep; Dream)", "sources": ["https://en.wikipedia.org/wiki/Rapid_eye_movement_sleep", "https://en.wikipedia.org/wiki/Dream"]},
  {"claim": "Adults report remembering around two dreams per week on average", "ref": "Wikipedia (Dream); Journal of Sleep Research (2015)", "sources": ["https://en.wikipedia.org/wiki/Dream", "https://doi.org/10.1111/jsr.12323"]},
  {"claim": "REM sleep has a nearly complete absence of norepinephrine (noradrenaline); experiences of REM sleep are not transferred to permanent memory due to this absence (a leading explanation, not the whole story)", "ref": "Wikipedia (Rapid eye movement sleep); Live Science", "sources": ["https://en.wikipedia.org/wiki/Rapid_eye_movement_sleep", "https://www.livescience.com/62703-why-we-forget-dreams-quickly.html"]},
  {"claim": "Dreams are usually recalled only if one wakes during or right after them; vivid, intense or unusual dreams and dream journals improve recall", "ref": "Wikipedia (Dream)", "sources": ["https://en.wikipedia.org/wiki/Dream", "https://www.livescience.com/62703-why-we-forget-dreams-quickly.html"]}],
 research="""# R175 · Sapne zyaadatar bhool kyun jaate hain? (Dimaag Ka Khel)

Researched 6 Dec 2026. Wikipedia pages read via curl (rendered and raw wikitext). Live Science, Scientific American and NIH pages are
blocked by this session's network ("snippet only").

| # | Claim | Sources | Checked |
|---|---|---|---|
| C1 | ~90-min sleep cycles with REM; dreams linked to REM | https://en.wikipedia.org/wiki/Rapid_eye_movement_sleep ; https://en.wikipedia.org/wiki/Dream | page read |
| C2 | Adults recall ~2 dreams per week | Wikipedia Dream (citing J Sleep Res 2015: 1-2.8 per week) | page read |
| C3 | Norepinephrine nearly absent in REM; REM experiences not moved to permanent memory because of this | Wikipedia REM sleep ; Live Science "Why Can't We Remember Our Dreams?" (2017 BBS paper: low noradrenaline reduces recall) | page read ; LS snippet only |
| C4 | Recall mostly if woken during/right after; vivid/unusual dreams and dream journals help | Wikipedia Dream ("Recollection") | page read |

Framing: "ek vajah" / "scientists maante hain" because Scientific American notes norepinephrine does not fully explain dream forgetting.
Skipped: 2019 mouse MCH-neuron study (mice only, snippet only), hippocampus-wakes-last idea (snippet only), "we forget 95%" (unsourced).
## Proof photo: none (abstract brain topic); drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '💭', anim: 'pulse' }, hero2: { emoji: '🤔', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'night', hero: { emoji: '😴', anim: 'bob' }, hero2: { emoji: '📅', at: 's2', anim: 'bob' }, labels: [{ text: '~90 MIN KA CHAKKAR · REM', at: 0.2, until: 's2', fill: KB.W }],
       counter: { from: 0, to: 2, unit: 'SAPNE / HAFTA', at: 's2+0.3', dur: 1.0, y: 640, col: KB.Y, size: 90 } },
  3: { bg: 'space', hero: { emoji: '🧠', anim: 'pulse' }, hero2: { emoji: '🫥', at: 's2', anim: 'bob' }, labels: [{ text: 'NOREPINEPHRINE (NORADRENALINE)', at: 0.2, until: 's2', fill: KB.W, size: 46 }],
       stamp: { text: 'REM MEIN GAAYAB!', at: 's2+0.3', y: 560, size: 88 } },
  4: { bg: 'night', hero: { emoji: '🎬', anim: 'bob' }, hero2: { emoji: '⏺️', at: 's2', anim: 'pulse' }, labels: [{ text: 'PAKKI MEMORY MEIN SAVE?', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'RECORD DABAAYA HI NAHI!', at: 's2+0.3', y: 560, size: 70 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '⏰', anim: 'shake' }, hero2: { emoji: '📓', at: 's2', anim: 'bob', y: 1090, size: 200 }, labels: [{ text: 'SAPNE KE BEECH YA BAAD JAAGO', at: 0.2, until: 's2', fill: KB.W }],
       list: { items: ['AJEEB SAPNA', 'TEZ SAPNA', 'LIKHA HUA SAPNA'], at: 's2+0.3', gap: 0.6, y: 520 } },
  6: { bg: 'sky', hero: { emoji: '✍️', anim: 'bob' }, labels: [{ text: 'KAL KA SAPNA YAAD RAKHNA HAI?', at: 0.2, until: 's2' }],
       stamp: { text: 'JAAGTE HI LIKH DAALO!', at: 's2+0.3', size: 78 } },
  7: { cta: true },
};""",
 photos={}, avoid=["'we forget 95% of dreams' (unsourced)", "mouse study results stated as human fact", "dream interpretation"],
 verify_note="~90-min cycles, REM dreams; ~2 dreams recalled per week; norepinephrine absent in REM so REM experiences not stored (Wikipedia REM sleep, Live Science); recall if woken during/after, vivid dreams and journals help (Wikipedia Dream).",
 caption="Hum raat mein kai baar sapne dekhte hain, par zyaadatar bhool jaate hain! Kyun? 💭\n\nNeend lagbhag 90 minute ke chakkaron mein chalti hai, aur har chakkar mein REM neend aati hai jab sabse zyaada sapne aate hain. Phir bhi bade log hafte mein ausatan sirf 2 sapne yaad rakhte hain! Ek vajah: REM neend mein dimaag ka chemical norepinephrine lagbhag gaayab ho jaata hai, aur scientists maante hain iske bina sapne pakki memory mein save nahi hote. Dimaag sapna dikhaata hai, par record nahi karta!\n\nSources: Wikipedia (Dream, REM sleep), Live Science, Journal of Sleep Research.\n\nComment karo: tumhe aakhri sapna kaunsa yaad hai? 👇",
 yt_title="Sapne Bhool Kyun Jaate Hain? 💭🧠 | Kya Baat Facts #Shorts",
 comment="Aakhri sapna kaunsa yaad hai? 👇",
 tags=["#KyaBaatFacts", "#DimaagKaKhel", "#Dreams", "#Sleep", "#Brain", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "ROZ RAAT SAPNE", "stamp": "PAR BHOOL KYUN?", "line": "What your brain does at night", "badge": "DIMAAG KA KHEL", "art_shift": 0},
 score_prompt="Dreamy brain underscore: hazy reversed piano and soft lullaby chimes under the setup, a floaty curious pulse through the sleep-cycle and brain-chemical part, a shimmering 'hit record' lift at the 'brain plays the dream but doesn't record' reveal around 28 seconds, then a bright wake-up-alarm-flavoured playful groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] हम रात में, कई बार सपने देखते हैं, पर ज़्यादातर भूल जाते हैं!", "en": "We dream many times a night but forget most!", "card": ["ROZ RAAT SAPNE", "PAR BHOOL KYUN?"]},
        {"hi": "[curious] तुम्हारा दिमाग़, सपना दिखाता है, पर record नहीं करता!", "en": "Your brain plays dreams but doesn't record them!", "card": ["DIMAAG SAPNA DIKHAATA HAI", "RECORD NAHI KARTA!"]}])
