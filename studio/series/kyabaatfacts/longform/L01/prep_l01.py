# Builds longform/L01/src/script.json (16:9 pilot, countdown 10 -> 1). Re-run after editing; narration not recorded yet.
# Sources: longform/L01/research/beat*.md (beats 10,8,5,4,3,2,1) and research/R137.md, R134.md, R124.md (beats 9,7,6).
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); os.makedirs(os.path.join(HERE, "src"), exist_ok=True)

def sh(id, act, units, en, beat=None, card=None, cite=None, cta=False, tail=0.3):
    units = list(units)
    if units and units[-1].rstrip().endswith("क्या बात है!") and units[-1].strip() != "क्या बात है!":   # the catchphrase is its own unit (fixed signature clip)
        units[-1] = units[-1].rstrip()[:-len("क्या बात है!")].rstrip(); units.append("क्या बात है!")
    d = {"id": id, "act": act, "voice": "narrator", "en": en, "units": units, "lead": 0.15, "tail": tail, "unit_gap": 0.3}
    if units and units[-1] == "क्या बात है!": d.update({"signature_unit": len(units) - 1, "no_cut": [len(units) - 1], "reveal": True, "tail": 0.45})
    if beat is not None: d["beat"] = beat
    if card: d["card"] = card
    if cite: d["cite"] = cite
    if cta: d.update({"cta": True, "lead": 0.3, "tail": 0.8, "min": 4.0})
    return d

S = []; n = [0]
def add(*a, **k): n[0] += 1; S.append(sh(n[0], *a, **k))

# ---- Act 0: cold open ----
add(0, ["[excited] एक गाँव, जहाँ लोग संस्कृत में बात करने की कोशिश करते हैं!",
        "[amazed] एक झील, जिसमें पूरा नेशनल पार्क तैरता है!",
        "[dramatically] और एक मंदिर, जिसे पहाड़ को ऊपर से नीचे काटकर बनाया गया!"],
    "A village that tries to talk in Sanskrit. A lake with a floating national park. And a temple carved top-down out of a mountain!",
    card=[["10 WONDERS OF INDIA", None], ["NOBODY TOLD YOU ABOUT", "#FF4B3E"]])
add(0, ["[curious] स्कूल की किताबों में ये शायद ही मिलें.",
        "[excited] तो आज गिनते हैं, भारत के दस अजूबे, नंबर दस से, नंबर एक तक! चलो!"],
    "You'll rarely find these in school books. So today let's count India's 10 wonders, from number 10 to number 1. Let's go!")

# ---- Act 1: beats 10-7 ----
add(1, ["[excited] नंबर दस! कर्नाटक में, शिवमोग्गा के पास, तुंगा नदी के किनारे, एक गाँव है, मत्तूर.",
        "[curious] इसे संस्कृत गाँव कहा जाता है!"],
    "Number 10! In Karnataka, near Shivamogga, on the Tunga river, there's a village called Mattur. It's called the Sanskrit village!",
    beat=10, card=[["#10 · MATTUR", None], ["THE SANSKRIT VILLAGE", "#FF4B3E"]], cite="Wikipedia")
add(1, ["[curious] पर मज़े की बात, यहाँ के कई घरों की अपनी भाषा संकेती है, संस्कृत नहीं.",
        "[warmly] अस्सी के दशक की शुरुआत में, एक संस्कृत वर्कशॉप के बाद, गाँव ने संस्कृत को रोज़ की बातचीत में लाने की कोशिश शुरू की."],
    "But here's the fun part: many homes here speak Sankethi, not Sanskrit. In the early 1980s, after a Sanskrit workshop, the village began trying to bring Sanskrit into daily talk.",
    beat=10, cite="Wikipedia · Outlook")
add(1, ["[curious] और नदी के उस पार, इसका जुड़वाँ गाँव होसहल्ली, वहाँ भी यही परंपरा है.",
        "[warmly] दोनों गाँव, गमक के लिए भी जाने जाते हैं, यानी पुरानी कन्नड़ कथाओं को गाकर सुनाने की कला."],
    "And across the river, its twin village Hosahalli shares the same tradition. Both are also known for gamaka: the art of singing old Kannada epics as stories.",
    beat=10, cite="The Better India · Wikipedia")
add(1, ["[excited] और इस गाँव से, तीस से ज़्यादा संस्कृत प्रोफ़ेसर निकले हैं!",
        "[serious] हाँ, 'यहाँ हर कोई संस्कृत बोलता है', ये बात बढ़ा-चढ़ाकर कही जाती है.",
        "[amazed] फिर भी, एक पुरानी भाषा को ज़िंदा रखने की ये कोशिश... क्या बात है!"],
    "And this village has produced over 30 Sanskrit professors! Yes, 'everyone here speaks Sanskrit' is an exaggeration. Still, this effort to keep an old language alive... kya baat hai!",
    beat=10, cite="Wikipedia · Outlook · FLAME University")
add(1, ["[excited] नंबर नौ! अंडमान के समुद्र में, एक छोटा सा द्वीप, बैरन आइलैंड.",
        "[dramatically] ये दक्षिण एशिया का इकलौता पक्का सक्रिय ज्वालामुखी है!"],
    "Number 9! In the Andaman Sea, a small island called Barren Island. It's the only confirmed active volcano in South Asia!",
    beat=9, card=[["#9 · BARREN ISLAND", None], ["ACTIVE VOLCANO!", "#FF4B3E"]], cite="Wikipedia · Free Press Journal")
add(1, ["[warmly] इसका पहला दर्ज विस्फोट सत्रह सौ सत्तासी में हुआ.",
        "[excited] फिर उन्नीस सौ इक्यानवे में, ये लगभग छह महीने तक फटता रहा!",
        "[curious] दो हज़ार सत्रह और दो हज़ार बाईस में भी. और यहाँ, कोई इंसान नहीं रहता."],
    "Its first recorded eruption was in 1787. Then in 1991 it kept erupting for about six months! Again in 2017 and 2022. And no people live there.",
    beat=9, cite="Wikipedia · NASA Earth Observatory")
add(1, ["[excited] नंबर आठ! मणिपुर की लोकटक झील, पूर्वोत्तर भारत की सबसे बड़ी मीठे पानी की झील.",
        "[curious] इसमें तैरते हैं, फुमदी, यानी घास, मिट्टी और सड़ी पत्तियों की मोटी चटाइयाँ!"],
    "Number 8! Manipur's Loktak Lake, the largest freshwater lake in Northeast India. Floating on it are phumdis: thick mats of grass, soil and rotting plants!",
    beat=8, card=[["#8 · LOKTAK LAKE", None], ["FLOATING ISLANDS!", "#FF4B3E"]], cite="Loktak Development Authority · Wikipedia")
add(1, ["[amazed] और इन्हीं फुमदियों पर है, केइबुल लामजाओ, जिसे दुनिया का इकलौता तैरता नेशनल पार्क माना जाता है!",
        "[warmly] यहाँ रहता है संगाई हिरण. नरम फुमदी पर इसके खुर धँसते हैं, तो लगता है, जैसे ये नाच रहा हो! इसलिए नाम पड़ा, डांसिंग डियर."],
    "And on these phumdis is Keibul Lamjao, considered the world's only floating national park! The sangai deer lives here. Its hooves sink into the soft phumdi, so it looks like it's dancing. Hence the name: dancing deer.",
    beat=8, cite="Incredible India · Mongabay · Wikipedia")
add(1, ["[serious] उन्नीस सौ पचास तक ये लगभग ख़त्म हो चुका था. उन्नीस सौ तिरेपन में, सिर्फ़ छह हिरण मिले!",
        "[curious] आज भी ये बहुत कम बचे हैं. तैरता जंगल, नाचता हिरण... क्या बात है!"],
    "By 1950 it was almost extinct. In 1953 only six deer were found! Even today very few are left. A floating forest and a dancing deer... kya baat hai!",
    beat=8, cite="Wikipedia · Mongabay India")
add(1, ["[serious] पर ख़तरा भी है. इथाई बराज बनने के बाद से, झील का पानी साल भर ऊँचा रहता है, और फुमदी पतली होती जा रही हैं.",
        "[curious] इसीलिए लोकटक, ख़तरे वाले वेटलैंड्स की लिस्ट में भी है."],
    "But there's a threat. Since the Ithai barrage was built, the lake stays high all year, and the phumdis are getting thinner. That's why Loktak is also on the list of threatened wetlands.",
    beat=8, cite="Mongabay India · Wikipedia")
add(1, ["[excited] नंबर सात! गुजरात के पाटन में, रानी की वाव.",
        "[curious] ग्यारहवीं सदी की ये बावड़ी, एक राजा की याद में बनी, और परंपरा कहती है, रानी उदयमती ने बनवाई."],
    "Number 7! Rani ki Vav in Patan, Gujarat. This 11th-century stepwell was built in memory of a king, and tradition says Queen Udayamati had it made.",
    beat=7, card=[["#7 · RANI KI VAV", None], ["ON THE 100 RUPEE NOTE", "#FF4B3E"]], cite="UNESCO · Wikipedia")
add(1, ["[warmly] सरस्वती नदी की बाढ़ में ये मिट्टी में दब गई, और सदियों बाद खोदकर निकाली गई.",
        "[curious] उन्नीस सौ चालीस के दशक में खुदाई हुई, और अस्सी के दशक में इसे फिर से सँवारा गया.",
        "[amazed] इसकी दीवारों पर पाँच सौ से ज़्यादा बड़ी मूर्तियाँ हैं! दो हज़ार चौदह से यूनेस्को साइट."],
    "Floods of the Saraswati buried it in silt, and it was dug out centuries later: excavated in the 1940s and restored in the 1980s. Its walls carry more than 500 major sculptures! A UNESCO site since 2014.",
    beat=7, cite="UNESCO · Wikipedia")
add(1, ["[playfully] और ये आपकी जेब में भी है!",
        "[excited] सौ रुपये के लैवेंडर नोट के पीछे, यही रानी की वाव छपी है! क्या बात है!"],
    "And it's in your pocket too! The back of the lavender 100-rupee note shows this very Rani ki Vav! Kya baat hai!",
    beat=7, cite="RBI (2018) · Business Standard")

# ---- Act 2: beats 6-4 ----
add(2, ["[excited] नंबर छह! जयपुर के जंतर मंतर में, सम्राट यंत्र.",
        "[curious] महाराजा सवाई जय सिंह द्वितीय ने अठारहवीं सदी में बनवाया, ये एक विशाल धूप-घड़ी है."],
    "Number 6! The Samrat Yantra at Jantar Mantar, Jaipur. Built under Maharaja Sawai Jai Singh II in the 18th century, it's a giant sundial.",
    beat=6, card=[["#6 · SAMRAT YANTRA", None], ["A STONE CLOCK", "#FF4B3E"]], cite="UNESCO · jantarmantar.org")
add(2, ["[curious] इसकी तिकोनी दीवार की परछाईं, घुमावदार पत्थर की पट्टियों पर चलती है.",
        "[amazed] इतनी बड़ी है, कि इससे लगभग दो सेकंड तक का समय पढ़ा जा सकता है!",
        "[serious] सच कहें तो, परछाईं का किनारा धुँधला होता है, तो इतना सटीक पढ़ना आसान नहीं. फिर भी, क्या बात है!"],
    "The shadow of its triangular wall moves across curved stone scales. It's so big that time can be read to about two seconds! Honestly, the shadow's edge is blurry, so it isn't easy. Still, kya baat hai!",
    beat=6, cite="jantarmantar.org · Sky at Night · Wikipedia")
add(2, ["[excited] नंबर पाँच! महाराष्ट्र में लोनार झील.",
        "[dramatically] ये झील एक उल्कापिंड के टकराने से बने गड्ढे में है, वो भी सख़्त बेसाल्ट चट्टान में!",
        "[curious] सबूत? किनारे की चट्टानों में, टक्कर के भारी दबाव के निशान मिले. बेसाल्ट में ऐसे गड्ढे, दुनिया में गिने-चुने हैं."],
    "Number 5! Lonar Lake in Maharashtra. This lake sits in a crater made by a meteorite impact, in hard basalt rock! The proof: rocks on the rim show the marks of a huge shock. Impact craters in basalt are rare worldwide.",
    beat=5, card=[["#5 · LONAR LAKE", None], ["A METEORITE CRATER!", "#FF4B3E"]], cite="Science (1973) · Wikipedia")
add(2, ["[curious] गड्ढा लगभग एक दशमलव आठ किलोमीटर चौड़ा, और लगभग डेढ़ सौ मीटर गहरा है.",
        "[serious] ये कितनी पुरानी है? वैज्ञानिक एक राय नहीं रखते. कुछ स्टडी कहती हैं, लगभग पचास हज़ार साल, कुछ कहती हैं, पाँच लाख साल से भी ज़्यादा!"],
    "The crater is about 1.8 km wide and about 150 m deep. How old is it? Scientists disagree: some studies say about 50,000 years, others more than 500,000!",
    beat=5, cite="Wikipedia · Geology (2011) · Incredible India")
add(2, ["[excited] और दो हज़ार बीस में, कुछ ही दिनों में, ये झील गुलाबी हो गई!",
        "[curious] वजह थी, खारे पानी में पनपने वाले नन्हे जीव. बारिश के बाद रंग फिर उतर गया. क्या बात है!"],
    "And in 2020, within days, the lake turned pink! The reason: tiny salt-loving microbes. After the rains, the colour faded again. Kya baat hai!",
    beat=5, cite="Wikipedia (Times of India, Hindustan Times)")
add(2, ["[excited] नंबर चार! मेघालय के पुल, जो बनाए नहीं गए, उगाए गए हैं!",
        "[warmly] खासी और जयंतिया लोग, रबर के पेड़ की हवाई जड़ों को, नदी के ऊपर धीरे-धीरे दूसरी तरफ़ ले जाते हैं."],
    "Number 4! Meghalaya's bridges that weren't built, they were grown! The Khasi and Jaintia people slowly guide the aerial roots of the rubber fig across the stream.",
    beat=4, card=[["#4 · LIVING ROOT BRIDGES", None], ["GROWN, NOT BUILT!", "#FF4B3E"]], cite="UNESCO tentative list · Scientific Reports (2019)")
add(2, ["[curious] एक पुल को चलने लायक बनने में, दस से तीस साल लगते हैं.",
        "[amazed] और जितना पुराना होता है, जड़ें उतनी मोटी, पुल उतना मज़बूत!",
        "[excited] नोंग्रियात में तो, एक के ऊपर एक, दो मंज़िला पुल भी है! क्या बात है!"],
    "A bridge takes 10 to 30 years to become usable. And the older it gets, the thicker the roots and the stronger the bridge! In Nongriat there's even a double-decker bridge! Kya baat hai!",
    beat=4, cite="UNESCO tentative list · Wikipedia")
add(2, ["[warmly] इनका पहला लिखित ज़िक्र, अठारह सौ चवालीस में, एक अंग्रेज़ अफ़सर, हेनरी यूल ने किया.",
        "[curious] आज सौ से ज़्यादा ऐसे पुल गिने जा चुके हैं, और दो हज़ार बाईस में, इन्हें यूनेस्को की संभावित सूची में जगह मिली."],
    "Their first written mention was in 1844, by a British officer, Henry Yule. Today more than 100 such bridges have been mapped, and in 2022 they were added to UNESCO's tentative list.",
    beat=4, cite="Wikipedia · Mongabay India")

# ---- Act 3: beats 3-1 + outro ----
add(3, ["[excited] नंबर तीन! राजस्थान के आभानेरी में, चाँद बावड़ी.",
        "[amazed] लगभग साढ़े तीन हज़ार सीढ़ियाँ, तेरह मंज़िल नीचे तक, एकदम ज्यामिति वाले पैटर्न में!"],
    "Number 3! Chand Baori in Abhaneri, Rajasthan. About 3,500 steps, going down 13 levels, in a perfect geometric pattern!",
    beat=3, card=[["#3 · CHAND BAORI", None], ["~3,500 STEPS!", "#FF4B3E"]], cite="Ministry of Culture · Wikipedia")
add(3, ["[warmly] इसके सबसे पुराने हिस्से, आठवीं-नौवीं सदी के माने जाते हैं, और परंपरा में इसे राजा चंदा से जोड़ा जाता है.",
        "[curious] ऊपर का महल जैसा हिस्सा, बहुत बाद में जोड़ा गया. और ठीक बगल में है, हर्षत माता का मंदिर.",
        "[curious] पानी बचाने के लिए बनी इस बावड़ी के नीचे, कहते हैं, ऊपर से काफ़ी ठंडक रहती है. क्या बात है!"],
    "Its oldest parts are dated to the 8th–9th century, and tradition links it to a Raja Chanda. The palace-like upper part was added much later, and right next door is the Harshat Mata temple. Built to store water, it's said to stay much cooler at the bottom. Kya baat hai!",
    beat=3, cite="Ministry of Culture · Atlas Obscura")
add(3, ["[excited] नंबर दो! दिल्ली में, क़ुतुब परिसर का लौह स्तंभ.",
        "[amazed] सोलह सौ साल से भी पुराना, और खुले आसमान में खड़ा, फिर भी ज़ंग से लगभग बचा हुआ!"],
    "Number 2! The Iron Pillar in Delhi's Qutub complex. More than 1,600 years old, standing in the open, yet almost free of rust!",
    beat=2, card=[["#2 · IRON PILLAR", None], ["1,600 YEARS, BARELY RUSTED", "#FF4B3E"]], cite="Britannica")
add(3, ["[curious] इस पर एक राजा 'चंद्र' का नाम है, शायद चंद्रगुप्त द्वितीय.",
        "[warmly] राज़ है इसके लोहे में ज़्यादा फ़ॉस्फ़ोरस. उससे सतह पर एक बहुत पतली परत बनती है, जो लोहे को बचाती है. ये बात आई आई टी कानपुर की रिसर्च ने समझाई.",
        "[amazed] सोचो, सोलह सौ साल में, ये परत बस एक मिलीमीटर के बीसवें हिस्से जितनी मोटी हुई है!",
        "[serious] ज़ंग लगती है, पर बहुत ही धीरे. क्या बात है!"],
    "It names a king 'Chandra', probably Chandragupta II. The secret is extra phosphorus in its iron: it forms a very thin protective film on the surface, as research at IIT Kanpur explained. In 1,600 years, that film has grown just one-twentieth of a millimetre thick! It does rust, but very slowly. Kya baat hai!",
    beat=2, cite="Wikipedia · Current Science (2002, IIT Kanpur)")
add(3, ["[excited] और नंबर एक! एलोरा का कैलाश मंदिर.",
        "[dramatically] ये ईंट-पत्थर जोड़कर नहीं बना. एक ही चट्टान को, ऊपर से नीचे काटकर, पूरा मंदिर निकाला गया!"],
    "And number 1! The Kailasa temple at Ellora. It wasn't built by stacking stones. One single rock was carved from the top down to bring out the whole temple!",
    beat=1, card=[["#1 · KAILASA, ELLORA", None], ["CARVED TOP-DOWN!", "#FF4B3E"]], cite="UNESCO · Ministry of Culture")
add(3, ["[warmly] कारीगरों ने चट्टान को ऊपर से काटना शुरू किया, और नीचे तक, पूरा मंदिर तराश दिया. ये बत्तीस मीटर से भी ऊँचा है!",
        "[curious] इसका श्रेय राष्ट्रकूट राजा कृष्ण प्रथम को दिया जाता है, आठवीं सदी में. मंदिर पर कोई शिलालेख नहीं, ये बात बाद के एक ताम्रपत्र से पता चलती है.",
        "[amazed] एलोरा की चौंतीस गुफाओं में, ये सबसे बड़ी है. एक पहाड़ से निकला पूरा मंदिर... क्या बात है!"],
    "The carvers started at the top of the rock and carved the whole temple down to the bottom. It's more than 32 metres tall! It's credited to the Rashtrakuta king Krishna I, in the 8th century; there's no inscription on the temple, we know it from a later copper plate. It's the largest of Ellora's 34 caves. A whole temple out of one mountain... kya baat hai!",
    beat=1, cite="Wikipedia")
add(3, ["[excited] तो ये थे, भारत के दस अजूबे, जो किताबों में कम ही मिलते हैं!",
        "[curious] आपको सबसे ज़्यादा किसने हैरान किया? कमेंट में नंबर बताओ!"],
    "So those were India's 10 wonders that school books rarely mention! Which one surprised you most? Tell us the number in the comments!")
add(3, ["[excited] ऐसी और हैरान कर देने वाली बातों के लिए... सब्सक्राइब करो!"], "", cta=True)

# claims: every row of the beat research tables (with its URLs) + the claims of the reels that cover beats 9, 7, 6
import re, glob
CLAIMS = []
for f in sorted(glob.glob(os.path.join(HERE, "research", "beat*.md")), reverse=True):
    for ln in open(f, encoding="utf-8"):
        m = re.match(r"^\|\s*C\d+\s*\|(.+?)\|(.+?)\|", ln)
        if m:
            urls = re.findall(r"https?://[^\s;|)]+", m.group(2))
            if urls: CLAIMS.append({"beat": int(re.search(r"beat(\d+)", f).group(1)), "claim": m.group(1).strip()[:300], "ref": re.sub(r"https?://\S+", "", m.group(2)).strip(" ;,")[:160], "sources": urls, "verified": True})
for r, b in (("R137", 9), ("R134", 7), ("R124", 6)):
    for c in json.load(open(os.path.join(HERE, "..", "..", "reels", r, "src", "script.json")))["claims"]: CLAIMS.append({"beat": b, **c})
CLAIMS.sort(key=lambda c: -c["beat"])

script = {
  "reel": "L01", "title": "10 Wonders of India Nobody Told You About", "series": "kyabaatfacts", "fps": 24, "frame": "wide",
  "status": "PREPARED — script from longform/L01/research (sources checked; voice pending)", "category": "Desh Ke Ajoobe",
  "source": "UNESCO · Wikipedia · Britannica · Ministry of Culture · research papers",
  "source_card": {"title": ["KYA BAAT", "FACTS"], "sub": "UNESCO · Britannica · Ministry of Culture · papers", "edition": "SOURCES CHECKED"},
  "acts": [
    {"n": 0, "name": "Cold open"},
    {"n": 1, "name": "#10 to #7", "music": "Curious, upbeat Indian travel-documentary underscore: light tabla groove, santoor and plucked strings, a sense of discovery, small lifts every 50 seconds for each new countdown number. No vocals."},
    {"n": 2, "name": "#6 to #4", "music": "Building wonder: steady dhol pulse with soaring bansuri flute and warm strings, rising energy, bright lifts on reveals, nature textures (water, forest). No vocals."},
    {"n": 3, "name": "#3 to #1 + outro", "music": "Epic finale: deep drums, choir-like pads and sitar motif, growing to a grand climax for number one (a temple carved from a mountain), then a proud, upbeat outro. No vocals."}],
  "claims": CLAIMS,
  "shots": S,
  "derived": {r: [x["id"] for x in S if x.get("beat") == b] for r, b in {"R130": 10, "R115": 8, "R091": 5, "R056": 4, "R017": 3}.items()},
  "youtube_title": "10 Wonders of India Nobody Told You About | Kya Baat Facts",
  "chapters_note": "Chapters from timeline after recording: one per countdown number (beat field).",
  "comment_prompt": "Kaunsa number sabse zyada hairaan kar gaya? 🤯",
  "hashtags": ["#KyaBaatFacts", "#IndiaFacts", "#Hindi", "#WondersOfIndia", "#Travel"],
  "thumbnail": {"hook": "10 WONDERS", "stamp": "NOBODY TOLD YOU!", "line": "Desh Ke Ajoobe", "badge": "DESH KE AJOOBE"},
}
# ---- media (every photo on screen, with source + licence; reused ones come from the reels they were found for) ----
def _reuse(rid, fname, shot):
    for m in json.load(open(os.path.join(HERE, "..", "..", "reels", rid, "src", "script.json"))).get("media", []):
        if m["file"].endswith(fname): return {**m, "file": "src/" + fname, "shot": shot}
    raise SystemExit(f"no media record for {fname} in {rid}")
script["media"] = [
    _reuse("R137", "proof_barren.jpg", 8), _reuse("R134", "proof_vav.jpg", 14), _reuse("R124", "proof_samrat.jpg", 17),
    _reuse("R010", "proof_pillar.jpg", 27), _reuse("R004", "proof_kailasa_top.jpg", 29),
    {"file": "src/proof_tunga.jpg", "what": "Tunga river near Shimoga (Shivamogga), Karnataka", "source": "https://commons.wikimedia.org/w/index.php?curid=7513791", "license": "public domain", "credit": "Ashwatham at English Wikipedia", "shot": 3},
    {"file": "src/proof_loktak.jpg", "what": "Loktak Lake, Manipur, from orbit (ASTER, 19 Mar 2018): phumdis visible", "source": "https://images.nasa.gov/details/PIA22369", "license": "public domain", "credit": "NASA/METI/AIST/Japan Space Systems, and U.S./Japan ASTER Science Team", "shot": 10},
    {"file": "src/proof_lonar.jpg", "what": "Lonar crater, Maharashtra, aerial/satellite view", "source": "https://commons.wikimedia.org/w/index.php?curid=30193751", "license": "public domain", "credit": "NASA", "shot": 19},
    {"file": "src/proof_bridge.jpg", "what": "Double-decker living root bridge, Meghalaya, Dec 2011 (cropped)", "source": "https://commons.wikimedia.org/w/index.php?curid=18808200", "license": "CC BY 2.0", "credit": "Vinayak Hegde", "shot": 22},
    {"file": "src/proof_baori.jpg", "what": "Chand Baori stepwell, Abhaneri (2018)", "source": "https://commons.wikimedia.org/w/index.php?curid=162275373", "license": "CC BY 4.0", "credit": "Gerd Eichmann", "shot": 25},
]
for _s in script["shots"]: _s.setdefault("hi", " ".join(re.sub(r"\[[^\]]*\]\s*", "", u) for u in _s["units"]))
json.dump(script, open(os.path.join(HERE, "src", "script.json"), "w"), ensure_ascii=False, indent=1)
chars = sum(len(u) for s in S for u in s["units"])
print("L01 script:", len(S), "shots,", chars, "narration chars (x2 takes =", chars * 2, ")")
