import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R072", title="Agar chand gayab ho jaaye toh?", category="Agar Aisa Ho Toh?",
 shots=[
  {"en": "What if the Moon suddenly disappeared tonight? It's not just about losing a pretty view... the whole Earth would change!",
   "units": ["[excited] अगर आज रात चाँद अचानक ग़ायब हो जाए...", "[amazed] तो बात सिर्फ़ सुंदर नज़ारे की नहीं, पूरी धरती बदल जाएगी!"],
   "card": [["AGAR CHAAND GAAYAB?", None], ["DHARTI BADAL JAAYE!", "#FF4B3E"]]},
  {"en": "First, nights would be much darker. No moonlight, only stars.",
   "units": ["[curious] पहली बात, रातें बहुत ज़्यादा अँधेरी हो जाएँगी.", "[playfully] ना चाँदनी, बस तारे!"],
   "cite": "Space.com · Astronomy magazine"},
  {"en": "The Moon is the main driver of ocean tides. Without it, tides would become much smaller: only the Sun's pull would remain.",
   "units": ["[curious] समुंदर में ज्वार-भाटा, ज़्यादातर चाँद की वजह से आता है.", "[serious] उसके बिना, लहरें बहुत छोटी हो जाएँगी... बस सूरज का खिंचाव बचेगा."],
   "cite": "Space.com · AIP Inside Science"},
  {"en": "And the biggest effect: the Moon keeps Earth's tilt steady. Without it, over a long time, the tilt could wobble a lot... and seasons could go crazy! Kya baat hai!",
   "units": ["[curious] और सबसे बड़ा असर: चाँद, धरती के झुकाव को स्थिर रखता है.", "[amazed] उसके बिना, लंबे समय में झुकाव बहुत डगमगा सकता है... और मौसम पागल हो सकते हैं!", "क्या बात है!"],
   "cite": "Space.com · Astronomy magazine", "reveal": True},
  {"en": "Hotter summers, harsher winters, maybe even ice ages in some regions. Don't worry, the Moon is going nowhere!",
   "units": ["[serious] ज़्यादा गरम गर्मियाँ, ज़्यादा कड़ी सर्दियाँ... कुछ जगहों पे शायद हिमयुग भी.", "[playfully] पर घबराओ मत, चाँद कहीं नहीं जा रहा!"],
   "cite": "Space.com"},
  {"en": "So next time you see the Moon... say thanks, it's quietly holding the Earth steady!",
   "units": ["[playfully] तो अगली बार चाँद देखो...", "[excited] थैंक यू बोलना, वो चुपचाप धरती को संभाले बैठा है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Without the Moon, nights would be much darker", "ref": "Space.com; Astronomy magazine", "sources": ["https://space.com/what-would-happen-if-the-moon-disappeared", "https://www.astronomy.com/science/what-if-the-moon-disappeared-tomorrow/"]},
  {"claim": "The Moon is the main driver of tides; without it tides would be reduced but persist due to the Sun", "ref": "Space.com; AIP Inside Science", "sources": ["https://space.com/what-would-happen-if-the-moon-disappeared", "https://www.aip.org/inside-science/what-would-happen-if-there-were-no-moon"]},
  {"claim": "The Moon stabilises Earth's ~23.5° axial tilt; without it the tilt could wobble significantly over long timescales, affecting seasons and climate (hotter summers, harsher winters, possibly ice ages)", "ref": "Space.com; Astronomy magazine", "sources": ["https://space.com/what-would-happen-if-the-moon-disappeared", "https://www.astronomy.com/science/what-if-the-moon-disappeared-tomorrow/"]}],
 research="""# R072 · Agar chand gayab ho jaaye toh? (Agar Aisa Ho Toh?)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Nights much darker | https://space.com/what-would-happen-if-the-moon-disappeared ; Astronomy |
| C2 | Tides reduced, Sun's tides remain | Space.com ; https://www.aip.org/inside-science/what-would-happen-if-there-were-no-moon |
| C3 | Moon stabilises the ~23.5° tilt; without it large wobble over long timescales → seasons/climate swings | Space.com ; Astronomy |

Framed as a thought experiment; "lambe samay mein" (long timescales) said explicitly. Skipped coral-spawning/moonlight biology (not verified).

## Proof photo (NASA, public domain): `moon` (shot 1): full Moon photographed by Apollo 11, AS11-44-6667.
""",
 vis_js="""const VIS = {
  1: { bg: 'night', proof: { key: 'moon', at: 0.3, len: 's2', label: 'ASLI · APOLLO 11 SE CHAAND', credit: 'NASA · public domain', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '🌍', anim: 'shake' }, card: true },
  2: { bg: 'night', hero: { emoji: '🌑', anim: 'bob' }, labels: [{ text: 'RAATEIN: BAHUT ANDHERI', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '✨', at: 's2', anim: 'pulse' }, stamp: { text: 'BAS TAARE!', at: 's2+0.2', y: 560, size: 90 } },
  3: { bg: 'sea', hero: { emoji: '🌊', anim: 'bob' }, labels: [{ text: 'JWAAR-BHAATA = CHAAND', at: 0.2, until: 's2', fill: KB.Y }],
       hero2: { emoji: '☀️', at: 's2', anim: 'pulse' }, stamp: { text: 'LEHREIN CHHOTI!', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'space', hero: { emoji: '🌍', anim: 'shake' }, big: { text: '23.5° JHUKAAV', at: 0.4, until: 's2', y: 520, size: 96, col: KB.Y, stroke: 10 },
       stamp: { text: 'MAUSAM PAAGAL!', at: 's2+0.3', y: 560, size: 90 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🥵', anim: 'shake' }, hero2: { emoji: '🥶', at: 's2-1', anim: 'shake' },
       labels: [{ text: 'GARMI · SARDI · HIMYUG?', at: 0.2, until: 's2', fill: KB.Y }], stamp: { text: 'CHAAND KAHIN NAHI JA RAHA!', at: 's2+0.3', y: 560, size: 62 } },
  6: { bg: 'night', hero: { emoji: '🌕', anim: 'pulse' }, labels: [{ text: 'AGLI BAAR CHAAND DEKHO...', at: 0.2, until: 's2' }],
       stamp: { text: 'THANK YOU, CHAAND!', at: 's2+0.3' } },
  7: { cta: true },
};""",
 photos={"moon": "proof_moon.jpg"},
 avoid=["'Earth would fly off' or instant-disaster exaggerations", "presenting long-term tilt changes as immediate"],
 verify_note="Darker nights; reduced (not zero) tides; tilt stabilisation and long-term seasonal swings (Space.com, Astronomy, AIP Inside Science).",
 caption="Agar chaand achaanak gaayab ho jaaye toh? Sirf sundar nazaara nahi, poori dharti badal jaayegi! 🌕🌍\n\nRaatein bahut andheri. Jwaar-bhaata zyaadatar chaand ki wajah se hota hai, toh lehrein kaafi chhoti (bas suraj ka khinchaav bachega). Aur sabse bada: chaand dharti ke ~23.5° jhukaav ko sthir rakhta hai; uske bina lambe samay mein jhukaav dagmaga sakta hai aur mausam paagal ho sakte hain!\n\nSources: Space.com, Astronomy magazine, AIP Inside Science.\nPhoto: NASA (public domain).\n\nComment karo: chaand ke bina sabse zyada kya miss karoge? 👇",
 yt_title="Agar Chaand Gaayab Ho Jaaye Toh? 🌕 | Kya Baat Facts #Shorts",
 comment="Chaand ke bina kya miss karoge? 👇",
 tags=["#KyaBaatFacts", "#AgarAisaHoToh", "#Moon", "#Space", "#WhatIf", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "AGAR CHAAND GAAYAB?", "stamp": "DHARTI BADAL JAAYE!", "line": "What if the Moon disappeared", "badge": "AGAR AISA HO TOH?", "art_shift": 0},
 score_prompt="Mysterious, dramatic what-if underscore: hushed night-time pads and a slow tidal swell, uneasy wobbling strings as the tilt idea builds, a big dramatic hit at the 'seasons could go crazy' reveal around 30 seconds, then reassuring and warm for the loop. No vocals.",
 hooks=[{"hi": "[excited] अगर आज रात चाँद अचानक ग़ायब हो जाए, तो क्या होगा?", "en": "What if the Moon vanished tonight?", "card": ["AGAR CHAAND GAAYAB?", "DHARTI BADAL JAAYE!"]},
        {"hi": "[amazed] चाँद चुपचाप, धरती के मौसमों को संभाले बैठा है!", "en": "The Moon quietly keeps our seasons steady!", "card": ["CHAAND SAMBHAALE", "HAMAARE MAUSAM!"]}])
