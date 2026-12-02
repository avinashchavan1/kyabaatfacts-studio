import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R046", title="Ek desh jahan saal mein 13 mahine: Ethiopia", category="Ajeeb Duniya",
 shots=[
  {"en": "There's a country where a year has 13 months, not 12! And there, it's still the year 2019!",
   "units": ["[excited] एक देश है जहाँ साल में बारह नहीं, तेरह महीने होते हैं!", "[amazed] और वहाँ अभी, साल 2019 चल रहा है!"],
   "card": [["SAAL MEIN 13 MAHINE!", None], ["ABHI 2019 CHAL RAHA!", "#FF4B3E"]]},
  {"en": "This is Ethiopia, in Africa. In its calendar, 12 months have exactly 30 days each...",
   "units": ["[curious] ये है अफ़्रीका का देश, इथियोपिया.", "[playfully] इसके calendar में बारह महीने, पूरे तीस-तीस दिन के होते हैं..."],
   "cite": "timeanddate.com · Ethiopian calendar"},
  {"en": "...and the 13th month, Pagume, is just 5 days long. In a leap year, 6 days!",
   "units": ["[excited] और तेरहवाँ महीना, पागुमे... बस पाँच दिन का!", "[playfully] लीप ईयर में, छह दिन का."],
   "cite": "timeanddate.com · Britannica"},
  {"en": "Their New Year isn't on 1 January, it's usually on 11 September... and they are 7 to 8 years behind us! Kya baat hai!",
   "units": ["[curious] वहाँ नया साल एक जनवरी को नहीं, आमतौर पे ग्यारह सितंबर को आता है...", "[amazed] और वो हमसे सात-आठ साल पीछे चलते हैं!", "क्या बात है!"],
   "cite": "timeanddate.com", "reveal": True},
  {"en": "Why behind? Because they counted the year of Jesus's birth differently, so their year count started later.",
   "units": ["[curious] पीछे क्यों?", "[serious] क्योंकि उन्होंने ईसा मसीह के जन्म का साल, अलग हिसाब से गिना... तो उनकी गिनती बाद में शुरू हुई."],
   "cite": "Britannica · Culture Trip"},
  {"en": "So next time someone says a year has 12 months... tell them, in Ethiopia it has 13!",
   "units": ["[playfully] तो अगली बार कोई कहे साल में बारह महीने होते हैं...", "[excited] बोलना, इथियोपिया में तेरह!"]},
  {"cta": True}],
 claims=[
  {"claim": "The Ethiopian calendar has 13 months: 12 of 30 days and Pagume of 5 days (6 in a leap year)", "ref": "timeanddate.com; Britannica", "sources": ["https://www.timeanddate.com/calendar/ethiopia-calendar.html", "https://www.britannica.com/topic/Ethiopian-calendar"]},
  {"claim": "Ethiopian New Year (1 Meskerem / Enkutatash) usually falls on 11 September (12 September before a Gregorian leap year)", "ref": "timeanddate.com", "sources": ["https://www.timeanddate.com/calendar/ethiopia-calendar.html"]},
  {"claim": "The Ethiopian year count is 7 years behind from 11 Sep to 31 Dec and 8 years behind from 1 Jan to 10 Sep; so in Dec 2026 it is 2019 there", "ref": "timeanddate.com; Culture Trip", "sources": ["https://www.timeanddate.com/calendar/ethiopia-calendar.html", "https://theculturetrip.com/africa/ethiopia/articles/why-is-the-ethiopian-calendar-7-years-behind"]},
  {"claim": "The gap comes from a different calculation of the year of Jesus's birth (annunciation)", "ref": "Britannica; Culture Trip", "sources": ["https://www.britannica.com/topic/Ethiopian-calendar", "https://theculturetrip.com/africa/ethiopia/articles/why-is-the-ethiopian-calendar-7-years-behind"]}],
 research="""# R046 · Ek desh jahan saal mein 13 mahine: Ethiopia (Ajeeb Duniya)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | 13 months: 12×30 + Pagume 5 (6 in leap year) | https://www.timeanddate.com/calendar/ethiopia-calendar.html ; https://www.britannica.com/topic/Ethiopian-calendar |
| C2 | New Year usually 11 Sep (12 Sep before Gregorian leap year) | timeanddate.com |
| C3 | 7 yrs behind 11 Sep–31 Dec, 8 yrs 1 Jan–10 Sep → "2019" in Dec 2026 (re-check the year if posted after 10 Sep 2027 or before 11 Sep 2026... i.e. if posted Jan–Sep 2027 it is still 2019 there; from 11 Sep 2027 it is 2020) | timeanddate.com ; https://theculturetrip.com/africa/ethiopia/articles/why-is-the-ethiopian-calendar-7-years-behind |
| C4 | Different reckoning of the annunciation / birth of Jesus | Britannica ; Culture Trip |

Skipped: the tourism slogan "13 months of sunshine" (marketing, not a fact).

## Proof photo: TODO `adey` (shot 4): Adey Abeba (Bidens) flowers, the yellow flowers of Enkutatash. Openly licensed, no people.
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '🗓️', anim: 'shake' }, counter: { to: 13, unit: 'MAHINE!', at: 's2-0.8', dur: 0.8, y: 640, until: 'end', col: KB.RED }, card: true },
  2: { bg: 'sky', hero: { emoji: '🇪🇹', anim: 'bob' }, labels: [{ text: 'ETHIOPIA · AFRICA', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '12 × 30 DIN', at: 's2+0.2', y: 600, size: 96 } },
  3: { bg: 'sky', hero: { emoji: '✨', anim: 'pulse' }, labels: [{ text: '13VAN MAHINA: PAGUME', at: 0.2, fill: KB.Y }],
       counter: { to: 5, unit: 'DIN KA!', at: 0.6, dur: 1.0, y: 620, until: 's2', col: KB.RED },
       stamp: { text: 'LEAP YEAR MEIN 6!', at: 's2+0.1', y: 620, size: 72 } },
  4: { bg: 'yellow', proof: { key: 'adey', at: 0.4, len: 's2', label: 'ADEY ABEBA · NAYE SAAL KE PHOOL', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🎉', anim: 'pulse' }, big: { text: '11 SEPTEMBER', at: 0.4, until: 's2', y: 560, size: 84 },
       stamp: { text: '7-8 SAAL PEECHHE!', at: 's2+0.2', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'sky', hero: { emoji: '🧮', anim: 'shake' }, labels: [{ text: 'PEECHHE KYUN?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GINTI ALAG HISAAB SE!', at: 's2+0.6', y: 560, size: 68 } },
  6: { bg: 'yellow', hero: { emoji: '🇪🇹', anim: 'bob' }, labels: [{ text: 'SAAL MEIN 12 MAHINE?', at: 0.2, until: 's2' }],
       stamp: { text: 'ETHIOPIA MEIN 13!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"adey": "proof_adey.jpg"},
 avoid=["'13 months of sunshine' slogan as fact", "a fixed '7 years' (it is 7 or 8 depending on the date)"],
 verify_note="13 months (12×30 + Pagume 5/6), New Year usually 11 Sep, 7–8 years behind: timeanddate.com, Britannica. Year '2019' valid 11 Sep 2026–10 Sep 2027.",
 caption="Ek desh jahan saal mein 13 mahine hote hain, aur wahan abhi 2019 chal raha hai! 🇪🇹🗓️\n\nEthiopia ke calendar mein 12 mahine poore 30-30 din ke, aur 13va mahina Pagume bas 5 din ka (leap year mein 6). Naya saal aamtaur pe 11 September ko aata hai, aur woh humse 7-8 saal peechhe chalte hain, kyunki unhone Isa Masih ke janam ka saal alag hisaab se gina.\n\nSources: timeanddate.com, Britannica, Culture Trip.\n\nComment karo: 13va mahina hota toh tum kya karte? 👇",
 yt_title="Saal Mein 13 Mahine? Ethiopia Abhi 2019 Mein Hai! 🇪🇹 | Kya Baat Facts #Shorts",
 comment="13va mahina hota toh kya karte? 👇",
 tags=["#KyaBaatFacts", "#AjeebDuniya", "#Ethiopia", "#Calendar", "#Facts", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SAAL MEIN 13 MAHINE!", "stamp": "ABHI 2019!", "line": "Ethiopia's 13-month calendar", "badge": "AJEEB DUNIYA", "art_shift": 0},
 score_prompt="Warm, playful world-music underscore: Ethiopian-flavoured krar-like plucks and light hand percussion, curious and bouncy through the setup, a joyful lift at the '7 to 8 years behind' reveal around 30 seconds, upbeat for the loop. No vocals.",
 hooks=[{"hi": "[excited] एक देश है जहाँ साल में बारह नहीं, तेरह महीने होते हैं!", "en": "A country with 13 months a year!", "card": ["SAAL MEIN", "13 MAHINE!"]},
        {"hi": "[amazed] एक देश में अभी साल 2019 चल रहा है... सच में!", "en": "In one country it's still 2019. Really!", "card": ["YAHAN ABHI", "2019 CHAL RAHA!"]}])
