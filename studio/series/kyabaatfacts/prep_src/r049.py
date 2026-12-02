import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R049", title="Har aankh mein ek andha dhabba hai, aur tumhe dikhta nahi!", category="Dimaag Ka Khel",
 shots=[
  {"en": "In each of your eyes there's a spot where you can't see anything... and you don't even notice!",
   "units": ["[excited] तुम्हारी हर आँख में एक जगह है, जहाँ तुम्हें कुछ नहीं दिखता...", "[amazed] और तुम्हें पता भी नहीं चलता!"],
   "card": [["HAR AANKH MEIN", None], ["EK ANDHA DHABBA!", "#FF4B3E"]]},
  {"en": "Where the nerve leaves the back of the eye for the brain, there are no light-sensing cells at all. That's the blind spot.",
   "units": ["[curious] आँख के पीछे जहाँ से नस दिमाग़ की तरफ़ जाती है...", "[serious] वहाँ रोशनी पकड़ने वाले cells होते ही नहीं. इसे कहते हैं, ब्लाइंड स्पॉट."],
   "cite": "Britannica · Athabasca University"},
  {"en": "So why don't we notice? Both eyes cover for each other... and the brain fills the gap with what's around it!",
   "units": ["[curious] तो पता क्यों नहीं चलता?", "[amazed] दोनों आँखें एक-दूसरे की कमी पूरी करती हैं... और दिमाग़ उस खाली जगह को, आसपास की तस्वीर से भर देता है!"],
   "cite": "Britannica"},
  {"en": "Try it now! Close your left eye, stare at the X with your right eye... and slowly bring the phone closer. At one point, the dot vanishes! Kya baat hai!",
   "units": ["[excited] अभी ट्राई करो! बाईं आँख बंद करो, दाईं आँख से X को घूरो...", "[playfully] और फ़ोन को धीरे-धीरे पास लाओ... एक जगह पे, डॉट ग़ायब हो जाएगा!", "क्या बात है!"],
   "cite": "York University · Athabasca University (Mariotte test)", "reveal": True, "min": 11},
  {"en": "Don't worry, it's completely normal. Everyone has one in both eyes!",
   "units": ["[playfully] घबराओ मत, ये बिल्कुल नॉर्मल है.", "[excited] हर इंसान की दोनों आँखों में होता है!"],
   "cite": "Britannica"},
  {"en": "So remember... a small part of what you see, your brain is just making up!",
   "units": ["[playfully] तो याद रखना...", "[excited] तुम जो देखते हो, उसका थोड़ा हिस्सा, दिमाग़ बस बना रहा है!"]},
  {"cta": True}],
 claims=[
  {"claim": "The optic disc, where the optic nerve leaves the eye, has no photoreceptors (rods or cones), creating a blind spot in each eye", "ref": "Britannica; Athabasca University", "sources": ["https://www.britannica.com/science/blind-spot", "https://psych.athabascau.ca/html/Psych289/Biotutorials/14/disk.shtml"]},
  {"claim": "We don't notice it because the two eyes' visual fields overlap and the brain fills in the missing part", "ref": "Britannica", "sources": ["https://www.britannica.com/science/blind-spot"]},
  {"claim": "Test: close the left eye, fix the right eye on an X with a dot to its right, change the distance and the dot disappears (right eye's blind spot lies right of centre)", "ref": "York University; Athabasca University", "sources": ["https://www.yorku.ca/eye/blndspot.htm", "https://psych.athabascau.ca/html/Psych289/Biotutorials/14/disk.shtml"]},
  {"claim": "Everyone has a blind spot in each eye; it is normal", "ref": "Britannica", "sources": ["https://www.britannica.com/science/blind-spot"]}],
 research="""# R049 · Har aankh mein ek andha dhabba hai (Dimaag Ka Khel)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Optic disc has no rods/cones → blind spot | https://www.britannica.com/science/blind-spot ; https://psych.athabascau.ca/html/Psych289/Biotutorials/14/disk.shtml |
| C2 | Not noticed: fields overlap + brain fills in | Britannica |
| C3 | Test: left eye closed, right eye on X, dot to the RIGHT of X vanishes at some distance (blind spot ~15° temporal: at ~17 cm, ~4.5 cm apart, fits a phone) | https://www.yorku.ca/eye/blndspot.htm ; Athabasca |
| C4 | Normal, in everyone | Britannica |

Test card drawn in shots.js (`r49Test`): X at x=300, dot at x=780, held ~11 s (shot 4 `min`). No photos needed (a diagram teaches it better).
""",
 vis_js="""function r49Test(c, u, t, y = 980) {
  const q = kbPop(u, 0.2); if (q <= 0) return;
  c.save(); c.translate(540, y); c.scale(q, q);
  c.fillStyle = '#fff'; c.strokeStyle = KB.INK; c.lineWidth = 8; c.beginPath(); c.roundRect(-460, -190, 920, 380, 40); c.fill(); c.stroke();
  c.strokeStyle = KB.INK; c.lineWidth = 22; c.lineCap = 'round';
  c.beginPath(); c.moveTo(-290, -50); c.lineTo(-190, 50); c.moveTo(-190, -50); c.lineTo(-290, 50); c.stroke();
  c.fillStyle = KB.RED; c.beginPath(); c.arc(240, 0, 52, 0, Math.PI * 2); c.fill();
  c.restore();
}
const VIS = {
  1: { bg: 'night', hero: { emoji: '👁️', anim: 'pulse' }, card: true },
  2: { bg: 'night', hero: { emoji: '🧠', anim: 'bob' }, labels: [{ text: 'AANKH → NAS → DIMAAG', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'BLIND SPOT!', at: 's2+1.0', y: 560, size: 84 } },
  3: { bg: 'night', hero: { emoji: '👀', anim: 'bob' }, hero2: { emoji: '🧩', at: 's2+1.5', anim: 'pulse' }, labels: [{ text: 'PATA KYUN NAHI CHALTA?', at: 0.2, until: 's2' }],
       list: { items: ['DONO AANKHEIN MADAD KARTI', 'DIMAAG GAP BHAR DETA'], at: 's2+0.3', gap: 1.6, y: 420 } },
  4: { bg: 'yellow', draw: (c, u, t) => r49Test(c, u, t), labels: [{ text: 'BAAYIN AANKH BAND · X KO GHOORO', at: 0.2, fill: KB.Y }],
       stamp: { text: 'PHONE DHEERE-DHEERE PAAS LAAO', at: 's2', y: 1300, size: 54 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '😌', anim: 'bob' }, labels: [{ text: 'BILKUL NORMAL', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SABKI AANKHON MEIN!', at: 's2+0.2', y: 560, size: 76 } },
  6: { bg: 'night', hero: { emoji: '🧠', anim: 'pulse' }, labels: [{ text: 'JO DEKHTE HO...', at: 0.2, until: 's2' }],
       stamp: { text: 'THODA DIMAAG BANAATA HAI!', at: 's2+0.3', size: 62 } },
  7: { cta: true },
};""",
 avoid=["medical advice", "claiming the blind spot is a defect"],
 verify_note="Optic disc has no photoreceptors; fields overlap + brain fills in (Britannica); left eye closed + right eye on X → dot on the right vanishes (York U, Athabasca).",
 caption="Tumhari har aankh mein ek andha dhabba hai, aur tumhe pata bhi nahi chalta! 👁️\n\nAankh ke peechhe jahan se nas dimaag tak jaati hai, wahan roshni pakadne wale cells hi nahi hote. Dono aankhein ek doosre ki kami poori karti hain, aur dimaag khaali jagah ko aaspaas ki tasveer se bhar deta hai.\n\n👉 Test: baayin aankh band karo, daayin aankh se X ko ghooro, phone dheere-dheere paas laao: dot gayab!\n\nSources: Britannica, York University, Athabasca University.\n\nComment karo: dot gayab hua? 👇",
 yt_title="Tumhari Aankh Mein Ek Andha Dhabba Hai! Abhi Test Karo 👁️ | Kya Baat Facts #Shorts",
 comment="Dot gayab hua? 👇",
 tags=["#KyaBaatFacts", "#DimaagKaKhel", "#BlindSpot", "#Eyes", "#Brain", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "HAR AANKH MEIN", "stamp": "ANDHA DHABBA!", "line": "Find your blind spot", "badge": "DIMAAG KA KHEL", "art_shift": 0},
 score_prompt="Mysterious, playful brain-teaser underscore: plucky pizzicato, soft synth bubbles and a ticking clock, suspense through the explanation, a hushed pause during the test then a sparkly 'aha' lift when the dot vanishes around 35 seconds, light and fun for the loop. No vocals.",
 hooks=[{"hi": "[excited] तुम्हारी हर आँख में एक जगह है, जहाँ तुम्हें कुछ नहीं दिखता!", "en": "Each eye has a spot where you see nothing!", "card": ["HAR AANKH MEIN", "EK ANDHA DHABBA!"]},
        {"hi": "[playfully] ये डॉट अभी ग़ायब होने वाला है... ट्राई करो!", "en": "This dot is about to vanish. Try it!", "card": ["YEH DOT", "GAYAB HOGA!"]}])
