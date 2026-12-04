import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R191", title="29 February har 4 saal mein - par 2100 mein nahi!", category="Numbers Ka Jaadu",
 shots=[
  {"en": "29 February comes every 4 years... but in 2100, it won't come at all!",
   "units": ["[excited] उनतीस फ़रवरी, हर चार साल में आती है...", "[amazed] पर दो हज़ार सौ में, आएगी ही नहीं!"],
   "card": [["29 FEBRUARY?", None], ["2100 MEIN NAHI!", "#FF4B3E"]]},
  {"en": "Earth takes a little less than 365 and a quarter days to go around the Sun. So, every 4 years, we add one extra day.",
   "units": ["[curious] धरती को, सूरज का एक चक्कर लगाने में, सवा तीन सौ पैंसठ दिन से, थोड़ा कम लगता है.", "[curious] इसलिए, हर चार साल में, हम एक दिन extra जोड़ते हैं."],
   "cite": "Wikipedia: Leap year"},
  {"en": "But that rule adds a bit too much: almost 11 minutes every year. Over 400 years, that's about 3 extra days!",
   "units": ["[curious] पर ये रूल, थोड़ा ज़्यादा जोड़ देता है: हर साल, लगभग ग्यारह मिनट.", "[surprised] चार सौ साल में, ये बन जाते हैं, लगभग तीन extra दिन!"],
   "cite": "Wikipedia: Gregorian calendar · Leap year"},
  {"en": "So in 1582, Pope Gregory the Thirteenth's calendar added a rule: a year divisible by 100 is NOT a leap year, unless it's also divisible by 400.",
   "units": ["[curious] तो पंद्रह सौ बयासी में, पोप ग्रेगरी तेरहवें के कैलेंडर ने, एक नया रूल जोड़ा:", "[intense] जो साल सौ से कटे, वो लीप ईयर नहीं, जब तक वो चार सौ से भी न कटे!"],
   "cite": "Wikipedia: Gregorian calendar · timeanddate"},
  {"en": "That's why 2000 was a leap year, 1900 was not... and 2100 won't be either! Kya baat hai!",
   "units": ["[excited] इसीलिए, दो हज़ार लीप ईयर था, उन्नीस सौ नहीं था...", "[amazed] और दो हज़ार सौ भी, नहीं होगा!", "क्या बात है!"],
   "cite": "Wikipedia: Leap year · timeanddate", "reveal": True},
  {"en": "And to fix the old error, 10 days simply vanished: 4 October 1582 was followed straight by 15 October!",
   "units": ["[curious] और पुरानी गड़बड़ ठीक करने के लिए, दस दिन, ग़ायब कर दिए गए:", "[amazed] चार अक्टूबर, पंद्रह सौ बयासी के बाद, सीधा, पंद्रह अक्टूबर आया!"],
   "cite": "Wikipedia: Gregorian calendar"},
  {"en": "So after 2096, the next 29 February... comes in 2104!",
   "units": ["[playfully] तो दो हज़ार छियानवे के बाद, अगली उनतीस फ़रवरी...", "[excited] आएगी, दो हज़ार एक सौ चार में!"]},
  {"cta": True}],
 claims=[
  {"claim": "The astronomical (tropical) year is slightly less than 365.25 days (about 365.2422); the Julian rule adds a leap day every 4 years", "ref": "Wikipedia: Leap year; Wikipedia: Gregorian calendar", "sources": ["https://en.wikipedia.org/wiki/Leap_year", "https://en.wikipedia.org/wiki/Gregorian_calendar"]},
  {"claim": "The Julian year is almost 11 minutes longer than the tropical year; over four centuries this adds about three extra days", "ref": "Wikipedia: Gregorian calendar; Wikipedia: Leap year", "sources": ["https://en.wikipedia.org/wiki/Gregorian_calendar", "https://en.wikipedia.org/wiki/Leap_year"]},
  {"claim": "The Gregorian calendar (1582, Pope Gregory XIII): years divisible by 100 are not leap years unless divisible by 400", "ref": "Wikipedia: Gregorian calendar; timeanddate", "sources": ["https://en.wikipedia.org/wiki/Gregorian_calendar", "https://www.timeanddate.com/date/leapyear.html"]},
  {"claim": "2000 was a leap year; 1900 was not; 2100 will not be", "ref": "Wikipedia: Leap year; timeanddate", "sources": ["https://en.wikipedia.org/wiki/Leap_year", "https://www.timeanddate.com/date/leapyear.html"]},
  {"claim": "At the switch, 10 days were deleted: Thursday 4 October 1582 was followed by Friday 15 October 1582", "ref": "Wikipedia: Gregorian calendar", "sources": ["https://en.wikipedia.org/wiki/Gregorian_calendar"]}],
 research="""# R191 · 29 February har 4 saal mein - par 2100 mein nahi! (Numbers Ka Jaadu)

Researched 4 Dec 2026. Network note: only Wikipedia/Wikimedia pages could be opened with curl in this session; timeanddate / USNO were checked through web-search result text ("snippet only").

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Tropical year slightly < 365.25 d (365.2422); Julian: +1 day every 4 years | https://en.wikipedia.org/wiki/Leap_year ; https://en.wikipedia.org/wiki/Gregorian_calendar | page read (both) |
| C2 | Julian year almost 11 min too long; ~3 extra days per 400 years | Wikipedia Gregorian calendar ("almost 11 minutes longer") ; Wikipedia Leap year ("about three extra days") | page read (both) |
| C3 | 1582 Gregory XIII rule: /100 not leap unless /400 | Wikipedia Gregorian calendar & Leap year ; timeanddate (archived) | Wikipedia page read; timeanddate snippet only |
| C4 | 2000 leap; 1900 not; 2100 not | Wikipedia Leap year (1700/1800/1900 not, 1600/2000 yes) ; Wikipedia Gregorian calendar (lists 2100) ; timeanddate | Wikipedia page read; timeanddate snippet only |
| C5 | 4 Oct 1582 → 15 Oct 1582, 10 days deleted | Wikipedia Gregorian calendar | page read |

Loop line (2096 → 2104) follows directly from the rule. Skipped: Britain's 1752 switch and India's adoption date (not needed).
## Proof photo: `earth` (shot 2) NASA Blue Marble (public domain). Other shots drawn art.
""",
 vis_js="""// a drawn calendar page "29 FEB" (the 📅 emoji shows "July 17"); cross: true draws a red X at a time
function calArt(c, u, t, sh, o = {}) {
  const q = backOut(map(u, 0.05, 0.5)); if (q <= 0) return;
  c.save(); c.translate(540, 1000 + Math.sin(t * 2.2) * 12); c.rotate(kbWiggle(t, 0.04, 2.4)); c.scale(q, q);
  kbPanel(c, -210, -230, 420, 460, KB.W, 34, 16);
  c.fillStyle = KB.RED; c.beginPath(); c.roundRect(-205, -225, 410, 120, [30, 30, 0, 0]); c.fill();
  text(c, o.mon ?? 'FEB', 0, -140, { size: 76, weight: 900, font: 'Montserrat', color: KB.W, shadow: 0 });
  text(c, o.day ?? '29', 0, 140, { size: 230, weight: 900, font: 'Montserrat', color: KB.INK, shadow: 0 });
  if (o.cross !== undefined) { const k = easeOut(map(u, kbT(o.cross, sh), kbT(o.cross, sh) + 0.4)); if (k > 0) { c.strokeStyle = KB.RED; c.lineWidth = 30; c.lineCap = 'round';
    c.beginPath(); c.moveTo(-170, -60); c.lineTo(-170 + 340 * k, -60 + 260 * k); c.stroke(); if (k > 0.5) { const k2 = (k - 0.5) * 2; c.beginPath(); c.moveTo(170, -60); c.lineTo(170 - 340 * k2, -60 + 260 * k2); c.stroke(); } } }
  c.restore();
  if (o.cross !== undefined) kbBurst(c, 540, 1000, u, kbT(o.cross, sh) + 0.4, 12, 260, [KB.Y, KB.W, KB.RED], 3);
}
const VIS = {
  1: { bg: 'yellow', draw: (c, u, t, sh) => calArt(c, u, t, sh, { cross: 's2+0.3' }), card: true },
  2: { bg: 'space', proof: { key: 'earth', at: 0.3, len: 4.3, label: 'ASLI · DHARTI (NASA)', credit: 'NASA · Apollo 17 · public domain', focus: [0.5, 0.5], zoom: 1.3, notes: [{ x: 0.5, y: 0.5, r: 0.3, at: 1.4, text: '1 CHAKKAR: ~365.24 DIN', tx: 0.5, ty: 0.9 }] },
       hero: { emoji: '🌍', anim: 'spin' }, stamp: { text: 'HAR 4 SAAL: +1 DIN', at: 's2+0.4', y: 560, size: 84 } },
  3: { bg: 'night', hero: { emoji: '⏱️', anim: 'pulse' }, counter: { from: 0, to: 11, unit: 'MIN / SAAL', at: 0.6, dur: 1.3, y: 520, col: KB.Y, size: 110, until: 's2' },
       stamp: { text: '400 SAAL = ~3 DIN!', at: 's2+0.4', y: 560, size: 90 } },
  4: { bg: 'yellow', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: '1582 · NAYA RULE', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['÷ 4 → LEAP YEAR', '÷ 100 → NAHI', '÷ 400 → PHIR SE LEAP!'], times: ['s2', 's2+1.4', 's2+2.8'], y: 450 } },
  5: { bg: 'yellow', hero: { emoji: '🗓️', anim: 'shake' }, list: { items: ['2000 · LEAP YEAR', '1900 · NAHI', '2100 · NAHI!'], times: [0.5, 1.8, 's2'], y: 450 }, kya: 's3' },
  6: { bg: 'sunset', hero: { emoji: '⏳', anim: 'pulse' }, labels: [{ text: '10 DIN GAAYAB!', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '4 OCT → 15 OCT', at: 's2+0.3', y: 560, size: 96, col: KB.W }, stamp: { text: '1582', at: 's2+1.5', y: 720, size: 100 } },
  7: { bg: 'yellow', draw: (c, u, t, sh) => calArt(c, u, t, sh), labels: [{ text: '2096 KE BAAD...', at: 0.2, until: 's2' }],
       stamp: { text: 'AGLI 29 FEB: 2104!', at: 's2+0.3', size: 86 } },
  8: { cta: true },
};""",
 media=[{"file": "src/proof_earth.jpg", "what": "Earth seen by the Apollo 17 crew (Blue Marble, 1972)", "source": "https://images.nasa.gov/details/as17-148-22727", "license": "public domain", "credit": "NASA / NASA", "shot": 2}],
 photos={"earth": "proof_earth.jpg"},
 avoid=["'a year is exactly 365.25 days'", "'2000 was not a leap year'"],
 verify_note="Year slightly less than 365.25 days, Julian rule ~11 min/year too long (~3 days per 400 years), 1582 Gregorian /100 /400 rule, 2000 leap / 1900 and 2100 not, 4 Oct → 15 Oct 1582 (Wikipedia Leap year / Gregorian calendar, timeanddate).",
 caption="29 February har 4 saal mein aati hai... par 2100 mein aayegi hi nahi! 📅\n\nDharti ko Sooraj ka ek chakkar lagaane mein sava 365 din se thoda kam lagta hai. Har 4 saal +1 din ka rule thoda zyaada jodta hai: har saal lagbhag 11 minute, yaani 400 saal mein ~3 din! Isliye 1582 mein Pope Gregory XIII ke calendar ne rule joda: jo saal 100 se kate woh leap year nahi, jab tak 400 se bhi na kate. Isliye 2000 leap year tha, 1900 nahi, aur 2100 bhi nahi hoga! (Aur 1582 mein 4 October ke baad seedha 15 October aaya!)\n\nSources: Wikipedia (Leap year, Gregorian calendar), timeanddate.\nPhoto: NASA (public domain).\n\nComment karo: tumhare ghar mein kisi ka birthday 29 Feb ko hai? 👇",
 yt_title="2100 Mein 29 February Nahi Aayegi! 📅 | Kya Baat Facts #Shorts",
 comment="29 Feb waala birthday kisi ka? 👇",
 tags=["#KyaBaatFacts", "#NumbersKaJaadu", "#LeapYear", "#Calendar", "#Maths", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "29 FEBRUARY?", "stamp": "2100 MEIN NAHI!", "line": "The 100 / 400 rule", "badge": "NUMBERS KA JAADU", "art_shift": 0},
 score_prompt="Clockwork puzzle underscore: ticking clocks, plucked strings and a light marimba ostinato under the setup, a building tension as the 11-minute error adds up, a bright satisfying 'click' lift with brass at the '2100 won't be a leap year' reveal around 28 seconds, a whoosh for the vanished 10 days, then a bouncy playful groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] उनतीस फ़रवरी, दो हज़ार सौ में, आएगी ही नहीं!", "en": "In 2100, there will be no 29 February!", "card": ["29 FEBRUARY?", "2100 MEIN NAHI!"]},
        {"hi": "[curious] पंद्रह सौ बयासी में, दस दिन, कैलेंडर से ग़ायब हो गए!", "en": "In 1582, ten days vanished from the calendar!", "card": ["1582 MEIN", "10 DIN GAAYAB!"]}])
