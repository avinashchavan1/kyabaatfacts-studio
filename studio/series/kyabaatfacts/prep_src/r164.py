import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R164", title="Golconda qila: neeche taali bajao, upar sunai de", category="Desh Ke Ajoobe",
 shots=[
  {"en": "Clap at the gate of a fort in Hyderabad... and it's said the sound reaches the top, almost a kilometre away!",
   "units": ["[excited] हैदराबाद के एक क़िले के दरवाज़े पर, ताली बजाओ...", "[amazed] तो कहते हैं, आवाज़, करीब एक किलोमीटर दूर, सबसे ऊपर तक पहुँचती है!"],
   "card": [["NEECHE TAALI,", None], ["UPAR AAWAAZ?!", "#FF4B3E"]]},
  {"en": "This is Golconda Fort. It began as a Kakatiya mud fort, and from 1518 the Qutb Shahi sultans turned it into a giant granite fort, about 5 kilometres around.",
   "units": ["[curious] ये है, गोलकोंडा का क़िला. शुरुआत में ये, काकतीय राजाओं का, मिट्टी का क़िला था.", "[excited] फिर पंद्रह सौ अठारह से, क़ुतुब शाही सुल्तानों ने, इसे ग्रेनाइट का, करीब पाँच किलोमीटर घेरे वाला, विशाल क़िला बना दिया!"],
   "cite": "Wikipedia (Golconda) · ASI"},
  {"en": "Its outer wall is about 10 kilometres long with 87 bastions. And the Fateh Darwaza gate has giant iron spikes, so elephants couldn't break it down.",
   "units": ["[curious] बाहरी दीवार, लगभग दस किलोमीटर लंबी, सत्तासी बुर्जों के साथ.", "[excited] और फ़तेह दरवाज़े पर, बड़ी-बड़ी लोहे की कीलें, ताकि हाथी इसे तोड़ न सकें!"],
   "cite": "Wikipedia (Golconda)"},
  {"en": "Now the famous trick: clap at one spot under the dome at the entrance, and it's said the sound can be heard at the Bala Hisar pavilion, the highest point, almost a kilometre away! Kya baat hai!",
   "units": ["[curious] अब मशहूर कमाल: एंट्रेंस के गुंबद के नीचे, एक ख़ास जगह पर ताली बजाओ...", "[amazed] तो कहा जाता है, वो सबसे ऊँचे, बाला हिसार मंडप तक सुनाई देती है, करीब एक किलोमीटर दूर!", "क्या बात है!"],
   "cite": "Wikipedia (Golconda) · Indian Culture portal (Govt. of India)", "reveal": True},
  {"en": "To be honest: guides show this to visitors every day, but we found no scientific measurement of it. Experts say only a sharp clap carries, from the right spot. And the 'warning system' is a popular story.",
   "units": ["[thoughtfully] सच बताऊँ: गाइड ये रोज़ टूरिस्टों को दिखाते हैं, पर इसका कोई वैज्ञानिक माप, हमें नहीं मिला.", "[serious] जानकार कहते हैं, सिर्फ़ तेज़ ताली ही, सही जगह से पहुँचती है. और ख़तरे की घंटी वाली बात, एक मशहूर कहानी है."],
   "cite": "Studio Matrx architecture guide · Deccan Herald"},
  {"en": "And this fort's strength was real: in 1687, Mughal emperor Aurangzeb needed an eight-month siege to take it.",
   "units": ["[serious] और इस क़िले की ताक़त, सच्ची थी: सोलह सौ सत्तासी में, मुग़ल बादशाह औरंगज़ेब को, इसे जीतने में, आठ महीने की घेराबंदी लगी."],
   "cite": "Wikipedia (Golconda, Siege of Golconda)"},
  {"en": "So if you visit Golconda, clap at the gate... and ask your friend at the top: did you hear it?",
   "units": ["[playfully] तो गोलकोंडा जाओ, तो दरवाज़े पर ताली ज़रूर बजाना...", "[laughs] और ऊपर खड़े दोस्त से पूछना: सुनाई दी?"]},
  {"cta": True}],
 claims=[
  {"claim": "Golconda began as a Kakatiya mud fort; from 1518 the Qutb Shahis expanded it into a granite fortification about 5 km in circumference", "ref": "Wikipedia (Golconda); Indian Culture portal", "sources": ["https://en.wikipedia.org/wiki/Golconda", "https://www.indianculture.gov.in/node/2801275"]},
  {"claim": "About 10 km outer wall with 87 bastions; Fateh Darwaza studded with giant iron spikes against elephants", "ref": "Wikipedia (Golconda); Indian Culture portal", "sources": ["https://en.wikipedia.org/wiki/Golconda", "https://www.indianculture.gov.in/node/2801275"]},
  {"claim": "Reported acoustic effect: a clap at a point under the entrance dome is said to be heard at the Bala Hisar pavilion, the highest point almost a kilometre away (no measured study found)", "ref": "Wikipedia (Golconda); Indian Culture portal; Deccan Herald", "sources": ["https://en.wikipedia.org/wiki/Golconda", "https://www.indianculture.gov.in/node/2801275", "https://www.deccanherald.com/archives/an-enigma-ruins-2086339"]},
  {"claim": "Commentators say only a sharp clap carries and only from specific spots; the warning-system purpose is a popular account, not documented", "ref": "Studio Matrx architecture guide; Deccan Herald", "sources": ["https://www.studiomatrx.org/architecture-canon/golconda-fort", "https://www.deccanherald.com/archives/an-enigma-ruins-2086339"]},
  {"claim": "In 1687 the fort fell to Aurangzeb after an eight-month siege", "ref": "Wikipedia (Golconda); Wikipedia (Siege of Golconda)", "sources": ["https://en.wikipedia.org/wiki/Golconda", "https://en.wikipedia.org/wiki/Siege_of_Golconda"]}],
 research="""# R164 · Golconda qila: neeche taali bajao, upar sunai de (Desh Ke Ajoobe)

Researched 7 Dec 2026. Wikipedia "Golconda" read through its API (raw text). Indian Culture portal (Govt. of India), Deccan Herald,
Studio Matrx and The Better India are refused by this environment's network proxy: "snippet only".

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Kakatiya mud fort → Qutb Shahi granite fort from 1518, ~5 km circumference | https://en.wikipedia.org/wiki/Golconda ; indianculture.gov.in | page read (Wikipedia); portal snippet only |
| C2 | 10 km outer wall, 87 bastions; Fateh Darwaza iron spikes against elephants | Wikipedia (Golconda) ; indianculture.gov.in | page read (Wikipedia); snippet only |
| C3 | Clap under the entrance dome heard at Bala Hisar pavilion, ~1 km away | Wikipedia (uncited sentence) ; indianculture.gov.in ; Deccan Herald | page read (Wikipedia); others snippet only |
| C4 | No measured study found; only a sharp impulse carries; specific spots; "warning" purpose = popular account | Studio Matrx ; hyderabadiaries blog ; search review | snippet only |
| C5 | 1687 eight-month siege by Aurangzeb | Wikipedia (Golconda ; Siege of Golconda) | page read (Golconda) |

PLAN note "acoustics claim - verify": verified only as a widely REPORTED effect (Wikipedia, Govt. culture portal, newspapers, guides).
No acoustic measurement found, so narration says "kaha jaata hai" and adds an honest "we found no scientific measurement" line. Dropped:
"Iranian architects designed it" (single travel blog), Koh-i-Noor vault (uncited in Wikipedia), exact summit height (sources differ).
## Proof photos: Commons "Golconda fort 15032012.jpg" (Joydeep, CC BY-SA 3.0) shot 2; "Ceiling of Echo Dome, Golconda Fort (Oct 2025).jpg" (Kuldeepburjbhalaike, CC BY-SA 4.0) shot 4; "Golconda Fort 002 - Baradari.jpg" (Bernard Gagnon, CC BY-SA 3.0) shot 5. Distant tiny figures only, not identifiable.
""",
 vis_js="""const VIS = {
  1: { bg: 'sunset', hero: { emoji: '👏', anim: 'shake' }, hero2: { emoji: '🏰', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sunset', proof: { key: 'fort', at: 0.3, len: 4.4, label: 'ASLI · GOLCONDA QILA (UPAR SE)', credit: 'Joydeep · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.6], zoom: 1.3, notes: [{ x: 0.55, y: 0.6, r: 0.18, at: 1.3, text: 'GRANITE KA QILA', tx: 0.5, ty: 0.9 }] },
       hero: { emoji: '🏰', anim: 'bob' }, labels: [{ text: '1518 · QUTB SHAHI', at: 4.8, until: 's2+1.5', fill: KB.Y }], stamp: { text: '~5 KM GHERA!', at: 's2+1.6', y: 600, size: 96 } },
  3: { bg: 'sunset', hero: { emoji: '🐘', anim: 'shake' }, hero2: { emoji: '🛡️', at: 's2', anim: 'pulse' },
       counter: { from: 0, to: 87, unit: 'BURJ', at: 0.6, until: 's2', y: 640, size: 100, col: KB.W },
       stamp: { text: 'HAATHI-ROK KEELEN!', at: 's2+0.3', y: 560, size: 80 } },
  4: { bg: 'sunset', proof: { key: 'dome', at: 0.3, len: 's2+0.3', label: 'ASLI · GUMBAD KI CHHAT (ENTRANCE)', credit: 'Kuldeepburjbhalaike · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.48], zoom: 1.4, notes: [{ x: 0.5, y: 0.48, r: 0.12, at: 1.3, text: 'YAHAN TAALI!', tx: 0.5, ty: 0.75 }] },
       hero: ['👏', '⛰️'], stamp: { text: '~1 KM DOOR SUNAI?!', at: 's2+0.4', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sunset', proof: { key: 'top', at: 0.3, len: 's2', label: 'ASLI · UPAR BARADARI (BALA HISAR)', credit: 'Bernard Gagnon · Wikimedia · CC BY-SA 3.0', focus: [0.6, 0.35], zoom: 1.3, notes: [{ x: 0.6, y: 0.33, r: 0.16, at: 1.2, text: 'SABSE UPAR · BALA HISAR', tx: 0.4, ty: 0.85 }] },
       hero: { emoji: '🤔', anim: 'bob' }, stamp: { text: 'KOI VAIGYANIK MAAP NAHI', at: 's2+0.2', y: 560, size: 66 } },
  6: { bg: 'sunset', hero: { emoji: '⚔️', anim: 'shake' }, labels: [{ text: '1687 · AURANGZEB', at: 0.2, fill: KB.Y }],
       stamp: { text: '8 MAHINE KI GHERABANDI!', at: 2.4, y: 680, size: 70 } },
  7: { bg: 'sunset', hero: { emoji: '👏', anim: 'shake' }, hero2: { emoji: '👂', at: 's2', anim: 'pulse' }, labels: [{ text: 'GOLCONDA JAAO TOH...', at: 0.2, until: 's2' }],
       stamp: { text: 'SUNAI DI?', at: 's2+0.3', size: 110 } },
  8: { cta: true },
};""",
 photos={"fort": "proof_fort.jpg", "dome": "proof_dome.jpg", "top": "proof_top.jpg"},
 media=[{"file": "src/proof_dome.jpg", "what": "Ceiling of the echo dome at the entrance of Golconda Fort", "source": "https://commons.wikimedia.org/w/index.php?curid=178499022", "license": "CC BY-SA 4.0", "credit": "Kuldeepburjbhalaike / Wikimedia Commons", "shot": 4}, {"file": "src/proof_fort.jpg", "what": "Golconda Fort, Hyderabad", "source": "https://commons.wikimedia.org/w/index.php?curid=28476296", "license": "CC BY-SA 3.0", "credit": "Joydeep / Wikimedia Commons", "shot": 2}, {"file": "src/proof_top.jpg", "what": "The Baradari at the summit (Bala Hisar) of Golconda Fort", "source": "https://commons.wikimedia.org/w/index.php?curid=34139140", "license": "CC BY-SA 3.0", "credit": "Bernard Gagnon / Wikimedia Commons", "shot": 5}],
 avoid=["the clap effect as a measured fact", "'warning system' as documented history", "Iranian architects claim", "Koh-i-Noor vault claim"],
 verify_note="Kakatiya origin, 1518 Qutb Shahi granite fort ~5 km, 10 km wall/87 bastions, iron spikes, reported clap effect (no measurement), 1687 siege (Wikipedia read; Indian Culture portal, Deccan Herald, Studio Matrx snippets).",
 caption="Hyderabad ke ek qile ke darwaaze par taali bajao, toh kehte hain aawaaz kareeb 1 km door, sabse upar tak pahunchti hai! 👏🏰\n\nGolconda qila pehle Kakatiya rajaon ka mitti ka qila tha; 1518 se Qutb Shahi sultanon ne ise granite ka ~5 km ghere wala qila bana diya. Baahri deewar ~10 km, 87 burj, aur Fateh Darwaza par haathi-rok lohe ki keelen! Entrance ke gumbad ke neeche ek khaas jagah taali bajao, toh kaha jaata hai Bala Hisar mandap tak sunai deti hai. Sach: guide yeh roz dikhaate hain, par iska koi vaigyanik maap humein nahi mila; sirf tez taali hi sahi jagah se pahunchti hai. 1687 mein Aurangzeb ko ise jeetne mein 8 mahine lage.\n\nSources: Wikipedia (Golconda), Indian Culture portal (Govt. of India), Deccan Herald, Studio Matrx.\nPhotos: Wikimedia Commons (credits on screen).\n\nComment karo: tumne Golconda mein taali bajaayi hai? Sunai di? 👇",
 yt_title="Golconda Qila: Neeche Taali, Upar Aawaaz?! 👏 | Kya Baat Facts #Shorts",
 comment="Taali bajaayi hai? Sunai di? 👇",
 tags=["#KyaBaatFacts", "#DeshKeAjoobe", "#Golconda", "#Hyderabad", "#IndianHistory", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "NEECHE TAALI,", "stamp": "UPAR AAWAAZ?!", "line": "Golconda Fort, Hyderabad", "badge": "DESH KE AJOOBE", "art_shift": 0},
 score_prompt="Deccan fort underscore: echoing hand-clap percussion, deep dhol and a shehnai-like reed melody with stone-hall reverb, mysterious tension under the setup, a grand echoing lift at the 'heard almost a kilometre away' reveal around 30 seconds, a thoughtful hush for the honest line, then an energetic dhol groove with claps for the loop. No vocals.",
 hooks=[{"hi": "[excited] हैदराबाद के एक क़िले के दरवाज़े पर, ताली बजाओ, तो कहते हैं, ऊपर तक सुनाई देती है!", "en": "Clap at the gate, heard at the top?", "card": ["NEECHE TAALI,", "UPAR AAWAAZ?!"]},
        {"hi": "[curious] एक ताली, जो एक किलोमीटर दूर सुनाई दे? सच या कहानी?", "en": "A clap heard 1 km away? True or tale?", "card": ["1 KM DOOR TAALI?", "SACH YA KAHAANI?"]}])
