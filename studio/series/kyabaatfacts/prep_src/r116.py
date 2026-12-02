import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R116", title="Shave karne se baal ghane aate hain?", category="Myth or Fact?", kind="M",
 shots=[
  {"en": "Shaving makes hair grow back thicker? No! It's a myth, and science checked it almost 100 years ago.",
   "units": ["[excited] शेव करने से बाल घने आते हैं? नहीं! ये मिथक है.", "[curious] और विज्ञान ने ये, लगभग सौ साल पहले ही जाँच लिया था!"],
   "card": [["SHAVE SE BAAL", None], ["GHANE? MYTH!", "#FF4B3E"]]},
  {"en": "In 1928, scientist Mildred Trotter studied shaving and found it doesn't change hair's colour, texture, or how fast it grows.",
   "units": ["[curious] उन्नीस सौ अट्ठाईस में, वैज्ञानिक मिल्ड्रेड ट्रॉटर ने शेविंग पर रिसर्च की.", "[excited] नतीजा: शेव से बालों का रंग, बनावट, या बढ़ने की रफ़्तार, कुछ नहीं बदलता!"],
   "cite": "Which? · UT Austin Think Twice"},
  {"en": "Later research in the Journal of Investigative Dermatology confirmed it.",
   "units": ["[curious] बाद में, एक बड़े त्वचा-विज्ञान जर्नल की रिसर्च ने, यही बात पक्की की."],
   "cite": "UT Austin Think Twice"},
  {"en": "So why does it feel thicker? A razor cuts the hair straight, leaving a blunt tip instead of a soft, thin one. So it feels rough and looks darker! Kya baat hai!",
   "units": ["[curious] तो फिर घने क्यों लगते हैं? रेज़र बाल को सीधा काटता है...", "[amazed] पतली नोक की जगह, मोटा कटा सिरा बचता है. इसलिए चुभता है, और गहरा दिखता है!", "क्या बात है!"],
   "cite": "Cleveland Clinic · Healthline", "reveal": True},
  {"en": "And a razor only cuts the hair above the skin. The root, the follicle that makes the hair, isn't touched at all.",
   "units": ["[curious] और रेज़र, सिर्फ़ चमड़ी के ऊपर का बाल काटता है.", "[serious] बाल बनाने वाली जड़, यानी फ़ॉलिकल, को छूता तक नहीं!"],
   "cite": "Healthline · Cleveland Clinic"},
  {"en": "So shaving doesn't make hair thicker... it just changes the tip!",
   "units": ["[playfully] तो शेव से बाल घने नहीं होते...", "[excited] बस उनकी नोक बदल जाती है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Mildred Trotter's 1928 study found shaving doesn't affect hair colour, texture or growth rate", "ref": "Which?; UT Austin Think Twice", "sources": ["https://www.which.co.uk/news/article/does-shaving-make-your-hair-grow-back-faster-aJdjk0U2FNj9", "https://sites.utexas.edu/think-twice/does-shaving-make-hair-grow-back-thicker-and-darker/"]},
  {"claim": "Later work in the Journal of Investigative Dermatology reaffirmed it", "ref": "UT Austin Think Twice", "sources": ["https://sites.utexas.edu/think-twice/does-shaving-make-hair-grow-back-thicker-and-darker/"]},
  {"claim": "Shaved hair has a blunt tip, which feels coarser and can look darker/thicker", "ref": "Cleveland Clinic; Healthline", "sources": ["https://health.clevelandclinic.org/does-shaving-make-hair-thicker/", "https://www.healthline.com/health/does-shaving-make-hair-thicker"]},
  {"claim": "Shaving cuts only the shaft; the follicle below the skin is unaffected", "ref": "Healthline; Cleveland Clinic", "sources": ["https://www.healthline.com/health/does-shaving-make-hair-thicker", "https://health.clevelandclinic.org/does-shaving-make-hair-thicker/"]}],
 research="""# R116 · Shave karne se baal ghane aate hain? (Myth or Fact?)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Trotter 1928: no effect on colour/texture/rate | Which? ; UT Austin Think Twice |
| C2 | Reaffirmed in J Invest Dermatol | UT Austin |
| C3 | Blunt tip illusion | https://health.clevelandclinic.org/does-shaving-make-hair-thicker/ ; Healthline |
| C4 | Follicle untouched | Healthline ; Cleveland Clinic |

## Proof photo: none (close-ups of shaving show people); drawn art.
""",
 vis_js="""function r116Hair(c, u, at, blunt) {
  const q = kbPop(u, at); if (q <= 0) return;
  c.save(); c.translate(540, 1000); c.scale(q, q);
  c.fillStyle = '#F2C9A0'; c.strokeStyle = KB.INK; c.lineWidth = 8;
  c.beginPath(); c.rect(-260, 40, 520, 120); c.fill(); c.stroke();
  for (const x of [-150, 0, 150]) {
    c.fillStyle = '#3A2A1E'; c.beginPath();
    if (blunt) { c.rect(x - 14, -40, 28, 80); } else { c.moveTo(x - 14, 40); c.quadraticCurveTo(x - 8, -120, x + 6, -230); c.quadraticCurveTo(x + 4, -110, x + 14, 40); c.closePath(); }
    c.fill();
    c.fillStyle = '#8B5A3C'; c.beginPath(); c.ellipse(x, 120, 22, 34, 0, 0, 7); c.fill();
  }
  c.restore();
}
const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🪒', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '🔬', anim: 'bob' }, labels: [{ text: 'MILDRED TROTTER · 1928', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['RANG: SAME', 'BANAWAT: SAME', 'RAFTAAR: SAME'], at: 's2+0.3', y: 400 } },
  3: { bg: 'yellow', hero: { emoji: '📖', anim: 'bob' }, labels: [{ text: 'BAAD KI RESEARCH BHI', at: 0.2, until: 1.3, fill: KB.Y }], stamp: { text: 'PAKKA!', at: 1.4, y: 560, size: 110 } },
  4: { bg: 'yellow', draw: (c, u, t, sh) => r116Hair(c, u, 0.1, u > kbT('s2', sh)), labels: [{ text: 'PATLI NOK...', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'MOTA KATA SIRA!', at: 's2+0.3', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🌱', anim: 'bob' }, labels: [{ text: 'RAZOR = SIRF UPAR', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'JAD KO CHHUA TAK NAHI', at: 's2+0.3', y: 560, size: 66 } },
  6: { bg: 'yellow', hero: { emoji: '🪒', anim: 'bob' }, labels: [{ text: 'GHANE? NAHI', at: 0.2, until: 's2' }],
       stamp: { text: 'BAS NOK BADLI!', at: 's2+0.3', size: 84 } },
  7: { cta: true },
};""",
 photos={}, avoid=["claims about waxing or laser"],
 verify_note="Trotter 1928, J Invest Dermatol reaffirmation, blunt tip, follicle untouched (Which?, UT Austin, Cleveland Clinic, Healthline).",
 caption="Shave karne se baal ghane aate hain? Nahi! Yeh myth hai 🪒\n\n1928 mein vaigyanik Mildred Trotter ne research ki: shave se baalon ka rang, banaawat ya badhne ki raftaar kuch nahi badalta. Razor baal ko seedha kaatta hai, toh patli nok ki jagah mota kata sira bachta hai. Isliye chubhta hai aur gehra dikhta hai! Aur jad (follicle) ko razor chhoota tak nahi.\n\nSources: Which?, UT Austin Think Twice, Cleveland Clinic, Healthline.\n\nComment karo: tumne bhi yeh myth suna tha? 👇",
 yt_title="Shave Se Baal Ghane Aate Hain? 🪒 Myth Busted | Kya Baat Facts #Shorts",
 comment="Yeh myth suna tha? 👇",
 tags=["#KyaBaatFacts", "#MythOrFact", "#Shaving", "#Hair", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SHAVE SE BAAL", "stamp": "GHANE? MYTH!", "line": "What science found in 1928", "badge": "MYTH OR FACT?", "art_shift": 0},
 score_prompt="Cheeky, bouncy underscore: plucky pizzicato, snappy finger-snaps and a light funky bass, playful suspicion under the myth, a bright 'aha' lift at the 'blunt tip' reveal around 28 seconds, confident and fun for the loop. No vocals.",
 hooks=[{"hi": "[excited] शेव करने से बाल घने आते हैं? नहीं! ये मिथक है.", "en": "Shaving doesn't make hair thicker!", "card": ["SHAVE SE BAAL", "GHANE? MYTH!"]},
        {"hi": "[curious] शेव के बाद बाल चुभते क्यों हैं? वजह बहुत सिंपल है!", "en": "Why does shaved hair feel rough?", "card": ["SHAVE KE BAAD", "BAAL CHUBHTE KYUN?"]}])
