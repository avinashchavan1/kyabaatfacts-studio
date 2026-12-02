import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R059", title="Rongte kyun khade hote hain?", category="Sharir Ka Sach",
 shots=[
  {"en": "Goosebumps aren't useless! Scientists found they're linked to hair growth!",
   "units": ["[excited] रोंगटे खड़े होना, बेकार नहीं है!", "[amazed] वैज्ञानिकों ने पाया, इसका रिश्ता बाल उगने से है!"],
   "card": [["RONGTE KYUN KHADE?", None], ["BAALON SE RISHTA!", "#FF4B3E"]]},
  {"en": "Next to every hair there's a tiny muscle. When you're cold or scared, a nerve signals it... the muscle tightens and the hair stands up!",
   "units": ["[curious] हर बाल के पास एक छोटी सी मांसपेशी होती है.", "[playfully] ठंड लगे या डर लगे, तो एक नस उसे सिग्नल देती है... मांसपेशी सिकुड़ती है, और बाल खड़ा!"],
   "cite": "NIH · Harvard"},
  {"en": "For furry animals this helps: fluffed-up fur traps warmth. But we have so little hair that it barely helps us.",
   "units": ["[curious] घने बालों वाले जानवरों के लिए ये काम का है... फूले हुए बाल गर्मी रोकते हैं.", "[playfully] पर हमारे बाल इतने कम हैं, कि हमें ख़ास फ़ायदा नहीं."],
   "cite": "Harvard Gazette"},
  {"en": "But in 2020, Harvard scientists found, in mice, that the same nerve and muscle also wake up the stem cells that grow new hair! Kya baat hai!",
   "units": ["[curious] पर दो हज़ार बीस में, हार्वर्ड के वैज्ञानिकों ने चूहों पे स्टडी में पाया...", "[amazed] कि वही नस और मांसपेशी, नए बाल उगाने वाले स्टेम सेल्स को भी जगाती हैं!", "क्या बात है!"],
   "cite": "Cell (2020) · Harvard · NIH", "reveal": True},
  {"en": "When the muscle was removed, the nerve lost its connection to those stem cells. So the goosebump team does two jobs!",
   "units": ["[serious] जब मांसपेशी हटाई गई, तो नस का उन स्टेम सेल्स से कनेक्शन टूट गया.", "[excited] यानी रोंगटे वाली टीम, दो काम करती है!"],
   "cite": "Harvard Stem Cell Institute"},
  {"en": "So next time you get goosebumps... remember, it's your hair's helper team at work!",
   "units": ["[playfully] तो अगली बार रोंगटे खड़े हों...", "[excited] याद रखना, तुम्हारे बालों की हेल्पर टीम काम पे है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Goosebumps happen when the arrector pili muscle at each hair contracts, triggered by sympathetic nerves (e.g. cold)", "ref": "NIH; Harvard", "sources": ["https://www.nih.gov/news-events/nih-research-matters/what-goosebumps-are", "https://news.harvard.edu/gazette/?p=309236"]},
  {"claim": "Goosebumps may help thick-furred animals keep warm; humans don't seem to benefit much", "ref": "Harvard Gazette", "sources": ["https://news.harvard.edu/gazette/?p=309236"]},
  {"claim": "A 2020 Cell study (Hsu lab, Harvard; in mice) found the sympathetic nerve, with the muscle, also activates hair follicle stem cells to regrow hair", "ref": "Cell (2020); Harvard; NIH", "sources": ["https://pubmed.ncbi.nlm.nih.gov/32679029/", "https://www.nih.gov/news-events/nih-research-matters/what-goosebumps-are"]},
  {"claim": "Removing the muscle caused the nerve connection to the stem cells to be lost", "ref": "Harvard Stem Cell Institute", "sources": ["https://www.hsci.harvard.edu/goosebumps-hair-follicle-stem-cells"]}],
 research="""# R059 · Rongte kyun khade hote hain? (Sharir Ka Sach)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Arrector pili + sympathetic nerve → hair stands (cold, fear) | https://www.nih.gov/news-events/nih-research-matters/what-goosebumps-are ; Harvard Gazette |
| C2 | Helps furry animals keep warm; little benefit to humans (framed as the usual explanation) | https://news.harvard.edu/gazette/?p=309236 |
| C3 | Shwartz et al., Cell 182(3), 2020: nerve + muscle form a niche activating hair follicle stem cells (MICE: said on screen and in narration) | https://pubmed.ncbi.nlm.nih.gov/32679029/ ; NIH |
| C4 | Muscle removed → nerve connection lost | https://www.hsci.harvard.edu/goosebumps-hair-follicle-stem-cells |

Skipped: "cure for baldness" (only a researchers' suggestion).

## Proof photo: TODO `bumps` (shot 2): close-up of goosebumps on skin (no face).
""",
 vis_js="""const VIS = {
  1: { bg: 'sky', hero: { emoji: '😨', anim: 'shake' }, hero2: { emoji: '💇', at: 's2', anim: 'bob' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🥶', anim: 'shake' }, labels: [{ text: 'HAR BAAL KE PAAS: MAANSPESHI', at: 0.2, until: 's2', fill: KB.Y }],
       proof: { key: 'bumps', at: 's2', len: 4.0, label: 'ASLI · RONGTE KHADE', credit: '', focus: [0.5, 0.5], zoom: 1.4 } },
  3: { bg: 'sky', hero: { emoji: '🐈', anim: 'bob' }, labels: [{ text: 'FOOLE BAAL = GARMI', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🧍', at: 's2', anim: 'bob' }, stamp: { text: 'HUMEIN KHAAS FAAYDA NAHI', at: 's2+0.3', y: 560, size: 64 } },
  4: { bg: 'sky', hero: { emoji: '🐭', anim: 'bob' }, labels: [{ text: 'HARVARD · 2020 · CHUHON PE STUDY', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🌱', at: 's2', anim: 'pulse' }, stamp: { text: 'NAYE BAAL UGAANE MEIN MADAD!', at: 's2+0.3', y: 560, size: 60 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🔌', anim: 'shake' }, labels: [{ text: 'MAANSPESHI HATAAI...', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'EK TEAM, DO KAAM!', at: 's2+0.3', y: 560, size: 80 } },
  6: { bg: 'sky', hero: { emoji: '💪', anim: 'pulse' }, labels: [{ text: 'AGLI BAAR RONGTE KHADE HON...', at: 0.2, until: 's2' }],
       stamp: { text: 'HELPER TEAM ON DUTY!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"bumps": "proof_bumps.jpg"},
 avoid=["baldness cure claims", "presenting the mouse study as proven in humans"],
 verify_note="Arrector pili + sympathetic nerve (NIH, Harvard); fur-warmth framing (Harvard Gazette); 2020 Cell mouse study: nerve+muscle activate follicle stem cells; muscle removal → nerve lost (PubMed, HSCI).",
 caption="Rongte khade hona bekaar nahi hai! Iska rishta baal ugne se hai 😨💇\n\nHar baal ke paas ek chhoti maanspeshi hoti hai. Thand ya darr mein ek nas use signal deti hai aur baal khada ho jaata hai. Ghane baalon wale jaanwaron ko isse garmi milti hai, humein khaas nahi. Par 2020 mein Harvard ki chuhon par study mein paaya gaya ki wahi nas aur maanspeshi naye baal ugaane wale stem cells ko bhi jagaati hain!\n\nSources: Cell (2020), Harvard, NIH.\n\nComment karo: tumhare rongte kis gaane pe khade hote hain? 👇",
 yt_title="Rongte Kyun Khade Hote Hain? Baalon Se Rishta! 😨 | Kya Baat Facts #Shorts",
 comment="Kis gaane pe rongte khade hote hain? 👇",
 tags=["#KyaBaatFacts", "#SharirKaSach", "#Goosebumps", "#Body", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "RONGTE KYUN KHADE?", "stamp": "BAALON SE RISHTA!", "line": "What goosebumps are for", "badge": "SHARIR KA SACH", "art_shift": 0},
 score_prompt="Shivery, intriguing body-science underscore: tremolo strings and icy chimes for the cold-and-fear setup, a curious pulse, a warm surprising lift at the 'stem cells that grow hair' reveal around 30 seconds, light and fun for the loop. No vocals.",
 hooks=[{"hi": "[excited] रोंगटे खड़े होना बेकार नहीं है! इसका रिश्ता बाल उगने से है!", "en": "Goosebumps are linked to hair growth!", "card": ["RONGTE KYUN KHADE?", "BAALON SE RISHTA!"]},
        {"hi": "[curious] रोंगटे खड़े होते ही, असल में क्या होता है?", "en": "What actually happens when you get goosebumps?", "card": ["RONGTE KHADE?", "ANDAR KYA HOTA HAI!"]}])
