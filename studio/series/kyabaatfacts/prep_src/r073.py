import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R073", title="Haathi aaine mein khud ko pehchaan lete hain", category="Jaanwaron Ki Duniya",
 shots=[
  {"en": "An elephant looked in a mirror... and realised: 'That's me!'",
   "units": ["[excited] एक हाथी ने आईने में देखा...", "[amazed] और समझ गया, 'ये तो मैं हूँ!'"],
   "card": [["HAATHI + AAINA", None], ["'YEH TO MAIN HOON!'", "#FF4B3E"]]},
  {"en": "Recognising yourself in a mirror is very rare in the animal kingdom. Most animals think it's another animal.",
   "units": ["[curious] आईने में ख़ुद को पहचानना, जानवरों में बहुत कम होता है.", "[playfully] ज़्यादातर जानवर सोचते हैं, ये कोई दूसरा जानवर है!"],
   "cite": "PNAS (Plotnik, de Waal & Reiss, 2006)"},
  {"en": "In 2006, scientists put a giant, elephant-proof mirror, 2.5 metres tall, in front of three Asian elephants at the Bronx Zoo.",
   "units": ["[curious] दो हज़ार छह में, वैज्ञानिकों ने न्यूयॉर्क के ब्रॉन्क्स ज़ू में...", "[excited] तीन एशियाई हाथियों के सामने, ढाई मीटर ऊँचा, हाथी-प्रूफ़ आईना रख दिया!"],
   "cite": "Nature News · PNAS"},
  {"en": "Then they put a mark on one side of an elephant's head. Happy the elephant looked in the mirror... and kept touching the mark on her own head with her trunk! Kya baat hai!",
   "units": ["[curious] फिर एक हाथी के सिर पे, एक तरफ़ निशान लगाया. 'हैप्पी' नाम की हथिनी ने आईने में देखा...", "[amazed] और अपनी सूँड़ से, अपने ही सिर का निशान बार-बार छूने लगी!", "क्या बात है!"],
   "cite": "PNAS · National Geographic", "reveal": True},
  {"en": "Only a few animals have passed this test, like great apes and dolphins. Scientists think it's linked to living in close, cooperative groups.",
   "units": ["[serious] ये टेस्ट बहुत कम जानवर पास करते हैं, जैसे बड़े बंदर और डॉल्फ़िन.", "[curious] वैज्ञानिक मानते हैं, इसका रिश्ता मिल-जुलकर रहने से है."],
   "cite": "PNAS (2006)"},
  {"en": "So next time you look in the mirror... remember, an elephant can recognise herself too!",
   "units": ["[playfully] तो अगली बार आईना देखो...", "[excited] याद रखना, हाथी भी ख़ुद को पहचान लेता है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Mirror self-recognition is exceedingly rare in the animal kingdom", "ref": "PNAS (Plotnik, de Waal & Reiss, 2006)", "sources": ["https://pmc.ncbi.nlm.nih.gov/articles/PMC1636577/"]},
  {"claim": "In 2006, researchers tested three female Asian elephants at the Bronx Zoo with a 2.5 m × 2.5 m elephant-proof mirror", "ref": "Nature News; PNAS", "sources": ["https://www.nature.com/news/2006/061030/full/news061030-2.html", "https://pmc.ncbi.nlm.nih.gov/articles/PMC1636577/"]},
  {"claim": "In the mark test (visible mark on one side of the head), the elephant Happy repeatedly touched the visible mark; she passed (the other two did not pass the mark test)", "ref": "PNAS; National Geographic", "sources": ["https://pmc.ncbi.nlm.nih.gov/articles/PMC1636577/", "https://www.nationalgeographic.com/science/article/elephants-recognise-themselves-in-mirror"]},
  {"claim": "MSR is known in great apes and dolphins; the authors suggest convergent evolution linked to complex sociality and cooperation", "ref": "PNAS (2006)", "sources": ["https://pmc.ncbi.nlm.nih.gov/articles/PMC1636577/"]}],
 research="""# R073 · Haathi aaine mein khud ko pehchaan lete hain (Jaanwaron Ki Duniya)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | MSR exceedingly rare | Plotnik, de Waal & Reiss, PNAS 103(45):17053 (2006) https://pmc.ncbi.nlm.nih.gov/articles/PMC1636577/ |
| C2 | 3 female Asian elephants, Bronx Zoo, 2.5 m mirror | https://www.nature.com/news/2006/061030/full/news061030-2.html |
| C3 | Mark test: Happy touched the visible mark (only Happy passed) | PNAS ; https://www.nationalgeographic.com/science/article/elephants-recognise-themselves-in-mirror |
| C4 | Apes, dolphins; sociality/cooperation hypothesis | PNAS |

Nuance: title says "haathi" generally; narration is specific (one elephant passed). Not claimed that all elephants pass.

## Proof photo: TODO `elephant` (shot 3): an Asian elephant (no people/zoo signage).
""",
 vis_js="""const VIS = {
  1: { bg: 'sky', hero: { emoji: '🐘', anim: 'bob' }, hero2: { emoji: '🪞', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🐕', anim: 'shake' }, labels: [{ text: 'BAHUT KAM JAANWAR', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: "'YEH KAUN HAI?'", at: 's2+0.2', y: 560, size: 84 } },
  3: { bg: 'sky', proof: { key: 'elephant', at: 0.4, len: 's2', label: 'ASLI · ASIAN ELEPHANT', credit: '', focus: [0.5, 0.45], zoom: 1.3 },
       hero: { emoji: '🪞', anim: 'pulse' }, counter: { to: 2.5, unit: 'METER UNCHA AAINA', at: 's2', dur: 0.8, y: 470, col: KB.Y } },
  4: { bg: 'sky', hero: { emoji: '🐘', anim: 'bob' }, labels: [{ text: "SIR PE NISHAAN · 'HAPPY'", at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'APNA NISHAAN CHHUA!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🦍', anim: 'bob' }, hero2: { emoji: '🐬', at: 's2-1', anim: 'bob' },
       labels: [{ text: 'BADE BANDAR · DOLPHIN · HAATHI', at: 0.2, until: 's2', fill: KB.Y }], stamp: { text: 'MIL-JULKAR RAHNE WALE!', at: 's2+0.3', y: 560, size: 66 } },
  6: { bg: 'sky', hero: { emoji: '🪞', anim: 'pulse' }, labels: [{ text: 'AGLI BAAR AAINA DEKHO...', at: 0.2, until: 's2' }],
       stamp: { text: 'HAATHI BHI PEHCHAANTA HAI!', at: 's2+0.3', size: 62 } },
  7: { cta: true },
};""",
 photos={"elephant": "proof_elephant.jpg"},
 avoid=["'all elephants pass the mirror test'", "zoo photos with people/signage"],
 verify_note="PNAS 2006 Bronx Zoo study; 2.5 m mirror (Nature); Happy passed mark test (PNAS, NatGeo); rarity and sociality link (PNAS).",
 caption="Ek haathi ne aaine mein dekha aur samajh gaya: 'yeh to main hoon!' 🐘🪞\n\n2006 mein vaigyanikon ne New York ke Bronx Zoo mein teen Asian haathiyon ke saamne 2.5 m ooncha haathi-proof aaina rakha. Phir 'Happy' naam ki hathini ke sir pe ek nishaan lagaaya, aur woh aaine mein dekhkar apni soond se apne hi sir ka nishaan baar-baar chhoone lagi! Yeh test bahut kam jaanwar paas karte hain.\n\nSources: PNAS (Plotnik, de Waal & Reiss, 2006), Nature, National Geographic.\n\nComment karo: tumhara pet aaine mein kya karta hai? 👇",
 yt_title="Haathi Aaine Mein Khud Ko Pehchaan Leta Hai! 🐘 | Kya Baat Facts #Shorts",
 comment="Pet aaine mein kya karta hai? 👇",
 tags=["#KyaBaatFacts", "#JaanwaronKiDuniya", "#Elephant", "#Animals", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "HAATHI + AAINA", "stamp": "'YEH TO MAIN HOON!'", "line": "Elephants recognise themselves", "badge": "JAANWARON KI DUNIYA", "art_shift": 0},
 score_prompt="Warm, gentle wildlife underscore: soft low brass like elephant footsteps, curious marimba and a shimmering mirror chime, a heartwarming lift at the 'Happy touched her own mark' reveal around 30 seconds, tender and playful for the loop. No vocals.",
 hooks=[{"hi": "[excited] एक हाथी ने आईने में देखा... और समझ गया, 'ये तो मैं हूँ!'", "en": "An elephant saw itself and knew: that's me!", "card": ["HAATHI + AAINA", "'YEH TO MAIN HOON!'"]},
        {"hi": "[curious] कुत्ता आईने में भौंकता है... पर हाथी? ख़ुद को पहचान लेता है!", "en": "Dogs bark at mirrors; elephants recognise themselves!", "card": ["AAINE MEIN", "KHUD KO PEHCHAANA!"]}])
