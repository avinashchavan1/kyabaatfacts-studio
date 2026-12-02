import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R142", title="Rani Lakshmibai: 1857 ki sherni", category="Itihaas Ke Raaz",
 shots=[
  {"en": "'I will not give up my Jhansi!' These famous words are linked to a queen who fought the British army in 1857.",
   "units": ["[excited] 'मैं अपनी झाँसी नहीं दूँगी!'", "[curious] ये मशहूर शब्द, उस रानी से जुड़े हैं, जो अठारह सौ सत्तावन में ब्रिटिश सेना से लड़ी."],
   "card": [["\"MAIN APNI JHANSI", None], ["NAHI DOONGI!\"", "#FF4B3E"]]},
  {"en": "She was born in Varanasi, named Manikarnika. Her birth year is disputed: sources say 1828 or 1835.",
   "units": ["[curious] उनका जन्म वाराणसी में हुआ, नाम था, मणिकर्णिका.", "[curious] जन्म का साल, विवादित है: कुछ स्रोत अठारह सौ अट्ठाईस कहते हैं, कुछ अठारह सौ पैंतीस."],
   "cite": "Wikipedia · Drishti IAS · Encyclopedia.com"},
  {"en": "She became the queen of Jhansi. When her husband died without a natural heir, the British refused to accept their adopted son.",
   "units": ["[curious] वो झाँसी की रानी बनीं. पति की मृत्यु के बाद, कोई अपना वारिस नहीं था...", "[serious] और अंग्रेज़ों ने उनके गोद लिए बेटे को, मानने से इनकार कर दिया."],
   "cite": "Britannica · Open"},
  {"en": "Using the 'Doctrine of Lapse', the East India Company took over Jhansi in 1854. But Lakshmibai didn't give up! Kya baat hai!",
   "units": ["[serious] 'डॉक्ट्रिन ऑफ़ लैप्स' के नाम पर, ईस्ट इंडिया कंपनी ने, अठारह सौ चौवन में झाँसी हड़प ली.", "[amazed] पर लक्ष्मीबाई ने हार नहीं मानी!", "क्या बात है!"],
   "cite": "Britannica · Open", "reveal": True},
  {"en": "In the revolt of 1857, she led the fight against the British. She died in battle near Gwalior, in June 1858.",
   "units": ["[excited] अठारह सौ सत्तावन के विद्रोह में, उन्होंने अंग्रेज़ों के ख़िलाफ़ लड़ाई की अगुवाई की.", "[serious] जून अठारह सौ अट्ठावन में, ग्वालियर के पास, लड़ते हुए वीरगति पाई."],
   "cite": "Britannica · National Geographic · Wikipedia"},
  {"en": "So when you hear 'I will not give up my Jhansi'... remember the queen who fought till the end!",
   "units": ["[playfully] तो जब भी सुनो, 'मैं अपनी झाँसी नहीं दूँगी'...", "[excited] याद करना, वो रानी, जो आख़िरी साँस तक लड़ी!"]},
  {"cta": True}],
 claims=[
  {"claim": "Lakshmibai was born in Varanasi as Manikarnika; birth year disputed (1827-30 or 1835; often 19 Nov 1828)", "ref": "Wikipedia; Drishti IAS; Encyclopedia.com", "sources": ["https://en.wikipedia.org/wiki/Rani_of_Jhansi", "https://www.drishtiias.com/daily-updates/daily-news-analysis/rani-lakshmibai-2/print_manually", "https://encyclopedia.com/women/encyclopedias-almanacs-transcripts-and-maps/lakshmibai-c-1835-1858"]},
  {"claim": "After her husband's death the British refused to recognise the adopted heir and annexed Jhansi (1854) under the doctrine of lapse", "ref": "Britannica; Open Magazine", "sources": ["https://www.britannica.com/biography/Lakshmi-Bai", "https://openthemagazine.com/india/quick-take-why-rani-lakshmibai-refused-to-give-up-jhansi-seven-things-to-know"]},
  {"claim": "She led resistance in the 1857 revolt and died in battle near Gwalior in June 1858 (17 or 18 June)", "ref": "Britannica; National Geographic; Wikipedia", "sources": ["https://www.britannica.com/biography/Lakshmi-Bai", "https://www.nationalgeographic.com/history/history-magazine/article/india-warrior-queen-lakshmi-bai-fought-british-rule", "https://en.wikipedia.org/wiki/Rani_of_Jhansi"]},
  {"claim": "The phrase 'Main apni Jhansi nahi doongi' is popularly attributed to her", "ref": "Open Magazine", "sources": ["https://openthemagazine.com/india/quick-take-why-rani-lakshmibai-refused-to-give-up-jhansi-seven-things-to-know"]}],
 research="""# R142 · Rani Lakshmibai: 1857 ki sherni (Itihaas Ke Raaz)

Researched 2 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | Varanasi, Manikarnika; birth year disputed | Wikipedia ; Drishti IAS ; Encyclopedia.com |
| C2 | Adopted heir refused; Jhansi annexed 1854 (doctrine of lapse) | Britannica ; Open |
| C3 | Led 1857 resistance; died near Gwalior June 1858 | Britannica ; NatGeo ; Wikipedia |
| C4 | "Main apni Jhansi nahi doongi" (attributed) | Open |

Framed the quote as "linked to / attributed". Skipped: Hugh Rose quote (not found), horse-and-child legends.
## Proof photo: TODO `fort` (shot 3): Jhansi Fort (no people).
""",
 vis_js="""const VIS = {
  1: { bg: 'sunset', hero: { emoji: '🗡️', anim: 'shake' }, card: true },
  2: { bg: 'sunset', hero: { emoji: '👧', anim: 'bob' }, labels: [{ text: 'MANIKARNIKA · VARANASI', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: '1828 YA 1835?', at: 's2+0.3', y: 560, size: 96 } },
  3: { bg: 'sunset', proof: { key: 'fort', at: 0.3, len: 's2+1.5', label: 'ASLI · JHANSI KA KILA', credit: '', focus: [0.5, 0.5], zoom: 1.2 },
       hero: { emoji: '👑', anim: 'bob' }, stamp: { text: 'GOD LIYA BETA: NAAMANZOOR', at: 's2+1.5', y: 560, size: 62 } },
  4: { bg: 'sunset', hero: { emoji: '📜', anim: 'shake' }, labels: [{ text: 'DOCTRINE OF LAPSE · 1854', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'HAAR NAHI MAANI!', at: 's2+0.3', y: 560, size: 90 }, kya: 's3' },
  5: { bg: 'sunset', hero: { emoji: '🐎', anim: 'shake' }, labels: [{ text: '1857 KA VIDROH', at: 0.2, until: 's2', fill: KB.Y }],
       stamp: { text: 'GWALIOR · JUNE 1858', at: 's2+0.3', y: 560, size: 80 } },
  6: { bg: 'sunset', hero: { emoji: '🗡️', anim: 'bob' }, labels: [{ text: '"MAIN APNI JHANSI NAHI DOONGI"', at: 0.2, until: 's2' }],
       stamp: { text: 'AAKHRI SAANS TAK!', at: 's2+0.3', size: 84 } },
  7: { cta: true },
};""",
 photos={"fort": "proof_fort.jpg"},
 avoid=["a single certain birth year", "legendary anecdotes as fact", "portraits"],
 verify_note="Varanasi/Manikarnika (birth year disputed), adopted heir refused + 1854 annexation, 1857 leadership, died near Gwalior June 1858, quote attributed (Britannica, Wikipedia, NatGeo, Open, Drishti).",
 caption="\"Main apni Jhansi nahi doongi!\" Yeh mashhoor shabd us rani se jude hain jo 1857 mein British sena se ladi 🗡️\n\nRani Lakshmibai ka janm Varanasi mein hua, naam tha Manikarnika (janm ka saal vivaadit: 1828 ya 1835). Pati ki mrityu ke baad angrezon ne unke god liye bete ko maanne se inkaar kiya aur 1854 mein \"Doctrine of Lapse\" se Jhansi hadap li. Par unhone haar nahi maani! 1857 ke vidroh mein ladaai ki aguvaai ki, aur June 1858 mein Gwalior ke paas ladte hue veergati paayi.\n\nSources: Britannica, National Geographic, Wikipedia, Open, Drishti IAS.\n\nComment karo: Rani Lakshmibai ki kahani pehli baar kab suni thi? 👇",
 yt_title="Rani Lakshmibai: 1857 Ki Sherni 🗡️ | Kya Baat Facts #Shorts",
 comment="Pehli baar kab suni thi? 👇",
 tags=["#KyaBaatFacts", "#ItihaasKeRaaz", "#RaniLakshmibai", "#Jhansi", "#1857", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "\"MAIN APNI JHANSI", "stamp": "NAHI DOONGI!\"", "line": "Rani Lakshmibai", "badge": "ITIHAAS KE RAAZ", "art_shift": 0},
 score_prompt="Heroic Bundelkhand underscore: galloping horse-like percussion, war drums, a fierce shehnai and string theme, rising defiance under the annexation story, a powerful stirring lift at 'she didn't give up' around 28 seconds, solemn honour for her death, then proud and resolute for the loop. No vocals.",
 hooks=[{"hi": "[excited] 'मैं अपनी झाँसी नहीं दूँगी!' ये शब्द किसके हैं?", "en": "'I will not give up my Jhansi!'", "card": ["\"MAIN APNI JHANSI", "NAHI DOONGI!\""]},
        {"hi": "[curious] एक रानी, जिसने अंग्रेज़ों का नियम मानने से इनकार कर दिया!", "en": "The queen who refused the British rule!", "card": ["EK RANI JISNE", "INKAAR KIYA!"]}])
