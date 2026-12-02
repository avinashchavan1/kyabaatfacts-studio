import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R131", title="Chewing gum 7 saal pet mein rehti hai?", category="Myth or Fact?", kind="M",
 shots=[
  {"en": "Swallowed chewing gum stays in your stomach for 7 years? No! It's a myth.",
   "units": ["[excited] निगली हुई च्युइंग गम, सात साल पेट में रहती है? नहीं! ये मिथक है."],
   "card": [["CHEWING GUM", None], ["7 SAAL PET MEIN? MYTH!", "#FF4B3E"]]},
  {"en": "Here's the truth: the gum base really can't be digested. Your body can't break it down.",
   "units": ["[curious] सच ये है: गम का बेस, सच में पचता नहीं.", "[curious] शरीर उसे तोड़ नहीं पाता."],
   "cite": "Cleveland Clinic · Healthline"},
  {"en": "But not digesting doesn't mean staying! Gum simply travels the same path as food.",
   "units": ["[playfully] पर ना पचने का मतलब, अटक जाना नहीं!", "[excited] गम, बस खाने के रास्ते पर ही आगे बढ़ती है."],
   "cite": "Duke Health · Mayo Clinic"},
  {"en": "Usually, it comes out within a few days, just like other things your body can't digest! Kya baat hai!",
   "units": ["[curious] आमतौर पर, कुछ ही दिनों में बाहर निकल जाती है...", "[amazed] बाक़ी न पचने वाली चीज़ों की तरह!", "क्या बात है!"],
   "cite": "Healthline · McGill OSS", "reveal": True},
  {"en": "One caution: swallowing a lot of gum often, especially for small children, can rarely cause a blockage. So it's better to spit it out.",
   "units": ["[serious] एक सावधानी: बहुत सारी गम बार-बार निगलना, ख़ासकर छोटे बच्चों के लिए, कभी-कभी रुकावट कर सकता है.", "[curious] तो थूक देना ही बेहतर!"],
   "cite": "McGill OSS · KidsHealth"},
  {"en": "So one swallowed gum won't stay for 7 years... it'll leave in a few days!",
   "units": ["[playfully] तो एक निगली हुई गम, सात साल नहीं रुकती...", "[excited] कुछ दिनों में विदा हो जाती है!"]},
  {"cta": True}],
 claims=[
  {"claim": "The seven-year claim is folklore", "ref": "Mayo Clinic; Scientific American", "sources": ["https://newsnetwork.mayoclinic.org/?p=214461", "https://www.scientificamerican.com/article/fact-or-fiction-chewing-gum-takes-seven-years-to-digest/"]},
  {"claim": "Gum base is indigestible", "ref": "Cleveland Clinic; Healthline", "sources": ["https://health.clevelandclinic.org/what-happens-when-you-swallow-gum/", "https://healthline.com/health/how-long-does-gum-take-to-digest"]},
  {"claim": "It travels through the gut like food and is excreted, usually within a few days", "ref": "Duke Health; Healthline; McGill OSS", "sources": ["https://www.dukehealth.org/blog/myth-or-fact-it-takes-seven-years-digest-chewing-gum", "https://healthline.com/health/how-long-does-gum-take-to-digest", "https://www.mcgill.ca/oss/node/7987"]},
  {"claim": "Swallowing large amounts regularly can rarely cause blockages, especially in children", "ref": "McGill OSS; KidsHealth", "sources": ["https://www.mcgill.ca/oss/node/7987", "https://kidshealth.org/en/parents/swallowed-gum.html"]}],
 research="""# R131 · Chewing gum 7 saal pet mein rehti hai? (Myth or Fact?)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | 7 years = folklore | Mayo Clinic News Network ; Scientific American |
| C2 | Gum base indigestible | Cleveland Clinic ; Healthline |
| C3 | Passes like food, within days | Duke Health ; Healthline ; McGill OSS |
| C4 | Large amounts → rare blockage, children | McGill OSS ; KidsHealth |

## Proof photo: none; drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🫧', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '🍬', anim: 'bob' }, labels: [{ text: 'GUM BASE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'PACHTA NAHI!', at: 's2+0.3', y: 560, size: 100 } },
  3: { bg: 'yellow', hero: { emoji: '🍽️', anim: 'shake' }, labels: [{ text: 'NA PACHNA ≠ ATAKNA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KHAANE KA RAASTA', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'yellow', hero: { emoji: '⏳', anim: 'pulse' }, big: { text: '7 SAAL ✗', at: 0.3, until: 's2', y: 560, size: 120, col: KB.RED, stroke: 10 },
       stamp: { text: 'KUCH HI DIN!', at: 's2+0.2', y: 560, size: 100 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🧒', anim: 'bob' }, labels: [{ text: 'BAHUT SAARI, BAAR-BAAR?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'THOOK DO!', at: 's2+0.3', y: 560, size: 110 } },
  6: { bg: 'yellow', hero: { emoji: '🫧', anim: 'bob' }, labels: [{ text: '7 SAAL? NAHI', at: 0.2, until: 's2' }],
       stamp: { text: 'KUCH DIN MEIN VIDAA!', at: 's2+0.3', size: 76 } },
  7: { cta: true },
};""",
 photos={}, avoid=["'perfectly safe to swallow lots'"],
 verify_note="7-year folklore, indigestible base, passes in days, rare blockage with large amounts in children (Mayo, SciAm, Cleveland Clinic, Healthline, Duke, McGill, KidsHealth).",
 caption="Nigli hui chewing gum 7 saal pet mein rehti hai? Nahi! Yeh myth hai 🫧\n\nSach: gum ka base sach mein pachta nahi. Par na pachne ka matlab atak jaana nahi! Gum khaane ke raaste par hi aage badhti hai aur aamtaur par kuch hi dinon mein bahar nikal jaati hai. Par bahut saari gum baar-baar nigalna, khaaskar chhote bachchon ke liye, kabhi-kabhi rukaavat kar sakta hai. Thook dena hi behtar!\n\nSources: Mayo Clinic, Cleveland Clinic, Duke Health, Healthline, McGill OSS, KidsHealth.\n\nComment karo: bachpan mein yeh suna tha? 👇",
 yt_title="Chewing Gum 7 Saal Pet Mein? 🫧 Myth Busted | Kya Baat Facts #Shorts",
 comment="Bachpan mein suna tha? 👇",
 tags=["#KyaBaatFacts", "#MythOrFact", "#ChewingGum", "#Health", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "CHEWING GUM", "stamp": "7 SAAL PET MEIN? MYTH!", "line": "What really happens", "badge": "MYTH OR FACT?", "art_shift": 0},
 score_prompt="Bubblegum-pop underscore: bouncy synth plucks, stretchy rubber-band sound effects and a playful bass line, cheeky suspense under the myth, a bright popping lift at the 'out in a few days' reveal around 22 seconds, sugary and fun for the loop. No vocals.",
 hooks=[{"hi": "[excited] निगली हुई च्युइंग गम, सात साल पेट में रहती है? नहीं!", "en": "Swallowed gum doesn't stay 7 years!", "card": ["CHEWING GUM", "7 SAAL PET MEIN? MYTH!"]},
        {"hi": "[curious] च्युइंग गम पचती नहीं, फिर भी पेट में नहीं रुकती! कैसे?", "en": "Gum isn't digested, yet it doesn't stay. How?", "card": ["GUM PACHTI NAHI", "PHIR BHI NIKALTI HAI!"]}])
