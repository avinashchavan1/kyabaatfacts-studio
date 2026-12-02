import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R051", title="Gandhi ji ki photo notes pe kab aayi?", category="Paise Ki Kahani",
 shots=[
  {"en": "Gandhi ji wasn't always on our notes! For over 20 years after independence, his photo wasn't on them at all!",
   "units": ["[excited] नोटों पे गांधी जी हमेशा से नहीं थे!", "[amazed] आज़ादी के बीस साल बाद तक, नोटों पे उनकी फ़ोटो थी ही नहीं!"],
   "card": [["NOTE PE GANDHI JI?", None], ["HAMESHA NAHI!", "#FF4B3E"]]},
  {"en": "In 1949, independent India's new one-rupee note came out... and on it was the Ashoka pillar, the lions of Sarnath.",
   "units": ["[curious] उन्नीस सौ उनचास में, आज़ाद भारत का नया एक रुपये का नोट आया...", "[serious] और उस पे था, अशोक स्तंभ... सारनाथ के शेर."],
   "cite": "RBI (Republic India issues)"},
  {"en": "Then in 1969, for Gandhi ji's 100th birth anniversary, his picture came on notes for the first time: seated, with Sevagram Ashram behind him.",
   "units": ["[curious] फिर उन्नीस सौ उनहत्तर में, गांधी जी की सौवीं जयंती पे...", "[excited] पहली बार नोटों पे उनकी तस्वीर आई... बैठे हुए, पीछे सेवाग्राम आश्रम!"],
   "cite": "RBI (Republic India issues)"},
  {"en": "In 1996 came the 'Mahatma Gandhi Series'. And that smiling face? It's actually cut from a real photo taken in 1946! Kya baat hai!",
   "units": ["[curious] उन्नीस सौ छियानवे में आई 'महात्मा गांधी सीरीज़'. और वो मुस्कुराता चेहरा?", "[amazed] असल में, उन्नीस सौ छियालीस की एक असली फ़ोटो से काटा गया है!", "क्या बात है!"],
   "cite": "RBI · British Library", "reveal": True},
  {"en": "In that photo Gandhi ji was with a British leader, Lord Pethick-Lawrence, at Viceroy's House, today's Rashtrapati Bhavan. And on the note, the face is mirrored!",
   "units": ["[curious] उस फ़ोटो में गांधी जी के साथ थे अंग्रेज़ नेता, लॉर्ड पेथिक-लॉरेंस... वायसराय हाउस में, जो आज राष्ट्रपति भवन है.", "[playfully] और नोट पे, चेहरा उल्टा यानी mirror करके लगाया गया है!"],
   "cite": "British Library · The Better India · Scroll"},
  {"en": "So next time you take out a note... look at Gandhi ji's smile. It's from a meeting in 1946!",
   "units": ["[playfully] तो अगली बार नोट निकालो...", "[excited] गांधी जी की मुस्कान देखना... वो उन्नीस सौ छियालीस की एक मुलाक़ात की है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Independent India's redesigned one-rupee note of 1949 carried the Ashoka Lion Capital (Sarnath) instead of a Gandhi portrait", "ref": "RBI (Republic India issues)", "sources": ["https://rbi.org.in/scripts/pm_republicindia.aspx"]},
  {"claim": "In 1969 a commemorative issue for Gandhi's birth centenary showed him seated with Sevagram Ashram behind", "ref": "RBI (Republic India issues)", "sources": ["https://rbi.org.in/scripts/pm_republicindia.aspx", "https://www.businesstoday.in/india/story/how-did-mahatma-gandhi-become-the-face-of-indian-currency-heres-the-history-559235-2026-10-02"]},
  {"claim": "The Mahatma Gandhi Series began in 1996", "ref": "RBI", "sources": ["https://rbi.org.in/scripts/pm_republicindia.aspx"]},
  {"claim": "The portrait is cropped (and mirrored) from a 1946 photograph of Gandhi with Lord Pethick-Lawrence at Viceroy's House (now Rashtrapati Bhavan)", "ref": "British Library; The Better India; Scroll", "sources": ["https://searcharchives.bl.uk/catalog/041-003177030", "https://www.thebetterindia.com/35477/gandhi-image-on-currency-notes/", "https://amp.scroll.in/article/849566/the-new-rupee-notes-may-be-eye-popping-but-they-have-mahatma-gandhi-on-the-right-side"]}],
 research="""# R051 · Gandhi ji ki photo notes pe kab aayi? (Paise Ki Kahani)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | 1949 ₹1 note: Ashoka Lion Capital, not Gandhi | https://rbi.org.in/scripts/pm_republicindia.aspx |
| C2 | 1969 centenary issue: Gandhi seated, Sevagram Ashram (denomination differs by source: ₹1 per RBI/Entrepreneur, ₹100 per PTI → script names no denomination) | RBI ; Business Today ; Entrepreneur India |
| C3 | Mahatma Gandhi Series from 1996 | RBI |
| C4 | Portrait = mirrored crop of 1946 photo with Lord Pethick-Lawrence, Viceroy's House (photographer unknown) | https://searcharchives.bl.uk/catalog/041-003177030 ; https://www.thebetterindia.com/35477/gandhi-image-on-currency-notes/ ; Scroll |

"20 years": 1947 → 1969 = 22 years ("bees saal baad tak" holds).

No photos: banknotes carry text/state emblems and the 1946 photo shows identifiable people. Drawn note (`r51Note`) with round glasses in the watermark circle instead.
""",
 vis_js="""function r51Note(c, u, t, at = 0.05, y = 1030, mark = '👓', col = '#C9B8E8') {
  const q = backOut(map(u, at, at + 0.45)); if (q <= 0) return;
  c.save(); c.translate(540, y + Math.sin(t * 2.2) * 12); c.rotate(-0.06 + Math.sin(t * 1.7) * 0.03); c.scale(q, q);
  c.fillStyle = KB.INK; c.beginPath(); c.roundRect(-300 + 14, -150 + 18, 600, 300, 26); c.fill();
  c.fillStyle = col; c.strokeStyle = KB.INK; c.lineWidth = 12; c.beginPath(); c.roundRect(-300, -150, 600, 300, 26); c.fill(); c.stroke();
  c.strokeStyle = 'rgba(20,18,58,0.35)'; c.lineWidth = 6; c.beginPath(); c.roundRect(-260, -112, 520, 224, 18); c.stroke();
  c.fillStyle = 'rgba(255,255,255,0.75)'; c.beginPath(); c.arc(130, 0, 92, 0, Math.PI * 2); c.fill();
  kbSticker(c, mark, 130, 0, 110, 0);
  text(c, '₹', -130, 62, { size: 190, font: 'Montserrat', weight: 900, color: KB.INK, shadow: 0 });
  c.restore();
}
const VIS = {
  1: { bg: 'yellow', draw: (c, u, t) => r51Note(c, u, t), hero2: { emoji: '🤔', at: 's2', anim: 'shake', y: 1400, size: 120 }, card: true },
  2: { bg: 'sky', hero: { emoji: '🦁', anim: 'pulse' }, labels: [{ text: '1949 · ₹1 KA NOTE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ASHOK STAMBH!', at: 's2+0.3', y: 560, size: 84 } },
  3: { bg: 'yellow', hero: { emoji: '🎂', anim: 'bob' }, labels: [{ text: '1969 · 100VIN JAYANTI', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🏡', at: 's2+1.2', anim: 'bob' }, stamp: { text: 'PEHLI BAAR NOTE PE!', at: 's2+0.2', y: 560, size: 74 } },
  4: { bg: 'yellow', draw: (c, u, t) => r51Note(c, u, t), labels: [{ text: '1996 · MAHATMA GANDHI SERIES', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1946 KI ASLI PHOTO SE!', at: 's2+0.2', y: 600, size: 70 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '📸', anim: 'pulse' }, labels: [{ text: 'VICEROY HOUSE · 1946', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🪞', at: 's2', anim: 'shake' }, stamp: { text: 'MIRROR KIYA HUA!', at: 's2+0.3', y: 560, size: 78 } },
  6: { bg: 'yellow', draw: (c, u, t) => r51Note(c, u, t), labels: [{ text: 'AGLI BAAR NOTE NIKAALO...', at: 0.2, until: 's2' }],
       stamp: { text: '1946 KI MUSKAAN!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 avoid=["real banknote images", "naming a denomination for the 1969 issue (sources differ)", "dollar emojis"],
 verify_note="1949 ₹1 with Lion Capital, 1969 centenary issue (seated Gandhi, Sevagram), 1996 MG Series (RBI); portrait cropped and mirrored from 1946 photo with Pethick-Lawrence at Viceroy's House (British Library, The Better India, Scroll).",
 caption="Notes pe Gandhi ji hamesha se nahi the! Aazadi ke 20 saal baad tak unki photo thi hi nahi 💸\n\n1949 ke naye ₹1 note pe tha Ashok stambh. 1969 mein Gandhi ji ki 100vi jayanti pe pehli baar unki tasveer aayi (baithe hue, peeche Sevagram ashram). 1996 mein aayi Mahatma Gandhi Series. Aur woh muskurata chehra? 1946 ki ek asli photo se kaata gaya hai, jismein woh Lord Pethick-Lawrence ke saath the, aur note pe use mirror karke lagaya gaya hai!\n\nSources: RBI, British Library, The Better India, Scroll.\n\nComment karo: tumhare paas sabse purana note kaun sa hai? 👇",
 yt_title="Notes Pe Gandhi Ji Kab Aaye? Woh Photo 1946 Ki Hai! | Kya Baat Facts #Shorts",
 comment="Sabse purana note kaun sa hai? 👇",
 tags=["#KyaBaatFacts", "#PaiseKiKahani", "#Rupee", "#Gandhi", "#History", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "NOTE PE GANDHI JI?", "stamp": "HAMESHA NAHI!", "line": "When Gandhi first came on Indian notes", "badge": "PAISE KI KAHANI", "art_shift": 0},
 score_prompt="Warm, nostalgic Indian history underscore: soft sitar and harmonium over a gentle tabla pulse, a sepia-toned build through the dates, a heartfelt lift at the '1946 photo' reveal around 30 seconds, light and warm for the loop. No vocals.",
 hooks=[{"hi": "[excited] नोटों पे गांधी जी हमेशा से नहीं थे!", "en": "Gandhi ji wasn't always on our notes!", "card": ["NOTE PE GANDHI JI?", "HAMESHA NAHI!"]},
        {"hi": "[amazed] नोट पे गांधी जी की मुस्कान, उन्नीस सौ छियालीस की एक फ़ोटो से है!", "en": "The smile on our notes is from a 1946 photo!", "card": ["NOTE KI MUSKAAN", "1946 KI PHOTO!"]}])
