import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R177", title="Phone ka 'night mode' andhere mein kaise dekhta hai?", category="Tech Ka Jaadu",
 shots=[
  {"en": "Your phone's night mode doesn't take one photo! It secretly takes many photos and joins them.",
   "units": ["[excited] फ़ोन का नाइट मोड, एक फ़ोटो नहीं खींचता!", "[surprised] वो चुपके से, कई फ़ोटो खींचकर जोड़ता है!"],
   "card": [["NIGHT MODE = EK PHOTO?", None], ["NAHI, KAI PHOTOS!", "#FF4B3E"]]},
  {"en": "The problem in the dark: very little light reaches the camera. So the photo fills with tiny grains, called noise.",
   "units": ["[curious] अँधेरे में दिक्कत ये है, कि कैमरा तक रोशनी बहुत कम पहुँचती है.", "[curious] तो फ़ोटो में आ जाते हैं, छोटे-छोटे दाने, जिन्हें नॉइज़ कहते हैं."],
   "cite": "Google Research blog (2018) · Wikipedia"},
  {"en": "Press the button, and Google Pixel's Night Sight can take up to 15 short photos, or six one-second photos: up to 6 seconds of light in total!",
   "units": ["[excited] बटन दबाते ही, गूगल पिक्सल का नाइट साइट, पंद्रह तक छोटी फ़ोटो खींच लेता है!", "[curious] या एक-एक सेकंड की छह फ़ोटो, यानी कुल छह सेकंड तक की रोशनी!"],
   "cite": "Google Research blog (2018) · Wikipedia"},
  {"en": "Then the phone lines up all these photos exactly and averages them. The grains keep changing from photo to photo, so they fade away, leaving a clean, bright picture! Kya baat hai!",
   "units": ["[curious] फिर फ़ोन, इन सब फ़ोटो को, एक के ऊपर एक, ठीक से मिलाता है, और उनका औसत निकालता है.", "[amazed] दाने हर फ़ोटो में बदलते रहते हैं, तो वो मिट जाते हैं, और बचती है साफ़, चमकदार फ़ोटो!", "क्या बात है!"],
   "cite": "Google Research blog (2018) · Wikipedia", "reveal": True},
  {"en": "That's why the phone says 'hold still!' It measures your hand shake: steady hands get longer photos, shaky hands get shorter ones.",
   "units": ["[playfully] इसीलिए फ़ोन कहता है, हिलना मत!", "[curious] फ़ोन आपके हाथ का हिलना नापता है: हाथ स्थिर, तो लंबी फ़ोटो, हाथ हिला, तो छोटी फ़ोटो."],
   "cite": "Google Research blog (2018) · Wikipedia"},
  {"en": "iPhone's Night mode works the same way: in a dark scene, one photo can take a few seconds.",
   "units": ["[curious] आईफ़ोन का नाइट मोड भी, ऐसे ही काम करता है:", "[excited] बहुत अँधेरे में, एक फ़ोटो में, कुछ सेकंड लग सकते हैं!"],
   "cite": "Apple Support · MacRumors"},
  {"en": "So night mode doesn't see in the dark... it collects light by joining many photos!",
   "units": ["[playfully] तो नाइट मोड, अँधेरे में देखता नहीं...", "[excited] वो कई फ़ोटो जोड़कर, रोशनी इकट्ठा करता है!"]},
  {"cta": True}],
 claims=[
  {"claim": "In low light, phone night modes capture a burst of several frames after the shutter press and merge (align + average) them into one photo; averaging reduces noise", "ref": "Google Research blog (Night Sight, 2018); Wikipedia (Pixel Camera)", "sources": ["https://research.google/blog/night-sight-seeing-in-the-dark-on-pixel-phones/", "https://en.wikipedia.org/wiki/Pixel_Camera"]},
  {"claim": "Pixel Night Sight captures up to 15 frames of 1/15 s or 6 frames of 1 s (anything in between), up to about 6 s of total exposure", "ref": "Google Research blog (2018); Wikipedia (Pixel Camera)", "sources": ["https://research.google/blog/night-sight-seeing-in-the-dark-on-pixel-phones/", "https://en.wikipedia.org/wiki/Pixel_Camera"]},
  {"claim": "Motion metering: Night Sight measures hand shake and scene motion; steady phone/still scene gets longer exposures, motion gets shorter exposures", "ref": "Google Research blog (2018); Wikipedia (Pixel Camera)", "sources": ["https://research.google/blog/night-sight-seeing-in-the-dark-on-pixel-phones/", "https://en.wikipedia.org/wiki/Pixel_Camera"]},
  {"claim": "iPhone Night mode turns on in low light and a capture may take several seconds depending on how dark it is; hold steady", "ref": "Apple Support (Use Night mode on your iPhone); MacRumors", "sources": ["https://support.apple.com/102519", "https://www.macrumors.com/roundup/night-mode/"]}],
 research="""# R177 · Phone ka 'night mode' andhere mein kaise dekhta hai? (Tech Ka Jaadu)

Researched 4 Dec 2026. Network note: only Wikipedia was reachable by curl from this session (Google, Apple, arXiv, MacRumors blocked), so those are "snippet only" (search-result text).

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Night mode takes a burst of frames and merges them (align + average); averaging reduces noise | Wikipedia "Pixel Camera" (HDR+ / Night Sight sections: burst, aligned and combined with image averaging, reduces shot noise) ; Google Research blog "Night Sight: Seeing in the Dark on Pixel Phones" (2018) | Wikipedia page read; Google snippet only |
| C2 | Up to 15 x 1/15 s or 6 x 1 s, up to a 6 s exposure | Wikipedia "Pixel Camera" (Night Sight section) ; Google Research blog (2018) | Wikipedia page read; Google snippet only |
| C3 | Motion metering: steady = longer exposures, motion = shorter | Wikipedia "Pixel Camera" (motion metering + tile-based processing) ; Google Research blog (2018) | Wikipedia page read (mentions motion metering); Google snippet only (steady/shaky detail) |
| C4 | iPhone Night mode: auto in low light, capture can take several seconds; hold steady | Apple Support 102519 ; MacRumors Night mode roundup | snippet only (both) |

Angle: the title asks how night mode "sees" in the dark; the honest answer is it doesn't see better, it collects light over many frames and merges them. Framed generally ("phone night modes"), with Pixel numbers given as Google's own figures.
Skipped: "12,000 tiles" and "8% displacement" (one source only), the 2023 neural-network speed-up, exact iPhone frame counts (Apple does not publish them), "1-30 s" iPhone range (third-party only).
## Proof photos: see script.json → media (no phones: logos; no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'night', hero: { emoji: '📱', anim: 'shake' }, hero2: { emoji: '📸', at: 's2', anim: 'pulse' }, card: true },
  2: { bg: 'night', hero: { emoji: '🌃', anim: 'bob' }, labels: [{ text: 'ANDHERA = KAM ROSHNI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'NOISE: CHHOTE DAANE!', at: 's2+0.3', y: 560, size: 74 } },
  3: { bg: 'tech', hero: { emoji: '📸', anim: 'pulse' }, counter: { from: 1, to: 15, unit: 'PHOTOS', at: 0.6, dur: 1.6, until: 's2', y: 560, col: KB.W },
       stamp: { text: '6 SECOND KI ROSHNI!', at: 's2+0.3', y: 560, size: 76 } },
  4: { bg: 'tech', hero: ['🖼️', '➕', '🖼️'], hero2: { emoji: '✨', at: 's2', anim: 'pulse' }, labels: [{ text: 'MILAAO + AUSAT NIKAALO', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'SAAF, CHAMAKDAAR PHOTO!', at: 's2+0.4', y: 560, size: 66 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🤚', anim: 'shake' }, stamp: [{ text: 'HILNA MAT!', at: 0.4, until: 's2', y: 560, size: 110 }],
       list: { items: ['HAATH STHIR = LAMBI PHOTO', 'HAATH HILA = CHHOTI PHOTO'], at: 's2+0.3', gap: 1.4, y: 480 } },
  6: { bg: 'tech', hero: { emoji: '⏳', anim: 'spin' }, labels: [{ text: 'IPHONE NIGHT MODE BHI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'KUCHH SECOND LAGTE HAIN!', at: 's2+0.3', y: 560, size: 64 } },
  7: { bg: 'night', hero: { emoji: '🌙', anim: 'bob' }, labels: [{ text: 'ANDHERE MEIN DEKHTA NAHI...', at: 0.2, until: 's2' }],
       stamp: { text: 'KAI PHOTOS JODTA HAI!', at: 's2+0.3', size: 76 } },
  8: { cta: true },
};""",
 photos={}, avoid=["exact iPhone frame counts", "claiming night mode 'sees' like infrared", "brand comparisons"],
 verify_note="Burst + align + average to cut noise, Pixel Night Sight 15 x 1/15 s or 6 x 1 s (up to ~6 s), motion metering, iPhone Night mode takes seconds (Google Research blog, Wikipedia Pixel Camera, Apple Support, MacRumors).",
 caption="Phone ka night mode ek photo nahi kheenchta! Woh chupke se kai photos kheench kar jodta hai 📸\n\nAndhere mein camera tak roshni kam pahunchti hai, toh photo mein chhote daane (noise) aate hain. Google Pixel ka Night Sight 15 tak chhoti photos ya 1-1 second ki 6 photos leta hai, kul 6 second tak ki roshni! Phir sabko milaakar ausat nikaalta hai, daane mit jaate hain aur saaf photo bachti hai. Isiliye phone kehta hai: hilna mat! iPhone ka Night mode bhi kuchh second le sakta hai.\n\nSources: Google Research blog (Night Sight, 2018), Wikipedia (Pixel Camera), Apple Support, MacRumors.\n\nComment karo: tumhari sabse achhi night photo kahaan ki hai? 👇",
 yt_title="Night Mode Andhere Mein Kaise Dekhta Hai? 📸 | Kya Baat Facts #Shorts",
 comment="Sabse achhi night photo kahaan ki hai? 👇",
 tags=["#KyaBaatFacts", "#TechKaJaadu", "#NightMode", "#PhoneCamera", "#Photography", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "NIGHT MODE = EK PHOTO?", "stamp": "NAHI, KAI PHOTOS!", "line": "How phones shoot in the dark", "badge": "TECH KA JAADU", "art_shift": 0},
 score_prompt="Sleek night-city tech underscore: soft ticking camera-shutter clicks and low synth pads in a dark, curious mood under the setup, a building pulse as the photos stack up, a bright shimmering lift with a sparkle hit at the 'clean bright photo' reveal around 30 seconds, then an upbeat electronic groove for the loop ending. No vocals.",
 hooks=[{"hi": "[excited] फ़ोन का नाइट मोड, एक फ़ोटो नहीं खींचता, कई फ़ोटो जोड़ता है!", "en": "Night mode doesn't take one photo!", "card": ["NIGHT MODE = EK PHOTO?", "NAHI, KAI PHOTOS!"]},
        {"hi": "[curious] फ़ोन बार-बार कहता है, हिलना मत! पता है क्यों?", "en": "Why does your phone say 'hold still'?", "card": ["PHONE KEHTA HAI", "HILNA MAT! KYUN?"]}])
