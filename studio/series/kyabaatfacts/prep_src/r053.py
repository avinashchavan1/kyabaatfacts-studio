import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R053", title="Bharat ki pehli film: Raja Harishchandra (1913)", category="Bharat Ka Pehla",
 shots=[
  {"en": "In India's first feature film, the heroine was played... by a man!",
   "units": ["[excited] भारत की पहली फ़ीचर फ़िल्म में, हीरोइन का रोल...", "[amazed] एक आदमी ने किया था!"],
   "card": [["PEHLI FILM KI HEROINE", None], ["EK AADMI THA!", "#FF4B3E"]]},
  {"en": "In 1913, Dadasaheb Phalke made 'Raja Harishchandra': a silent film, with the words on screen in Marathi.",
   "units": ["[curious] उन्नीस सौ तेरह में, दादासाहेब फाल्के ने बनाई, 'राजा हरिश्चंद्र'.", "[playfully] बिना आवाज़ की फ़िल्म... और पर्दे पे लिखे शब्द, मराठी में!"],
   "cite": "Public Domain Review · Scroll"},
  {"en": "Where did the idea come from? Phalke watched a film, 'The Life of Christ', and thought: why not our Ram and Krishna on screen?",
   "units": ["[curious] आइडिया कहाँ से आया? फाल्के ने एक फ़िल्म देखी, 'द लाइफ़ ऑफ़ क्राइस्ट'...", "[excited] और सोचा, हमारे राम और कृष्ण पर्दे पे क्यों नहीं?"],
   "cite": "ThePrint · Britannica"},
  {"en": "But finding a heroine was hard: back then women weren't willing to act... so Queen Taramati was played by a man! Kya baat hai!",
   "units": ["[serious] पर हीरोइन ढूँढना मुश्किल था. उस ज़माने में औरतें एक्टिंग के लिए तैयार नहीं थीं...", "[amazed] तो रानी तारामती का रोल, एक आदमी ने किया!", "क्या बात है!"],
   "cite": "Scroll · The Quint", "reveal": True},
  {"en": "It released on 3 May 1913 at Bombay's Coronation Cinema. And today India's top film award carries his name: the Dadasaheb Phalke Award, since 1969.",
   "units": ["[curious] तीन मई उन्नीस सौ तेरह को, बॉम्बे के कोरोनेशन सिनेमा में रिलीज़ हुई.", "[excited] और आज सिनेमा का सबसे बड़ा अवॉर्ड, उन्हीं के नाम पे है: दादासाहेब फाल्के अवॉर्ड, उन्नीस सौ उनहत्तर से!"],
   "cite": "PIB · Britannica"},
  {"en": "So next time you watch a film... remember, it all began with a silent film whose heroine was a man!",
   "units": ["[playfully] तो अगली बार फ़िल्म देखो...", "[excited] याद रखना, शुरुआत एक साइलेंट फ़िल्म से हुई, जिसकी हीरोइन भी आदमी था!"]},
  {"cta": True}],
 claims=[
  {"claim": "Raja Harishchandra (1913), directed and produced by Dadasaheb Phalke, is considered India's first full-length feature film; silent, with Marathi intertitles", "ref": "Public Domain Review; Scroll", "sources": ["https://publicdomainreview.org/collection/raja-harishchandra-1913/", "https://scroll.in/reel/836441/here-is-what-went-into-the-making-of-the-first-indian-feature-film"]},
  {"claim": "Phalke was inspired after watching the silent film The Life of Christ, imagining Indian gods on screen", "ref": "ThePrint; Britannica", "sources": ["https://theprint.in/theprint-profile/dadasaheb-phalke-the-painter-photographer-who-set-india-on-the-course-to-film-making/193568", "https://www.britannica.com/biography/Dhundiraj-Govind-Phalke"]},
  {"claim": "Phalke could not find women willing to act, so men played the female roles, including Taramati", "ref": "Scroll; The Quint", "sources": ["https://scroll.in/reel/836441/here-is-what-went-into-the-making-of-the-first-indian-feature-film", "https://www.thequint.com/entertainment/indian-cinema/making-of-raja-harishchandra-india-first-feature-film"]},
  {"claim": "Theatrical release 3 May 1913 at the Coronation Cinematograph, Girgaon, Bombay (premiere 21 April 1913 at the Olympia Theatre)", "ref": "Scroll; Public Domain Review", "sources": ["https://scroll.in/reel/836441/here-is-what-went-into-the-making-of-the-first-indian-feature-film"]},
  {"claim": "The Government of India instituted the Dadasaheb Phalke Award in 1969; India's highest award in cinema", "ref": "PIB; Britannica", "sources": ["https://pib.gov.in/PressReleasePage.aspx?PRID=1690048"]}],
 research="""# R053 · Bharat ki pehli film: Raja Harishchandra (1913) (Bharat Ka Pehla)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | First full-length Indian feature (framed "feature film"; Pundalik 1912 debate avoided); silent, Marathi intertitles | https://publicdomainreview.org/collection/raja-harishchandra-1913/ ; https://scroll.in/reel/836441/here-is-what-went-into-the-making-of-the-first-indian-feature-film |
| C2 | Inspired by The Life of Christ (date of viewing varies: 1910/1906) | ThePrint ; Britannica |
| C3 | No women would act → men played female roles incl. Taramati (actor's name disputed: Salunke vs Sane → not named) | Scroll ; The Quint |
| C4 | Release 3 May 1913, Coronation Cinema, Girgaon (premiere 21 Apr, Olympia) | Scroll |
| C5 | Phalke Award since 1969 | https://pib.gov.in/PressReleasePage.aspx?PRID=1690048 |

No photos: the 1913 stills show identifiable actors. Drawn film strip + emojis.
""",
 vis_js="""function r53Reel(c, u, t, y = 1030) {
  const q = kbPop(u, 0.1); if (q <= 0) return;
  c.save(); c.translate(540, y); c.scale(q, q); c.rotate(Math.sin(t * 1.3) * 0.04);
  c.fillStyle = KB.INK; c.beginPath(); c.roundRect(-430, -130, 860, 260, 20); c.fill();
  const off = (t * 120) % 90;
  c.fillStyle = '#fff'; for (let x = -460 + off; x < 440; x += 90) { c.fillRect(x, -115, 40, 26); c.fillRect(x, 89, 40, 26); }
  c.fillStyle = '#E9E3D3'; for (let i = -1; i <= 1; i++) { c.beginPath(); c.roundRect(i * 280 - 120, -78, 240, 156, 10); c.fill(); }
  text(c, 'RAJA', -280, 18, { size: 54, weight: 900, color: KB.INK, shadow: 0 });
  text(c, 'HARISH', 0, 18, { size: 54, weight: 900, color: KB.INK, shadow: 0 });
  text(c, 'CHANDRA', 280, 18, { size: 48, weight: 900, color: KB.INK, shadow: 0 });
  c.restore();
}
const VIS = {
  1: { bg: 'night', hero: { emoji: '🎬', anim: 'pulse' }, hero2: { emoji: '🎭', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'night', draw: (c, u, t) => r53Reel(c, u, t), labels: [{ text: '1913 · DADASAHEB PHALKE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SILENT FILM!', at: 's2+0.2', y: 600, size: 84 } },
  3: { bg: 'night', hero: { emoji: '🎞️', anim: 'bob' }, labels: [{ text: "'THE LIFE OF CHRIST' DEKHI", at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🏹', at: 's2', anim: 'pulse' }, stamp: { text: 'RAM AUR KRISHNA PARDE PE!', at: 's2+0.6', y: 560, size: 64 } },
  4: { bg: 'night', hero: { emoji: '👑', anim: 'bob' }, labels: [{ text: 'HEROINE KAHAN SE?', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '🧔', at: 's2', anim: 'shake' }, stamp: { text: 'RANI TARAMATI = EK AADMI!', at: 's2+0.3', y: 560, size: 62 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🎟️', anim: 'pulse' }, big: { text: '3 MAY 1913', at: 0.4, until: 's2', y: 520, size: 100, col: KB.Y },
       hero2: { emoji: '🏆', at: 's2', anim: 'pulse' }, stamp: { text: 'PHALKE AWARD · 1969 SE', at: 's2+0.3', y: 560, size: 66 } },
  6: { bg: 'night', draw: (c, u, t) => r53Reel(c, u, t), labels: [{ text: 'AGLI BAAR FILM DEKHO...', at: 0.2, until: 's2' }],
       stamp: { text: 'HEROINE BHI AADMI THA!', at: 's2+0.3', y: 600, size: 68 } },
  7: { cta: true },
};""",
 avoid=["naming the actor who played Taramati (disputed)", "'first Indian film ever' (Pundalik 1912 debate): say 'first feature film'", "film stills with identifiable people"],
 verify_note="Raja Harishchandra 1913, silent, Marathi intertitles (PDR, Scroll); Life of Christ inspiration (ThePrint, Britannica); men in female roles (Scroll, Quint); release 3 May 1913 Coronation Cinema; Phalke Award 1969 (PIB).",
 caption="Bharat ki pehli feature film mein heroine ka role ek aadmi ne kiya tha! 🎬🎭\n\n1913 mein Dadasaheb Phalke ne banayi 'Raja Harishchandra': bina awaaz ki film, parde pe Marathi shabd. Idea aaya 'The Life of Christ' film dekh ke: hamare Ram aur Krishna parde pe kyun nahi? Us zamaane mein auratein acting ke liye taiyaar nahi thi, toh rani Taramati ka role ek aadmi ne kiya. 3 May 1913 ko Bombay ke Coronation Cinema mein release hui!\n\nSources: Public Domain Review, Scroll, The Quint, ThePrint, Britannica, PIB.\n\nComment karo: tumhari favourite purani film? 👇",
 yt_title="Bharat Ki Pehli Film Ki Heroine Ek Aadmi Tha! 🎬 | Kya Baat Facts #Shorts",
 comment="Favourite purani film? 👇",
 tags=["#KyaBaatFacts", "#BharatKaPehla", "#IndianCinema", "#DadasahebPhalke", "#History", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "PEHLI FILM KI HEROINE", "stamp": "EK AADMI THA!", "line": "India's first feature film, 1913", "badge": "BHARAT KA PEHLA", "art_shift": 0},
 score_prompt="Vintage silent-film underscore with an Indian twist: jaunty ragtime-style piano with harmonium and light tabla, a flickering projector rhythm, a playful dramatic sting at the 'Taramati was played by a man' reveal around 30 seconds, upbeat for the loop. No vocals.",
 hooks=[{"hi": "[excited] भारत की पहली फ़ीचर फ़िल्म में, हीरोइन का रोल एक आदमी ने किया था!", "en": "India's first film heroine was a man!", "card": ["PEHLI FILM KI HEROINE", "EK AADMI THA!"]},
        {"hi": "[curious] भारत की पहली फ़िल्म में, एक भी आवाज़ नहीं थी!", "en": "India's first film had no sound at all!", "card": ["PEHLI FILM MEIN", "AWAAZ HI NAHI!"]}])
