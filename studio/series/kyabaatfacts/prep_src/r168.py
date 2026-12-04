import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R168", title="Notes par ubhre nishaan kyun? Na dekh paane waalon ke liye", category="Paise Ki Kahani",
 shots=[
  {"en": "Those raised marks on our banknotes aren't decoration! They're for people who can't see!",
   "units": ["[excited] नोट पर उभरे हुए निशान, सजावट नहीं हैं!", "[amazed] ये उन लोगों के लिए हैं, जो देख नहीं सकते!"],
   "card": [["NOTE KE UBHRE NISHAAN", None], ["BLIND LOGON KE LIYE!", "#FF4B3E"]]},
  {"en": "Gently touch a note: Gandhi ji's portrait and some printing feel slightly raised. That's intaglio printing, the ink stands up off the paper!",
   "units": ["[curious] नोट को हल्के से छूकर देखो, गांधी जी की तस्वीर, और कुछ छपाई, थोड़ी उभरी हुई लगती है.", "[excited] इसे intaglio printing कहते हैं, स्याही काग़ज़ से ऊपर उभर आती है!"],
   "cite": "Wikipedia (MG New Series) · RBI"},
  {"en": "On the note there's also a small raised identification mark, with a different shape for different notes, so you can tell them apart by touch!",
   "units": ["[curious] नोट पर, एक छोटा सा उभरा हुआ पहचान का निशान भी होता है.", "[excited] अलग-अलग नोट के लिए, अलग shape, ताकि छूकर पहचान सको!"],
   "cite": "RBI"},
  {"en": "And look at these slanted lines on the edges... the number of lines changes with the note, so you can tell its value without seeing it! Kya baat hai!",
   "units": ["[curious] और किनारों पर, ये तिरछी लाइनें देखो...", "[amazed] नोट के हिसाब से, लाइनों की गिनती बदलती है, तो बिना देखे पता चल जाता है, नोट कितने का है!", "क्या बात है!"],
   "cite": "Wikipedia (MG New Series) · RBI", "reveal": True},
  {"en": "Notes also come in different sizes and colours. And in 2020, RBI launched an app called MANI that helps identify a note with the phone camera!",
   "units": ["[curious] नोटों का साइज़ और रंग भी, अलग-अलग होता है.", "[excited] और दो हज़ार बीस में, RBI ने MANI नाम का एक app लॉन्च किया, जो फ़ोन के कैमरे से नोट पहचानने में मदद करता है!"],
   "cite": "RBI · Business Standard"},
  {"en": "So next time, feel the raised marks on a note... for someone, they do the work of eyes!",
   "units": ["[warmly] तो अगली बार, नोट पर उभरे निशान छूकर देखना...", "[warmly] किसी के लिए, ये आँखों का काम करते हैं!"]},
  {"cta": True}],
 claims=[
  {"claim": "Indian banknotes carry features to help visually impaired people identify them; intaglio printing (portrait, emblem, etc.) is raised and can be felt", "ref": "Wikipedia (Mahatma Gandhi New Series); RBI", "sources": ["https://en.wikipedia.org/wiki/Mahatma_Gandhi_New_Series", "https://website.rbi.org.in/web/rbi/-/notifications/banknotes-with-new-numbering-pattern-and-special-features-for-the-visually-impaired-10040"]},
  {"claim": "A raised (intaglio) identification mark with a different shape for each denomination", "ref": "RBI; Vikaspedia", "sources": ["https://website.rbi.org.in/web/rbi/-/notifications/banknotes-with-new-numbering-pattern-and-special-features-for-the-visually-impaired-10040", "https://en.vikaspedia.in/social-welfare/financial-inclusion/know-about-indian-currency/security-features-in-banknotes"]},
  {"claim": "Angular (bleed) lines on the left and right edges help visually impaired people identify notes; the number of lines differs by denomination", "ref": "Wikipedia (Mahatma Gandhi New Series); RBI; Business Standard", "sources": ["https://en.wikipedia.org/wiki/Mahatma_Gandhi_New_Series", "https://website.rbi.org.in/web/rbi/-/notifications/banknotes-with-new-numbering-pattern-and-special-features-for-the-visually-impaired-10040", "https://www.business-standard.com/amp/article/pti-stories/special-identification-features-in-notes-for-visually-impaired-115092401330_1.html"]},
  {"claim": "Notes vary in size and colour; RBI launched the MANI (Mobile Aided Note Identifier) app in January 2020", "ref": "RBI; Business Standard", "sources": ["https://website.rbi.org.in/web/rbi/-/press-releases/launch-of-mobile-aided-note-identifier-mani-by-rbi-49022", "https://business-standard.com/article/finance/rbi-comes-up-with-mobile-app-to-help-visually-impaired-identify-notes-120010200031_1.html"]}],
 research="""# R168 · Notes par ubhre nishaan kyun? Na dekh paane waalon ke liye (Paise Ki Kahani)

Researched 4 Dec 2026. The session network allows Wikipedia but blocks rbi.org.in / website.rbi.org.in, Business Standard and Vikaspedia,
so those are supported by search-result text from RBI's own notices ("snippet only").

| # | Claim | Sources | Checked |
|---|---|---|---|
| C1 | Features for the visually impaired; intaglio printing is raised, felt by touch | https://en.wikipedia.org/wiki/Mahatma_Gandhi_New_Series (intaglio portrait) ; RBI notice 10040 (intaglio = raised, tactile) | Wikipedia page read ; RBI snippet only |
| C2 | Raised identification mark, different shape per denomination | RBI notice 10040 ; Vikaspedia | snippet only |
| C3 | Angular lines on both edges help the visually impaired; count differs by note | Wikipedia MG New Series ("Angular lines ... utilized to help those with visual impairments", ₹100/200/500/2000) ; RBI 2015 notice (bleed lines added) ; Business Standard (4/5/6 lines on old 100/500/1000) | Wikipedia page read ; RBI + BS snippet only |
| C4 | Sizes and colours vary; MANI app launched Jan 2020 | RBI press release 49022 ; Business Standard (2 Jan 2020) | snippet only |

Notes: exact shapes and line counts per denomination skipped (sources disagree, series changed). ₹2000 not named (withdrawn from
circulation in 2023). Owner may want to re-read the RBI pages (blocked here) before recording.
## Proof photo: none (banknote images carry text and RBI design); drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '👆', anim: 'pulse' }, card: true },
  2: { bg: 'yellow', hero: { emoji: '🖐️', anim: 'bob' }, labels: [{ text: 'HALKE SE CHHOO KE DEKHO', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'INTAGLIO = UBHRI SYAAHI!', at: 's2+0.3', y: 560, size: 66 } },
  3: { bg: 'yellow', hero: { emoji: '🔺', anim: 'spin' }, hero2: { emoji: '⚪', at: 's2', anim: 'pulse' }, labels: [{ text: 'UBHRA PEHCHAAN NISHAAN', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'HAR NOTE KA ALAG SHAPE!', at: 's2+0.3', y: 560, size: 66 } },
  4: { bg: 'night', hero: { emoji: '🤚', anim: 'bob' }, labels: [{ text: 'KINAARON PAR TIRCHHI LINES', at: 0.2, until: 's2', fill: KB.W }],
       big: { text: '/ / / /', at: 's2', y: 680, size: 110, col: KB.Y, stroke: 12 },
       stamp: { text: 'BINA DEKHE PEHCHAAN!', at: 's2+1.4', y: 520, size: 72 }, kya: 's3' },
  5: { bg: 'tech', hero: { emoji: '📏', anim: 'bob' }, hero2: { emoji: '📱', at: 's2', anim: 'pulse' }, labels: [{ text: 'ALAG SIZE · ALAG RANG', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '2020 · MANI APP', at: 's2+0.3', y: 560, size: 84 } },
  6: { bg: 'yellow', hero: { emoji: '👀', anim: 'bob' }, labels: [{ text: 'UBHRE NISHAAN CHHOO KE DEKHNA...', at: 0.2, until: 's2' }],
       stamp: { text: 'AANKHON KA KAAM!', at: 's2+0.3', size: 84 } },
  7: { cta: true },
};""",
 photos={}, avoid=["exact identification-mark shapes and line counts (sources disagree)", "₹2000 note (withdrawn from circulation)", "claims about how MANI speaks"],
 verify_note="Intaglio raised print, identification mark shapes per denomination, angular lines for the visually impaired (Wikipedia MG New Series; RBI notices), sizes/colours vary, MANI app 2020 (RBI, Business Standard). RBI pages blocked here: snippet only.",
 caption="Note par ubhre nishaan sajaavat nahi hain! Yeh un logon ke liye hain jo dekh nahi sakte 👆\n\nGandhi ji ki tasveer aur kuch chhapaai intaglio printing se ubhri hoti hai. Ek chhota ubhra pehchaan ka nishaan hota hai, har note ka alag shape. Aur kinaaron par tirchhi lines: note ke hisaab se unki ginti badalti hai, toh bina dekhe pata chal jaata hai note kitne ka hai! 2020 mein RBI ne MANI app bhi launch kiya.\n\nSources: RBI, Wikipedia (Mahatma Gandhi New Series), Business Standard.\n\nComment karo: tumhe yeh pata tha? 👇",
 yt_title="Note Par Ubhre Nishaan Kyun? 👆 Na Dekh Paane Waalon Ke Liye | Kya Baat Facts #Shorts",
 comment="Tumhe yeh pata tha? 👇",
 tags=["#KyaBaatFacts", "#PaiseKiKahani", "#IndianCurrency", "#RBI", "#Accessibility", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "NOTE KE UBHRE NISHAAN", "stamp": "BLIND LOGON KE LIYE!", "line": "Feel your banknote", "badge": "PAISE KI KAHANI", "art_shift": 0},
 score_prompt="Warm, curious underscore: soft plucked strings and gentle tabla ticks with a hint of mystery under the setup, a rising touch-and-discover build as the marks are explained, a warm uplifting lift at the 'tell the value without seeing' reveal around 30 seconds, then a heartfelt, light, hopeful groove for the loop ending. No vocals.",
 hooks=[{"hi": "[excited] नोट पर उभरे हुए निशान, सजावट नहीं हैं!", "en": "The raised marks on notes aren't decoration!", "card": ["NOTE KE UBHRE NISHAAN", "BLIND LOGON KE LIYE!"]},
        {"hi": "[curious] बिना देखे, नोट कितने का है, कैसे पता चलता है?", "en": "How do you know a note's value without seeing it?", "card": ["BINA DEKHE", "NOTE PEHCHAANO!"]}])
