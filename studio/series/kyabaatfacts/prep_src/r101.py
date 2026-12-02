import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R101", title="Biryani ki asli kahani: kahan se aayi?", category="Khaane Ka Itihaas",
 shots=[
  {"en": "Where did biryani come from? Even food historians argue about it!",
   "units": ["[excited] बिरयानी आई कहाँ से?", "[amazed] इस पे तो खाने के इतिहासकार भी झगड़ते हैं!"],
   "card": [["BIRYANI KAHAN SE AAYI?", None], ["ITIHAASKAAR BHI CONFUSED!", "#FF4B3E"]]},
  {"en": "The name is usually traced to Persian: 'birinj' means rice, and 'biryan' means fried or roasted.",
   "units": ["[curious] नाम ज़्यादातर फ़ारसी से जोड़ा जाता है:", "[playfully] 'बिरिंज' यानी चावल, और 'बिरयान' यानी तला या भुना हुआ!"],
   "cite": "Wikipedia (Biryani) · Gulf News"},
  {"en": "Historian Lizzie Collingham says it took shape in the Mughal royal kitchens: Persian pulao mixed with India's spicy rice dishes.",
   "units": ["[curious] इतिहासकार लिज़ी कॉलिंगहैम कहती हैं, ये मुग़ल शाही रसोई में बनी...", "[excited] फ़ारसी पुलाव, और भारत के मसालेदार चावल का मेल!"],
   "cite": "Lizzie Collingham ('Curry') via Wikipedia"},
  {"en": "But food historian Pushpesh Pant disagrees: he says it came from Iran, and there's no evidence it arrived with the Mughals! Kya baat hai!",
   "units": ["[curious] पर खाने के इतिहासकार पुष्पेश पंत असहमत हैं: वो कहते हैं, ये ईरान से आई...", "[amazed] और मुग़लों के साथ आने का कोई सबूत नहीं!", "क्या बात है!"],
   "cite": "Pushpesh Pant via Wikipedia · Global Voices", "reveal": True},
  {"en": "Some say Arab traders brought it. One thing is clear: today India has dozens of styles, from Hyderabadi to Kolkata to Malabar!",
   "units": ["[serious] कुछ कहते हैं, अरब व्यापारी लाए. पर एक बात पक्की:", "[excited] आज भारत में दर्जनों तरह की बिरयानी है... हैदराबादी, कोलकाता, मालाबार!"],
   "cite": "Wikipedia (Biryani) · SCMP"},
  {"en": "So wherever it came from... biryani belongs to everyone now!",
   "units": ["[playfully] तो कहीं से भी आई हो...", "[excited] बिरयानी अब सबकी है!"]},
  {"cta": True}],
 claims=[
  {"claim": "'Biryani' is usually traced to Persian birinj (rice) or biryan (fried/roasted)", "ref": "Wikipedia (Biryani); Gulf News", "sources": ["https://en.wikipedia.org/wiki/Biryani", "https://gulfnews.com/uae/food-facts-biryani-without-borders-1.982449"]},
  {"claim": "Lizzie Collingham argues it developed in Mughal royal kitchens as a mix of Indian spicy rice dishes and Persian pilaf", "ref": "Lizzie Collingham via Wikipedia", "sources": ["https://en.wikipedia.org/wiki/Biryani"]},
  {"claim": "Pushpesh Pant says it originated in Iran and there is no evidence it came with the Mughals; Pratibha Karan suggests Arab traders", "ref": "Wikipedia; Global Voices", "sources": ["https://en.wikipedia.org/wiki/Biryani", "https://globalvoices.org/2019/02/16/biryani-stories-in-search-of-the-origin-of-biryani/"]},
  {"claim": "Many regional styles exist (e.g. Hyderabadi, Kolkata, Malabar)", "ref": "Wikipedia; SCMP", "sources": ["https://en.wikipedia.org/wiki/Biryani", "https://www.scmp.com/print/lifestyle/food-drink/article/3076127/story-biryani-rice-dish-special-occasions-unites-people-india"]}],
 research="""# R101 · Biryani ki asli kahani (Khaane Ka Itihaas)

Researched 2 Dec 2026 by web search (result text read). Plan note: origin debated → reel is about the debate.

| # | Claim | Sources |
|---|---|---|
| C1 | birinj (rice) / biryan (fried) | https://en.wikipedia.org/wiki/Biryani ; Gulf News |
| C2 | Collingham: Mughal kitchens (pulao + Indian rice dishes) | Wikipedia (citing 'Curry: A Tale of Cooks and Conquerors') |
| C3 | Pant: from Iran, no evidence of Mughal arrival; Karan: Arab traders | Wikipedia ; Global Voices |
| C4 | Regional styles | Wikipedia ; SCMP |

Skipped: "Mumtaz Mahal invented it" and "Timur brought it" legends.
## Proof photo: TODO `biryani` (shot 5): a plate/handi of biryani (no people, no restaurant logos).
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🍛', anim: 'pulse' }, hero2: { emoji: '🤔', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '📖', anim: 'bob' }, list: { items: ["'BIRINJ' = CHAAWAL", "'BIRYAN' = TALA / BHUNA"], at: 0.6, gap: 1.6, y: 420 } },
  3: { bg: 'yellow', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: 'LIZZIE COLLINGHAM', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'MUGHAL RASOI: PULAO + MASALA', at: 's2+0.3', y: 560, size: 58 } },
  4: { bg: 'yellow', hero: { emoji: '🙅', anim: 'shake' }, labels: [{ text: 'PUSHPESH PANT', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'IRAN SE! MUGHAL SABOOT NAHI!', at: 's2+0.3', y: 560, size: 58 }, kya: 's3' },
  5: { bg: 'yellow', proof: { key: 'biryani', at: 's2', len: 4.0, label: 'APNI WALI BIRYANI', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '⛵', anim: 'fly' }, list: { items: ['HYDERABADI', 'KOLKATA', 'MALABAR'], at: 's2', gap: 0.6, y: 380 } },
  6: { bg: 'yellow', hero: { emoji: '🍛', anim: 'pulse' }, labels: [{ text: 'KAHIN SE BHI AAYI HO...', at: 0.2, until: 's2' }],
       stamp: { text: 'BIRYANI SABKI HAI!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"biryani": "proof_biryani.jpg"},
 avoid=["Mumtaz Mahal / Timur legends as fact", "picking a winner in the debate"],
 verify_note="Persian etymology (Wikipedia, Gulf News); Collingham vs Pant vs Karan views (Wikipedia, Global Voices); regional styles (Wikipedia, SCMP).",
 caption="Biryani aayi kahaan se? Is pe toh khaane ke itihaaskaar bhi jhagadte hain! 🍛\n\nNaam zyaadatar Faarsi se: 'birinj' yaani chaawal, 'biryan' yaani tala/bhuna. Itihaaskaar Lizzie Collingham kehti hain yeh Mughal shaahi rasoi mein bani (Faarsi pulao + Bharat ke masaaledaar chaawal). Par Pushpesh Pant kehte hain yeh Iran se aayi, Mughalon ke saath aane ka koi saboot nahi! Kuch kehte hain Arab vyaapaari laaye. Ek baat pakki: aaj Bharat mein darjanon tarah ki biryani hai!\n\nSources: Wikipedia (Collingham, Pant, Karan), Gulf News, Global Voices, SCMP.\n\nComment karo: tumhari favourite biryani kaun si? 👇",
 yt_title="Biryani Kahan Se Aayi? Itihaaskaar Bhi Confused! 🍛 | Kya Baat Facts #Shorts",
 comment="Favourite biryani? 👇",
 tags=["#KyaBaatFacts", "#KhaaneKaItihaas", "#Biryani", "#FoodHistory", "#IndianFood", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "BIRYANI KAHAN SE AAYI?", "stamp": "ITIHAASKAAR CONFUSED!", "line": "The real story of biryani", "badge": "KHAANE KA ITIHAAS", "art_shift": 0},
 score_prompt="Rich, regal food-story underscore: oud and sitar trading lines over a slow dum-pukht rhythm, an aromatic build, a playful 'debate' sting at the 'no evidence it came with the Mughals' reveal around 30 seconds, festive for the loop. No vocals.",
 hooks=[{"hi": "[excited] बिरयानी आई कहाँ से? इतिहासकार भी झगड़ते हैं!", "en": "Where did biryani come from? Historians argue!", "card": ["BIRYANI KAHAN SE AAYI?", "ITIHAASKAAR BHI CONFUSED!"]},
        {"hi": "[curious] बिरयानी का नाम, फ़ारसी शब्द 'चावल' से आया!", "en": "Biryani's name comes from Persian 'rice'!", "card": ["BIRYANI =", "'CHAAWAL'?"]}])
