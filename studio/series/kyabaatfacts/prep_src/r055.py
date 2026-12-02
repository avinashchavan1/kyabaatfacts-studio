import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R055", title="Flamingo gulabi kyun hote hain? Khaane ki wajah se!", category="Jaanwaron Ki Duniya",
 shots=[
  {"en": "Flamingos aren't born pink! Their pink colour comes... from their food!",
   "units": ["[excited] फ़्लेमिंगो गुलाबी पैदा नहीं होते!", "[amazed] उनका गुलाबी रंग आता है... खाने से!"],
   "card": [["FLAMINGO GULABI KYUN?", None], ["KHAANE SE!", "#FF4B3E"]]},
  {"en": "Flamingo chicks hatch with grey, fluffy feathers.",
   "units": ["[curious] फ़्लेमिंगो के बच्चे, अंडे से निकलते हैं...", "[playfully] ग्रे, रुई जैसे पंखों के साथ!"],
   "cite": "San Diego Zoo"},
  {"en": "Then they eat tiny algae and brine shrimp, which are full of colours called carotenoids. Those colours slowly turn the feathers pink!",
   "units": ["[curious] फिर वो खाते हैं छोटी-छोटी काई और झींगे, जिनमें भरे होते हैं कैरोटीनॉइड नाम के रंग.", "[amazed] यही रंग धीरे-धीरे, पंखों को गुलाबी कर देते हैं!"],
   "cite": "San Diego Zoo · Smithsonian's National Zoo"},
  {"en": "And here's the twist: both mum and dad feed the chick a special 'crop milk'... and their own colour goes into it, so the parents turn pale! Kya baat hai!",
   "units": ["[curious] और ट्विस्ट ये है: माँ और पापा दोनों, बच्चे को एक ख़ास 'क्रॉप मिल्क' पिलाते हैं...", "[amazed] और उनका अपना रंग उसमें चला जाता है, तो मम्मी-पापा फीके पड़ जाते हैं!", "क्या बात है!"],
   "cite": "San Diego Zoo", "reveal": True},
  {"en": "When the chick starts eating on its own, the parents' pink slowly comes back.",
   "units": ["[playfully] जब बच्चा ख़ुद खाने लगता है...", "[excited] तो मम्मी-पापा का गुलाबी रंग, धीरे-धीरे वापस आ जाता है!"],
   "cite": "San Diego Zoo"},
  {"en": "So a flamingo really is... what it eats!",
   "units": ["[playfully] तो फ़्लेमिंगो सच में...", "[excited] जो खाता है, वही दिखता है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Flamingo chicks hatch with grey down", "ref": "San Diego Zoo", "sources": ["https://blogs.sandiegozoo.org/zoonooz/growing-up-flamingo/", "https://animals.sandiegozoo.org/node/68"]},
  {"claim": "Flamingos get their pink from carotenoid pigments in the algae and brine shrimp they eat", "ref": "San Diego Zoo; Smithsonian's National Zoo", "sources": ["https://animals.sandiegozoo.org/node/68", "https://nationalzoo.si.edu/animals/news/why-are-flamingos-pink-and-other-flamingo-facts"]},
  {"claim": "Both parents feed chicks crop milk; pigments pass into it, so parents turn pale pink or white", "ref": "San Diego Zoo", "sources": ["https://blogs.sandiegozoo.org/zoonooz/growing-up-flamingo/", "https://ielc.libguides.com/sdzg/factsheets/americanflamingo/reproduction"]},
  {"claim": "Parents' colour returns as chicks become independent", "ref": "San Diego Zoo", "sources": ["https://blogs.sandiegozoo.org/zoonooz/growing-up-flamingo/"]}],
 research="""# R055 · Flamingo gulabi kyun hote hain? Khaane ki wajah se! (Jaanwaron Ki Duniya)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Chicks hatch grey | https://blogs.sandiegozoo.org/zoonooz/growing-up-flamingo/ ; https://animals.sandiegozoo.org/node/68 |
| C2 | Carotenoids in algae + brine shrimp → pink | San Diego Zoo ; https://nationalzoo.si.edu/animals/news/why-are-flamingos-pink-and-other-flamingo-facts |
| C3 | Both parents make crop milk; parents turn pale | San Diego Zoo blog ; SDZG fact sheet |
| C4 | Colour returns as chicks become independent | San Diego Zoo blog |

## Proof photos: TODO `flock` (shot 3): pink flamingos (no people); `chick` (shot 2): grey flamingo chick.
""",
 vis_js="""const VIS = {
  1: { bg: 'sea', hero: { emoji: '🦩', anim: 'bob' }, hero2: { emoji: '🍤', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sea', proof: { key: 'chick', at: 0.4, len: 4.0, label: 'ASLI · GREY BACHCHA', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🐣', anim: 'bob' }, labels: [{ text: 'PAIDA HOTE HI: GREY!', at: 0.2, fill: KB.Y }] },
  3: { bg: 'sea', hero: { emoji: '🦐', anim: 'bob' }, labels: [{ text: 'KAAI + JHEENGE = CAROTENOIDS', at: 0.2, until: 's2', fill: KB.Y }],
       proof: { key: 'flock', at: 's2', len: 4.0, label: 'ASLI · GULABI JHUND', credit: '', focus: [0.5, 0.5], zoom: 1.3 } },
  4: { bg: 'sea', hero: { emoji: '🍼', anim: 'pulse' }, labels: [{ text: "MAA + PAPA: 'CROP MILK'", at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🤍', at: 's2', anim: 'shake' }, stamp: { text: 'MUMMY-PAPA FEEKE!', at: 's2+0.3', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '🦩', anim: 'pulse' }, labels: [{ text: 'BACHCHA KHUD KHAANE LAGA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GULABI WAPAS!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'sea', hero: { emoji: '🦩', anim: 'bob' }, labels: [{ text: 'FLAMINGO SACH MEIN...', at: 0.2, until: 's2' }],
       stamp: { text: 'JO KHAATA, WAHI DIKHTA!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};""",
 photos={"chick": "proof_chick.jpg", "flock": "proof_flock.jpg"},
 avoid=["'flamingos eat only shrimp'", "zoo feed details"],
 verify_note="Grey chicks, carotenoids from algae + brine shrimp, crop milk from both parents, pale parents (San Diego Zoo, Smithsonian's National Zoo).",
 caption="Flamingo gulabi paida nahi hote! Unka rang aata hai khaane se 🦩🦐\n\nBachche grey, rui jaise pankhon ke saath nikalte hain. Phir woh khaate hain chhoti kaai aur jheenge, jinmein carotenoids naam ke rang hote hain, aur pankh dheere-dheere gulabi ho jaate hain. Twist: maa-papa dono bachche ko 'crop milk' pilaate hain, aur unka apna rang usmein chala jaata hai, toh woh feeke pad jaate hain!\n\nSources: San Diego Zoo, Smithsonian's National Zoo.\n\nComment karo: tum jo khaate ho, uska rang chadhe toh tum kis rang ke hote? 👇",
 yt_title="Flamingo Gulabi Kyun Hote Hain? Khaane Se! 🦩 | Kya Baat Facts #Shorts",
 comment="Tum kis rang ke hote? 👇",
 tags=["#KyaBaatFacts", "#JaanwaronKiDuniya", "#Flamingo", "#Animals", "#Nature", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "FLAMINGO GULABI KYUN?", "stamp": "KHAANE SE!", "line": "Why flamingos are pink", "badge": "JAANWARON KI DUNIYA", "art_shift": 0},
 score_prompt="Sunny, playful wildlife underscore: tropical marimba, light steel-drum and soft flute, a bouncy curious groove, a warm sweet lift at the 'parents turn pale' reveal around 30 seconds, cheerful for the loop. No vocals.",
 hooks=[{"hi": "[excited] फ़्लेमिंगो गुलाबी पैदा नहीं होते! उनका रंग आता है खाने से!", "en": "Flamingos aren't born pink!", "card": ["FLAMINGO GULABI KYUN?", "KHAANE SE!"]},
        {"hi": "[amazed] फ़्लेमिंगो मम्मी-पापा, बच्चे को खिलाते-खिलाते सफ़ेद पड़ जाते हैं!", "en": "Flamingo parents turn white feeding their chick!", "card": ["MUMMY-PAPA", "SAFED PAD GAYE!"]}])
