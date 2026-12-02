import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R113", title="Sugar cube jitna neutron star = 1 arab ton!", category="Antriksh",
 shots=[
  {"en": "A piece of a neutron star the size of a sugar cube would weigh about a billion tons on Earth!",
   "units": ["[excited] न्यूट्रॉन स्टार का, एक शुगर क्यूब जितना टुकड़ा...", "[amazed] धरती पर लगभग एक अरब टन का होगा!"],
   "card": [["SUGAR CUBE JITNA", None], ["= 1 ARAB TON!", "#FF4B3E"]]},
  {"en": "A neutron star is what's left when a giant star explodes as a supernova. Its core collapses and gets squeezed incredibly tight.",
   "units": ["[curious] न्यूट्रॉन स्टार, वो है जो एक विशाल तारे के सुपरनोवा धमाके के बाद बचता है.", "[serious] उसका केंद्र सिकुड़कर, बेहद कसकर दब जाता है."],
   "cite": "NASA"},
  {"en": "It can pack up to twice the Sun's mass into a ball just about 20 kilometres wide, the size of a city!",
   "units": ["[excited] ये सूरज से दोगुना तक भार, सिर्फ़ बीस किलोमीटर की गेंद में भर देता है!", "[playfully] एक शहर जितना!"],
   "cite": "NASA · National Geographic"},
  {"en": "That's why NASA says one sugar cube of it would weigh about as much as a mountain: a billion tons! Kya baat hai!",
   "units": ["[curious] इसीलिए नासा कहता है, इसका एक शुगर क्यूब, एक पहाड़ जितना भारी होगा...", "[amazed] एक अरब टन!", "क्या बात है!"],
   "cite": "NASA", "reveal": True},
  {"en": "And some spin unbelievably fast. The fastest known one, PSR J1748-2446ad, spins 43,000 times a minute!",
   "units": ["[curious] और कुछ तो बहुत तेज़ घूमते हैं.", "[excited] सबसे तेज़ जाना-माना, एक मिनट में तैंतालीस हज़ार बार घूमता है!"],
   "cite": "NASA"},
  {"en": "So a sugar cube of a neutron star... weighs as much as a mountain!",
   "units": ["[playfully] तो न्यूट्रॉन स्टार का एक शुगर क्यूब...", "[excited] एक पूरे पहाड़ जितना भारी!"]},
  {"cta": True}],
 claims=[
  {"claim": "Neutron stars are collapsed cores left after massive stars explode as supernovae", "ref": "NASA", "sources": ["https://science.nasa.gov/universe/stories/quick-reads/neutron-stars-are-weird/", "https://imagine.gsfc.nasa.gov/science/objects/pulsars1.html"]},
  {"claim": "They pack up to about two solar masses into a city-sized sphere ~20 km across", "ref": "NASA; National Geographic", "sources": ["https://science.nasa.gov/universe/stories/quick-reads/neutron-stars-are-weird/", "https://www.nationalgeographic.com/science/article/neutron-stars"]},
  {"claim": "A sugar cube of neutron-star material would weigh about 1 trillion kg (1 billion tons) on Earth, about as much as a mountain", "ref": "NASA", "sources": ["https://science.nasa.gov/universe/stories/quick-reads/neutron-stars-are-weird/"]},
  {"claim": "The fastest known pulsar, PSR J1748-2446ad, rotates about 43,000 times per minute", "ref": "NASA", "sources": ["https://science.nasa.gov/universe/stories/quick-reads/neutron-stars-are-weird/"]}],
 research="""# R113 · Sugar cube jitna neutron star = 1 arab ton! (Antriksh)

Researched 2 Dec 2026 by web search (result text read). Plan title "Ek chammach neutron star = arabon ton!" changed: NASA's own comparison is a sugar cube (~1 billion tons); teaspoon figures vary widely between sources.

| # | Claim | Sources |
|---|---|---|
| C1 | Supernova remnant core | https://science.nasa.gov/universe/stories/quick-reads/neutron-stars-are-weird/ |
| C2 | Up to ~2 solar masses, ~20 km | NASA ; National Geographic |
| C3 | Sugar cube ≈ 1 trillion kg ≈ 1 billion tons, "a mountain" | NASA |
| C4 | PSR J1748-2446ad, 43,000 rpm | NASA |

Skipped: teaspoon numbers (sources disagree by orders of magnitude).
## Proof photo: TODO `crab` (shot 2): NASA image of the Crab Nebula (supernova remnant with a pulsar).
""",
 vis_js="""function r113Cube(c, u, at = 0.1) {
  const q = kbPop(u, at); if (q <= 0) return;
  c.save(); c.translate(540, 960 + Math.sin(u * 2.2) * 8); c.scale(q, q); c.rotate(Math.sin(u * 1.3) * 0.05);
  const s = 150, d = 70;
  c.lineJoin = 'round'; c.lineWidth = 10; c.strokeStyle = KB.INK;
  c.fillStyle = '#FFFFFF'; c.beginPath(); c.rect(-s, -s + d / 2, 2 * s, 2 * s); c.fill(); c.stroke();
  c.fillStyle = '#F2F0FA'; c.beginPath(); c.moveTo(-s, -s + d / 2); c.lineTo(-s + d, -s - d / 2); c.lineTo(s + d, -s - d / 2); c.lineTo(s, -s + d / 2); c.closePath(); c.fill(); c.stroke();
  c.fillStyle = '#E3E0F0'; c.beginPath(); c.moveTo(s, -s + d / 2); c.lineTo(s + d, -s - d / 2); c.lineTo(s + d, s - d / 2); c.lineTo(s, s + d / 2); c.closePath(); c.fill(); c.stroke();
  c.fillStyle = '#D8D4EA'; for (let i = 0; i < 26; i++) { const x = ((i * 97) % 260) - 130, y = ((i * 61) % 260) - 130 + d / 2; c.fillRect(x, y, 9, 9); }
  c.restore();
}
const VIS = {
  1: { bg: 'space', draw: (c, u) => r113Cube(c, u, 0.1), card: true },
  2: { bg: 'space', proof: { key: 'crab', at: 0.3, len: 's2+1', label: 'ASLI · CRAB NEBULA (NASA)', credit: '', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '💥', anim: 'pulse' }, stamp: { text: 'SUPERNOVA KE BAAD', at: 's2+1', y: 560, size: 72 } },
  3: { bg: 'space', hero: { emoji: '☀️', anim: 'bob' }, labels: [{ text: 'SURAJ SE 2× TAK BHAAR', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '~20 KM GEND!', at: 's2+0.3', y: 560, size: 110, col: KB.Y, stroke: 10 } },
  4: { bg: 'space', hero: { emoji: '⛰️', anim: 'shake' }, labels: [{ text: '1 SUGAR CUBE = 1 PAHAAD', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '1 ARAB TON!', at: 's2+0.2', y: 560, size: 120, col: KB.RED, stroke: 10 }, kya: 's3' },
  5: { bg: 'space', hero: { emoji: '🌀', anim: 'shake' }, labels: [{ text: 'PSR J1748-2446ad', at: 0.2, until: 's2', fill: KB.Y }],
       counter: { from: 0, to: 43000, unit: '/ MIN', at: 's2+0.2', dur: 1.4, y: 560, col: KB.Y, size: 110 } },
  6: { bg: 'space', draw: (c, u) => r113Cube(c, u, 0.1), labels: [{ text: 'EK SUGAR CUBE...', at: 0.2, until: 's2' }],
       stamp: { text: 'PAHAAD JITNA BHAARI!', at: 's2+0.3', size: 74 } },
  7: { cta: true },
};""",
 photos={"crab": "proof_crab.jpg"},
 avoid=["teaspoon numbers", "'heaviest object' claims"],
 verify_note="Supernova remnant, ~2 solar masses in ~20 km, sugar cube ≈ 1 billion tons, 43,000 rpm pulsar (NASA, National Geographic).",
 caption="Neutron star ka ek sugar cube jitna tukda dharti par lagbhag 1 arab ton ka hoga! 🧊\n\nNeutron star ek vishaal taare ke supernova dhamaake ke baad bachta hai. Yeh Suraj se 2× tak bhaar sirf ~20 km ki gend mein bhar deta hai, ek shehar jitna! NASA kehta hai iska ek sugar cube ek pahaad jitna bhaari hoga. Aur sabse tez pulsar ek minute mein 43,000 baar ghoomta hai!\n\nSources: NASA, National Geographic.\n\nComment karo: tum yeh sugar cube utha paoge? 👇",
 yt_title="Sugar Cube Jitna Neutron Star = 1 Arab Ton! 🧊 | Kya Baat Facts #Shorts",
 comment="Utha paoge? 👇",
 tags=["#KyaBaatFacts", "#Antriksh", "#NeutronStar", "#Space", "#NASA", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "SUGAR CUBE JITNA", "stamp": "= 1 ARAB TON!", "line": "Neutron stars, explained", "badge": "ANTRIKSH", "art_shift": 0},
 score_prompt="Cosmic, heavy underscore: deep sub-bass swells, shimmering space pads and a pulsing pulsar-like tick, dramatic collapse feel under the supernova setup, a massive awe-filled lift at the 'billion tons' reveal around 25 seconds, fast spinning arpeggios for the pulsar beat, then energetic for the loop. No vocals.",
 hooks=[{"hi": "[excited] न्यूट्रॉन स्टार का, एक शुगर क्यूब जितना टुकड़ा, एक अरब टन का!", "en": "A sugar cube of neutron star weighs a billion tons!", "card": ["SUGAR CUBE JITNA", "= 1 ARAB TON!"]},
        {"hi": "[curious] एक तारा, जो एक मिनट में तैंतालीस हज़ार बार घूमता है!", "en": "A star that spins 43,000 times a minute!", "card": ["43,000 BAAR", "HAR MINUTE!"]}])
