import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R107", title="Microwave khaana andar se garam nahi karta!", category="Tech Ka Jaadu", kind="M",
 shots=[
  {"en": "Microwaves cook food from the inside out? No! That's a myth.",
   "units": ["[excited] माइक्रोवेव खाना अंदर से बाहर पकाता है? नहीं! ये एक मिथक है."],
   "card": [["MICROWAVE ANDAR SE", None], ["GARAM KARTA HAI? NAHI!", "#FF4B3E"]]},
  {"en": "A microwave sends out invisible waves at 2.45 gigahertz. The electric field flips about 2.45 billion times every second!",
   "units": ["[curious] माइक्रोवेव, दो दशमलव चार पाँच गीगाहर्ट्ज़ की अदृश्य तरंगें भेजता है.", "[excited] उसका इलेक्ट्रिक फ़ील्ड, हर सेकंड लगभग ढाई अरब बार पलटता है!"],
   "cite": "McGill OSS · IEEE"},
  {"en": "Water molecules in the food try to follow it, spinning back and forth. They bump into each other, and that friction makes heat.",
   "units": ["[curious] खाने के पानी के कण, उसके साथ-साथ घूमने लगते हैं.", "[playfully] आपस में टकराते हैं, और इसी रगड़ से गर्मी बनती है!"],
   "cite": "McGill OSS · LSBU Water"},
  {"en": "But the waves only reach about 2.5 to 4 centimetres into the food. The centre heats up later, as heat spreads inward! Kya baat hai!",
   "units": ["[serious] पर ये तरंगें, खाने में सिर्फ़ ढाई से चार सेंटीमीटर तक ही जाती हैं.", "[amazed] बीच का हिस्सा बाद में गर्म होता है, जब गर्मी अंदर की तरफ़ फैलती है!", "क्या बात है!"],
   "cite": "USDA FSIS · Virginia Tech Extension", "reveal": True},
  {"en": "That's why the middle is often still cold, and why the instructions say: stir it, or let it stand for a minute.",
   "units": ["[playfully] इसीलिए अक्सर बीच में खाना ठंडा रह जाता है...", "[curious] और इसीलिए कहते हैं: हिलाओ, या एक मिनट रुको."],
   "cite": "USDA FSIS"},
  {"en": "So microwaves don't cook from the inside out... they heat the outer layer, and the rest follows!",
   "units": ["[playfully] तो माइक्रोवेव अंदर से बाहर नहीं पकाता...", "[excited] बाहर की परत गरम करता है, और बाक़ी पीछे-पीछे!"]},
  {"cta": True}],
 claims=[
  {"claim": "Microwave ovens operate at 2.45 GHz; the field rotates polar water molecules, whose collisions produce heat", "ref": "McGill Office for Science and Society; IEEE; LSBU Water", "sources": ["https://www.mcgill.ca/oss/article/general/device-causes-water-molecules-flip-back-and-forth-some-245-billion-times-second-what-it", "https://technav.ieee.org/topic/microwave-ovens/", "https://water.lsbu.ac.uk/water/microwave_water.html"]},
  {"claim": "Microwaves penetrate food only about 1 to 1.5 inches (2.5-3.8 cm); deeper parts heat by conduction", "ref": "USDA FSIS; Virginia Tech Extension", "sources": ["https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/microwave-ovens-and-food-safety", "https://www.pubs.ext.vt.edu/content/pubs_ext_vt_edu/en/FST/FST-324/FST-324.html"]},
  {"claim": "Microwaves don't cook from the inside out", "ref": "Today I Found Out; NC State Extension; Explain That Stuff", "sources": ["https://www.todayifoundout.com/index.php/2010/10/microwaves-dont-cook-from-the-inside-out/", "https://brunswick.ces.ncsu.edu/news/microwave-mythbusters/", "https://explainthatstuff.com/microwaveovens.html"]},
  {"claim": "Stirring and standing time help even out cold spots", "ref": "USDA FSIS", "sources": ["https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/microwave-ovens-and-food-safety"]}],
 research="""# R107 · Microwave khaana andar se garam nahi karta! (Tech Ka Jaadu)

Researched 2 Dec 2026 by web search (result text read). Plan title "Microwave khaana andar se kaise garam karta hai?" changed: the premise is a myth.

| # | Claim | Sources |
|---|---|---|
| C1 | 2.45 GHz, polar water molecules rotate, collisions → heat | McGill OSS ; IEEE ; LSBU |
| C2 | Penetration ~1–1.5 in (2.5–3.8 cm) | USDA FSIS ; Virginia Tech Extension FST-324 |
| C3 | Not inside-out | TodayIFoundOut ; NCSU Extension ; ExplainThatStuff (nuance: a wetter centre under a dry crust can heat first) |
| C4 | Stir / standing time | USDA FSIS |

Skipped: Percy Spencer chocolate-bar story (not verified in this search).
## Proof photo: none planned (a microwave oven would show a brand); drawn art.
""",
 vis_js="""const VIS = {
  1: { bg: 'kitchen', hero: { emoji: '🍲', anim: 'shake' }, card: true },
  2: { bg: 'kitchen', hero: { emoji: '〰️', anim: 'pulse' }, labels: [{ text: '2.45 GHz', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '2.45 ARAB / SEC', at: 's2+0.3', y: 560, size: 90 } },
  3: { bg: 'kitchen', hero: { emoji: '💧', anim: 'shake' }, labels: [{ text: 'PAANI KE KAN GHOOMTE', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'RAGAD = GARMI!', at: 's2+0.3', y: 560, size: 84 } },
  4: { bg: 'kitchen', hero: { emoji: '📏', anim: 'bob' }, labels: [{ text: 'SIRF 2.5–4 CM ANDAR', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'BEECH BAAD MEIN!', at: 's2+0.3', y: 560, size: 84 }, kya: 's3' },
  5: { bg: 'kitchen', hero: { emoji: '🥄', anim: 'shake' }, labels: [{ text: 'BEECH MEIN THANDA?', at: 0.2, until: 's2', fill: KB.P }],
       stamp: { text: 'HILAO YA 1 MIN RUKO', at: 's2+0.3', y: 560, size: 72 } },
  6: { bg: 'kitchen', hero: { emoji: '🍲', anim: 'bob' }, labels: [{ text: 'ANDAR SE BAAHAR? NAHI', at: 0.2, until: 's2' }],
       stamp: { text: 'BAAHAR SE ANDAR!', at: 's2+0.3', size: 80 } },
  7: { cta: true },
};""",
 photos={}, avoid=["'inside out' as fact", "Percy Spencer chocolate story (unverified here)", "brand logos on ovens"],
 verify_note="2.45 GHz, water rotation/friction, 2.5–3.8 cm penetration, not inside-out, stir/stand (McGill, IEEE, USDA FSIS, VT Extension, NCSU).",
 caption="Microwave khaana andar se bahar pakaata hai? Nahi! Yeh ek myth hai 🍲\n\nMicrowave 2.45 GHz ki tarangein bhejta hai. Khaane ke paani ke kan ghoomte hain, aapas mein takraate hain, aur ragad se garmi banti hai. Par tarangein sirf 2.5–4 cm andar tak jaati hain; beech ka hissa baad mein garam hota hai. Isliye hilao ya ek minute ruko!\n\nSources: McGill OSS, IEEE, USDA FSIS, Virginia Tech Extension.\n\nComment karo: tumhara khaana bhi beech mein thanda reh jaata hai? 👇",
 yt_title="Microwave Andar Se Garam Nahi Karta! 🍲 Myth Busted | Kya Baat Facts #Shorts",
 comment="Beech mein thanda reh jaata hai? 👇",
 tags=["#KyaBaatFacts", "#TechKaJaadu", "#Microwave", "#Science", "#MythBusted", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "MICROWAVE ANDAR SE?", "stamp": "NAHI!", "line": "How a microwave really heats", "badge": "TECH KA JAADU", "art_shift": 0},
 score_prompt="Playful kitchen-tech underscore: humming synth drone like an appliance, ticking percussion, bubbly plucks, curious tension under the myth, a bright 'ding'-flavoured lift at the reveal around 27 seconds, upbeat and bouncy for the loop. No vocals.",
 hooks=[{"hi": "[excited] माइक्रोवेव खाना अंदर से बाहर पकाता है? नहीं! ये एक मिथक है.", "en": "Microwaves don't cook from the inside out!", "card": ["MICROWAVE ANDAR SE", "GARAM KARTA HAI? NAHI!"]},
        {"hi": "[curious] माइक्रोवेव में खाना, बीच में ठंडा क्यों रह जाता है?", "en": "Why is microwaved food cold in the middle?", "card": ["BEECH MEIN THANDA", "KYUN REHTA HAI?"]}])
