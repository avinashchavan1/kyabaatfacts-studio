import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R112", title="USB banane wali team mein ek Indian - Ajay Bhatt", category="Kisne Banaya?",
 shots=[
  {"en": "That USB port you use every day? An Indian engineer from Vadodara helped create it!",
   "units": ["[excited] जो यूएसबी पोर्ट तुम रोज़ इस्तेमाल करते हो?", "[amazed] उसे बनाने में, वडोदरा के एक इंजीनियर का बड़ा हाथ है!"],
   "card": [["USB KE PEECHHE", None], ["EK INDIAN!", "#FF4B3E"]]},
  {"en": "His name is Ajay Bhatt. Born in Vadodara, Gujarat, in 1957, he joined Intel in America in 1990.",
   "units": ["[curious] उनका नाम है, अजय भट्ट.", "[curious] उन्नीस सौ सत्तावन में वडोदरा में जन्मे, और उन्नीस सौ नब्बे में अमेरिका में इंटेल से जुड़े."],
   "cite": "Wikipedia · Outlook India"},
  {"en": "Back then, every device needed a different plug: one for the printer, one for the mouse, one for the keyboard. It was a mess!",
   "units": ["[playfully] उस ज़माने में, हर चीज़ का अलग प्लग होता था.", "[playfully] प्रिंटर का अलग, माउस का अलग, कीबोर्ड का अलग. पूरी गड़बड़!"],
   "cite": "Fast Company · Business Insider"},
  {"en": "Bhatt's team at Intel worked with other companies to make one universal plug: USB 1.0 arrived in January 1996! Kya baat hai!",
   "units": ["[curious] भट्ट की इंटेल वाली टीम ने, दूसरी कंपनियों के साथ मिलकर, एक ही प्लग बनाया.", "[amazed] जनवरी उन्नीस सौ छियानवे में, आया यूएसबी वन पॉइंट ओ!", "क्या बात है!"],
   "cite": "SlashGear · EPO", "reveal": True},
  {"en": "And he didn't earn royalties from it. Intel made USB open and royalty-free, so everyone could use it.",
   "units": ["[serious] और इससे उन्हें रॉयल्टी नहीं मिली.", "[curious] इंटेल ने यूएसबी को फ़्री और खुला रखा, ताकि सब इस्तेमाल कर सकें."],
   "cite": "Business Insider · SlashGear"},
  {"en": "So next time you plug in a USB... remember the engineer from Vadodara!",
   "units": ["[playfully] तो अगली बार यूएसबी लगाओ...", "[excited] तो वडोदरा के इंजीनियर को याद करना!"]},
  {"cta": True}],
 claims=[
  {"claim": "Ajay Bhatt, born 1957 in Vadodara, Gujarat, joined Intel in 1990 and is credited as a co-inventor of USB", "ref": "Wikipedia; Outlook India", "sources": ["https://en.wikipedia.org/wiki/Ajay_Bhatt", "https://www.outlookindia.com/business/bhatt-naturally-news-291183"]},
  {"claim": "Before USB, peripherals used many different connectors", "ref": "Fast Company oral history; Business Insider", "sources": ["https://www.fastcompany.com/3060705/an-oral-history-of-the-usb", "https://www.businessinsider.in/tech/The-guy-who-invented-the-USB-didnt-make-a-dime-off-of-it-but-heres-why-hes-OK-with-that/articleshow/49794565.cms"]},
  {"claim": "USB was developed with a consortium of companies (Intel, Microsoft, Compaq, IBM and others); USB 1.0 spec released January 1996", "ref": "SlashGear; EPO European Inventor Award", "sources": ["https://www.slashgear.com/1914617/usb-who-invented-who-owns-patent/", "https://epo.org/en/news-events/european-inventor-award/meet-the-finalists/ajay-v-bhatt-bala-sudarshan-cadambi-jeff"]},
  {"claim": "Intel made USB open and royalty-free; Bhatt didn't earn royalties", "ref": "Business Insider; SlashGear", "sources": ["https://www.businessinsider.in/tech/The-guy-who-invented-the-USB-didnt-make-a-dime-off-of-it-but-heres-why-hes-OK-with-that/articleshow/49794565.cms", "https://www.slashgear.com/1914617/usb-who-invented-who-owns-patent/"]}],
 research="""# R112 · USB banane wali team mein ek Indian - Ajay Bhatt (Kisne Banaya?)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Born 1957 Vadodara; Intel 1990; USB co-inventor | https://en.wikipedia.org/wiki/Ajay_Bhatt ; Outlook India |
| C2 | Many connectors before USB | Fast Company ; Business Insider |
| C3 | Consortium; USB 1.0 Jan 1996 | SlashGear ; EPO |
| C4 | Open, royalty-free; no royalties for Bhatt | Business Insider ; SlashGear |

Framed as "team / co-inventor" (USB was a group effort). Skipped: exact invention year (sources differ).
## Proof photo: TODO `usb` (shot 4): a close-up of a USB-A plug (no logos); no portrait (identifiable person).
""",
 vis_js="""const VIS = {
  1: { bg: 'tech', hero: { emoji: '💻', anim: 'shake' }, card: true },
  2: { bg: 'tech', hero: { emoji: '🇮🇳', anim: 'bob' }, labels: [{ text: 'AJAY BHATT · VADODARA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1990 · INTEL', at: 's2+2.2', y: 560, size: 90 } },
  3: { bg: 'tech', hero: { emoji: '🖨️', anim: 'shake' }, hero2: { emoji: '🖱️', anim: 'bob', at: 's1+0.6' }, labels: [{ text: 'HAR CHEEZ KA ALAG PLUG', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GADBAD!', at: 's2+0.3', y: 560, size: 100 } },
  4: { bg: 'tech', proof: { key: 'usb', at: 0.3, len: 's2+1', label: 'ASLI · USB PLUG', credit: '', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '💻', anim: 'bob' }, stamp: { text: 'USB 1.0 · JAN 1996!', at: 's2+1', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'tech', hero: { emoji: '🆓', anim: 'pulse' }, labels: [{ text: 'ROYALTY: ZERO', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SABKE LIYE FREE!', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'tech', hero: { emoji: '💻', anim: 'bob' }, labels: [{ text: 'AGLI BAAR USB LAGAO...', at: 0.2, until: 's2' }],
       stamp: { text: 'VADODARA KO YAAD KARO!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};""",
 photos={"usb": "proof_usb.jpg"},
 avoid=["'sole inventor of USB'", "a portrait photo"],
 verify_note="Born 1957 Vadodara, Intel 1990, consortium, USB 1.0 Jan 1996, royalty-free (Wikipedia, Outlook, SlashGear, EPO, Business Insider, Fast Company).",
 caption="Jo USB port tum roz use karte ho? Use banaane mein Vadodara ke ek engineer ka bada haath hai! 🔌\n\nAjay Bhatt (janm 1957, Vadodara) 1990 mein Intel se jude. Us zamaane mein har cheez ka alag plug hota tha. Bhatt ki team ne doosri companiyon ke saath milkar ek universal plug banaaya: USB 1.0, January 1996! Aur unhe royalty nahi mili: Intel ne USB ko sabke liye free rakha.\n\nSources: Wikipedia, Outlook India, SlashGear, EPO, Business Insider, Fast Company.\n\nComment karo: tumhare paas kitne USB cables hain? 👇",
 yt_title="USB Ke Peechhe Ek Indian! Ajay Bhatt 🔌 | Kya Baat Facts #Shorts",
 comment="Kitne USB cables hain? 👇",
 tags=["#KyaBaatFacts", "#KisneBanaya", "#USB", "#AjayBhatt", "#Tech", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "USB KE PEECHHE", "stamp": "EK INDIAN!", "line": "Ajay Bhatt, from Vadodara", "badge": "KISNE BANAYA?", "art_shift": 0},
 score_prompt="Upbeat retro-tech underscore with a proud Indian touch: chiptune-style arpeggios, light electronic beat and a subtle sitar motif, playful chaos under the 'too many plugs' setup, a triumphant lift at the 'USB 1.0 in 1996' reveal around 28 seconds, bright and proud for the loop. No vocals.",
 hooks=[{"hi": "[excited] जो यूएसबी पोर्ट तुम रोज़ इस्तेमाल करते हो? उसके पीछे एक भारतीय है!", "en": "An Indian helped create USB!", "card": ["USB KE PEECHHE", "EK INDIAN!"]},
        {"hi": "[curious] यूएसबी बनाने वाले को, इससे एक रुपया रॉयल्टी नहीं मिली!", "en": "USB's co-inventor got no royalties!", "card": ["USB SE ROYALTY", "ZERO!"]}])
