import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R050", title="Tumhari har doosri saans samundar ki den hai", category="Samundar Ke Raaz",
 shots=[
  {"en": "Every second breath you take is a gift from the ocean! Not the trees... the ocean!",
   "units": ["[excited] तुम्हारी हर दूसरी साँस, समुंदर की देन है!", "[amazed] पेड़ों की नहीं... समुंदर की!"],
   "card": [["HAR DOOSRI SAANS", None], ["SAMUNDAR KI DEN!", "#FF4B3E"]]},
  {"en": "According to NOAA, roughly half of all the oxygen made on Earth comes from the ocean.",
   "units": ["[curious] अमेरिका की समुंदर एजेंसी NOAA के मुताबिक...", "[serious] धरती पे जितनी ऑक्सीजन बनती है, उसका लगभग आधा हिस्सा समुंदर से आता है."],
   "cite": "NOAA Ocean Service"},
  {"en": "Who makes it? Tiny floating plants called phytoplankton, too small to see. Their blooms are so big they show up from space!",
   "units": ["[curious] बनाता कौन है? छोटे-छोटे तैरते पौधे, फ़ाइटोप्लैंकटन... इतने छोटे कि आँख से दिखते भी नहीं.", "[amazed] पर इनके झुंड इतने बड़े, कि space से दिख जाते हैं!"],
   "cite": "NOAA · NASA Earth Observatory"},
  {"en": "And one of them, Prochlorococcus, is the smallest photosynthetic living thing on Earth... and also one of the most numerous! Kya baat hai!",
   "units": ["[curious] और इनमें से एक, प्रोक्लोरोकॉकस...", "[amazed] धरती का सबसे छोटा, धूप से खाना बनाने वाला जीव है... और सबसे ज़्यादा गिनती वालों में से एक!", "क्या बात है!"],
   "cite": "NOAA · Smithsonian Ocean", "reveal": True},
  {"en": "One honest point: ocean life also uses up a lot of that oxygen. But in making it, the ocean's share is about half!",
   "units": ["[serious] एक सच्ची बात: समुंदर के जीव भी उसमें से काफ़ी ऑक्सीजन इस्तेमाल कर लेते हैं.", "[excited] पर बनाने में, समुंदर का हिस्सा लगभग आधा है!"],
   "cite": "NOAA Ocean Service"},
  {"en": "So next time you take a deep breath... say thanks to the ocean too!",
   "units": ["[playfully] तो अगली बार गहरी साँस लो...", "[excited] तो समुंदर को भी थैंक यू बोलना!"]},
  {"cta": True}],
 claims=[
  {"claim": "Scientists estimate roughly half of the oxygen production on Earth comes from the ocean (estimates vary, 50-80%)", "ref": "NOAA Ocean Service; WHOI", "sources": ["https://oceanservice.noaa.gov/facts/ocean-oxygen.html", "https://www.whoi.edu/know-your-ocean/did-you-know/does-the-ocean-produce-oxygen"]},
  {"claim": "Most of it comes from phytoplankton, drifting microscopic plants and algae; blooms are visible from space", "ref": "NOAA; NASA Earth Observatory", "sources": ["https://oceanservice.noaa.gov/facts/ocean-oxygen.html", "https://images.nasa.gov/details/GSFC_20171208_Archive_e001969"]},
  {"claim": "Prochlorococcus is the smallest photosynthetic organism on Earth and thought to be the most abundant photosynthesizer", "ref": "NOAA; Smithsonian Ocean", "sources": ["https://oceanservice.noaa.gov/facts/ocean-oxygen.html", "https://ocean.si.edu/ocean-life/plankton/every-breath-you-take-thank-ocean"]},
  {"claim": "Roughly the same amount of ocean-made oxygen is consumed by marine life", "ref": "NOAA Ocean Service", "sources": ["https://oceanservice.noaa.gov/facts/ocean-oxygen.html"]}],
 research="""# R050 · Tumhari har doosri saans samundar ki den hai (Samundar Ke Raaz)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | ~half of Earth's oxygen production from the ocean (EarthSky: 50–80%; WHOI: >half from top 200 m) | https://oceanservice.noaa.gov/facts/ocean-oxygen.html ; https://www.whoi.edu/know-your-ocean/did-you-know/does-the-ocean-produce-oxygen |
| C2 | Phytoplankton; blooms visible from space | NOAA ; NASA image GSFC_20171208_Archive_e001969 |
| C3 | Prochlorococcus: smallest photosynthetic organism, most abundant photosynthesizer | NOAA ; https://ocean.si.edu/ocean-life/plankton/every-breath-you-take-thank-ocean |
| C4 | About the same amount is consumed by marine life (honesty beat) | NOAA |

Skipped: Prochlorococcus "20% of all oxygen" (NOAA/Smithsonian say up to 20%, WHOI says 5–10%: disputed).

## Proof photo (NASA, public domain): `bloom` (shot 3): phytoplankton bloom in the Barents Sea, 31 Aug 2010 (detail).
""",
 vis_js="""const VIS = {
  1: { bg: 'sea', hero: { emoji: '🌊', anim: 'bob' }, hero2: { emoji: '🫁', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'sea', hero: { emoji: '🌍', anim: 'pulse' }, labels: [{ text: 'NOAA KE MUTABIK', at: 0.2, until: 's2', fill: KB.Y }],
       compare: { a: ['SAMUNDAR', 50], b: ['BAAKI SAB', 50], unit: '%', at: 's2+0.6', y: 560 } },
  3: { bg: 'sea', hero: { emoji: '🦠', anim: 'bob' }, labels: [{ text: 'PHYTOPLANKTON', at: 0.2, until: 's2', fill: KB.Y }],
       proof: { key: 'bloom', at: 's2', len: 4.2, label: 'ASLI · SPACE SE DIKHA JHUND', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.3,
         notes: [{ x: 0.45, y: 0.5, r: 0.22, at: 1.0, text: 'YEH HARI-NEELI LEHREIN = PLANKTON', tx: 0.5, ty: 0.1 }] } },
  4: { bg: 'sea', hero: { emoji: '🔬', anim: 'shake' }, labels: [{ text: 'PROCHLOROCOCCUS', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SABSE CHHOTA, PAR SABSE ZYAADA!', at: 's2+0.6', y: 560, size: 58 }, kya: 's3' },
  5: { bg: 'sea', hero: { emoji: '⚖️', anim: 'bob' }, labels: [{ text: 'SACHCHI BAAT', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'BANAANE MEIN ~AADHA!', at: 's2+0.2', y: 560, size: 72 } },
  6: { bg: 'sea', hero: { emoji: '🌊', anim: 'bob' }, labels: [{ text: 'GEHRI SAANS LO...', at: 0.2, until: 's2' }],
       stamp: { text: 'THANK YOU, SAMUNDAR!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"bloom": "proof_bloom.jpg"},
 avoid=["'trees don't matter'", "Prochlorococcus 20% figure (disputed)", "net vs gross confusion: say 'banta hai' (production)"],
 verify_note="~half of oxygen production from the ocean (NOAA; estimates 50–80%); phytoplankton; Prochlorococcus smallest + most abundant (NOAA, Smithsonian); marine life consumes about as much (NOAA).",
 caption="Tumhari har doosri saans samundar ki den hai! Pedon ki nahi, samundar ki 🌊🫁\n\nNOAA ke mutabik dharti pe jitni oxygen banti hai, uska lagbhag aadha samundar se aata hai. Banate hain chhote-chhote tairte paudhe, phytoplankton, jinke jhund space se dikhte hain! Inmein Prochlorococcus duniya ka sabse chhota photosynthesis karne wala jeev hai. (Sachchi baat: samundar ke jeev bhi kaafi oxygen istemaal kar lete hain.)\n\nSources: NOAA, WHOI, Smithsonian Ocean, NASA.\nPhoto: NASA (public domain).\n\nComment karo: aakhri baar samundar kab dekha? 👇",
 yt_title="Tumhari Har Doosri Saans Samundar Ki Den Hai! 🌊 | Kya Baat Facts #Shorts",
 comment="Aakhri baar samundar kab dekha? 👇",
 tags=["#KyaBaatFacts", "#SamundarKeRaaz", "#Ocean", "#Oxygen", "#Science", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "HAR DOOSRI SAANS", "stamp": "SAMUNDAR KI DEN!", "line": "Half of Earth's oxygen comes from the ocean", "badge": "SAMUNDAR KE RAAZ", "art_shift": 0},
 score_prompt="Flowing, oceanic wonder underscore: soft wave-like synth swells, gentle marimba ripples and airy breaths, curious build through the plankton part, a shimmering uplifting lift at the 'smallest yet most numerous' reveal around 30 seconds, warm and grateful for the loop. No vocals.",
 hooks=[{"hi": "[excited] तुम्हारी हर दूसरी साँस, समुंदर की देन है!", "en": "Every second breath comes from the ocean!", "card": ["HAR DOOSRI SAANS", "SAMUNDAR KI DEN!"]},
        {"hi": "[amazed] धरती की आधी ऑक्सीजन... पेड़ नहीं, समुंदर बनाता है!", "en": "Half of Earth's oxygen: the ocean, not trees!", "card": ["AADHI OXYGEN", "SAMUNDAR SE!"]}])
