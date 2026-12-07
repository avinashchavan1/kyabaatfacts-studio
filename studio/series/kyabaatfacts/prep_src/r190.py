import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R190", title="Coral: paudha nahi, jaanwar hai!", category="Samundar Ke Raaz",
 shots=[
  {"en": "Coral is not a plant. It's an animal! In fact, thousands of tiny animals.",
   "units": ["[excited] कोरल पौधा नहीं है, जानवर है!", "[amazed] बल्कि, हज़ारों छोटे-छोटे जानवर!"],
   "card": [["CORAL PAUDHA NAHI,", None], ["JAANWAR HAI!", "#FF4B3E"]]},
  {"en": "It looks like a plant, stays stuck in one place, and even has 'branches'. That's why people get fooled.",
   "units": ["[curious] दिखता पौधे जैसा है, एक जगह जमा रहता है, और उसकी डालियाँ भी होती हैं.", "[playfully] इसीलिए लोग धोखा खा जाते हैं!"],
   "cite": "NOAA Ocean Service · Wikipedia: Coral"},
  {"en": "But each coral is a colony of tiny animals called polyps, just a few millimetres wide: a mouth in the middle, with tentacles all around.",
   "units": ["[curious] पर हर कोरल, छोटे जानवरों की एक कॉलोनी है, जिन्हें पॉलिप कहते हैं.", "[curious] बस कुछ मिलीमीटर के: बीच में मुँह, और चारों तरफ़, टेंटेकल्स."],
   "cite": "Wikipedia: Coral · NOAA Ocean Explorer"},
  {"en": "And corals are cousins of jellyfish! At night they open their tentacles and catch tiny prey with stinging cells. Kya baat hai!",
   "units": ["[excited] और कोरल, जेलीफ़िश के रिश्तेदार हैं!", "[amazed] रात में ये टेंटेकल्स खोलते हैं, और डंक वाले सेल्स से, छोटे शिकार पकड़ते हैं!", "क्या बात है!"],
   "cite": "Wikipedia: Coral · NOAA Ocean Explorer", "reveal": True},
  {"en": "So where's the plant part? Tiny algae live inside the coral. They make food from sunlight, share it, and give coral its colours.",
   "units": ["[curious] तो पौधे वाली बात कहाँ से आई?", "[curious] कोरल के अंदर, छोटी एल्गी रहती है, जो धूप से खाना बनाती है...", "[excited] कोरल के साथ बाँटती है, और उसे रंग देती है!"],
   "cite": "Wikipedia: Coral · NOAA Ocean Service"},
  {"en": "For centuries, people thought coral was a plant or even a stone. Only in the 1700s did scientists argue it was an animal.",
   "units": ["[curious] सदियों तक, लोग कोरल को पौधा, या पत्थर तक समझते रहे.", "[serious] सत्रह सौ के दशक में जाकर, वैज्ञानिकों ने कहा, ये जानवर है."],
   "cite": "Wikipedia: Coral · Jean-André Peyssonnel"},
  {"en": "And coral reefs cover less than 0.1% of the ocean, yet they are home to at least a quarter of all sea species!",
   "units": ["[excited] और कोरल रीफ़, समुंदर का, शून्य दशमलव एक प्रतिशत से भी कम हिस्सा हैं...", "[amazed] फिर भी, कम से कम एक चौथाई समुद्री जीवों का घर हैं!"],
   "cite": "Wikipedia: Coral reef · NOAA"},
  {"en": "So next time you see coral, remember: it's not a plant... it's a city of animals!",
   "units": ["[playfully] तो अगली बार कोरल देखो, तो याद रखना...", "[excited] ये पौधा नहीं, जानवरों का शहर है!"]},
  {"cta": True}],
 claims=[
  {"claim": "Corals are animals that stay fixed in one place, which is why they are often mistaken for plants", "ref": "NOAA Ocean Service; Wikipedia: Coral", "sources": ["https://oceanservice.noaa.gov/facts/coral.html", "https://en.wikipedia.org/wiki/Coral"]},
  {"claim": "A coral is a colony of many polyps, each a sac-like animal a few millimetres across with a mouth surrounded by tentacles", "ref": "Wikipedia: Coral; NOAA Ocean Explorer", "sources": ["https://en.wikipedia.org/wiki/Coral", "https://oceanexplorer.noaa.gov/facts/coral-animal.html"]},
  {"claim": "Corals are cnidarians like jellyfish; most extend tentacles at night and catch prey with stinging cells (nematocysts)", "ref": "Wikipedia: Coral; NOAA Ocean Explorer", "sources": ["https://en.wikipedia.org/wiki/Coral", "https://oceanexplorer.noaa.gov/facts/coral-animal.html"]},
  {"claim": "Symbiotic algae (zooxanthellae) live in coral tissue, photosynthesise, supply most of the coral's energy and give it colour", "ref": "Wikipedia: Coral; NOAA Ocean Service", "sources": ["https://en.wikipedia.org/wiki/Coral", "https://oceanservice.noaa.gov/facts/coral.html"]},
  {"claim": "Corals were long considered plants or stones; in the 18th century naturalists (e.g. Peyssonnel) argued they are animals", "ref": "Wikipedia: Coral; Wikipedia: Jean-André Peyssonnel", "sources": ["https://en.wikipedia.org/wiki/Coral", "https://en.wikipedia.org/wiki/Jean-Andr%C3%A9_Peyssonnel"]},
  {"claim": "Shallow coral reefs occupy less than 0.1% of the ocean area but are home to at least 25% of marine species", "ref": "Wikipedia: Coral reef; NOAA", "sources": ["https://en.wikipedia.org/wiki/Coral_reef", "https://oceanservice.noaa.gov/facts/coral.html"]}],
 research="""# R190 · Coral: paudha nahi, jaanwar hai! (Samundar Ke Raaz)

Researched 4 Dec 2026. Network note: only Wikipedia/Wikimedia pages could be opened with curl in this session; NOAA pages were checked through web-search result text ("snippet only").

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Corals are animals; sessile, so mistaken for plants | NOAA Ocean Service (coral.html) ; https://en.wikipedia.org/wiki/Coral | Wikipedia page read; NOAA snippet only |
| C2 | Colony of polyps, few mm, mouth + ring of tentacles | Wikipedia Coral ; NOAA Ocean Explorer ("each polyp is a separate animal") | Wikipedia page read; NOAA snippet only |
| C3 | Cnidarians (jellyfish relatives); tentacles out at night; stinging cells (nematocysts) | Wikipedia Coral ; NOAA Ocean Explorer | Wikipedia page read; NOAA snippet only |
| C4 | Zooxanthellae in tissue, photosynthesis, most of the energy, colour | Wikipedia Coral ; NOAA Ocean Service | Wikipedia page read; NOAA snippet only |
| C5 | Long thought plants/stones; 18th century: animal (Peyssonnel letters 1750) | Wikipedia Coral ; https://en.wikipedia.org/wiki/Jean-Andr%C3%A9_Peyssonnel | page read (both) |
| C6 | Reefs < 0.1% of ocean area, home to at least 25% of marine species | https://en.wikipedia.org/wiki/Coral_reef ; NOAA | Wikipedia page read; NOAA snippet only |

Skipped: who exactly "proved" coral is an animal (Wikipedia Coral says Herschel, the Peyssonnel article says Peyssonnel; the reel says "scientists in the 1700s"), "visible from space" claims about the Great Barrier Reef.
## Proof photos: TODO (Wikimedia downloads were throttled for two days; drawn art for now). Candidates: `polyps` (shot 3): File:Coral (Galaxea fascicularis), mar Rojo, Egipto, 2023-04-18, DD 128.jpg ; `reef` (shot 7): a NOAA/USFWS reef photo e.g. File:Baker Island reef Anthias 2023.png
""",
 vis_js="""const VIS = {
  1: { bg: 'ocean', hero: { emoji: '🪸', anim: 'bob' }, hero2: { emoji: '🔬', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'ocean', hero: { emoji: '🌿', anim: 'bob' }, hero2: { emoji: '🪸', at: 's2', anim: 'shake' }, labels: [{ text: 'PAUDHE JAISA? DAALIYAN?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'DHOKHA!', at: 's2+0.3', y: 560, size: 120 } },
  3: { bg: 'ocean', hero: { emoji: '🔬', anim: 'bob' }, labels: [{ text: 'POLYP = CHHOTA JAANWAR', at: 0.2, until: 's2', fill: KB.Y }], big: { text: 'KUCH MM!', at: 's2', y: 560, size: 110, col: KB.Y } },
  4: { bg: 'night', hero: { emoji: '🪼', anim: 'fly' }, hero2: { emoji: '🌙', at: 's2', anim: 'bob' }, labels: [{ text: 'JELLYFISH KE RISHTEDAAR!', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'RAAT KA SHIKAARI!', at: 's2+0.5', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'ocean', hero: { emoji: '☀️', anim: 'spin' }, hero2: { emoji: '🦠', at: 's2', anim: 'pulse' }, labels: [{ text: 'PAUDHA KAHAAN?', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'ANDAR ALGAE = RANG + KHAANA', at: 's3', y: 560, size: 58 } },
  6: { bg: 'sunset', hero: { emoji: '📜', anim: 'bob' }, labels: [{ text: 'PAUDHA? PATTHAR?', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '1700s', at: 's2', y: 540, size: 140, col: KB.W }, stamp: { text: 'JAANWAR!', at: 's2+1.0', y: 700, size: 110 } },
  7: { bg: 'ocean', hero: { emoji: '🐠', anim: 'fly' }, labels: [{ text: 'CORAL REEF', at: 0.2, until: 's2', fill: KB.Y }], compare: { a: ['SAMUNDAR MEIN JAGAH', 0.1], b: ['SEA SPECIES KA GHAR', 25], at: 's2', y: 520, unit: '%' } },
  8: { bg: 'ocean', hero: { emoji: '🪸', anim: 'bob' }, labels: [{ text: 'PAUDHA NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'JAANWARON KA SHEHER!', at: 's2+0.3', size: 80 } },
  9: { cta: true },
};""",
 photos={},
 avoid=["'coral is a plant that eats'", "naming a single discoverer", "'visible from space'"],
 verify_note="Corals are animals (cnidarians), polyp colonies, night feeding with stinging cells, zooxanthellae algae give food and colour, 18th-century reclassification, reefs <0.1% of ocean with 25%+ of marine species (Wikipedia Coral / Coral reef / Peyssonnel, NOAA Ocean Service, NOAA Ocean Explorer).",
 caption="Coral paudha nahi hai, jaanwar hai! Balki hazaaron chhote-chhote jaanwar 🪸\n\nHar coral chhote jaanwaron ki colony hai, jinhe polyp kehte hain: kuch millimeter ke, beech mein munh aur chaaron taraf tentacles. Yeh jellyfish ke rishtedaar hain, aur raat mein dank waale cells se chhota shikaar pakadte hain! Paudhe waali baat? Inke andar chhoti algae rehti hai jo dhoop se khaana banaati hai aur rang deti hai. Aur coral reef samundar ka 0.1% se bhi kam hissa hain, phir bhi kam se kam ek chauthaai samudri jeevon ka ghar!\n\nSources: Wikipedia (Coral, Coral reef, Jean-André Peyssonnel), NOAA Ocean Service, NOAA Ocean Explorer.\n\nComment karo: tumne kabhi asli coral dekha hai? 👇",
 yt_title="Coral Paudha Nahi, Jaanwar Hai! 🪸 | Kya Baat Facts #Shorts",
 comment="Asli coral dekha hai kabhi? 👇",
 tags=["#KyaBaatFacts", "#SamundarKeRaaz", "#Coral", "#CoralReef", "#Ocean", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "CORAL PAUDHA NAHI,", "stamp": "JAANWAR HAI!", "line": "Jellyfish ka rishtedaar", "badge": "SAMUNDAR KE RAAZ", "art_shift": 0},
 score_prompt="Underwater wonder underscore: soft bubbling textures, dreamy marimba and gentle pads under the setup, a mysterious low pulse as the polyps appear, a bright shimmering lift with glassy bells at the 'cousins of jellyfish' reveal around 25 seconds, then a playful tropical-reef groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] कोरल पौधा नहीं है, जानवर है!", "en": "Coral isn't a plant, it's an animal!", "card": ["CORAL PAUDHA NAHI,", "JAANWAR HAI!"]},
        {"hi": "[curious] कोरल, जेलीफ़िश का रिश्तेदार है!", "en": "Coral is a cousin of the jellyfish!", "card": ["CORAL HAI", "JELLYFISH KA RISHTEDAAR!"]}])
