import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R108", title="Neend mein jhatka kyun lagta hai?", category="Sharir Ka Sach",
 shots=[
  {"en": "Ever been falling asleep, and suddenly your whole body jerks, like you're falling? That has a name!",
   "units": ["[excited] कभी सोते-सोते अचानक पूरा शरीर झटका खाता है, जैसे गिर रहे हो?", "[playfully] इसका एक नाम है!"],
   "card": [["NEEND MEIN JHATKA?", None], ["ISKA NAAM HAI!", "#FF4B3E"]]},
  {"en": "It's called a hypnic jerk, or a sleep start. An estimated 60 to 70 percent of people get them.",
   "units": ["[curious] इसे कहते हैं, हिप्निक जर्क, या स्लीप स्टार्ट.", "[excited] अंदाज़ा है, कि साठ से सत्तर प्रतिशत लोगों को ये होता है!"],
   "cite": "McGill OSS · TIME"},
  {"en": "As you drift off, your muscles relax and your nervous system slows down.",
   "units": ["[curious] जब नींद आती है, तो मांसपेशियाँ ढीली पड़ती हैं, और नर्वस सिस्टम धीमा होता है."],
   "cite": "TIME · NBC News"},
  {"en": "One leading idea: the brain mistakes that sudden relaxation for falling, and jerks the body to catch you! Kya baat hai!",
   "units": ["[curious] एक बड़ा अंदाज़ा ये है: दिमाग़ उस ढीलेपन को, गिरना समझ बैठता है...", "[amazed] और तुम्हें बचाने के लिए, शरीर को झटका दे देता है!", "क्या बात है!"],
   "cite": "TIME · McGill OSS", "reveal": True},
  {"en": "Scientists still aren't fully sure why it happens. But too much caffeine, stress, hard workouts and poor sleep can make it more common.",
   "units": ["[serious] सच ये है, कि वैज्ञानिक अभी पूरी तरह पक्के नहीं हैं.", "[curious] पर ज़्यादा कैफ़ीन, तनाव, भारी कसरत, और कम नींद से, ये ज़्यादा होता है."],
   "cite": "NBC News · Mental Floss"},
  {"en": "It's usually harmless. So next time you jerk awake... it's just your brain trying to catch you!",
   "units": ["[playfully] ये आमतौर पर बिल्कुल नुक़सान नहीं करता.", "[excited] तो अगली बार झटका लगे... समझना, दिमाग़ तुम्हें पकड़ रहा था!"]},
  {"cta": True}],
 claims=[
  {"claim": "The jolt while falling asleep is called a hypnic jerk / sleep start", "ref": "McGill OSS; TIME", "sources": ["https://www.mcgill.ca/oss/article/did-you-know/hypnic-jerks", "https://time.com/5008693/sleep-start-hypnic-jerk/"]},
  {"claim": "An estimated 60-70% of people experience them", "ref": "TIME; Mental Floss", "sources": ["https://time.com/5008693/sleep-start-hypnic-jerk/", "https://www.mentalfloss.com/science/health/causes-of-hypnic-jerk-during-sleep"]},
  {"claim": "Leading hypothesis: as muscles relax the brain misreads it as falling; exact cause not clear", "ref": "TIME; NBC News; McGill OSS", "sources": ["https://time.com/5008693/sleep-start-hypnic-jerk/", "https://www.nbcnews.com/health/body-odd/why-do-we-twitch-were-falling-asleep-flna785741"]},
  {"claim": "Caffeine, stress, intense exercise and sleep deprivation can increase them; generally harmless", "ref": "NBC News; Mental Floss", "sources": ["https://www.nbcnews.com/health/body-odd/why-do-we-twitch-were-falling-asleep-flna785741", "https://www.mentalfloss.com/science/health/causes-of-hypnic-jerk-during-sleep"]}],
 research="""# R108 · Neend mein jhatka kyun lagta hai? (Sharir Ka Sach)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Name: hypnic jerk / sleep start | https://www.mcgill.ca/oss/article/did-you-know/hypnic-jerks ; https://time.com/5008693/sleep-start-hypnic-jerk/ |
| C2 | ~60–70% of people (estimate) | TIME ; Mental Floss |
| C3 | Brain misreads relaxation as falling (hypothesis); cause not clear | TIME ; NBC News ; McGill |
| C4 | Caffeine, stress, exercise, poor sleep; harmless | NBC ; Mental Floss |

Framed as a hypothesis. Skipped: "tree-falling primate" evolutionary story (not in these sources).
## Proof photo: none (a sleeping person would be identifiable); drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '😴', anim: 'shake' }, card: true },
  2: { bg: 'night', hero: { emoji: '⚡', anim: 'pulse' }, labels: [{ text: 'HYPNIC JERK', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '60–70% LOG', at: 's2+0.3', y: 560, size: 110, col: KB.Y, stroke: 10 } },
  3: { bg: 'night', hero: { emoji: '🛌', anim: 'bob' }, labels: [{ text: 'MUSCLES DHEELI', at: 0.2, fill: KB.Y }] },
  4: { bg: 'night', hero: { emoji: '🧠', anim: 'shake' }, labels: [{ text: 'DIMAAG: "GIR RAHE HO!"', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'JHATKA = BACHAAO!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '☕', anim: 'bob' }, labels: [{ text: 'PAKKA KAARAN? ABHI NAHI', at: 0.2, until: 's2', fill: KB.P }],
       list: { items: ['CAFFEINE', 'TANAAV', 'KAM NEEND'], at: 's2+0.2', y: 430 } },
  6: { bg: 'night', hero: { emoji: '😴', anim: 'bob' }, labels: [{ text: 'NUKSAAN NAHI', at: 0.2, until: 's2' }],
       stamp: { text: 'DIMAAG NE PAKDA!', at: 's2+0.3', size: 80 } },
  7: { cta: true },
};""",
 photos={}, avoid=["stating the cause as certain", "evolutionary tree-falling story (not sourced)"],
 verify_note="Name, 60–70% estimate, misread-relaxation hypothesis with honest uncertainty, triggers, harmless (TIME, McGill OSS, NBC, Mental Floss).",
 caption="Sote-sote achaanak poora shareer jhatka khaata hai, jaise gir rahe ho? Iska ek naam hai! 😴\n\nIse kehte hain hypnic jerk. Andaaza hai ki 60–70% logon ko hota hai. Ek bada idea: neend aate hi muscles dheeli padti hain aur dimaag use girna samajh baithta hai, toh tumhe bachaane ke liye jhatka de deta hai! Pakka kaaran abhi bhi clear nahi; caffeine, tanaav aur kam neend se yeh zyada hota hai.\n\nSources: TIME, McGill OSS, NBC News, Mental Floss.\n\nComment karo: tumhe bhi yeh jhatka lagta hai? 👇",
 yt_title="Neend Mein Jhatka Kyun Lagta Hai? 😴 | Kya Baat Facts #Shorts",
 comment="Tumhe bhi lagta hai? 👇",
 tags=["#KyaBaatFacts", "#SharirKaSach", "#Sleep", "#HypnicJerk", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "NEEND MEIN JHATKA?", "stamp": "ISKA NAAM HAI!", "line": "The hypnic jerk", "badge": "SHARIR KA SACH", "art_shift": 0},
 score_prompt="Dreamy lullaby underscore: soft music-box and warm pads, drifting slowly, then a sudden playful percussion hit like a jolt at the hook, curious build, a magical lift at the 'brain thinks you're falling' reveal around 25 seconds, gentle and bouncy for the loop. No vocals.",
 hooks=[{"hi": "[excited] कभी सोते-सोते अचानक पूरा शरीर झटका खाता है, जैसे गिर रहे हो?", "en": "That falling jolt as you drift off has a name!", "card": ["NEEND MEIN JHATKA?", "ISKA NAAM HAI!"]},
        {"hi": "[curious] सोते वक़्त, तुम्हारा दिमाग़ सोचता है कि तुम गिर रहे हो!", "en": "Your brain thinks you're falling!", "card": ["DIMAAG SOCHTA HAI", "TUM GIR RAHE HO!"]}])
