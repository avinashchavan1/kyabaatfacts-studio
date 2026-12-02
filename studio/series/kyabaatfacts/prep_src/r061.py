import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R061", title="Statue of Unity: 182 meter, duniya ki sabse oonchi murti", category="Duniya Ke Record",
 shots=[
  {"en": "The world's tallest statue is in India! 182 metres: almost twice the Statue of Liberty!",
   "units": ["[excited] दुनिया की सबसे ऊँची मूर्ति, भारत में है!", "[amazed] एक सौ बयासी मीटर... स्टैच्यू ऑफ़ लिबर्टी से लगभग दुगनी!"],
   "card": [["DUNIYA KI SABSE UNCHI", None], ["MURTI: INDIA MEIN!", "#FF4B3E"]]},
  {"en": "It's the Statue of Unity, of Sardar Vallabhbhai Patel, in Gujarat. It was unveiled on 31 October 2018, his birth anniversary.",
   "units": ["[curious] ये है स्टैच्यू ऑफ़ यूनिटी, सरदार वल्लभभाई पटेल की मूर्ति, गुजरात में.", "[playfully] इसका उद्घाटन हुआ, इकतीस अक्टूबर दो हज़ार अठारह को... उनकी जयंती पे."],
   "cite": "Britannica · Incredible India"},
  {"en": "The Statue of Liberty, including its pedestal, is about 93 metres. The Statue of Unity is 182 metres!",
   "units": ["[curious] स्टैच्यू ऑफ़ लिबर्टी, अपने चबूतरे समेत, करीब तिरानवे मीटर की है.", "[excited] और स्टैच्यू ऑफ़ यूनिटी, एक सौ बयासी मीटर!"],
   "cite": "Business Insider · Dezeen"},
  {"en": "And there's a viewing gallery inside, about 153 metres up... you look out from around the statue's chest! Kya baat hai!",
   "units": ["[curious] और इसके अंदर एक व्यूइंग गैलरी है, करीब एक सौ तिरपन मीटर ऊपर...", "[amazed] तुम मूर्ति के सीने के पास से बाहर देखते हो!", "क्या बात है!"],
   "cite": "Dezeen · Architizer", "reveal": True},
  {"en": "Before it, the world record belonged to China's Spring Temple Buddha. The Statue of Unity beat it by about 54 metres!",
   "units": ["[curious] इससे पहले रिकॉर्ड था, चीन के स्प्रिंग टेम्पल बुद्धा का.", "[excited] स्टैच्यू ऑफ़ यूनिटी ने उसे करीब चौवन मीटर से पीछे छोड़ दिया!"],
   "cite": "Atlas Obscura"},
  {"en": "So the world's tallest statue... stands right here in India!",
   "units": ["[playfully] तो दुनिया की सबसे ऊँची मूर्ति...", "[excited] खड़ी है, हमारे भारत में!"]},
  {"cta": True}],
 claims=[
  {"claim": "The Statue of Unity (Sardar Vallabhbhai Patel), Gujarat, is 182 m tall, the world's tallest statue", "ref": "Britannica; Incredible India", "sources": ["https://britannica.com/topic/Statue-of-Unity", "https://www.incredibleindia.gov.in/en/gujarat/vadodara/statue-of-unity"]},
  {"claim": "Inaugurated on 31 October 2018 (Patel's birth anniversary)", "ref": "Dezeen; Business Insider", "sources": ["https://www.dezeen.com/2018/11/01/worlds-tallest-statue-unity-sardar-vallabhbhai-patel-michael-graves/", "https://www.businessinsider.in/worlds-tallest-statue-in-india-sardar-vallabhbhai-patel-2018/amp_articleshow/66441817.cms"]},
  {"claim": "The Statue of Liberty is about 93 m including its pedestal; the Statue of Unity is about twice as tall", "ref": "Business Insider; Dezeen", "sources": ["https://www.businessinsider.in/worlds-tallest-statue-in-india-sardar-vallabhbhai-patel-2018/amp_articleshow/66441817.cms"]},
  {"claim": "A viewing gallery sits at about 153 m", "ref": "Dezeen; Architizer", "sources": ["https://www.dezeen.com/2018/11/01/worlds-tallest-statue-unity-sardar-vallabhbhai-patel-michael-graves/", "https://architizer.com/blog/inspiration/industry/worlds-tallest-statue/"]},
  {"claim": "It surpassed the previous record holder, the Spring Temple Buddha in China, by about 54 m", "ref": "Atlas Obscura", "sources": ["https://www.atlasobscura.com/places/statue-of-unity"]}],
 research="""# R061 · Statue of Unity: 182 meter (Duniya Ke Record)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | 182 m, world's tallest statue | https://britannica.com/topic/Statue-of-Unity ; https://www.incredibleindia.gov.in/en/gujarat/vadodara/statue-of-unity |
| C2 | Inaugurated 31 Oct 2018 (Patel's birth anniversary) | Dezeen ; Business Insider |
| C3 | Liberty ≈ 93 m with pedestal (statue alone ~46 m) → "chabootre samet" said aloud | Business Insider ; Dezeen |
| C4 | Gallery ~153 m (Dezeen ~152; Britannica's 193 m is above sea level) → "karib" | Dezeen ; Architizer |
| C5 | Beat Spring Temple Buddha by ~54 m | https://www.atlasobscura.com/places/statue-of-unity |

Skipped: "182 = Gujarat assembly seats" (only weak sourcing).

## Proof photo: TODO `statue` (shot 2): the Statue of Unity (openly licensed, no crowds/signage).
""",
 vis_js="""const VIS = {
  1: { bg: 'sky', hero: { emoji: '🗽', anim: 'bob' }, counter: { to: 182, unit: 'METER!', at: 's2', dur: 1.2, y: 640, until: 'end', col: KB.RED }, card: true },
  2: { bg: 'sky', proof: { key: 'statue', at: 0.4, len: 's2+1', label: 'ASLI · STATUE OF UNITY, GUJARAT', credit: '', focus: [0.5, 0.35], zoom: 1.3 },
       hero: { emoji: '🇮🇳', anim: 'bob' }, big: { text: '31 OCT 2018', at: 's2+1', y: 520, size: 96, col: KB.RED } },
  3: { bg: 'sky', hero: { emoji: '📏', anim: 'pulse' },
       compare: { a: ['STATUE OF UNITY', 182], b: ['STATUE OF LIBERTY', 93], unit: 'm', at: 0.6, y: 520 } },
  4: { bg: 'sky', hero: { emoji: '🔭', anim: 'bob' }, counter: { to: 153, unit: 'M UPAR GALLERY', at: 0.4, dur: 1.2, y: 470, until: 's2', col: KB.Y },
       stamp: { text: 'MURTI KE SEENE SE NAZAARA!', at: 's2+0.3', y: 560, size: 62 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🏆', anim: 'pulse' }, labels: [{ text: 'PEHLE: SPRING TEMPLE BUDDHA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '~54 M SE AAGE!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'sky', hero: { emoji: '🇮🇳', anim: 'pulse' }, labels: [{ text: 'DUNIYA KI SABSE UNCHI MURTI...', at: 0.2, until: 's2' }],
       stamp: { text: 'HAMARE BHARAT MEIN!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"statue": "proof_statue.jpg"},
 avoid=["comparing to the Liberty statue without its pedestal", "politics"],
 verify_note="182 m tallest statue (Britannica, Incredible India); inaugurated 31 Oct 2018; Liberty ~93 m with pedestal; gallery ~153 m (Dezeen, Architizer); beat Spring Temple Buddha by ~54 m (Atlas Obscura).",
 caption="Duniya ki sabse oonchi murti Bharat mein hai! Statue of Unity: 182 meter 🇮🇳🗽\n\nSardar Vallabhbhai Patel ki yeh murti Gujarat mein hai, 31 October 2018 ko unki jayanti pe udghaatan hua. Statue of Liberty (chabootre samet ~93 m) se lagbhag dugni! Andar ~153 m upar viewing gallery hai, aur isne China ke Spring Temple Buddha ka record ~54 m se toda.\n\nSources: Britannica, Incredible India, Dezeen, Architizer, Atlas Obscura, Business Insider.\n\nComment karo: tum Statue of Unity gaye ho? 👇",
 yt_title="Duniya Ki Sabse Oonchi Murti: 182 Meter! 🇮🇳 | Kya Baat Facts #Shorts",
 comment="Statue of Unity gaye ho? 👇",
 tags=["#KyaBaatFacts", "#DuniyaKeRecord", "#StatueOfUnity", "#SardarPatel", "#India", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "DUNIYA KI SABSE UNCHI", "stamp": "182 METER!", "line": "The world's tallest statue", "badge": "DUNIYA KE RECORD", "art_shift": 0},
 score_prompt="Grand, proud and uplifting underscore: big Indian orchestral drums, soaring strings and a shehnai motif, rising scale as the heights stack up, a majestic lift at the 'look out from the statue's chest' reveal around 30 seconds, triumphant for the loop. No vocals.",
 hooks=[{"hi": "[excited] दुनिया की सबसे ऊँची मूर्ति, भारत में है!", "en": "The world's tallest statue is in India!", "card": ["DUNIYA KI SABSE UNCHI", "MURTI: INDIA MEIN!"]},
        {"hi": "[amazed] एक मूर्ति, जो स्टैच्यू ऑफ़ लिबर्टी से लगभग दुगनी ऊँची है!", "en": "A statue almost twice the Statue of Liberty!", "card": ["LIBERTY SE", "LAGBHAG DUGNI!"]}])
