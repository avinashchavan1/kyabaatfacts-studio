import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R083", title="Bhutan sirf GDP nahi, khushi bhi naapta hai", category="Ajeeb Duniya",
 shots=[
  {"en": "Most countries measure success by money... but our neighbour Bhutan also measures happiness!",
   "units": ["[excited] ज़्यादातर देश, तरक्क़ी पैसों से नापते हैं...", "[amazed] पर हमारा पड़ोसी भूटान, ख़ुशी भी नापता है!"],
   "card": [["DESH KI TARAKKI?", None], ["BHUTAN: KHUSHI SE!", "#FF4B3E"]]},
  {"en": "In the 1970s, Bhutan's fourth king, Jigme Singye Wangchuck, said: 'Gross National Happiness is more important than Gross Domestic Product.'",
   "units": ["[curious] उन्नीस सौ सत्तर के दशक में, भूटान के चौथे राजा, जिग्मे सिंग्ये वांगचुक ने कहा...", "[excited] 'ग्रॉस नेशनल हैप्पीनेस, GDP से ज़्यादा ज़रूरी है!'"],
   "cite": "OECD · Asian Development Bank"},
  {"en": "And it isn't just a slogan: Bhutan's constitution of 2008 makes Gross National Happiness a goal of the government.",
   "units": ["[curious] और ये बस नारा नहीं:", "[serious] भूटान के दो हज़ार आठ के संविधान में, ग्रॉस नेशनल हैप्पीनेस को सरकार का लक्ष्य बनाया गया."],
   "cite": "Constitution of Bhutan (2008) · Wikipedia"},
  {"en": "Bhutan even runs a national happiness survey, the GNH Index, measuring health, education, time use, community, environment and more! Kya baat hai!",
   "units": ["[curious] भूटान तो बाक़ायदा ख़ुशी का सर्वे करता है, GNH इंडेक्स...", "[amazed] सेहत, पढ़ाई, समय, समाज, पर्यावरण... सब नापता है!", "क्या बात है!"],
   "cite": "OECD · OPHI (Oxford)", "reveal": True},
  {"en": "To be fair, Bhutan still tracks its GDP too. But happiness sits right beside it in every big decision.",
   "units": ["[serious] सच कहें तो, भूटान GDP भी नापता है.", "[warm] पर बड़े फ़ैसलों में, ख़ुशी भी साथ में तौली जाती है."],
   "cite": "World Economic Forum · ADB"},
  {"en": "So next time someone asks how a country is doing... ask them: but is it happy?",
   "units": ["[playfully] तो अगली बार कोई पूछे, देश कैसा चल रहा है...", "[excited] पूछना, पर क्या लोग ख़ुश हैं?"]},
  {"cta": True}],
 claims=[
  {"claim": "In the 1970s Bhutan's fourth king, Jigme Singye Wangchuck, said Gross National Happiness is more important than Gross Domestic Product (dates given as 1972 or late 1970s)", "ref": "OECD; Asian Development Bank", "sources": ["https://www.oecd.org/en/publications/well-being-knowledge-exchange-platform-kep_93d45d63-en/bhutan-s-gross-national-happiness-gnh-index_ff75e0a9-en.html", "https://www.adb.org/news/features/gross-national-happiness-bhutan-12-things-know"]},
  {"claim": "GNH is a goal of government in the Constitution of Bhutan (2008)", "ref": "Constitution of Bhutan (2008) via Wikipedia; Gulf News", "sources": ["https://en.wikipedia.com/wiki/Bhutan_GNH_Index"]},
  {"claim": "Bhutan measures well-being through the GNH Index across nine domains (e.g. health, education, time use, community vitality, ecology)", "ref": "OECD; OPHI", "sources": ["https://www.oecd.org/en/publications/well-being-knowledge-exchange-platform-kep_93d45d63-en/bhutan-s-gross-national-happiness-gnh-index_ff75e0a9-en.html", "https://ophi.org.uk/node/3258"]},
  {"claim": "Bhutan pursues happiness alongside (not instead of) economic growth", "ref": "World Economic Forum; ADB", "sources": ["https://www.weforum.org/stories/2016/05/4-lessons-from-bhutan-on-the-pursuit-of-happiness-above-gdp/"]}],
 research="""# R083 · Bhutan sirf GDP nahi, khushi bhi naapta hai (Ajeeb Duniya)

Researched 1 Dec 2026 by web search (result text read). Title adjusted from "GDP nahi" to "sirf GDP nahi": Bhutan does track GDP.

| # | Claim | Sources |
|---|---|---|
| C1 | 4th king's "GNH > GDP" (1972 per WEF; late 1970s per OECD → "1970s") | OECD ; ADB ; WEF |
| C2 | Constitution 2008 makes GNH a goal | Wikipedia (Bhutan GNH Index) ; Gulf News |
| C3 | GNH Index, nine domains | OECD ; https://ophi.org.uk/node/3258 |
| C4 | Happiness alongside GDP | WEF ; ADB |

## Proof photo: TODO `dzong` (shot 4): a Bhutanese dzong / valley landscape (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'sky', hero: { emoji: '💰', anim: 'shake' }, hero2: { emoji: '😊', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sky', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: 'CHAUTHE RAJA · 1970s', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KHUSHI > GDP!', at: 's2+0.6', y: 560, size: 96 } },
  3: { bg: 'sky', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'BHUTAN KA SAMVIDHAAN · 2008', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KHUSHI = SARKAAR KA LAKSHYA', at: 's2+0.3', y: 560, size: 58 } },
  4: { bg: 'sky', proof: { key: 'dzong', at: 0.3, len: 's2', label: 'ASLI · BHUTAN', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '📋', anim: 'pulse' }, list: { items: ['SEHAT · PADHAAI', 'SAMAY · SAMAAJ', 'PARYAAVARAN ...'], at: 's2', gap: 0.7, y: 380 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '⚖️', anim: 'bob' }, labels: [{ text: 'GDP BHI NAAPTA HAI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KHUSHI BHI TAULI JAATI!', at: 's2+0.3', y: 560, size: 66 } },
  6: { bg: 'sky', hero: { emoji: '🇧🇹', anim: 'pulse' }, labels: [{ text: 'DESH KAISA CHAL RAHA?', at: 0.2, until: 's2' }],
       stamp: { text: 'LOG KHUSH HAIN?', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"dzong": "proof_dzong.jpg"},
 avoid=["'Bhutan doesn't measure GDP'", "'happiest country in the world' claims", "dollar emojis"],
 verify_note="4th king's GNH>GDP (OECD, ADB, WEF); constitution 2008 (Wikipedia/Gulf News); GNH Index nine domains (OECD, OPHI); GDP still tracked (WEF).",
 caption="Zyaadatar desh taraqqi paison se naapte hain, par hamaara padosi Bhutan khushi bhi naapta hai! 🇧🇹😊\n\n1970s mein Bhutan ke chauthe raja Jigme Singye Wangchuck ne kaha: 'Gross National Happiness, GDP se zyaada zaroori hai.' 2008 ke samvidhaan mein yeh sarkaar ka lakshya bana. Bhutan baakaayda GNH Index survey karta hai: sehat, padhaai, samay, samaaj, paryaavaran! (Haan, GDP bhi naapta hai.)\n\nSources: OECD, Asian Development Bank, OPHI (Oxford), World Economic Forum.\n\nComment karo: tumhe sabse zyaada khushi kis cheez se milti hai? 👇",
 yt_title="Bhutan Paise Nahi, Khushi Bhi Naapta Hai! 🇧🇹 | Kya Baat Facts #Shorts",
 comment="Sabse zyaada khushi kisse? 👇",
 tags=["#KyaBaatFacts", "#AjeebDuniya", "#Bhutan", "#Happiness", "#GNH", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "DESH KI TARAKKI?", "stamp": "BHUTAN: KHUSHI SE!", "line": "Bhutan's Gross National Happiness", "badge": "AJEEB DUNIYA", "art_shift": 0},
 score_prompt="Serene, joyful Himalayan underscore: soft dramyen-like plucks, prayer-bell shimmer and gentle flute, a peaceful warm build, a bright smiling lift at the 'national happiness survey' reveal around 30 seconds, uplifting for the loop. No vocals.",
 hooks=[{"hi": "[excited] हमारा पड़ोसी भूटान, पैसे ही नहीं, ख़ुशी भी नापता है!", "en": "Bhutan measures happiness, not just money!", "card": ["DESH KI TARAKKI?", "BHUTAN: KHUSHI SE!"]},
        {"hi": "[amazed] एक देश के संविधान में, ख़ुशी सरकार का लक्ष्य है!", "en": "A country whose constitution aims for happiness!", "card": ["SAMVIDHAAN MEIN", "KHUSHI!"]}])
