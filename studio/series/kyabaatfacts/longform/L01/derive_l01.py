#!/usr/bin/env python3
"""Derive the 9:16 reels of L01 (PLAYBOOK rule 24): new hook + L01's beat lines (never re-recorded) + new loop line + CTA.
  python3 derive_l01.py              write reels/<ID>/src/{script.json, shots.js, proof_*.jpg} for every derived reel
  python3 derive_l01.py --copy-takes after L01 is recorded: copy its chosen takes into each derived reel under the new shot/unit numbers
Each reused unit is recorded in the shot's "reuse": [[L01 shot, L01 unit] or null (new line), ...]; `narration` then records only the new
units (hook, loop, CTA). Art: L01's VIS entries (series/art kbAuto, tall frame), with custom entries where a "Number N!" line was dropped."""
import json, os, re, shutil, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__)); SER = os.path.abspath(os.path.join(HERE, "..", ".."))
L = json.load(open(os.path.join(HERE, "src", "script.json"), encoding="utf-8")); LS = {s["id"]: s for s in L["shots"]}
LJS = open(os.path.join(HERE, "src", "shots.js"), encoding="utf-8").read()
PHOTOS_ALL = dict(re.findall(r"(\w+): '(proof_\w+\.jpg)'", LJS.split("const PHOTOS = {")[1].split("};")[0]))
_vis = LJS.split("const VIS = {")[1].split("\n};")[0]
VIS_L = {}
for m in re.finditer(r"^  (\d+): (.*?)(?=^  \d+: |^  // |\Z)", _vis, re.S | re.M):
    VIS_L[int(m.group(1))] = m.group(2).strip().rstrip(",")
CTA = {"voice": "narrator", "hi": "ऐसे और मज़ेदार facts के लिए... फ़ॉलो करो!", "en": "", "units": ["[excited] ऐसे और मज़ेदार facts के लिए... फ़ॉलो करो!"], "cta": True, "lead": 0.3, "tail": 0.7, "min": 3.7}
strip = lambda u: re.sub(r"\[[^\]]*\]\s*", "", u)

# shot spec: ("new", units, en, extra)  |  ("L01", old id)  |  ("part", old id, [unit idx...], en, vis)  — units in "new" may be [old id, unit] pairs (reused lines)
SPECS = {
 "R130": dict(title="Mattur: the village where people still speak Sanskrit", beat=10, photos=["tunga"],
   hook=(["[excited] कर्नाटक में एक गाँव है, जहाँ लोग संस्कृत में बात करने की कोशिश करते हैं!", "[curious] शिवमोग्गा के पास, तुंगा नदी के किनारे, मत्तूर.", [3, 1]],
         "In Karnataka there's a village where people try to talk in Sanskrit! Mattur, on the Tunga river near Shivamogga. It's called the Sanskrit village!",
         [["SANSKRIT BOLNE", None], ["WAALA GAANV!", "#FF4B3E"]],
         "{ bg: 'yellow', hero: { emoji: '🏡', anim: 'bob' }, card: true, proof: { key: 'tunga', at: 's2', len: 's3', label: 'ASLI · TUNGA NADI, SHIVAMOGGA', credit: 'Ashwatham · Wikimedia · public domain', focus: [0.5, 0.6], zoom: 1.15 } }"),
   body=[("L01", 4), ("L01", 5), ("L01", 6)],
   loop=(["[playfully] तो अगली बार कोई कहे, संस्कृत सिर्फ़ किताबों में है...", "[excited] तो मत्तूर का नाम ले लेना!"], "So next time someone says Sanskrit lives only in books... just say: Mattur!",
         "{ bg: 'yellow', hero: { emoji: ['📚', '➡️', '🗣️'], anim: 'bob' }, stamp: { text: 'MATTUR!', at: 's2', y: 560, size: 110 } }"),
   thumbnail={"frame": "3.0s", "hook": "SANSKRIT BOLNE", "stamp": "WAALA GAANV!", "line": "Mattur, Karnataka", "badge": "DESH KE AJOOBE", "art_shift": 0},
   score="Warm South Indian village underscore: veena and mridangam over soft strings, curious and light under the setup (the village and its home language), a bright uplifting lift at the 'thirty-plus Sanskrit professors' reveal, then a playful energetic ending for the loop. No vocals.",
   caption="Karnataka ka ek gaanv jahaan log Sanskrit mein baat karne ki koshish karte hain! 🗣️\n\nMattur (Shivamogga ke paas, Tunga nadi ke kinaare) ko 'Sanskrit gaanv' kaha jaata hai. Mazedaar baat: yahaan ke kai gharon ki apni bhasha Sanketi hai. 1980s ki shuruaat mein ek Sanskrit workshop ke baad gaanv ne Sanskrit ko roz ki baatcheet mein laane ki koshish shuru ki. Nadi ke paar Hosahalli bhi yahi parampara nibhaata hai, aur dono gaanv gamaka (Kannada kathaayein gaakar sunaana) ke liye bhi jaane jaate hain. 'Yahaan har koi Sanskrit bolta hai' badha-chadhaakar kaha jaata hai, par 30+ Sanskrit professors yahin se nikle hain!\n\nSources: Ministry of Tourism, Wikipedia, The Better India. Photo: Ashwatham (Wikimedia, public domain).\n\nComment karo: tumhe Sanskrit ka koi shabd aata hai? 👇",
   youtube_title="Sanskrit Bolne Waala Gaanv! Mattur, Karnataka 🗣️ | Kya Baat Facts #Shorts", comment_prompt="Sanskrit ka koi shabd aata hai? 👇",
   hashtags=["#KyaBaatFacts", "#DeshKeAjoobe", "#Mattur", "#Sanskrit", "#Karnataka", "#HindiFacts"]),
 "R115": dict(title="Loktak: tairte huye islands aur floating national park", beat=8, photos=["loktak"],
   hook=(["[excited] भारत में एक नेशनल पार्क है, जो पानी पर तैरता है!", "[curious] मणिपुर की लोकटक झील, पूर्वोत्तर भारत की सबसे बड़ी मीठे पानी की झील."],
         "India has a national park that floats on water! Manipur's Loktak Lake, the largest freshwater lake in Northeast India.",
         [["TAIRTA HUA", None], ["NATIONAL PARK!", "#FF4B3E"]], "{ bg: 'sea', hero: { emoji: ['🏝️', '🌊'], anim: 'bob' }, card: true }"),
   body=[("part", 9, [1], "In it float phumdis: thick mats of grass, soil and rotting leaves!",
          "{ bg: 'sea', hero: { emoji: '🌿', anim: 'bob' }, labels: [{ text: 'PHUMDI = GHAAS + MITTI', at: 0.3, fill: KB.Y }] }"),
         ("L01", 10), ("L01", 11), ("L01", 12)],
   loop=(["[playfully] तो जिसे दुनिया का इकलौता तैरता नेशनल पार्क माना जाता है...", "[excited] वो हमारे मणिपुर में है!"], "So the park considered the world's only floating national park... is in our own Manipur!",
         "{ bg: 'sea', hero: { emoji: '🦌', anim: 'bob' }, stamp: { text: 'MANIPUR!', at: 's2', y: 560, size: 110 } }"),
   thumbnail={"frame": "3.0s", "hook": "TAIRTA HUA", "stamp": "NATIONAL PARK!", "line": "Loktak Lake, Manipur", "badge": "DESH KE AJOOBE", "art_shift": 0},
   score="Misty lake underscore from Northeast India: soft bamboo flute, gentle plucked strings and water textures, floating and curious under the setup, a lifting joyful swell at the 'dancing deer' and 'only six deer' reveal, light energetic percussion for the loop. No vocals.",
   caption="Bhaarat mein ek national park hai jo paani par tairta hai! 🌿🦌\n\nManipur ki Loktak jheel mein phumdi tairti hain: ghaas, mitti aur sadi pattiyon ki moti chataaiyaan. Inhi par hai Keibul Lamjao, jise duniya ka ikloota tairta national park maana jaata hai. Yahaan rehta hai sangai hiran, 'dancing deer': naram phumdi par iske khur dhanste hain to lagta hai naach raha hai. 1953 mein sirf 6 hiran mile the! Par khatra bhi hai: Ithai barrage ke baad paani saal bhar ooncha rehta hai.\n\nSources: Incredible India, Mongabay India, Wikipedia, NASA. Photo: NASA/METI/AIST (public domain).\n\nComment karo: tum yahaan jaana chahoge? 👇",
   youtube_title="Tairta Hua National Park! Loktak, Manipur 🌿 | Kya Baat Facts #Shorts", comment_prompt="Yahaan jaana chahoge? 👇",
   hashtags=["#KyaBaatFacts", "#DeshKeAjoobe", "#Loktak", "#Manipur", "#Sangai", "#HindiFacts"]),
 "R091": dict(title="Lonar Jheel: meteor ne banayi jheel", beat=5, photos=["lonar"],
   hook=(["[excited] महाराष्ट्र में एक झील है, जिसे आसमान से गिरे एक पत्थर ने बनाया!", "[curious] लोनार झील."],
         "There's a lake in Maharashtra made by a rock that fell from the sky! Lonar Lake.",
         [["METEOR NE", None], ["BANAYI JHEEL!", "#FF4B3E"]], "{ bg: 'space', hero: { emoji: '☄️', anim: 'fly' }, card: true }"),
   body=[("part", 18, [1, 2], "This lake sits in a crater made by a meteorite impact, and in hard basalt rock! The proof? The rim rocks carry marks of the impact's huge pressure. Craters like this in basalt are very rare in the world.",
          "{ bg: 'space', hero: { emoji: '☄️', anim: 'fly' }, hero2: { emoji: '🪨', at: 's2', anim: 'shake' }, stamp: { text: 'BESALT MEIN GADDHA!', at: 0.8, until: 's2', y: 540, size: 72 }, labels: [{ text: 'SABOOT: DABAAV KE NISHAAN', at: 's2+0.2', fill: KB.Y }] }"),
         ("L01", 19), ("L01", 20)],
   loop=(["[playfully] तो महाराष्ट्र की ये झील...", "[excited] एक उल्कापिंड की निशानी है!"], "So this lake in Maharashtra... is the mark of a meteorite!",
         "{ bg: 'space', hero: { emoji: '🌊', anim: 'bob' }, stamp: { text: 'METEOR KI NISHAANI!', at: 's2', y: 560, size: 84 } }"),
   thumbnail={"frame": "3.0s", "hook": "METEOR NE", "stamp": "BANAYI JHEEL!", "line": "Lonar, Maharashtra", "badge": "DESH KE AJOOBE", "art_shift": 0},
   score="Cosmic impact underscore: deep synth drones and distant thunder for a meteor arriving, mysterious and curious under the crater facts, a bright shimmering lift when the lake turns pink, punchy energetic beat for the loop. No vocals.",
   caption="Maharashtra ki ek jheel jo aasmaan se gire ek patthar ne banayi! ☄️\n\nLonar jheel ek ulkaapind (meteorite) ki takkar se bane gaddhe mein hai, aur woh bhi sakht basalt chattaan mein. Kinaare ki chattaanon mein takkar ke bhaari dabaav ke nishaan mile. Gaddha lagbhag 1.8 km chauda aur ~150 m gehra hai. Umar par vaigyaanik ek raay nahi: kuch study ~50,000 saal kehti hain, kuch 5 lakh saal se zyaada! Aur 2020 mein kuch hi dinon mein jheel gulaabi ho gayi thi.\n\nSources: Wikipedia, Geology (2011), NASA Earth Observatory, Incredible India. Photo: NASA (public domain).\n\nComment karo: tumne Lonar dekhi hai? 👇",
   youtube_title="Meteor Ne Banayi Jheel! Lonar, Maharashtra ☄️ | Kya Baat Facts #Shorts", comment_prompt="Lonar dekhi hai? 👇",
   hashtags=["#KyaBaatFacts", "#DeshKeAjoobe", "#Lonar", "#Maharashtra", "#Meteorite", "#HindiFacts"]),
 "R056": dict(title="Meghalaya ke zinda pul - roots se bane bridge", beat=4, photos=["bridge"],
   hook=(["[excited] भारत में ऐसे पुल हैं, जो बनाए नहीं गए, उगाए गए हैं!", "[curious] मेघालय के जड़ों वाले पुल."],
         "India has bridges that weren't built, they were grown! Meghalaya's living root bridges.",
         [["UGAAYE GAYE", None], ["PUL!", "#FF4B3E"]], "{ bg: 'sea', hero: { emoji: '🌳', anim: 'bob' }, card: true }"),
   body=[("part", 21, [1], "Khasi and Jaintia people slowly guide the aerial roots of rubber trees across the river to the other side.",
          "{ bg: 'sea', hero: { emoji: '🌳', anim: 'bob' }, hero2: { emoji: '🌉', at: 0.5, anim: 'bob' }, labels: [{ text: 'RUBBER PED KI JADEIN', at: 0.3, fill: KB.Y }] }"),
         ("L01", 22), ("L01", 23)],
   loop=(["[playfully] तो जो पुल, हर साल और मज़बूत होता जाए...", "[excited] वो उगाया हुआ ही हो सकता है!"], "So a bridge that gets stronger every year... has to be a grown one!",
         "{ bg: 'sea', hero: { emoji: '🌉', anim: 'bob' }, stamp: { text: 'UGAAYA HUA PUL!', at: 's2', y: 560, size: 90 } }"),
   thumbnail={"frame": "3.0s", "hook": "UGAAYE GAYE", "stamp": "PUL!", "line": "Living root bridges, Meghalaya", "badge": "DESH KE AJOOBE", "art_shift": 0},
   score="Rainforest underscore: rain and stream textures, wooden percussion and warm plucked strings, patient and organic under the growing roots, a strong uplifting lift at the 'double-decker bridge' reveal, lively rhythmic energy for the loop. No vocals.",
   caption="Bhaarat mein aise pul hain jo banaaye nahi gaye, ugaaye gaye hain! 🌳🌉\n\nMeghalaya mein Khasi aur Jaintia log rubber ke ped ki hawaai jadon ko nadi ke upar dheere-dheere doosri taraf le jaate hain. Ek pul ko chalne laayak banne mein 10 se 30 saal lagte hain, aur jitna puraana, utna mazboot! Nongriat mein to do manzila pul bhi hai. Pehla likhit zikr 1844 mein Henry Yule ne kiya; aaj 100+ pul gine ja chuke hain aur 2022 mein yeh UNESCO ki tentative list mein aaye.\n\nSources: UNESCO, Wikipedia, Mongabay India. Photo: Vinayak Hegde (Wikimedia, CC BY 2.0).\n\nComment karo: is pul par chaloge? 👇",
   youtube_title="Ugaaye Gaye Pul! Meghalaya Root Bridges 🌳 | Kya Baat Facts #Shorts", comment_prompt="Is pul par chaloge? 👇",
   hashtags=["#KyaBaatFacts", "#DeshKeAjoobe", "#Meghalaya", "#RootBridge", "#Nongriat", "#HindiFacts"]),
 "R017": dict(title="Chand Baori: 13 manzil neeche, 3,500 seedhiyan", beat=3, photos=["baori"],
   hook=(["[excited] राजस्थान की एक बावड़ी, जिसकी सीढ़ियाँ देखकर, आँखें घूम जाएँ!", "[curious] आभानेरी की चाँद बावड़ी."],
         "A stepwell in Rajasthan whose steps will make your eyes spin! Chand Baori in Abhaneri.",
         [["AANKHEIN GHUMAA", None], ["DE YEH BAORI!", "#FF4B3E"]], "{ bg: 'yellow', hero: { emoji: '🪜', anim: 'pulse' }, card: true }"),
   body=[("part", 24, [1], "About 3,500 steps, 13 storeys down, in a perfect geometric pattern!",
          "{ bg: 'yellow', hero: { emoji: '🪜', anim: 'pulse' }, counter: { from: 0, to: 3500, unit: 'SEEDHIYAAN', at: 0.4, dur: 1.4, y: 560, col: KB.RED } }"),
         ("L01", 25)],
   loop=(["[playfully] तो साढ़े तीन हज़ार सीढ़ियाँ...", "[excited] गिनने बैठोगे, तो आँखें घूम जाएँगी!"], "So, 3,500 steps... try counting them and your eyes will spin!",
         "{ bg: 'yellow', hero: { emoji: '😵‍💫', anim: 'spin' }, stamp: { text: '3,500 SEEDHIYAAN!', at: 's2', y: 560, size: 90 } }"),
   thumbnail={"frame": "3.0s", "hook": "AANKHEIN GHUMAA", "stamp": "DE YEH BAORI!", "line": "Chand Baori, Abhaneri", "badge": "DESH KE AJOOBE", "art_shift": 0},
   score="Desert Rajasthani underscore: kamaicha-style bowed strings, dholak and hand claps, mysterious and echoing as we descend the steps, a bright royal lift at the 'cooler at the bottom' reveal, festive energy for the loop. No vocals.",
   caption="Rajasthan ki ek baori jiski seedhiyaan dekhkar aankhein ghoom jaayein! 🪜\n\nAbhaneri ki Chand Baori mein lagbhag 3,500 seedhiyaan hain, 13 manzil neeche tak, ekdam jyaamiti waale pattern mein. Sabse puraane hisse 8th-9th sadi ke maane jaate hain aur parampara mein ise Raja Chanda se joda jaata hai; upar ka mahal jaisa hissa bahut baad mein joda gaya. Bagal mein Harshat Mata ka mandir hai. Kehte hain neeche upar se kaafi thandak rehti hai.\n\nSources: Ministry of Culture, Atlas Obscura, Wikipedia. Photo: Gerd Eichmann (Wikimedia, CC BY 4.0).\n\nComment karo: kitni seedhiyaan utar paaoge? 👇",
   youtube_title="3,500 Seedhiyaan! Chand Baori, Rajasthan 🪜 | Kya Baat Facts #Shorts", comment_prompt="Kitni seedhiyaan utar paaoge? 👇",
   hashtags=["#KyaBaatFacts", "#DeshKeAjoobe", "#ChandBaori", "#Rajasthan", "#Stepwell", "#HindiFacts"]),
}

def build(rid, sp):
    shots, vis = [], {}
    def add(sh, v):
        sh = {"id": len(shots) + 1, "voice": "narrator", **sh}; shots.append(sh); vis[sh["id"]] = v
    def units_of(lst):
        us, reuse = [], []
        for u in lst:
            if isinstance(u, list): us.append(LS[u[0]]["units"][u[1]]); reuse.append(u)
            else: us.append(u); reuse.append(None)
        return us, reuse
    hu, hr = units_of(sp["hook"][0])
    add({"hi": " ".join(strip(u) for u in hu), "en": sp["hook"][1], "units": hu, "reuse": hr, "lead": 0.15, "tail": 0.3, "unit_gap": 0.3, "card": sp["hook"][2]}, sp["hook"][3])
    for b in sp["body"]:
        if b[0] == "L01":
            o = LS[b[1]]; sh = {k: v for k, v in o.items() if k not in ("id", "act", "beat", "voice")}
            sh["reuse"] = [[b[1], i] for i in range(len(o["units"]))]; sh.setdefault("hi", " ".join(strip(u) for u in o["units"])); add(sh, VIS_L[b[1]])
        else:
            o = LS[b[1]]; us = [o["units"][i] for i in b[2]]
            add({"hi": " ".join(strip(u) for u in us), "en": b[3], "units": us, "reuse": [[b[1], i] for i in b[2]], "cite": o.get("cite"), "unit_gap": o.get("unit_gap", 0.3)}, b[4])
    lu, lr = units_of(sp["loop"][0])
    add({"hi": " ".join(strip(u) for u in lu), "en": sp["loop"][1], "units": lu, "reuse": lr, "lead": 0.15, "tail": 0.3, "unit_gap": 0.3}, sp["loop"][2])
    add(dict(CTA), "{ cta: true }")
    used_old = {r[0] for s in shots for r in (s.get("reuse") or []) if r}
    keys = sorted({k for k in PHOTOS_ALL if any(f"key: '{k}'" in v for v in vis.values())})
    media = []
    for m in L.get("media", []):
        k = [k for k, f in PHOTOS_ALL.items() if m["file"].endswith(f)]
        if k and k[0] in keys:
            new = next(i for i, v in vis.items() if f"key: '{k[0]}'" in v); media.append({**m, "shot": new})
    S = {"reel": rid, "title": sp["title"], "series": L.get("series", "kyabaatfacts"), "fps": L.get("fps", 24),
         "status": "PREPARED — derived from L01 (beat lines reused; hook, loop and CTA are new recordings)", "derived_from": "L01",
         "source": L.get("source", "Wikipedia"), "source_card": L.get("source_card"), "category": "Desh Ke Ajoobe", "layout": "safe_v2",
         "thumbnail": sp["thumbnail"],
         "score": {"engine": "elevenlabs music_v1", "file": "audio/score.mp3", "duration_s": 70, "gain": 2.0, "duck": 0.6, "prompt": sp["score"]},
         "avoid": L.get("avoid", []), "verify_note": f"Claims of L01 beat {sp['beat']}, each read in its source for L01 (see longform/L01/research).",
         "claims": [{k: c[k] for k in ("claim", "ref", "sources", "verified") if k in c} for c in L["claims"] if c.get("beat") == sp["beat"]],
         "media": media, "caption": sp["caption"], "youtube_title": sp["youtube_title"], "comment_prompt": sp["comment_prompt"], "hashtags": sp["hashtags"],
         "shots": shots}
    assert S["claims"], rid
    d = os.path.join(SER, "reels", rid, "src"); os.makedirs(d, exist_ok=True)
    json.dump(S, open(os.path.join(d, "script.json"), "w"), ensure_ascii=False, indent=1)
    for k in keys: shutil.copy2(os.path.join(HERE, "src", PHOTOS_ALL[k]), os.path.join(d, PHOTOS_ALL[k]))
    js = [f"// ===== {rid} · {sp['title']} (Desh Ke Ajoobe) — derived from L01 (beats {sorted(used_old)}); generated by longform/L01/derive_l01.py =====",
          "const KB_SAFE = true;", "const KB_MOTION = true;", "const SUB_STYLE = { maxW: 640, bottom: 1400 };", "const CAT = { label: 'DESH KE AJOOBE', col: '#E8743B' };",
          "const PHOTOS = { " + ", ".join(f"{k}: '{PHOTOS_ALL[k]}'" for k in keys) + " };", "function buildScenes() { return kbAutoScenes(); }", "const VIS = {"]
    js += [f"  {i}: {v}," for i, v in vis.items()] + ["};", "const SHOTS = kbAuto(VIS);", ""]
    open(os.path.join(d, "shots.js"), "w", encoding="utf-8").write("\n".join(js))
    new_chars = sum(len(strip(u)) for s in shots for u, r in zip(s["units"], s.get("reuse") or [None] * len(s["units"])) if r is None)
    print(f"{rid}: {len(shots)} shots, {len(S['claims'])} claims, photos {keys}, new narration {new_chars} chars/take")

def copy_takes():
    src = os.path.join(HERE, "audio")
    for rid in SPECS:
        r = os.path.join(SER, "reels", rid); S = json.load(open(os.path.join(r, "src", "script.json"), encoding="utf-8")); n = 0
        for sh in S["shots"]:
            for ui, ref in enumerate(sh.get("reuse") or []):
                if not ref: continue
                for sub, ext in (("narrator", "mp3"), ("cb", "wav")):
                    os.makedirs(os.path.join(r, "audio", sub), exist_ok=True)
                    for f in glob.glob(os.path.join(src, sub, f"s{ref[0]:02d}_{ref[1]}_t*.{ext}")):
                        t = re.search(r"_t(\d+)\.", f).group(1); shutil.copy2(f, os.path.join(r, "audio", sub, f"s{sh['id']:02d}_{ui}_t{t}.{ext}")); n += 1
        print(rid, n, "take files copied")

if __name__ == "__main__":
    if "--copy-takes" in sys.argv: copy_takes()
    else: [build(k, v) for k, v in SPECS.items()]
