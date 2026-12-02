import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R057", title="Goldfish ki memory 3 second? Myth!", category="Myth or Fact?", kind="M",
 shots=[
  {"en": "Goldfish only remember things for 3 seconds? Totally wrong! Their memory lasts for months!",
   "units": ["[excited] गोल्डफ़िश को बस तीन सेकंड याद रहता है? बिल्कुल ग़लत!", "[amazed] उसकी याददाश्त, महीनों तक चलती है!"],
   "card": [["GOLDFISH: 3 SECOND?", None], ["MYTH! MAHINON TAK!", "#FF4B3E"]]},
  {"en": "This myth is everywhere: sometimes 3 seconds, sometimes 2, sometimes 10. But it's always 'short'.",
   "units": ["[playfully] ये myth हर जगह है... कहीं तीन सेकंड, कहीं दो, कहीं दस.", "[curious] पर हमेशा, 'बहुत कम'!"],
   "cite": "Live Science (Culum Brown, Macquarie University)"},
  {"en": "In one experiment, goldfish learned to push a lever to get food.",
   "units": ["[curious] एक एक्सपेरिमेंट में, गोल्डफ़िश ने सीखा...", "[excited] कि एक लीवर दबाओ, तो खाना मिलता है!"],
   "cite": "University of Plymouth (via BBC Wildlife)"},
  {"en": "Then the lever was set to work for just one hour a day... and the fish learned to press it at exactly that hour! Kya baat hai!",
   "units": ["[curious] फिर लीवर को दिन में बस एक घंटे के लिए चालू रखा गया...", "[amazed] और मछलियों ने सीख लिया, कि ठीक उसी घंटे दबाना है!", "क्या बात है!"],
   "cite": "University of Plymouth (via BBC Wildlife, ScienceBlog)", "reveal": True},
  {"en": "Scientists say goldfish can remember learned things for months. And we've known about their good memory since the 1950s and 60s!",
   "units": ["[serious] वैज्ञानिक कहते हैं, गोल्डफ़िश सीखी हुई चीज़ें महीनों तक याद रख सकती है.", "[playfully] और ये बात, उन्नीस सौ पचास-साठ के दशक से पता है!"],
   "cite": "Live Science (Culum Brown) · BBC Wildlife"},
  {"en": "So next time someone says 'goldfish memory'... tell them, a goldfish remembers longer than they think!",
   "units": ["[playfully] तो अगली बार कोई कहे, 'गोल्डफ़िश जैसी याददाश्त'...", "[excited] बोलना, गोल्डफ़िश तो महीनों याद रखती है!"]},
  {"cta": True}],
 claims=[
  {"claim": "The '3-second memory' figure varies in popular telling (2, 3, 10 seconds) but is a myth; fish memory researchers say goldfish have reasonably good memories, known since the 1950s-60s", "ref": "Live Science (Culum Brown, Macquarie University)", "sources": ["https://livescience.com/goldfish-memory.html"]},
  {"claim": "In University of Plymouth experiments, goldfish learned to push a lever for food, and learned to push it at the right time when it worked only one hour a day", "ref": "BBC Wildlife (Discover Wildlife); ScienceBlog", "sources": ["https://www.discoverwildlife.com/animal-facts/fish/goldfish-memory", "https://scienceblog.com/m-goldfish-memory-myth-months-levers-colours/"]},
  {"claim": "Goldfish can retain learned behaviour for months", "ref": "Live Science; BBC Wildlife", "sources": ["https://livescience.com/goldfish-memory.html", "https://www.discoverwildlife.com/animal-facts/fish/goldfish-memory"]}],
 research="""# R057 · Goldfish ki memory 3 second? Myth! (Myth or Fact?)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Myth figure varies (2/3/10 s); good memory known since '50s–'60s (Culum Brown) | https://livescience.com/goldfish-memory.html |
| C2 | Plymouth: lever for food; then lever active 1 hr/day → fish pressed at that hour (study year varies 1994/2003 → no year said) | https://www.discoverwildlife.com/animal-facts/fish/goldfish-memory ; https://scienceblog.com/m-goldfish-memory-myth-months-levers-colours/ |
| C3 | Retention for months (said as "mahinon tak", no exact figure) | Live Science ; BBC Wildlife |

Skipped: the "fish return to a sound after 5 months" study (not goldfish-specific).

## Proof photo: TODO `goldfish` (shot 3): a goldfish (no people, no tank branding).
""",
 vis_js="""const VIS = {
  1: { bg: 'sea', hero: { emoji: '🐠', anim: 'bob' }, stamp: { text: 'MYTH!', at: 's2', y: 560, size: 110 }, card: true },
  2: { bg: 'sea', hero: { emoji: '⏱️', anim: 'shake' }, list: { items: ['3 SECOND?', '2 SECOND?', '10 SECOND?'], at: 0.4, gap: 0.8, y: 380 } },
  3: { bg: 'sea', proof: { key: 'goldfish', at: 0.4, len: 's2', label: 'ASLI GOLDFISH', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🕹️', anim: 'pulse' }, stamp: { text: 'LEVER DABAO = KHAANA!', at: 's2+0.2', y: 560, size: 70 } },
  4: { bg: 'sea', hero: { emoji: '⏰', anim: 'shake' }, labels: [{ text: 'DIN MEIN BAS 1 GHANTA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'THEEK USI GHANTE!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🧠', anim: 'pulse' }, labels: [{ text: 'VAIGYANIK KEHTE HAIN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1950s SE PATA HAI!', at: 's2+0.3', y: 560, size: 76 } },
  6: { bg: 'sea', hero: { emoji: '🐠', anim: 'bob' }, labels: [{ text: "'GOLDFISH JAISI YAADDAASHT'?", at: 0.2, until: 's2' }],
       stamp: { text: 'MAHINON YAAD RAKHTI HAI!', at: 's2+0.3', size: 64 } },
  7: { cta: true },
};""",
 photos={"goldfish": "proof_goldfish.jpg"},
 avoid=["a specific study year (sources differ)", "the 5-month sound study (not goldfish)"],
 verify_note="Myth; lever + one-hour-a-day timing (Plymouth via BBC Wildlife, ScienceBlog); months-long retention, known since '50s-'60s (Live Science, Culum Brown).",
 caption="Goldfish ko bas 3 second yaad rehta hai? Bilkul galat! Uski yaaddaasht mahinon tak chalti hai 🐠🧠\n\nEk experiment mein goldfish ne lever dabaa ke khaana lena seekha. Phir lever din mein bas ek ghante chaalu rakha gaya, aur machhliyon ne theek usi ghante dabaana seekh liya! Vaigyanik 1950s-60s se jaante hain ki goldfish ki yaaddaasht achhi hoti hai.\n\nSources: Live Science, BBC Wildlife, ScienceBlog (University of Plymouth).\n\nComment karo: aur kaun sa myth bust karein? 👇",
 yt_title="Goldfish Ki Memory 3 Second? MYTH! 🐠 | Kya Baat Facts #Shorts",
 comment="Agla myth kaun sa? 👇",
 tags=["#KyaBaatFacts", "#MythOrFact", "#Goldfish", "#Animals", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "GOLDFISH: 3 SECOND?", "stamp": "MYTH!", "line": "Goldfish memory lasts months", "badge": "MYTH OR FACT?", "art_shift": 0},
 score_prompt="Bubbly, cheeky myth-busting underscore: underwater-sounding plucks and bubble pops, a ticking clock motif for the '3 seconds' setup, a bright triumphant 'busted' lift at the 'same hour every day' reveal around 30 seconds, playful for the loop. No vocals.",
 hooks=[{"hi": "[excited] गोल्डफ़िश को बस तीन सेकंड याद रहता है? बिल्कुल ग़लत!", "en": "Goldfish 3-second memory? Wrong!", "card": ["GOLDFISH: 3 SECOND?", "MYTH!"]},
        {"hi": "[amazed] गोल्डफ़िश को घड़ी देखना भी आता है... लगभग!", "en": "Goldfish can almost tell the time!", "card": ["GOLDFISH KO", "TIME PATA HAI!"]}])
