import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R076", title="Wi-Fi ka 'Fi' kisi cheez ka short form nahi hai!", category="Tech Ka Jaadu",
 shots=[
  {"en": "You think Wi-Fi means 'Wireless Fidelity'? Wrong! Wi-Fi doesn't stand for anything at all!",
   "units": ["[excited] तुम्हें लगता है Wi-Fi का मतलब है 'वायरलेस फ़िडेलिटी'? ग़लत!", "[amazed] Wi-Fi किसी चीज़ का शॉर्ट फ़ॉर्म है ही नहीं!"],
   "card": [["WI-FI = WIRELESS FIDELITY?", None], ["KUCH BHI NAHI!", "#FF4B3E"]]},
  {"en": "The technology's real name was very boring: 'IEEE 802.11b Direct Sequence'!",
   "units": ["[curious] इस टेक्नोलॉजी का असली नाम था...", "[playfully] 'IEEE 802.11b डायरेक्ट सीक्वेंस'! बोलो, कौन याद रखे?"],
   "cite": "Boing Boing (Phil Belanger, 2005)"},
  {"en": "So the group behind it, now the Wi-Fi Alliance, hired a branding company, Interbrand, which suggested ten names.",
   "units": ["[curious] तो इसके पीछे के ग्रुप ने, जो आज Wi-Fi Alliance है, एक ब्रांडिंग कंपनी को बुलाया, इंटरब्रांड.", "[excited] उसने दस नाम सुझाए!"],
   "cite": "Boing Boing (Phil Belanger)"},
  {"en": "They picked 'Wi-Fi', a catchy play on 'Hi-Fi'. Founding member Phil Belanger said: 'Wi-Fi doesn't stand for anything. There is no meaning.' Kya baat hai!",
   "units": ["[curious] उन्होंने चुना 'Wi-Fi'... 'हाई-फ़ाई' जैसा मज़ेदार नाम.", "[amazed] संस्थापक सदस्य फ़िल बेलांजर ने कहा: 'Wi-Fi का कोई मतलब नहीं. ये शॉर्ट फ़ॉर्म नहीं है!'", "क्या बात है!"],
   "cite": "Boing Boing (Phil Belanger) · Merriam-Webster", "reveal": True},
  {"en": "Later someone added the tagline 'The Standard for Wireless Fidelity'... and that's where the confusion started! Belanger called it a mistake.",
   "units": ["[curious] बाद में किसी ने टैगलाइन जोड़ दी, 'द स्टैंडर्ड फ़ॉर वायरलेस फ़िडेलिटी'...", "[playfully] और वहीं से कन्फ़्यूज़न शुरू! बेलांजर ने इसे ग़लती कहा."],
   "cite": "Boing Boing · Mental Floss"},
  {"en": "So next time you ask for the Wi-Fi password... remember, the name means nothing!",
   "units": ["[playfully] तो अगली बार Wi-Fi का पासवर्ड माँगो...", "[excited] याद रखना, इस नाम का कोई मतलब ही नहीं!"]},
  {"cta": True}],
 claims=[
  {"claim": "Wi-Fi is not an acronym for 'wireless fidelity'; it has no meaning (Phil Belanger, Wi-Fi Alliance founding member)", "ref": "Boing Boing (Phil Belanger, 2005); Merriam-Webster", "sources": ["https://boingboing.net/2005/11/08/wifi-isnt-short-for-.html", "https://www.merriam-webster.com/wordplay/what-does-wi-fi-really-mean"]},
  {"claim": "The technology was known as IEEE 802.11b Direct Sequence; the group chose the name from ten proposed by Interbrand, a play on Hi-Fi", "ref": "Boing Boing (Phil Belanger)", "sources": ["https://boingboing.net/2005/11/08/wifi-isnt-short-for-.html"]},
  {"claim": "The tagline 'The Standard for Wireless Fidelity' was added later; Belanger called it a mistake that confused people; it was dropped", "ref": "Boing Boing; Mental Floss", "sources": ["https://boingboing.net/2005/11/08/wifi-isnt-short-for-.html", "https://www.mentalfloss.com/technology/what-does-wi-fi-stand-for"]}],
 research="""# R076 · Wi-Fi ka 'Fi' kisi cheez ka short form nahi hai! (Tech Ka Jaadu)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Not an acronym; "no meaning" (Belanger quote) | https://boingboing.net/2005/11/08/wifi-isnt-short-for-.html ; https://www.merriam-webster.com/wordplay/what-does-wi-fi-really-mean |
| C2 | "IEEE 802.11b Direct Sequence"; Interbrand proposed 10 names; Hi-Fi pun | Boing Boing |
| C3 | Tagline added later, called a mistake, dropped | Boing Boing ; https://www.mentalfloss.com/technology/what-does-wi-fi-stand-for |

Year of naming not stated (sources disagree).
No photos (logos are trademarked).
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '📶', anim: 'pulse' }, hero2: { emoji: '🤯', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'night', hero: { emoji: '😴', anim: 'bob' }, big: { text: 'IEEE 802.11b DIRECT SEQUENCE', at: 0.4, y: 520, size: 52, col: KB.Y, stroke: 8 },
       stamp: { text: 'KAUN YAAD RAKHE?', at: 's2+0.3', y: 620, size: 76 } },
  3: { bg: 'night', hero: { emoji: '🏢', anim: 'bob' }, labels: [{ text: 'BRANDING COMPANY: INTERBRAND', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { to: 10, unit: 'NAAM SUJHAAYE', at: 's2+0.2', dur: 0.8, y: 470, col: KB.Y } },
  4: { bg: 'night', hero: { emoji: '🎵', anim: 'pulse' }, labels: [{ text: 'HI-FI → WI-FI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: "'KOI MATLAB NAHI!'", at: 's2+0.3', y: 560, size: 88 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🏷️', anim: 'shake' }, labels: [{ text: 'BAAD MEIN JUDI TAGLINE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'CONFUSION SHURU!', at: 's2+0.3', y: 560, size: 80 } },
  6: { bg: 'night', hero: { emoji: '🔑', anim: 'bob' }, labels: [{ text: 'WI-FI KA PASSWORD?', at: 0.2, until: 's2' }],
       stamp: { text: 'NAAM KA MATLAB: ZERO!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};""",
 avoid=["Wi-Fi logo images", "a naming year (sources disagree)"],
 verify_note="Not an acronym, Interbrand's 10 names, 802.11b DS, Hi-Fi pun, tagline later called a mistake (Boing Boing/Belanger, Merriam-Webster, Mental Floss).",
 caption="Wi-Fi ka matlab 'Wireless Fidelity'? Galat! Wi-Fi kisi cheez ka short form hai hi nahi! 📶🤯\n\nAsli naam tha 'IEEE 802.11b Direct Sequence'. Toh group ne branding company Interbrand ko bulaaya, jisne 10 naam sujhaaye, aur chuna gaya 'Wi-Fi', 'Hi-Fi' jaisa catchy naam. Founding member Phil Belanger ne kaha: 'Wi-Fi doesn't stand for anything.' 'Wireless Fidelity' wali tagline baad mein judi, aur unhone use galti kaha!\n\nSources: Boing Boing (Phil Belanger), Merriam-Webster, Mental Floss.\n\nComment karo: tumhara Wi-Fi ka naam kya hai? 😄👇",
 yt_title="Wi-Fi Ka Matlab Kya Hai? Kuch Bhi Nahi! 📶 | Kya Baat Facts #Shorts",
 comment="Tumhare Wi-Fi ka naam? 👇",
 tags=["#KyaBaatFacts", "#TechKaJaadu", "#WiFi", "#Tech", "#Facts", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "WI-FI = WIRELESS FIDELITY?", "stamp": "KUCH BHI NAHI!", "line": "Wi-Fi doesn't stand for anything", "badge": "TECH KA JAADU", "art_shift": 0},
 score_prompt="Quirky, upbeat tech underscore: bubbly synth blips, a bouncy electro beat and a modem-like chirp motif, playful build through the boring-name joke, a funny 'no meaning' reveal sting and bright lift around 30 seconds, fun for the loop. No vocals.",
 hooks=[{"hi": "[excited] Wi-Fi का मतलब 'वायरलेस फ़िडेलिटी'? ग़लत!", "en": "Wi-Fi = Wireless Fidelity? Wrong!", "card": ["WI-FI = WIRELESS FIDELITY?", "KUCH BHI NAHI!"]},
        {"hi": "[amazed] Wi-Fi नाम का कोई मतलब ही नहीं है!", "en": "The name Wi-Fi means nothing!", "card": ["WI-FI KA MATLAB?", "ZERO!"]}])
