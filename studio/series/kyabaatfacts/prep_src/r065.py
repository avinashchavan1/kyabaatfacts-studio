import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R065", title="Nepal ka jhanda chaukor kyun nahi?", category="Ajeeb Duniya",
 shots=[
  {"en": "Every country's national flag is a rectangle... except one: Nepal!",
   "units": ["[excited] हर देश का झंडा चौकोर है...", "[amazed] सिर्फ़ एक को छोड़कर... नेपाल!"],
   "card": [["SAB JHANDE CHAUKOR...", None], ["NEPAL KA NAHI!", "#FF4B3E"]]},
  {"en": "Nepal's flag is two triangles stacked one above the other: crimson, with a blue border.",
   "units": ["[curious] नेपाल का झंडा, दो त्रिकोण हैं, एक के ऊपर एक.", "[playfully] गहरा लाल रंग, और नीला बॉर्डर!"],
   "cite": "Britannica"},
  {"en": "The top triangle has a white moon, the bottom one a white sun. And before 1962, both even had faces!",
   "units": ["[curious] ऊपर वाले त्रिकोण में सफ़ेद चाँद, नीचे वाले में सफ़ेद सूरज.", "[amazed] और उन्नीस सौ बासठ से पहले, दोनों के चेहरे भी थे!"],
   "cite": "Britannica · Flags of the World"},
  {"en": "And here's the best part: Nepal's constitution itself explains how to draw the flag, with ruler and compass, in 24 steps! Kya baat hai!",
   "units": ["[curious] और सबसे मज़ेदार: नेपाल के संविधान में ख़ुद लिखा है, कि झंडा कैसे बनाना है...", "[amazed] रूलर और कम्पास से, चौबीस स्टेप्स में!", "क्या बात है!"],
   "cite": "Constitution of Nepal, Schedule 1 · Flags of the World", "reveal": True},
  {"en": "The shape comes from two old pennants joined together. Today's version was adopted on 16 December 1962.",
   "units": ["[curious] ये आकार, दो पुरानी तिकोनी झंडियों को जोड़कर बना है.", "[serious] आज वाला रूप, सोलह दिसंबर उन्नीस सौ बासठ को अपनाया गया."],
   "cite": "Flags of the World · Britannica"},
  {"en": "So next time you see the world's flags... only one won't be a rectangle: Nepal's!",
   "units": ["[playfully] तो अगली बार दुनिया के झंडे देखो...", "[excited] सिर्फ़ एक चौकोर नहीं होगा... नेपाल का!"]},
  {"cta": True}],
 claims=[
  {"claim": "Nepal is the only country with a non-rectangular national flag: two stacked triangular pennants, crimson with a blue border", "ref": "Britannica", "sources": ["https://britannica.com/topic/flag-of-Nepal"]},
  {"claim": "The upper pennant has a white moon, the lower a white sun; before 1962 both had faces", "ref": "Britannica; Flags of the World", "sources": ["https://britannica.com/topic/flag-of-Nepal", "https://crwflags.com/fotw/FLAGS/np.html"]},
  {"claim": "Schedule 1 of Nepal's constitution sets out the flag's geometric construction (ruler and compass, 24 steps)", "ref": "Constitution of Nepal, Schedule 1; Flags of the World", "sources": ["https://nepallaws.com/?p=38031", "https://crwflags.com/fotw/flags/np-law.html"]},
  {"claim": "The shape combines two single pennants; the current flag was adopted on 16 December 1962", "ref": "Flags of the World; Britannica", "sources": ["https://crwflags.com/fotw/FLAGS/np.html", "https://britannica.com/topic/flag-of-Nepal"]}],
 research="""# R065 · Nepal ka jhanda chaukor kyun nahi? (Ajeeb Duniya)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Only non-rectangular national flag; two pennants, crimson, blue border | https://britannica.com/topic/flag-of-Nepal |
| C2 | Moon top, sun bottom; faces before 1962 | Britannica ; https://crwflags.com/fotw/FLAGS/np.html |
| C3 | Constitution Schedule 1: ruler-and-compass construction, 24 steps | https://nepallaws.com/?p=38031 ; https://crwflags.com/fotw/flags/np-law.html |
| C4 | Two pennants combined; adopted 16 Dec 1962 | FOTW ; Britannica |

Skipped: symbolism claims (sun = resolve, moon = calm; "as long as the sun and moon") — only blog-level sources.
No photos: the flag is drawn (`r65Flag`), simplified (not the exact constitutional geometry).
""",
 vis_js="""function r65Flag(c, u, t, at = 0.1, y = 1000, s = 1) {
  const q = kbPop(u, at); if (q <= 0) return;
  c.save(); c.translate(540, y + Math.sin(t * 1.8) * 8); c.scale(q * s, q * s); c.rotate(Math.sin(t * 1.2) * 0.03);
  const P = [[-200, -260], [200, -20], [-60, -20], [200, 260], [-200, 260]];
  const path = () => { c.beginPath(); c.moveTo(P[0][0], P[0][1]); for (const p of P.slice(1)) c.lineTo(p[0], p[1]); c.closePath(); };
  c.fillStyle = '#003893'; c.save(); c.translate(10, 10); path(); c.restore(); c.lineJoin = 'round';
  c.strokeStyle = '#003893'; c.lineWidth = 34; path(); c.stroke();
  c.fillStyle = '#DC143C'; path(); c.fill();
  c.fillStyle = '#fff';
  c.beginPath(); c.arc(-120, -95, 44, 0, Math.PI); c.fill();
  c.fillStyle = '#DC143C'; c.beginPath(); c.arc(-120, -108, 40, 0, Math.PI); c.fill();
  c.fillStyle = '#fff'; c.beginPath(); c.arc(-120, -88, 24, Math.PI, 0); c.fill();
  for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6 + t * 0.4; c.beginPath(); c.moveTo(-100 + Math.cos(a) * 66, 150 + Math.sin(a) * 66); c.lineTo(-100 + Math.cos(a + 0.18) * 44, 150 + Math.sin(a + 0.18) * 44); c.lineTo(-100 + Math.cos(a - 0.18) * 44, 150 + Math.sin(a - 0.18) * 44); c.fill(); }
  c.beginPath(); c.arc(-100, 150, 40, 0, Math.PI * 2); c.fill();
  c.restore();
}
const VIS = {
  1: { bg: 'sky', hero: { emoji: '🏳️', anim: 'bob' }, draw: (c, u, t, sh) => { if (u > kbT('s2', sh)) r65Flag(c, u, t, kbT('s2', sh)); }, card: true },
  2: { bg: 'sky', draw: (c, u, t) => r65Flag(c, u, t), labels: [{ text: 'DO TRIKON, EK KE UPAR EK', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'LAAL + NEELA BORDER', at: 's2+0.2', y: 560, size: 70 } },
  3: { bg: 'sky', draw: (c, u, t) => r65Flag(c, u, t), labels: [{ text: 'UPAR CHAAND · NEECHE SURAJ', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1962 SE PEHLE CHEHRE BHI!', at: 's2+0.3', y: 560, size: 62 } },
  4: { bg: 'yellow', hero: { emoji: '📐', anim: 'shake' }, labels: [{ text: 'SAMVIDHAAN MEIN TAREEKA', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { to: 24, unit: 'STEPS!', at: 's2+0.2', dur: 1.0, y: 470, col: KB.RED }, stamp: { text: 'RULER + COMPASS', at: 's2+1.2', y: 580, size: 72 }, kya: 's3' },
  5: { bg: 'sky', draw: (c, u, t) => r65Flag(c, u, t), labels: [{ text: 'DO JHANDIYAAN JUDI', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '16 DEC 1962', at: 's2+0.2', y: 560, size: 96, col: KB.RED } },
  6: { bg: 'sky', draw: (c, u, t) => r65Flag(c, u, t), labels: [{ text: 'DUNIYA KE JHANDE...', at: 0.2, until: 's2' }],
       stamp: { text: 'SIRF NEPAL KA ALAG!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 avoid=["unsourced symbolism (Himalayas, Hindu/Buddhist, 'as long as sun and moon')", "claiming the drawn flag is the exact constitutional geometry"],
 verify_note="Only non-rectangular flag, two pennants, moon/sun, faces before 1962, adopted 16 Dec 1962 (Britannica, FOTW); constitutional 24-step construction (Constitution Schedule 1, FOTW).",
 caption="Har desh ka jhanda chaukor hai, sirf ek ko chhod ke: Nepal! 🇳🇵\n\nNepal ka jhanda do trikon hai, ek ke upar ek: gehra laal, neela border, upar chaand aur neeche suraj (1962 se pehle dono ke chehre bhi the!). Aur sabse mazedaar: Nepal ke samvidhaan mein khud likha hai jhanda kaise banana hai, ruler aur compass se, 24 steps mein!\n\nSources: Britannica, Constitution of Nepal (Schedule 1), Flags of the World.\n\nComment karo: tumhe kaun sa jhanda sabse sundar lagta hai? 👇",
 yt_title="Nepal Ka Jhanda Chaukor Kyun Nahi? 🇳🇵 | Kya Baat Facts #Shorts",
 comment="Sabse sundar jhanda? 👇",
 tags=["#KyaBaatFacts", "#AjeebDuniya", "#Nepal", "#Flags", "#Facts", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SAB JHANDE CHAUKOR...", "stamp": "NEPAL KA NAHI!", "line": "The world's only non-rectangular flag", "badge": "AJEEB DUNIYA", "art_shift": 0},
 score_prompt="Bright, curious Himalayan-flavoured underscore: plucked strings, light singing-bowl shimmer and a bouncy madal-style drum, a clever 'aha' lift at the '24 steps in the constitution' reveal around 30 seconds, cheerful for the loop. No vocals.",
 hooks=[{"hi": "[excited] हर देश का झंडा चौकोर है... सिर्फ़ एक को छोड़कर, नेपाल!", "en": "Every flag is a rectangle, except Nepal's!", "card": ["SAB JHANDE CHAUKOR...", "NEPAL KA NAHI!"]},
        {"hi": "[amazed] एक देश के संविधान में, झंडा बनाने के चौबीस स्टेप्स लिखे हैं!", "en": "A constitution with 24 steps to draw the flag!", "card": ["JHANDA BANAO", "24 STEPS MEIN!"]}])
