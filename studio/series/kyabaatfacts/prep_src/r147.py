import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R147", title="Heera aur pencil ka graphite: dono sirf carbon!", category="Science Wala Sach",
 shots=[
  {"en": "A diamond and your pencil's graphite are made of the same thing! Just carbon atoms, nothing else.",
   "units": ["[excited] हीरा और तुम्हारी पेंसिल का ग्रेफ़ाइट, एक ही चीज़ से बने हैं!", "[amazed] सिर्फ़ कार्बन के एटम, और कुछ नहीं!"],
   "card": [["HEERA = PENCIL?", None], ["DONO SIRF CARBON!", "#FF4B3E"]]},
  {"en": "Scientists call them allotropes: the same element, with the atoms arranged differently.",
   "units": ["[curious] वैज्ञानिक इन्हें, एलोट्रोप कहते हैं.", "[curious] यानी एक ही एलिमेंट, पर एटम अलग तरीक़े से जुड़े हुए."],
   "cite": "Wikipedia (Allotropes of carbon)"},
  {"en": "In diamond, every carbon atom grips four others in a strong 3D cage. That's why it's the hardest natural mineral.",
   "units": ["[excited] हीरे में, हर कार्बन एटम, चार और एटम को पकड़ता है, एक मज़बूत थ्री-डी जाल में.", "[impressed] इसीलिए ये, सबसे सख़्त कुदरती मिनरल है!"],
   "cite": "Wikipedia (Allotropes of carbon) · GIA"},
  {"en": "In graphite, the atoms sit in flat sheets that slide over each other. Rub it on paper, and the sheets come off as a line! Kya baat hai!",
   "units": ["[curious] और ग्रेफ़ाइट में, एटम चपटी परतों में होते हैं, जो एक-दूसरे पर फिसलती हैं.", "[amazed] काग़ज़ पर रगड़ो, तो परतें उतरकर, लाइन बन जाती हैं!", "क्या बात है!"],
   "cite": "Wikipedia (Allotropes of carbon) · Scientific American", "reveal": True},
  {"en": "Diamonds need huge pressure: most formed about 150 to 200 km deep inside the Earth. At the surface, graphite is the more stable form.",
   "units": ["[serious] हीरे के लिए, बहुत ज़्यादा दबाव चाहिए: ज़्यादातर हीरे, ज़मीन के अंदर, लगभग डेढ़ सौ से दो सौ किलोमीटर गहराई में बने.", "[curious] ज़मीन के ऊपर, ग्रेफ़ाइट ज़्यादा स्थिर रूप है."],
   "cite": "GIA · Wikipedia (Diamond)"},
  {"en": "And bonus: pencil 'lead' never had any lead. It's graphite mixed with clay!",
   "units": ["[playfully] और बोनस: पेंसिल की लेड में, कभी लेड था ही नहीं!", "[excited] ये ग्रेफ़ाइट और मिट्टी का मिक्स है!"],
   "cite": "Wikipedia (Pencil) · McGill OSS"},
  {"en": "So next time you write... remember, it's carbon, just like a diamond!",
   "units": ["[playfully] तो अगली बार जब लिखो...", "[excited] याद रखना, ये भी कार्बन है, बिल्कुल हीरे जैसा!"]},
  {"cta": True}],
 claims=[
  {"claim": "Diamond and graphite are both forms (allotropes) of pure carbon with different atomic arrangements", "ref": "Wikipedia (Allotropes of carbon); Scientific American", "sources": ["https://en.wikipedia.org/wiki/Allotropes_of_carbon", "https://www.scientificamerican.com/article/how-can-graphite-and-diam/"]},
  {"claim": "In diamond each carbon atom bonds to four others in a tetrahedral 3D network; diamond is the hardest known natural mineral", "ref": "Wikipedia (Allotropes of carbon); GIA", "sources": ["https://en.wikipedia.org/wiki/Allotropes_of_carbon", "https://www.gia.edu/gems-gemology/winter-2018-how-do-diamonds-form-in-the-deep-earth"]},
  {"claim": "Graphite has carbon atoms in strongly bonded flat sheets with weak bonds between them, so the sheets slide (soft; used in pencils)", "ref": "Wikipedia (Allotropes of carbon); Scientific American", "sources": ["https://en.wikipedia.org/wiki/Allotropes_of_carbon", "https://www.scientificamerican.com/article/how-can-graphite-and-diam/"]},
  {"claim": "Most natural diamonds formed at about 150-250 km depth in the mantle under high pressure; graphite is the stable form of carbon at the surface", "ref": "GIA; Wikipedia (Diamond)", "sources": ["https://www.gia.edu/gems-gemology/winter-2018-how-do-diamonds-form-in-the-deep-earth", "https://en.wikipedia.org/wiki/Diamond"]},
  {"claim": "Pencil 'lead' never contained the element lead; most pencil cores are graphite mixed with clay", "ref": "Wikipedia (Pencil); McGill OSS", "sources": ["https://en.wikipedia.org/wiki/Pencil", "https://www.mcgill.ca/oss/article/did-you-know/pencils-never-contained-lead"]}],
 research="""# R147 · Heera aur pencil ka graphite: dono sirf carbon! (Science Wala Sach)

Researched 4 Dec 2026. The network here only reaches Wikipedia/Commons/NCBI/Nature, so other publishers are "snippet only" (web search result text).

| # | Claim | Sources | Status |
|---|---|---|---|
| C1 | Diamond and graphite are both allotropes of pure carbon | https://en.wikipedia.org/wiki/Allotropes_of_carbon ; https://www.scientificamerican.com/article/how-can-graphite-and-diam/ | Wikipedia page read; SciAm snippet only |
| C2 | Diamond: each atom bonded to 4 others (tetrahedral 3D network); hardest known natural mineral | Wikipedia (Allotropes of carbon) ; GIA Winter 2018 | Wikipedia page read ("Diamond is the hardest known natural mineral"); GIA snippet only |
| C3 | Graphite: strongly bonded sheets, weak bonds between them, sheets slide; soft | Wikipedia (Allotropes of carbon) ; Scientific American | Wikipedia page read (planes/layers, lubricant); SciAm snippet only |
| C4 | Most diamonds formed 150-250 km deep (GIA: 150-200 km in cratons); graphite stable at the surface | https://en.wikipedia.org/wiki/Diamond ; https://www.gia.edu/gems-gemology/winter-2018-how-do-diamonds-form-in-the-deep-earth | Wikipedia page read ("depths between 150 and 250 kilometres"); GIA snippet only. Narration says "lagbhag 150 se 200 km" (inside both ranges) |
| C5 | Pencil "lead" never contained lead; core = graphite + clay; graphite once thought to be lead ("plumbago") | https://en.wikipedia.org/wiki/Pencil ; https://www.mcgill.ca/oss/article/did-you-know/pencils-never-contained-lead | Wikipedia page read ("even though it never contained the element lead"; "graphite powder mixed with a clay binder"); McGill snippet only |

Skipped: Mohs numbers for graphite (sources vary), "graphite turns into diamond at 2000 C / 5 GPa" (Wikipedia line is [citation needed]), conductivity (true, but one fact too many).
## Proof photos: see script.json → media (diamond + graphite side by side, graphite specimen).
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: ['💎', '✏️'], anim: 'pulse' }, card: true },
  2: { bg: 'tech', proof: { key: 'pair', at: 0.3, len: 's2+1.2', label: 'ASLI · HEERA + GRAPHITE', credit: 'Robert M. Lavinsky · Wikimedia · CC BY-SA 3.0', focus: [0.5, 0.5], zoom: 1.25, notes: [{ x: 0.27, y: 0.62, r: 0.2, at: 1.0, text: 'HEERA', tx: 0.25, ty: 0.18 }, { x: 0.74, y: 0.5, r: 0.22, at: 2.2, text: 'GRAPHITE', tx: 0.74, ty: 0.92 }] },
       hero: { emoji: '⚛️', anim: 'spin' },
       stamp: { text: 'EK CARBON, ALAG JAAL!', at: 's2+1.3', y: 560, size: 72 } },
  3: { bg: 'night', hero: { emoji: '💎', anim: 'pulse' }, labels: [{ text: '1 ATOM = 4 PAKAD · 3D JAAL', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'SABSE SAKHT MINERAL!', at: 's2+0.3', y: 560, size: 74 } },
  4: { bg: 'tech', proof: { key: 'graphite', at: 0.3, len: 's2', label: 'ASLI · GRAPHITE (PATTHAR PAR)', credit: 'Robert M. Lavinsky · Wikimedia · CC BY-SA 3.0', focus: [0.6, 0.4], zoom: 1.5, notes: [{ x: 0.69, y: 0.43, r: 0.1, at: 1.3, text: 'CHAMAKTI PARTEIN', tx: 0.45, ty: 0.86 }] },
       hero: { emoji: '✏️', anim: 'shake' }, hero2: { emoji: '📝', at: 's2', anim: 'bob' },
       stamp: { text: 'PARTEIN FISALTI HAIN!', at: 's2+0.2', y: 560, size: 74 }, kya: 's3' },
  5: { bg: 'night', hero: { emoji: '🌍', anim: 'bob' }, counter: { from: 150, to: 200, unit: 'KM NEECHE', at: 1.0, dur: 1.6, y: 600, col: KB.Y, until: 's2' },
       stamp: { text: 'UPAR: GRAPHITE STHIR', at: 's2+0.3', y: 560, size: 70 } },
  6: { bg: 'yellow', hero: { emoji: '✏️', anim: 'bob' }, labels: [{ text: 'PENCIL "LEAD" MEIN LEAD?', at: 0.2, until: 's2', fill: KB.W }],
       stamp: { text: 'NAHI! GRAPHITE + MITTI', at: 's2+0.3', y: 560, size: 70 } },
  7: { bg: 'yellow', hero: { emoji: ['✏️', '💎'], anim: 'pulse' }, labels: [{ text: 'AGLI BAAR LIKHO TOH...', at: 0.2, until: 's2' }],
       stamp: { text: 'YE BHI CARBON!', at: 's2+0.3', size: 92 } },
  8: { cta: true },
};""",
 media=[{"file": "src/proof_pair.jpg", "what": "Natural diamond crystal next to a piece of graphite", "source": "https://commons.wikimedia.org/w/index.php?curid=10173689", "license": "CC BY-SA 3.0", "credit": "Robert M. Lavinsky / Wikimedia Commons", "shot": 2}, {"file": "src/proof_graphite.jpg", "what": "Graphite mineral specimen", "source": "https://commons.wikimedia.org/w/index.php?curid=10160362", "license": "CC BY-SA 3.0", "credit": "Robert M. Lavinsky / Wikimedia Commons", "shot": 4}],
 photos={"pair": "proof_pair.jpg", "graphite": "proof_graphite.jpg"},
 avoid=["'pencils contain lead'", "graphite-to-diamond lab conditions (citation needed)", "exact Mohs numbers"],
 verify_note="Diamond and graphite both pure carbon (allotropes); diamond 4-bond 3D network, hardest natural mineral; graphite sliding sheets; diamonds formed ~150-250 km deep, graphite stable at surface; pencil lead never had lead (Wikipedia, GIA, Scientific American, McGill OSS).",
 caption="Heera aur tumhaari pencil ka graphite, dono ek hi cheez se bane hain: sirf carbon! 💎✏️\n\nFark sirf atoms ke judne ka hai. Heere mein har carbon atom chaar aur atoms ko pakadta hai, ek mazboot 3D jaal mein, isliye yeh sabse sakht kudrati mineral hai. Graphite mein atoms chapti parton mein hote hain jo fisalti hain, isliye kaagaz par line ban jaati hai! Zyaadatar heere zameen ke andar lagbhag 150-200 km gehraai mein bane. Aur pencil ki 'lead' mein kabhi lead tha hi nahi: yeh graphite aur mitti ka mix hai.\n\nSources: Wikipedia (Allotropes of carbon, Diamond, Pencil), GIA, Scientific American, McGill OSS.\nPhotos: Robert M. Lavinsky / Wikimedia Commons (CC BY-SA 3.0).\n\nComment karo: tumhe yeh pata tha? 👇",
 yt_title="Heera Aur Pencil: Dono Sirf Carbon! 💎✏️ | Kya Baat Facts #Shorts",
 comment="Tumhe yeh pata tha? 👇",
 tags=["#KyaBaatFacts", "#ScienceWalaSach", "#Diamond", "#Graphite", "#Carbon", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "HEERA = PENCIL?", "stamp": "DONO SIRF CARBON!", "line": "Same atoms, different shape", "badge": "SCIENCE WALA SACH", "art_shift": 0},
 score_prompt="Sparkly science underscore: glassy crystal plucks and soft ticking percussion with a curious tension under the setup, a shimmering bright lift with a pencil-scratch accent at the 'sheets slide off as a line' reveal around 25 seconds, deep bass rumble for the earth-depth line, then a bouncy upbeat groove for the loop. No vocals.",
 hooks=[{"hi": "[excited] हीरा और तुम्हारी पेंसिल का ग्रेफ़ाइट, एक ही चीज़ से बने हैं!", "en": "Diamond and pencil graphite are the same stuff!", "card": ["HEERA = PENCIL?", "DONO SIRF CARBON!"]},
        {"hi": "[curious] तुम्हारी पेंसिल, हीरे की रिश्तेदार है!", "en": "Your pencil is a diamond's cousin!", "card": ["TUMHAARI PENCIL", "HEERE KI BEHEN!"]}])
