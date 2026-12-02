import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R077", title="Paani mein ungliyan sikud kyun jaati hain?", category="Sharir Ka Sach",
 shots=[
  {"en": "Fingers wrinkling in water isn't because they soak up water... your brain does it!",
   "units": ["[excited] पानी में उंगलियाँ सिकुड़ना, पानी सोखने से नहीं होता...", "[amazed] ये तुम्हारा दिमाग़ करवाता है!"],
   "card": [["UNGLIYAAN KYUN SIKUDTI?", None], ["DIMAAG KARWAATA HAI!", "#FF4B3E"]]},
  {"en": "It's an active process: your nervous system tightens the tiny blood vessels under the skin of your fingertips.",
   "units": ["[curious] ये एक ऐक्टिव प्रोसेस है.", "[serious] तुम्हारा नर्वस सिस्टम, उंगलियों की खाल के नीचे की छोटी ख़ून की नसों को सिकोड़ देता है."],
   "cite": "Newcastle University · Nature News"},
  {"en": "The proof? When the nerves to a finger are damaged, it doesn't wrinkle at all! Doctors have known this since the 1930s.",
   "units": ["[curious] सबूत? जिस उंगली की नस कट जाए, वो सिकुड़ती ही नहीं!", "[amazed] डॉक्टर ये बात, उन्नीस सौ तीस के दशक से जानते हैं!"],
   "cite": "Smithsonian · Nature News"},
  {"en": "But why? One idea: wrinkles work like tyre treads, for a better grip on wet things. In a 2013 study, people moved wet marbles faster with wrinkled fingers! Kya baat hai!",
   "units": ["[curious] पर क्यों? एक आइडिया: झुर्रियाँ, टायर की धारियों जैसी हैं... गीली चीज़ें पकड़ने के लिए.", "[amazed] दो हज़ार तेरह की एक स्टडी में, लोगों ने सिकुड़ी उंगलियों से गीले कंचे तेज़ी से उठाए!", "क्या बात है!"],
   "cite": "Newcastle University (Kareklas et al., 2013)", "reveal": True},
  {"en": "But be honest: a 2014 study found no such benefit. So the grip idea is still just a hypothesis!",
   "units": ["[serious] पर सच्चाई: दो हज़ार चौदह की एक स्टडी में, ऐसा कोई फ़ायदा नहीं मिला.", "[playfully] तो ग्रिप वाली बात, अभी बस एक अंदाज़ा है!"],
   "cite": "PLoS One (2014) · Smithsonian"},
  {"en": "So next time your fingers wrinkle in the bath... remember, that's your brain at work!",
   "units": ["[playfully] तो अगली बार नहाते वक़्त उंगलियाँ सिकुड़ें...", "[excited] याद रखना, ये तुम्हारे दिमाग़ का काम है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Water-induced finger wrinkling is an active process: the autonomic nervous system constricts blood vessels below the skin", "ref": "Newcastle University; Nature News", "sources": ["https://www.ncl.ac.uk/press/articles/archive/2013/01/getagrip-whywegetwrinklyfingersandtoes.html", "https://www.nature.com/articles/nature.2013.12175"]},
  {"claim": "Fingers with damaged/severed nerves do not wrinkle; known since the 1930s", "ref": "Smithsonian; Nature News", "sources": ["https://www.smithsonianmag.com/smithsonian-institution/ask-smithsonian-why-do-we-get-prune-fingers-180956024/", "https://www.nature.com/articles/nature.2013.12175"]},
  {"claim": "Kareklas et al. (2013): participants moved wet marbles faster with wrinkled fingers (no difference for dry objects)", "ref": "Newcastle University (Kareklas et al., 2013)", "sources": ["https://www.ncl.ac.uk/press/articles/archive/2013/01/getagrip-whywegetwrinklyfingersandtoes.html"]},
  {"claim": "A 2014 PLoS One study found wrinkling did not improve handling of wet objects; the grip benefit is unresolved", "ref": "PLoS One (2014); Smithsonian", "sources": ["https://pubmed.ncbi.nlm.nih.gov/24416318/", "https://www.smithsonianmag.com/smithsonian-institution/ask-smithsonian-why-do-we-get-prune-fingers-180956024/"]}],
 research="""# R077 · Paani mein ungliyan sikud kyun jaati hain? (Sharir Ka Sach)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Autonomic vasoconstriction (active) | https://www.ncl.ac.uk/press/articles/archive/2013/01/getagrip-whywegetwrinklyfingersandtoes.html ; https://www.nature.com/articles/nature.2013.12175 |
| C2 | Nerve damage → no wrinkling; known since the 1930s | Smithsonian ; Nature News |
| C3 | Kareklas 2013 (Biol. Lett.): wet marbles faster | Newcastle |
| C4 | 2014 PLoS One: no benefit → hypothesis | https://pubmed.ncbi.nlm.nih.gov/24416318/ ; Smithsonian |

Plan note honoured: the grip theory is presented as a hypothesis, with the failed replication.
## Proof photo: TODO `fingers` (shot 2): close-up of wrinkled fingertips (no face).
""",
 vis_js="""const VIS = {
  1: { bg: 'sea', hero: { emoji: '🖐️', anim: 'bob' }, hero2: { emoji: '🧠', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sea', hero: { emoji: '🩸', anim: 'pulse' }, labels: [{ text: 'NERVOUS SYSTEM KA KAAM', at: 0.2, until: 's2', fill: KB.Y }],
       proof: { key: 'fingers', at: 's2', len: 4.0, label: 'ASLI · SIKUDI UNGLIYAAN', credit: '', focus: [0.5, 0.5], zoom: 1.4 } },
  3: { bg: 'sea', hero: { emoji: '✂️', anim: 'shake' }, labels: [{ text: 'NAS KATI = NO JHURRIYAAN', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1930s SE PATA HAI!', at: 's2+0.3', y: 560, size: 78 } },
  4: { bg: 'sea', hero: { emoji: '🛞', anim: 'pulse' }, labels: [{ text: 'TYRE KI DHAARIYON JAISI?', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🔮', at: 's2', anim: 'bob' }, stamp: { text: 'GEELE KANCHE TEZ!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🤔', anim: 'shake' }, labels: [{ text: '2014: KOI FAAYDA NAHI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ABHI BAS ANDAAZA!', at: 's2+0.3', y: 560, size: 80 } },
  6: { bg: 'sea', hero: { emoji: '🛁', anim: 'bob' }, labels: [{ text: 'NAHAATE WAQT SIKUDI UNGLIYAAN...', at: 0.2, until: 's2' }],
       stamp: { text: 'DIMAAG KA KAAM!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"fingers": "proof_fingers.jpg"},
 avoid=["stating the grip theory as fact", "'skin absorbs water' as the cause"],
 verify_note="Active vasoconstriction, nerve-damage evidence (Newcastle, Nature, Smithsonian); 2013 grip study vs 2014 null result (Newcastle, PLoS One) → hypothesis.",
 caption="Paani mein ungliyan paani sokhne se nahi sikudtin, yeh tumhara dimaag karwaata hai! 🖐️🧠\n\nNervous system ungliyon ki khaal ke neeche ki chhoti nason ko sikod deta hai. Saboot? Jis ungli ki nas kat jaaye, woh sikudti hi nahi (1930s se pata hai)! Kyun? Ek idea: tyre ki dhaariyon jaisi grip. 2013 ki study mein log geele kanche tezi se uthaa paaye, par 2014 ki study mein koi faayda nahi mila. Toh yeh abhi bas andaaza hai!\n\nSources: Newcastle University, Nature, Smithsonian, PLoS One.\n\nComment karo: tum kitni der nahaate ho? 😄👇",
 yt_title="Paani Mein Ungliyan Kyun Sikudti Hain? Dimaag Ka Kaam! 🖐️ | Kya Baat Facts #Shorts",
 comment="Kitni der nahaate ho? 👇",
 tags=["#KyaBaatFacts", "#SharirKaSach", "#Body", "#Science", "#Brain", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "UNGLIYAAN KYUN SIKUDTI?", "stamp": "DIMAAG KARWAATA HAI!", "line": "Why fingers wrinkle in water", "badge": "SHARIR KA SACH", "art_shift": 0},
 score_prompt="Splashy, curious body-science underscore: watery plucks, drip-like percussion and soft bubbly synths, an investigative pulse, a bright 'aha' lift at the 'wet marbles faster' reveal around 30 seconds, then a thoughtful beat for the honest twist and playful for the loop. No vocals.",
 hooks=[{"hi": "[excited] पानी में उंगलियाँ सिकुड़ना, पानी सोखने से नहीं होता... दिमाग़ करवाता है!", "en": "Wrinkly fingers are your brain's doing!", "card": ["UNGLIYAAN KYUN SIKUDTI?", "DIMAAG KARWAATA HAI!"]},
        {"hi": "[curious] नस कटी उंगली, पानी में सिकुड़ती ही नहीं!", "en": "A finger with a cut nerve doesn't wrinkle!", "card": ["NAS KATI UNGLI", "SIKUDTI HI NAHI!"]}])
