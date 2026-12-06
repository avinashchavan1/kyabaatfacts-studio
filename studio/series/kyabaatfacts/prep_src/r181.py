import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R181", title="Bread toast karne par brown kyun hoti hai?", category="Aisa Kyun?",
 shots=[
  {"en": "Toast turning brown isn't just burning, it's a chemical reaction! And that same reaction makes it so tasty.",
   "units": ["[excited] टोस्ट का भूरा होना, सिर्फ़ जलना नहीं, एक केमिकल रिएक्शन है!", "[amazed] और यही रिएक्शन, उसे इतना टेस्टी बनाता है!"],
   "card": [["TOAST BROWN KYUN?", None], ["EK CHEMICAL REACTION!", "#FF4B3E"]]},
  {"en": "Bread has tiny protein building blocks, called amino acids, and sugars. When the toaster's heat dries the surface and makes it very hot...",
   "units": ["[curious] ब्रेड में होते हैं, प्रोटीन के छोटे टुकड़े, यानी अमीनो एसिड, और शक्कर.", "[curious] जब टोस्टर की गर्मी से, ब्रेड की सतह सूखकर, बहुत गर्म हो जाती है..."],
   "cite": "Wikipedia (Maillard reaction · Toast)"},
  {"en": "...the two join up and make new brown compounds! It's called the Maillard reaction, and it creates hundreds of new flavours and smells! Kya baat hai!",
   "units": ["[excited] तो ये दोनों मिलकर, नए भूरे कंपाउंड बनाते हैं!", "[amazed] इसे कहते हैं, मायार्ड रिएक्शन, और इससे सैकड़ों नए स्वाद और ख़ुशबू बनती हैं!", "क्या बात है!"],
   "cite": "Wikipedia · Chemistry World", "reveal": True},
  {"en": "It's named after French chemist Louis Camille Maillard, who described it in 1912. The same reaction browns bread crusts, biscuits and roasted peanuts!",
   "units": ["[curious] ये नाम है, फ़्रांस के केमिस्ट, लुई कैमिल मायार्ड पर, जिन्होंने इसे उन्नीस सौ बारह में बताया.", "[impressed] यही रिएक्शन, ब्रेड की पपड़ी, बिस्किट, और भुनी मूंगफली को भी, भूरा और टेस्टी बनाता है!"],
   "cite": "Wikipedia · Science Focus"},
  {"en": "It runs fast at about 140 to 165 degrees Celsius. That's why boiled bread never turns brown: boiling water can't get much hotter than 100 degrees!",
   "units": ["[curious] ये तेज़ी से होता है, करीब एक सौ चालीस से एक सौ पैंसठ डिग्री पर.", "[surprised] इसलिए उबली हुई चीज़ें, भूरी नहीं होतीं: उबलता पानी, सौ डिग्री से ज़्यादा गर्म होता ही नहीं!"],
   "cite": "Wikipedia · Science Focus"},
  {"en": "But don't make it too dark: darker toast has more of a chemical called acrylamide. The UK's Food Standards Agency says: aim for golden!",
   "units": ["[serious] पर टोस्ट को ज़्यादा काला मत करना: जितना गहरा, उतना ज़्यादा एक्रिलामाइड नाम का केमिकल.", "[gently] ब्रिटेन की फ़ूड स्टैंडर्ड्स एजेंसी कहती है: सुनहरा रंग, काफ़ी है!"],
   "cite": "Wikipedia (Toast) · UK Food Standards Agency"},
  {"en": "So next time your toast turns brown... remember, it's not burning, it's the Maillard reaction!",
   "units": ["[playfully] तो अगली बार टोस्ट भूरा हो...", "[excited] समझ जाना, ये जलना नहीं, मायार्ड रिएक्शन है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Toast browns because of the Maillard reaction between amino acids and reducing sugars, forming melanoidins and hundreds of flavour compounds", "ref": "Wikipedia (Maillard reaction; Toast); Chemistry World", "sources": ["https://en.wikipedia.org/wiki/Maillard_reaction", "https://en.wikipedia.org/wiki/Toast_(food)", "https://www.chemistryworld.com/features/the-marvellous-maillard-reaction/3009723.article"]},
  {"claim": "Named after French chemist Louis Camille Maillard, who described it in 1912; it also browns bread crusts, biscuits and roasted peanuts", "ref": "Wikipedia (Maillard reaction); Science Focus", "sources": ["https://en.wikipedia.org/wiki/Maillard_reaction", "https://www.sciencefocus.com/science/what-is-the-maillard-reaction"]},
  {"claim": "The reaction proceeds rapidly from about 140 to 165 C; boiled/steamed food does not brown because water stays near 100 C", "ref": "Wikipedia (Maillard reaction); Science Focus", "sources": ["https://en.wikipedia.org/wiki/Maillard_reaction", "https://www.sciencefocus.com/science/what-is-the-maillard-reaction"]},
  {"claim": "Darker toast has more acrylamide; the UK Food Standards Agency advises aiming for a golden yellow colour or lighter (human cancer risk not proven)", "ref": "Wikipedia (Toast); UK Food Standards Agency", "sources": ["https://en.wikipedia.org/wiki/Toast_(food)", "https://www.food.gov.uk/safety-hygiene/acrylamide"]}],
 research="""# R181 · Bread toast karne par brown kyun hoti hai? (Aisa Kyun?)

Researched 4 Dec 2026. Network note: only Wikipedia was readable by curl here; Chemistry World, Science Focus and the FSA page are "snippet only".

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Maillard reaction: amino acids + reducing sugars → melanoidins; hundreds of flavour compounds; toast browning is Maillard | Wikipedia "Maillard reaction" ; Wikipedia "Toast (food)" ; Chemistry World | Wikipedia pages read; CW snippet only |
| C2 | Louis Camille Maillard, 1912; bread crust, biscuits, roasted peanuts | Wikipedia "Maillard reaction" ; Science Focus | Wikipedia page read; SF snippet only |
| C3 | Fast at ~140-165 C; boiled food doesn't brown (water ~100 C) | Wikipedia ("proceeds rapidly from around 140 to 165 C") ; Science Focus ("noticeable above about 120 C ... boiled or steamed food doesn't") | Wikipedia page read; SF snippet only |
| C4 | Darker toast = more acrylamide; FSA "aim for golden yellow or lighter"; human cancer link not proven | Wikipedia "Toast (food)" (Carcinogens section) ; UK FSA acrylamide page | Wikipedia page read; FSA snippet only |

Framing: the acrylamide line is a gentle "safe side" tip, not a cancer claim (Wikipedia: epidemiology as of 2019 suggests increased cancer risk unlikely). Caramelisation (a separate sugar-only browning) not mentioned to keep it simple; narration says "not just burning".
Skipped: Jean-Marie Lehn quote, 155-190 C toasting range (single source), coffee/chocolate (not in the pages read).
## Proof photos: see script.json → media (toast slices, brioche crust, Indian toast). No brands, no people.
""",
 vis_js="""const VIS = {
  1: { bg: 'kitchen', hero: { emoji: '🍞', anim: 'shake' }, hero2: { emoji: '😋', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'kitchen', hero: ['🧬', '➕', '🍬'], hero2: { emoji: '🔥', at: 's2', anim: 'shake' }, labels: [{ text: 'AMINO ACID + SHAKKAR', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SATAH: BAHUT GARAM!', at: 's2+0.3', y: 560, size: 74 } },
  3: { bg: 'kitchen', proof: { key: 'toast', at: 0.3, len: 's2', label: 'ASLI · TOAST KA BHOORA RANG', credit: 'Rainer Z ... · Wikimedia · CC BY-SA 3.0', focus: [0.6, 0.5], zoom: 1.25, notes: [{ x: 0.3, y: 0.5, r: 0.13, at: 0.9, text: 'PEHLE', tx: 0.3, ty: 0.9 }, { x: 0.67, y: 0.45, r: 0.13, at: 1.8, text: 'TOAST KE BAAD', tx: 0.7, ty: 0.9 }] },
       hero: { emoji: '🍞', anim: 'bob' }, stamp: { text: 'MAILLARD REACTION!', at: 's2+0.1', y: 560, size: 80 }, kya: 's3' },
  4: { bg: 'kitchen', proof: { key: 'crust', at: 's2', len: 4.2, label: 'ASLI · BREAD KI PAPDI', credit: 'FranHogan · Wikimedia · CC BY-SA 4.0', focus: [0.4, 0.3], zoom: 1.35, notes: [{ x: 0.4, y: 0.2, r: 0.16, at: 1.2, text: 'BHOORI PAPDI = MAILLARD', tx: 0.6, ty: 0.88 }] },
       hero: { emoji: '🧪', anim: 'bob' }, labels: [{ text: 'LOUIS CAMILLE MAILLARD · 1912', at: 0.2, until: 's2', fill: KB.Y }] },
  5: { bg: 'kitchen', hero: { emoji: '🌡️', anim: 'pulse' }, hero2: { emoji: '♨️', at: 's2', anim: 'bob' }, big: { text: '140-165°C', at: 0.6, until: 's2', y: 560, size: 104, col: KB.W },
       stamp: { text: 'PAANI: SIRF 100°C!', at: 's2+0.4', y: 560, size: 84 } },
  6: { bg: 'kitchen', hero: { emoji: '⚠️', anim: 'pulse' }, hero2: { emoji: '🥇', at: 's2', anim: 'bob' }, labels: [{ text: 'ZYAADA KAALA = ZYAADA ACRYLAMIDE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SUNEHRA KAAFI HAI!', at: 's2+0.3', y: 560, size: 82 } },
  7: { bg: 'kitchen', proof: { key: 'indian', at: 0.3, len: 3.8, label: 'ASLI · TOAST (WEST BENGAL)', credit: 'Billjones94 · Wikimedia · CC BY-SA 4.0', focus: [0.5, 0.65], zoom: 1.3, notes: [{ x: 0.48, y: 0.78, r: 0.12, at: 1.2, text: 'SUNEHRE KINAARE', tx: 0.75, ty: 0.15 }] },
       hero: { emoji: '🍞', anim: 'bob' }, stamp: { text: 'JALNA NAHI, MAILLARD!', at: 'end-1.6', size: 76 } },
  8: { cta: true },
};""",
 photos={"toast": "proof_toast.jpg", "crust": "proof_crust.jpg", "indian": "proof_indian.jpg"},
 avoid=["'toast causes cancer'", "naming brands of bread or toasters", "caramelisation = Maillard (they're different)"],
 verify_note="Maillard reaction (amino acids + sugars → brown melanoidins, hundreds of flavours), Maillard 1912, fast at ~140-165 C so boiled food doesn't brown, darker toast = more acrylamide and FSA advises golden (Wikipedia, Chemistry World, Science Focus, UK FSA).",
 caption="Toast ka bhoora hona sirf jalna nahi, ek chemical reaction hai! Aur yahi use itna tasty banaata hai 🍞\n\nBread mein amino acids aur shakkar hote hain. Toaster ki garmi se satah sookh kar bahut garam hoti hai, toh dono milkar naye bhoore compounds banaate hain: Maillard reaction! Isse saikdon naye swaad aur khushboo bante hain. Naam French chemist Louis Camille Maillard par hai (1912). Yeh kareeb 140-165°C par tez hota hai, isliye ubli cheezein bhoori nahi hotin. Tip: zyaada kaala mat karo, UK Food Standards Agency kehti hai sunehra kaafi hai.\n\nSources: Wikipedia, Chemistry World, Science Focus, UK Food Standards Agency.\nPhotos: Wikimedia Commons (credits on screen).\n\nComment karo: tumhe halka toast pasand hai ya kadak? 👇",
 yt_title="Toast Brown Kyun Hota Hai? 🍞 Maillard Reaction | Kya Baat Facts #Shorts",
 comment="Halka toast ya kadak? 👇",
 tags=["#KyaBaatFacts", "#AisaKyun", "#Toast", "#FoodScience", "#Chemistry", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "TOAST BROWN KYUN?", "stamp": "EK CHEMICAL REACTION!", "line": "The Maillard reaction", "badge": "AISA KYUN?", "art_shift": 0},
 score_prompt="Warm breakfast-kitchen underscore: playful pizzicato strings, a ticking toaster-timer rhythm and soft marimba in a curious mood under the setup, a bright 'pop!' and a sparkling brass lift at the 'Maillard reaction' reveal around 20 seconds, then a cosy bouncy groove for the loop ending. No vocals.",
 hooks=[{"hi": "[excited] टोस्ट का भूरा होना, सिर्फ़ जलना नहीं, एक केमिकल रिएक्शन है!", "en": "Brown toast is a chemical reaction!", "card": ["TOAST BROWN KYUN?", "EK CHEMICAL REACTION!"]},
        {"hi": "[curious] उबली हुई ब्रेड, कभी भूरी क्यों नहीं होती?", "en": "Why doesn't boiled bread ever turn brown?", "card": ["UBLI BREAD", "BHOORI KYUN NAHI?"]}])
