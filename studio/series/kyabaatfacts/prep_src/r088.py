import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R088", title="PIN code 1972 mein kyun aaya?", category="Bharat Ka Pehla",
 shots=[
  {"en": "Your 6-digit PIN code isn't random... every digit tells the postman where to go!",
   "units": ["[excited] तुम्हारा छह अंकों का पिन कोड, ऐसे ही नहीं है...", "[amazed] हर अंक, डाकिए को रास्ता बताता है!"],
   "card": [["PIN CODE KE 6 ANK", None], ["HAR ANK EK PATA!", "#FF4B3E"]]},
  {"en": "Before 1972, letters often got lost: many places had similar names, and addresses were written in many languages.",
   "units": ["[curious] उन्नीस सौ बहत्तर से पहले, चिट्ठियाँ अक्सर भटक जाती थीं...", "[serious] कई जगहों के नाम मिलते-जुलते थे, और पते अलग-अलग भाषाओं में लिखे होते थे."],
   "cite": "Wikipedia (Postal Index Number) · Business Standard"},
  {"en": "So on 15 August 1972, India introduced the PIN: the Postal Index Number. The idea is credited to Shriram Bhikaji Velankar of the Ministry of Communications.",
   "units": ["[curious] तो पंद्रह अगस्त उन्नीस सौ बहत्तर को, भारत में आया पिन... यानी पोस्टल इंडेक्स नंबर.", "[excited] इसका श्रेय दिया जाता है, संचार मंत्रालय के श्रीराम भीकाजी वेलणकर को!"],
   "cite": "Wikipedia · The News Minute · Business Standard"},
  {"en": "The first digit is the zone, the second a sub-zone, the third the sorting district... and the last three, your exact post office! Kya baat hai!",
   "units": ["[curious] पहला अंक: ज़ोन. दूसरा: सब-ज़ोन. तीसरा: छँटाई वाला ज़िला...", "[amazed] और आख़िरी तीन: तुम्हारा अपना डाकघर!", "क्या बात है!"],
   "cite": "Wikipedia · BankBazaar (PIN structure)", "reveal": True},
  {"en": "India has nine PIN zones: eight for regions, and zone 9 is just for the Army Postal Service!",
   "units": ["[curious] भारत में पिन के नौ ज़ोन हैं: आठ इलाक़ों के लिए...", "[excited] और ज़ोन नौ, सिर्फ़ आर्मी पोस्टल सर्विस के लिए!"],
   "cite": "Wikipedia (Postal Index Number)"},
  {"en": "So next time you type your PIN code for an order... remember, it's a 6-digit map!",
   "units": ["[playfully] तो अगली बार ऑर्डर पे पिन कोड डालो...", "[excited] याद रखना, ये छह अंकों का नक्शा है!"]},
  {"cta": True}],
 claims=[
  {"claim": "PIN was introduced to simplify sorting and delivery amid confusion over incorrect addresses, similar place names and different languages", "ref": "Wikipedia (Postal Index Number); Business Standard", "sources": ["https://en.wikipedia.org/wiki/Postal_Index_Number", "https://www.business-standard.com/amp/about/what-is-pin-code"]},
  {"claim": "The PIN system was introduced on 15 August 1972 by Shriram Bhikaji Velankar, additional secretary, Ministry of Communications", "ref": "Wikipedia; The News Minute; Business Standard", "sources": ["https://en.wikipedia.org/wiki/Postal_Index_Number", "https://www.thenewsminute.com/amp/story/news/independence-day-postal-pin-codes-celebrate-their-46th-birthday-86588"]},
  {"claim": "Digits: 1st zone, 2nd sub-zone, 3rd sorting district, last three the delivery post office", "ref": "Wikipedia; BankBazaar", "sources": ["https://en.wikipedia.org/wiki/Postal_Index_Number", "https://bankbazaar.com/pin-code/how-india-pin-codes-works.html"]},
  {"claim": "There are nine PIN zones: eight regional and one (9) for the Army Postal Service", "ref": "Wikipedia (Postal Index Number)", "sources": ["https://en.wikipedia.org/wiki/Postal_Index_Number"]}],
 research="""# R088 · PIN code 1972 mein kyun aaya? (Bharat Ka Pehla)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Why: wrong addresses, similar names, many languages | https://en.wikipedia.org/wiki/Postal_Index_Number ; Business Standard |
| C2 | 15 Aug 1972, S. B. Velankar ("shrey diya jaata hai") | Wikipedia ; The News Minute ; Business Standard |
| C3 | Digit structure (zone/sub-zone/sorting district/post office) | Wikipedia ; BankBazaar |
| C4 | 9 zones, 9 = Army Postal Service | Wikipedia |

No official India Post page found in this search (secondary sources agree).
No photos.
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '📮', anim: 'bob' }, big: { text: '1 1 0 0 0 1', at: 's2', y: 640, size: 96, col: KB.RED }, card: true },
  2: { bg: 'yellow', hero: { emoji: '✉️', anim: 'shake' }, labels: [{ text: '1972 SE PEHLE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'CHITTHIYAAN BHATAKTI THIN!', at: 's2+0.3', y: 560, size: 62 } },
  3: { bg: 'yellow', hero: { emoji: '🇮🇳', anim: 'pulse' }, big: { text: '15 AUG 1972', at: 0.4, until: 's2', y: 520, size: 100, col: KB.RED },
       stamp: { text: 'POSTAL INDEX NUMBER', at: 's2+0.3', y: 560, size: 70 } },
  4: { bg: 'yellow', hero: { emoji: '🗺️', anim: 'pulse' },
       list: { items: ['1 → ZONE', '2 → SUB-ZONE', '3 → SORTING ZILA', '4-6 → TUMHARA DAAKGHAR'], at: 0.4, gap: 1.2, y: 360 }, kya: 's3' },
  5: { bg: 'yellow', hero: { emoji: '🪖', anim: 'bob' }, counter: { to: 9, unit: 'ZONE', at: 0.4, dur: 0.8, y: 470, until: 's2', col: KB.RED },
       stamp: { text: 'ZONE 9 = ARMY POST!', at: 's2+0.3', y: 560, size: 78 } },
  6: { bg: 'yellow', hero: { emoji: '📦', anim: 'bob' }, labels: [{ text: 'ORDER PE PIN CODE...', at: 0.2, until: 's2' }],
       stamp: { text: '6 ANKON KA NAKSHA!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 avoid=["claiming each first digit = one state"],
 verify_note="15 Aug 1972, Velankar, reasons, digit structure, 9 zones incl. Army (Wikipedia, News Minute, Business Standard, BankBazaar).",
 caption="Tumhara 6 ankon ka PIN code aise hi nahi hai, har ank daakiye ko raasta bataata hai! 📮\n\n1972 se pehle chitthiyaan aksar bhatak jaati thin: naam milte-julte, pate alag-alag bhaashaon mein. Toh 15 August 1972 ko aaya PIN (Postal Index Number), jiska shrey Shriram Bhikaji Velankar ko diya jaata hai. Pehla ank zone, doosra sub-zone, teesra sorting zila, aur aakhri teen tumhaara daakghar! Aur zone 9 sirf Army Postal Service ke liye!\n\nSources: Wikipedia, The News Minute, Business Standard, BankBazaar.\n\nComment karo: tumhaare PIN ka pehla ank kya hai? 👇",
 yt_title="Tumhare PIN Code Ka Har Ank Ek Pata Hai! 📮 | Kya Baat Facts #Shorts",
 comment="PIN ka pehla ank? 👇",
 tags=["#KyaBaatFacts", "#BharatKaPehla", "#PINCode", "#IndiaPost", "#India", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "PIN CODE KE 6 ANK", "stamp": "HAR ANK EK PATA!", "line": "What your PIN code means", "badge": "BHARAT KA PEHLA", "art_shift": 0},
 score_prompt="Bright, nostalgic Indian post-office underscore: playful typewriter and rubber-stamp percussion, a cycling postman's bell motif, a light shehnai melody, a satisfying 'click into place' lift at the digit reveal around 30 seconds, cheerful for the loop. No vocals.",
 hooks=[{"hi": "[excited] तुम्हारा छह अंकों का पिन कोड, हर अंक डाकिए को रास्ता बताता है!", "en": "Every PIN code digit guides the postman!", "card": ["PIN CODE KE 6 ANK", "HAR ANK EK PATA!"]},
        {"hi": "[curious] पिन कोड का ज़ोन नौ, किसी राज्य का नहीं... आर्मी का है!", "en": "PIN zone 9 isn't a state: it's the Army!", "card": ["PIN ZONE 9 =", "INDIAN ARMY!"]}])
