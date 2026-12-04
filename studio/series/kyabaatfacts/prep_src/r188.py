import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R188", title="₹1 ka note RBI nahi, sarkar chhaapti hai!", category="Paise Ki Kahani",
 shots=[
  {"en": "The ₹1 note is not issued by RBI! It comes from the Government of India itself.",
   "units": ["[excited] एक रुपये का नोट, RBI जारी नहीं करता!", "[amazed] ये आता है, सीधे भारत सरकार से!"],
   "card": [["₹1 KA NOTE", None], ["RBI KA NAHI!", "#FF4B3E"]]},
  {"en": "₹10, ₹100, ₹500: all these notes are issued by the Reserve Bank of India, and they carry the RBI Governor's signature.",
   "units": ["[curious] दस, सौ, पाँच सौ, ये सारे नोट, रिज़र्व बैंक जारी करता है...", "[curious] और इन पर, RBI गवर्नर का साइन होता है."],
   "cite": "Wikipedia: Indian rupee · RBI"},
  {"en": "But the ₹1 note is issued by the Government of India. So it has the signature of the Finance Secretary, not the RBI Governor! Kya baat hai!",
   "units": ["[curious] पर एक रुपये का नोट, भारत सरकार जारी करती है.", "[amazed] इसलिए उस पर, RBI गवर्नर नहीं, वित्त सचिव, यानी Finance Secretary का साइन होता है!", "क्या बात है!"],
   "cite": "Wikipedia: Indian 1-rupee note · RBI press release", "reveal": True},
  {"en": "And at the top it says 'Government of India', in Hindi and English, where other notes say 'Reserve Bank of India'.",
   "units": ["[excited] और ऊपर लिखा होता है, भारत सरकार, Government of India...", "[playfully] जहाँ बाक़ी नोटों पर, रिज़र्व बैंक ऑफ़ इंडिया लिखा होता है."],
   "cite": "RBI press release (2015)"},
  {"en": "The ₹1 note first came in 1917, during World War One, to save metal for coins.",
   "units": ["[curious] एक रुपये का नोट, पहली बार उन्नीस सौ सत्रह में आया...", "[curious] पहले विश्व युद्ध के दौरान, सिक्कों का metal बचाने के लिए."],
   "cite": "Wikipedia: Indian 1-rupee note · Indian rupee"},
  {"en": "Its printing stopped in 1994 because of the cost, and after more than 20 years, it came back in 2015.",
   "units": ["[serious] उन्नीस सौ चौरानवे में, ख़र्चे की वजह से, इसकी छपाई बंद हो गई...", "[excited] और बीस साल से ज़्यादा बाद, दो हज़ार पंद्रह में, ये फिर लौट आया!"],
   "cite": "Wikipedia: Indian 1-rupee note · RBI press release (2015)"},
  {"en": "So next time you hold a ₹1 note, check the signature: not RBI... the government!",
   "units": ["[playfully] तो अगली बार, एक रुपये का नोट हाथ में आए, तो साइन देखना...", "[excited] RBI नहीं, सरकार!"]},
  {"cta": True}],
 claims=[
  {"claim": "Other Indian banknotes are issued by the Reserve Bank of India and carry the RBI Governor's signature", "ref": "Wikipedia: Indian 1-rupee note; Wikipedia: Indian rupee", "sources": ["https://en.wikipedia.org/wiki/Indian_1-rupee_note", "https://en.wikipedia.org/wiki/Indian_rupee"]},
  {"claim": "The ₹1 note is issued by the Government of India (not RBI) and carries the Finance Secretary's signature", "ref": "Wikipedia: Indian 1-rupee note; RBI press release", "sources": ["https://en.wikipedia.org/wiki/Indian_1-rupee_note", "https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=36599", "https://en.wikipedia.org/wiki/Indian_rupee"]},
  {"claim": "The obverse carries the words 'भारत सरकार' above 'Government of India' with the Finance Secretary's bilingual signature", "ref": "RBI press release (Feb 2015)", "sources": ["https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=33248"]},
  {"claim": "The ₹1 note was first introduced on 30 November 1917 during World War I to conserve metal", "ref": "Wikipedia: Indian 1-rupee note; Wikipedia: Indian rupee", "sources": ["https://en.wikipedia.org/wiki/Indian_1-rupee_note", "https://en.wikipedia.org/wiki/Indian_rupee"]},
  {"claim": "Printing was halted in 1994 over cost and the note was reintroduced in 2015, after more than 20 years", "ref": "Wikipedia: Indian 1-rupee note; RBI press release (2015)", "sources": ["https://en.wikipedia.org/wiki/Indian_1-rupee_note", "https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=33248"]}],
 research="""# R188 · ₹1 ka note RBI nahi, sarkar chhaapti hai! (Paise Ki Kahani)

Researched 4 Dec 2026. Network note: only Wikipedia/Wikimedia pages could be opened with curl in this session; rbi.org.in was checked through web-search result text ("snippet only").

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | All other notes issued by RBI, signed by the RBI Governor | https://en.wikipedia.org/wiki/Indian_1-rupee_note ; https://en.wikipedia.org/wiki/Indian_rupee | page read (both) |
| C2 | ₹1 note issued by Government of India; only note signed by the Finance Secretary | Wikipedia Indian 1-rupee note ; RBI press release prid=36599 ("printed by the Government of India", Finance Secretary signature) ; Wikipedia Indian rupee ("Government of India has the only right to mint the coins and one rupee note") | Wikipedia page read; RBI snippet only |
| C3 | Obverse: "भारत सरकार" above "Government of India" + Finance Secretary's bilingual signature | RBI press release prid=33248 (Feb 2015) | snippet only |
| C4 | First introduced 30 Nov 1917, WWI, to conserve metal | Wikipedia Indian 1-rupee note ; Wikipedia Indian rupee (1917 silver crisis) | page read |
| C5 | Printing halted 1994 (cost), reintroduced 2015 after 20+ years | Wikipedia Indian 1-rupee note ; RBI press release 2015 | Wikipedia page read; RBI snippet only |

Title nuance: the accurate verb is "issues" (jaari karti hai). Printing is done by SPMCIL, a government-owned company (Wikipedia, page read), so the narration says "sarkar jaari karti hai" and the title's "chhaapti" is loosely true; the reel does not name the presses.
Skipped: "not a promissory note" (could not confirm in a readable source), exact 2015 date, the RBI Act section number.
## Proof photo: none (banknotes carry text, emblems and portraits); drawn art.
""",
 vis_js="""// a drawn ₹1 note (no real banknote image): green note, "₹1", "GOVERNMENT OF INDIA" line, signature squiggle
function noteArt(c, u, t, sh, opt = {}) {
  const q = backOut(map(u, 0.05, 0.5)); if (q <= 0) return;
  c.save(); c.translate(540, (opt.y ?? 1000) + Math.sin(t * 2.2) * 12); c.rotate(-0.06 + kbWiggle(t, 0.03, 2.4)); c.scale(q, q);
  kbPanel(c, -330, -170, 660, 340, '#BFE3C0', 30, 16);
  c.strokeStyle = '#3E8E5A'; c.lineWidth = 6; c.beginPath(); c.roundRect(-300, -140, 600, 280, 20); c.stroke();
  text(c, '₹1', -150, 60, { size: 170, weight: 900, font: 'Montserrat', color: KB.INK, shadow: 0 });
  text(c, opt.top ?? 'GOVERNMENT OF INDIA', 120, -80, { size: 30, weight: 900, font: 'Montserrat', color: '#1F5E3A', shadow: 0 });
  c.strokeStyle = KB.INK; c.lineWidth = 5; c.beginPath(); for (let i = 0; i <= 30; i++) { const x = 40 + i * 7, y = 70 + Math.sin(i * 0.9) * 14 - i * 0.6; i ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke();
  text(c, opt.sign ?? 'FINANCE SECRETARY', 150, 120, { size: 22, weight: 800, font: 'Montserrat', color: '#1F5E3A', shadow: 0 });
  c.restore();
}
const VIS = {
  1: { bg: 'yellow', draw: noteArt, card: true },
  2: { bg: 'yellow', hero: ['🧾', '🏛️', '✍️'], list: { items: ['₹10 · ₹100 · ₹500', 'ISSUER: RBI', 'SIGN: RBI GOVERNOR'], times: [0.4, 's2', 's2+0.9'], y: 470 } },
  3: { bg: 'yellow', draw: noteArt, labels: [{ text: '₹1 · GOVERNMENT OF INDIA', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SIGN: FINANCE SECRETARY!', at: 's2+0.4', y: 560, size: 66 }, kya: 's3' },
  4: { bg: 'yellow', draw: noteArt,
       labels: [{ text: 'UPAR: "GOVERNMENT OF INDIA"', at: 0.2, until: 's2', fill: KB.Y }], stamp: { text: 'BAAKI: "RESERVE BANK"', at: 's2+0.3', y: 560, size: 72, col: KB.INK } },
  5: { bg: 'sunset', hero: { emoji: '📜', anim: 'bob' }, hero2: { emoji: '🪙', at: 's2', anim: 'spin' }, big: { text: '1917', at: 0.5, y: 540, size: 140, col: KB.W },
       stamp: { text: 'METAL BACHAAO!', at: 's2+0.5', y: 680, size: 84 } },
  6: { bg: 'yellow', hero: { emoji: '🖨️', anim: 'shake' }, labels: [{ text: '1994 · CHHAPAI BAND', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: '2015 · WAAPAS!', at: 's2+0.6', y: 560, size: 100 } },
  7: { bg: 'yellow', draw: noteArt, labels: [{ text: 'SIGN DEKHO...', at: 0.2, until: 's2' }],
       stamp: { text: 'RBI NAHI, SARKAAR!', at: 's2+0.3', size: 86 } },
  8: { cta: true },
};""",
 photos={}, avoid=["'the government prints it in its own office' (SPMCIL prints it)", "'not legal tender' (it is legal tender)", "showing a real banknote image"],
 verify_note="₹1 note issued by Government of India, Finance Secretary's signature, 'Government of India' on the obverse, first issued 1917 in WWI, printing stopped 1994, back in 2015 (Wikipedia Indian 1-rupee note / Indian rupee, RBI press releases 2015 and 2016).",
 caption="₹1 ka note RBI jaari nahi karta! Yeh aata hai seedhe Bhaarat Sarkaar se 💵\n\n₹10, ₹100, ₹500 jaise saare note Reserve Bank jaari karta hai aur un par RBI Governor ka sign hota hai. Par ₹1 ka note Government of India jaari karti hai, isliye us par Finance Secretary ka sign hota hai! Upar likha hota hai \"Bhaarat Sarkaar / Government of India\". Yeh note pehli baar 1917 mein aaya (pehla vishv yuddh, metal bachaane ke liye), 1994 mein chhapai band hui, aur 2015 mein waapas aaya.\n\nSources: Wikipedia (Indian 1-rupee note, Indian rupee), RBI press releases (2015, 2016).\n\nComment karo: tumhare paas ₹1 ka note hai? 👇",
 yt_title="₹1 Ka Note RBI Ka Nahi, Sarkaar Ka Hai! 💵 | Kya Baat Facts #Shorts",
 comment="Tumhare paas ₹1 ka note hai? 👇",
 tags=["#KyaBaatFacts", "#PaiseKiKahani", "#Rupee", "#RBI", "#IndianCurrency", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "₹1 KA NOTE", "stamp": "RBI KA NAHI!", "line": "Finance Secretary ka sign", "badge": "PAISE KI KAHANI", "art_shift": 0},
 score_prompt="Sneaky detective-style money underscore: plucked pizzicato strings and soft cash-register ticks under the setup, a curious magnifying-glass build, a bright brassy lift at the 'signed by the Finance Secretary, not the RBI Governor' reveal around 20 seconds, a short vintage 1917 gramophone colour for the history, then an upbeat bouncy groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] एक रुपये का नोट, RBI जारी नहीं करता!", "en": "The ₹1 note isn't issued by RBI!", "card": ["₹1 KA NOTE", "RBI KA NAHI!"]},
        {"hi": "[curious] एक रुपये के नोट पर, RBI गवर्नर का साइन ही नहीं होता!", "en": "The ₹1 note has no RBI Governor's signature!", "card": ["₹1 KE NOTE PAR", "GOVERNOR KA SIGN NAHI!"]}])
