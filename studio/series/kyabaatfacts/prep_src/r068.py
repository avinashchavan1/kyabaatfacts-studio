import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R068", title="Dimaag khud dard mehsoos nahi karta", category="Dimaag Ka Khel",
 shots=[
  {"en": "Your brain feels all your body's pain... but the brain tissue itself can't feel pain!",
   "units": ["[excited] तुम्हारा दिमाग़, पूरे शरीर का दर्द महसूस करता है...", "[amazed] पर दिमाग़ का अपना टिशू, ख़ुद दर्द महसूस नहीं कर सकता!"],
   "card": [["DIMAAG KO DARD?", None], ["KHUD NAHI HOTA!", "#FF4B3E"]]},
  {"en": "Pain is detected by special nerve endings called nociceptors. And the brain tissue has none of them!",
   "units": ["[curious] दर्द पकड़ने के लिए, ख़ास नसें होती हैं... नोसिसेप्टर्स.", "[playfully] और दिमाग़ के टिशू में, ये होती ही नहीं!"],
   "cite": "BrainFacts.org (Society for Neuroscience)"},
  {"en": "That's why doctors can do some brain operations while the patient is awake! It's called awake brain surgery.",
   "units": ["[curious] इसीलिए डॉक्टर कुछ दिमाग़ के ऑपरेशन, मरीज़ के जागते हुए भी कर सकते हैं!", "[serious] इसे कहते हैं, अवेक ब्रेन सर्जरी."],
   "cite": "BrainFacts.org · TIME"},
  {"en": "The patient can even talk during the operation, so doctors can check that important areas stay safe! Kya baat hai!",
   "units": ["[curious] ऑपरेशन के दौरान मरीज़ बात भी कर सकता है...", "[amazed] ताकि डॉक्टर देख सकें, कि ज़रूरी हिस्से सुरक्षित रहें!", "क्या बात है!"],
   "cite": "TIME (awake brain surgery)", "reveal": True},
  {"en": "Then where does a headache come from? From the layers around the brain, the meninges, and blood vessels, which do have pain sensors.",
   "units": ["[curious] तो फिर सिरदर्द कहाँ से आता है?", "[serious] दिमाग़ के आसपास की परतों, मेनिन्जेस, और ख़ून की नसों से... उनमें दर्द के सेंसर होते हैं."],
   "cite": "BrainLine · BrainFacts.org"},
  {"en": "So the organ that feels every pain... can't feel its own!",
   "units": ["[playfully] तो जो हर दर्द महसूस करता है...", "[excited] वो अपना दर्द महसूस नहीं करता!"]},
  {"cta": True}],
 claims=[
  {"claim": "Brain tissue has no nociceptors (pain receptors)", "ref": "BrainFacts.org (Society for Neuroscience)", "sources": ["https://brainfacts.org/thinking-sensing-and-behaving/pain/2021/why-doesnt-the-brain-have-nociceptors-020321"]},
  {"claim": "Because of this, awake brain surgery is possible; patients can talk so surgeons can map and protect critical areas", "ref": "BrainFacts.org; TIME", "sources": ["https://brainfacts.org/thinking-sensing-and-behaving/pain/2021/why-doesnt-the-brain-have-nociceptors-020321", "https://time.com/awake-brain-surgery"]},
  {"claim": "Headache pain comes from the meninges (especially the dura) and blood vessels, which do have nociceptors", "ref": "BrainLine; BrainFacts.org", "sources": ["https://www.brainline.org/author/brian-greenwald/qa/can-brain-itself-feel-pain", "https://brainfacts.org/thinking-sensing-and-behaving/pain/2021/why-doesnt-the-brain-have-nociceptors-020321"]}],
 research="""# R068 · Dimaag khud dard mehsoos nahi karta (Dimaag Ka Khel)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Brain tissue lacks nociceptors | https://brainfacts.org/thinking-sensing-and-behaving/pain/2021/why-doesnt-the-brain-have-nociceptors-020321 |
| C2 | Awake brain surgery possible; patient talks so surgeons map critical areas | BrainFacts ; https://time.com/awake-brain-surgery |
| C3 | Headache from meninges (dura) + vessels | https://www.brainline.org/author/brian-greenwald/qa/can-brain-itself-feel-pain ; BrainFacts |

Nuance kept: "dimaag ka tissue" (not "the head"); Inserm work shows some membranes/vessels DO hurt when stimulated, consistent with C3.
No photos (surgery photos would show identifiable people).
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '🧠', anim: 'pulse' }, hero2: { emoji: '🚫', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'night', hero: { emoji: '📡', anim: 'bob' }, labels: [{ text: 'NOCICEPTORS = DARD KE SENSOR', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🧠', at: 's2', anim: 'pulse' }, stamp: { text: 'DIMAAG MEIN: ZERO!', at: 's2+0.3', y: 560, size: 80 } },
  3: { bg: 'night', hero: { emoji: '🏥', anim: 'bob' }, labels: [{ text: 'MAREEZ JAAGTA HUA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'AWAKE BRAIN SURGERY', at: 's2+0.3', y: 560, size: 72 } },
  4: { bg: 'night', hero: { emoji: '🗣️', anim: 'shake' }, labels: [{ text: 'OPERATION KE DAURAN BAAT!', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ZAROORI HISSE SURAKSHIT!', at: 's2+0.3', y: 560, size: 64 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🤕', anim: 'shake' }, labels: [{ text: 'SIRDARD KAHAN SE?', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['MENINGES (PARTEIN)', 'KHOON KI NASEIN'], at: 's2+0.3', gap: 1.4, y: 420 } },
  6: { bg: 'night', hero: { emoji: '🧠', anim: 'pulse' }, labels: [{ text: 'JO HAR DARD MEHSOOS KARE...', at: 0.2, until: 's2' }],
       stamp: { text: 'APNA DARD NAHI!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 avoid=["medical advice about headaches", "saying 'the head' feels no pain"],
 verify_note="No nociceptors in brain tissue; awake surgery (BrainFacts, TIME); headache from meninges + vessels (BrainLine, BrainFacts).",
 caption="Dimaag poore shareer ka dard mehsoos karta hai, par khud ka dard nahi! 🧠\n\nDard pakadne wali khaas nasein (nociceptors) dimaag ke tissue mein hoti hi nahi. Isiliye kuch brain operations mareez ke jaagte hue ho sakte hain, aur mareez baat bhi karta hai! Toh sirdard? Woh aata hai dimaag ke aaspaas ki parton (meninges) aur khoon ki nason se.\n\nSources: BrainFacts.org (Society for Neuroscience), TIME, BrainLine.\n\nComment karo: tumhe sabse zyada sirdard kab hota hai? 👇",
 yt_title="Dimaag Khud Dard Mehsoos Nahi Karta! 🧠 | Kya Baat Facts #Shorts",
 comment="Sirdard kab hota hai? 👇",
 tags=["#KyaBaatFacts", "#DimaagKaKhel", "#Brain", "#Science", "#Body", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "DIMAAG KO DARD?", "stamp": "KHUD NAHI HOTA!", "line": "Why the brain can't feel pain", "badge": "DIMAAG KA KHEL", "art_shift": 0},
 score_prompt="Intriguing, clinical-but-friendly underscore: soft heartbeat-monitor pulse, curious plucked synths and airy pads, quiet suspense through the surgery part, a bright astonished lift at the 'patient can talk during the operation' reveal around 30 seconds, light for the loop. No vocals.",
 hooks=[{"hi": "[excited] तुम्हारा दिमाग़, पूरे शरीर का दर्द महसूस करता है... पर अपना नहीं!", "en": "Your brain feels every pain except its own!", "card": ["DIMAAG KO DARD?", "KHUD NAHI HOTA!"]},
        {"hi": "[amazed] कुछ ब्रेन ऑपरेशन में, मरीज़ जागता रहता है... और बात भी करता है!", "en": "In some brain surgeries, the patient stays awake and talks!", "card": ["BRAIN SURGERY MEIN", "MAREEZ JAAGTA HAI!"]}])
