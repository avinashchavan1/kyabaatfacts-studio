import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R145", title="Konark mein chumbak tha?", category="Myth or Fact?", kind="M",
 shots=[
  {"en": "A giant magnet on top of the Konark temple, pulling ships to the shore? It's a famous story. But is it true?",
   "units": ["[excited] कोणार्क मंदिर के ऊपर, एक विशाल चुंबक, जो जहाज़ों को किनारे खींच लेता था?", "[curious] मशहूर कहानी है. पर क्या ये सच है?"],
   "card": [["KONARK MEIN", None], ["VISHAAL CHUMBAK?", "#FF4B3E"]]},
  {"en": "The legend says a huge lodestone, around 52 tons, sat at the top, holding the temple together and confusing ships' compasses at sea.",
   "units": ["[curious] कहानी कहती है, ऊपर लगभग बावन टन का एक बड़ा चुंबक-पत्थर था...", "[curious] जो मंदिर को जोड़े रखता था, और समुंदर में जहाज़ों के कम्पास गड़बड़ा देता था."],
   "cite": "OrissaPOST · New World Encyclopedia"},
  {"en": "Then, the story goes, sailors removed the magnet, and the temple fell. But even the stories disagree: some blame Portuguese sailors, others different voyagers.",
   "units": ["[curious] फिर कहते हैं, नाविकों ने चुंबक निकाल लिया, और मंदिर गिर गया.", "[serious] पर कहानियाँ भी आपस में अलग हैं: कुछ पुर्तगाली नाविकों को दोष देती हैं, कुछ दूसरों को."],
   "cite": "New World Encyclopedia · Savaari"},
  {"en": "The truth: no historical record of such a magnet has ever been found! Kya baat hai!",
   "units": ["[amazed] सच्चाई: ऐसे किसी चुंबक का, कोई ऐतिहासिक रिकॉर्ड, आज तक नहीं मिला!", "क्या बात है!"],
   "cite": "New World Encyclopedia · Maps of India", "reveal": True},
  {"en": "Even the weight changes from telling to telling, 52 tons or 53. That's usually a sign of a legend, not a record.",
   "units": ["[curious] वज़न भी, हर कहानी में बदल जाता है, बावन टन या तिरपन.", "[serious] ये अक्सर, किंवदंती की निशानी होती है, रिकॉर्ड की नहीं."],
   "cite": "OrissaPOST · Savaari"},
  {"en": "So the Konark magnet is a great story... but no proof! The temple's real magic is its stone art.",
   "units": ["[playfully] तो कोणार्क का चुंबक, एक मज़ेदार कहानी है, पर कोई सबूत नहीं!", "[excited] मंदिर का असली जादू, उसकी पत्थर की कला है!"]},
  {"cta": True}],
 claims=[
  {"claim": "A popular legend says a huge lodestone (~52 tons) at Konark held the temple together and disturbed ships' compasses", "ref": "OrissaPOST; New World Encyclopedia", "sources": ["https://www.orissapost.com/this-sea-side-indian-temple-could-pull-ships-towards-its-shores", "https://www.newworldencyclopedia.org/entry/Konark_Sun_Temple"]},
  {"claim": "Versions differ on who removed it (Portuguese or other voyagers)", "ref": "New World Encyclopedia; Savaari", "sources": ["https://www.newworldencyclopedia.org/entry/Konark_Sun_Temple", "https://www.savaari.com/blog/mystery-of-the-konark-sun-temple/"]},
  {"claim": "No historical record of such a lodestone has been found", "ref": "New World Encyclopedia; Maps of India", "sources": ["https://www.newworldencyclopedia.org/entry/Konark_Sun_Temple", "https://www.mapsofindia.com/my-india/history/the-konark-sun-temple-scientific-marvel-of-ancient-india"]},
  {"claim": "The stated weight varies between tellings (52 or 53 tons)", "ref": "OrissaPOST; Savaari", "sources": ["https://www.orissapost.com/this-sea-side-indian-temple-could-pull-ships-towards-its-shores", "https://www.savaari.com/blog/mystery-of-the-konark-sun-temple/"]}],
 research="""# R145 · Konark mein chumbak tha? (Myth or Fact?)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Legend: ~52-ton lodestone, compasses | OrissaPOST ; New World Encyclopedia |
| C2 | Remover varies (Portuguese / others) | NWE ; Savaari |
| C3 | No historical record found | NWE ; Maps of India |
| C4 | Weight varies 52/53 | OrissaPOST ; Savaari |

Pairs with R140 (Konark wheels). Skipped: iron beams claim (not confirmed in this search), causes of the tower's collapse (debated).
## Proof photo: TODO `konark` (shot 6): the Konark Sun Temple exterior (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'ocean', hero: { emoji: '🧲', anim: 'shake' }, card: true },
  2: { bg: 'ocean', hero: { emoji: '🧭', anim: 'shake' }, labels: [{ text: 'KAHAANI: ~52 TON CHUMBAK', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'COMPASS GADBAD!', at: 's2+0.3', y: 560, size: 90 } },
  3: { bg: 'ocean', hero: { emoji: '🌊', anim: 'bob' }, labels: [{ text: 'CHUMBAK NIKAALA → MANDIR GIRA?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KAHAANIYAN BHI ALAG!', at: 's2+0.3', y: 560, size: 78 } },
  4: { bg: 'ocean', hero: { emoji: '📜', anim: 'pulse' }, stamp: { text: 'KOI RECORD NAHI!', at: 0.8, y: 560, size: 100 }, kya: 's2' },
  5: { bg: 'ocean', hero: { emoji: '⚖️', anim: 'bob' }, labels: [{ text: '52 TON? 53 TON?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KINVADANTI KI NISHAANI', at: 's2+0.3', y: 560, size: 70 } },
  6: { bg: 'ocean', proof: { key: 'konark', at: 0.3, len: 's2+1', label: 'ASLI · KONARK SURYA MANDIR', credit: '', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🛞', anim: 'bob' }, stamp: { text: 'ASLI JAADU: PATTHAR KI KALA!', at: 's2+1', y: 560, size: 60 } },
  7: { cta: true },
};""",
 photos={"konark": "proof_konark.jpg"},
 avoid=["the magnet as fact", "blaming a specific group as fact"],
 verify_note="Legend of ~52-ton lodestone, varying versions, no historical record, weight varies (OrissaPOST, New World Encyclopedia, Savaari, Maps of India).",
 caption="Konark mandir ke upar ek vishaal chumbak, jo jahaazon ko kinaare kheench leta tha? Mashhoor kahaani hai. Par kya yeh sach hai? 🧲\n\nKahaani kehti hai ~52 ton ka chumbak-patthar mandir ko jode rakhta tha aur jahaazon ke compass gadbada deta tha. Phir naavikon ne use nikaala aur mandir gir gaya. Par kahaaniyan bhi alag hain, aur vazan bhi (52 ya 53 ton)! Sach: aise kisi chumbak ka koi aitihaasik record aaj tak nahi mila. Mandir ka asli jaadu uski patthar ki kala hai!\n\nSources: OrissaPOST, New World Encyclopedia, Savaari, Maps of India.\n\nComment karo: tumne yeh kahaani suni thi? 👇",
 yt_title="Konark Mein Vishaal Chumbak Tha? 🧲 Myth Busted | Kya Baat Facts #Shorts",
 comment="Yeh kahaani suni thi? 👇",
 tags=["#KyaBaatFacts", "#MythOrFact", "#Konark", "#Odisha", "#Legends", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "KONARK MEIN", "stamp": "VISHAAL CHUMBAK?", "line": "Legend vs record", "badge": "MYTH OR FACT?", "art_shift": 0},
 score_prompt="Mysterious coastal-legend underscore: swirling magnetic synth hums, creaking ship timbers and ocean swells, a spooky storytelling vibe under the legend, then a clean 'truth reveal' sting at 'no record has ever been found' around 25 seconds, ending warm and appreciative with Odishi flute for the loop. No vocals.",
 hooks=[{"hi": "[excited] कोणार्क मंदिर पर एक विशाल चुंबक, जो जहाज़ खींच लेता था? सच क्या है?", "en": "Did Konark have a ship-pulling magnet?", "card": ["KONARK MEIN", "VISHAAL CHUMBAK?"]},
        {"hi": "[curious] बावन टन का चुंबक, जिसका कोई रिकॉर्ड ही नहीं!", "en": "A 52-ton magnet with no record at all!", "card": ["52 TON CHUMBAK", "RECORD NAHI!"]}])
