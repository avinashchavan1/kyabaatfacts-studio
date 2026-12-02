import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts")); from prep_reel import reel
reel(code="R048", title="Chai India mein popular kaise hui? Ek ad campaign se!", category="Khaane Ka Itihaas",
 shots=[
  {"en": "Today India feels incomplete without chai... but about 100 years ago, most Indians didn't drink it at all!",
   "units": ["[excited] आज इंडिया चाय के बिना अधूरा है...", "[amazed] पर करीब सौ साल पहले, ज़्यादातर इंडियन्स चाय पीते ही नहीं थे!"],
   "card": [["100 SAAL PEHLE", None], ["CHAI? NAHI!", "#FF4B3E"]]},
  {"en": "The tea plant grew wild in Assam. In 1823, a Singpho chief, Bessa Gam, is said to have given tea plants to a British trader, Robert Bruce.",
   "units": ["[curious] चाय का पौधा असम में जंगली उगता था.", "[serious] कहते हैं, अठारह सौ तेईस में सिंगफ़ो मुखिया बीसा गाम ने, अंग्रेज़ व्यापारी रॉबर्ट ब्रूस को चाय के पौधे दिए."],
   "cite": "Indian Culture portal (Govt of India)"},
  {"en": "The British planted huge tea gardens... but sold the tea abroad. Even around 1930, over 90 percent of the crop was exported!",
   "units": ["[curious] अंग्रेज़ों ने बड़े-बड़े चाय बागान लगाए... पर चाय बेचते थे बाहर.", "[amazed] उन्नीस सौ तीस के आसपास भी, नब्बे प्रतिशत से ज़्यादा फ़सल विदेश जाती थी!"],
   "cite": "ThePrint (book excerpt)"},
  {"en": "Then in the 1930s, a tea board ran a huge campaign: free cups of tea at railway stations, posters showing how to make it... and Indians got hooked! Kya baat hai!",
   "units": ["[curious] फिर उन्नीस सौ तीस के दशक में, एक टी बोर्ड ने बड़ा कैंपेन चलाया...", "[excited] रेलवे स्टेशनों पे मुफ़्त चाय, चाय बनाने के तरीके के पोस्टर... और इंडियन्स को लत लग गई!", "क्या बात है!"],
   "cite": "ThePrint · Lafayette College exhibit", "reveal": True},
  {"en": "But Indians made it their own way: boiling the leaves with lots of milk, sugar, ginger and cardamom... and that became our 'chai'!",
   "units": ["[playfully] पर इंडियन्स ने चाय अपने तरीके से बनाई...", "[excited] पत्ती को ढेर सारे दूध, चीनी, अदरक, इलायची के साथ उबाल दिया... और बन गई अपनी 'चाय'!"],
   "cite": "Lafayette College exhibit · Stir Tea & Coffee"},
  {"en": "So next time you sip a cutting chai... remember, an ad campaign took it to every home!",
   "units": ["[playfully] तो अगली बार कटिंग चाय की चुस्की लो...", "[excited] याद रखना, इसे घर-घर एक ऐड कैंपेन ने पहुँचाया था!"]},
  {"cta": True}],
 claims=[
  {"claim": "In 1823 Robert Bruce was shown/given tea plants by the Singpho chief Bessa Gam in Assam (accounts vary in detail)", "ref": "Indian Culture portal (Govt of India)", "sources": ["https://indianculture.gov.in/snippets/bruce-brothers-and-assam-tea"]},
  {"claim": "By around 1930, only a small fraction of Indians drank tea and over 90% of the crop was exported", "ref": "ThePrint (book excerpt)", "sources": ["https://theprint.in/pageturner/excerpt/how-british-used-indian-railways-free-cups-women-to-make-indians-tea-drinkers/711106"]},
  {"claim": "In the 1930s the Indian Tea Market Expansion Board ran a campaign aimed at Indians: free cups of tea at railway stations, brewing-instruction posters", "ref": "ThePrint; Lafayette College exhibit", "sources": ["https://theprint.in/pageturner/excerpt/how-british-used-indian-railways-free-cups-women-to-make-indians-tea-drinkers/711106", "https://exhibits.lafayette.edu/s/mate/page/advertisements-for-chai-in-ind"]},
  {"claim": "Indians boiled tea with lots of milk, sugar and spices such as ginger and cardamom, creating today's chai", "ref": "Lafayette College exhibit; Stir Tea & Coffee", "sources": ["https://exhibits.lafayette.edu/s/mate/page/the-evolution-of-chai-in-india", "https://stir-tea-coffee.com/features/how-tea-became-chai/"]}],
 research="""# R048 · Chai India mein popular kaise hui? Ek ad campaign se! (Khaane Ka Itihaas)

Researched 1 Dec 2026 by web search (result text read).

| # | Claim | Sources |
|---|---|---|
| C1 | 1823: Singpho chief Bessa Gam gave tea plants/seeds to Robert Bruce ("kehte hain": details vary) | https://indianculture.gov.in/snippets/bruce-brothers-and-assam-tea |
| C2 | ~1930: small fraction of Indians drank tea; >90% of crop exported | https://theprint.in/pageturner/excerpt/how-british-used-indian-railways-free-cups-women-to-make-indians-tea-drinkers/711106 |
| C3 | 1930s Indian Tea Market Expansion Board: free tea at stations (e.g. Howrah), brewing posters, tea vans | ThePrint ; https://exhibits.lafayette.edu/s/mate/page/advertisements-for-chai-in-ind ; Lutgendorf (quoted) |
| C4 | Indians boiled tea with milk, sugar, spices → chai | https://exhibits.lafayette.edu/s/mate/page/the-evolution-of-chai-in-india ; https://stir-tea-coffee.com/features/how-tea-became-chai/ |

Board founding date varies by source (1933/1935/1937), so the script says "1930s". Skipped: claims that tea was unknown in ancient India (disputed).

## Proof photos: TODO `garden` (shot 3): Assam tea garden, no people; `chai` (shot 5): a glass/kulhad of masala chai.
""",
 vis_js="""const VIS = {
  1: { bg: 'yellow', hero: { emoji: '☕', anim: 'bob' }, hero2: { emoji: '🤷', at: 's2', anim: 'shake' }, card: true },
  2: { bg: 'sky', hero: { emoji: '🌿', anim: 'bob' }, labels: [{ text: 'ASSAM KE JUNGLE', at: 0.2, until: 's2', fill: KB.Y }],
       big: { text: '1823', at: 's2+0.2', y: 600, size: 120, col: KB.RED } },
  3: { bg: 'sky', proof: { key: 'garden', at: 0.4, len: 's2', label: 'ASLI · ASSAM KA CHAI BAAGAN', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🚢', anim: 'fly' }, counter: { to: 90, unit: '% FASAL VIDESH!', at: 's2+0.2', dur: 1.2, y: 620, col: KB.RED } },
  4: { bg: 'yellow', hero: { emoji: '🚂', anim: 'fly' }, labels: [{ text: '1930s · TEA CAMPAIGN', at: 0.2, until: 's2', fill: KB.Y }],
       list: { items: ['STATION PE MUFT CHAI', 'BANANE KE POSTER', 'CHAI VANS'], at: 's2', gap: 1.0, y: 380 },
       stamp: { text: 'LAT LAG GAYI!', at: 's3-0.5', y: 560, size: 80 }, kya: 's3' },
  5: { bg: 'yellow', proof: { key: 'chai', at: 's2', len: 4.0, label: 'APNI WALI CHAI', credit: '', focus: [0.5, 0.5], zoom: 1.3 },
       hero: { emoji: '🥛', anim: 'bob' }, labels: [{ text: 'INDIAN STYLE', at: 0.2, until: 's2', fill: KB.Y }] },
  6: { bg: 'yellow', hero: { emoji: '☕', anim: 'bob' }, labels: [{ text: 'CUTTING CHAI...', at: 0.2, until: 's2' }],
       stamp: { text: 'AD CAMPAIGN KA KAMAAL!', at: 's2+0.3', size: 66 } },
  7: { cta: true },
};""",
 photos={"garden": "proof_garden.jpg", "chai": "proof_chai.jpg"},
 avoid=["a fixed founding year for the tea board (sources say 1933/1935/1937)", "saying Indians never knew tea before the British"],
 verify_note="1823 Bruce/Bessa Gam (Indian Culture portal, 'kehte hain'); >90% exported c.1930 and 1930s campaign with free tea at stations (ThePrint excerpt, Lafayette exhibit); milk-sugar-spice boiling (Lafayette, Stir).",
 caption="100 saal pehle zyaadatar Indians chai peete hi nahi the! Phir ek ad campaign ne sab badal diya ☕🚂\n\nAssam mein chai jungli ugti thi. Angrezon ne baagaan lagaye, par 1930 ke aaspaas bhi 90% se zyada chai videsh jaati thi. Phir 1930s mein tea board ne campaign chalaya: railway stations pe muft chai, chai banane ke poster. Aur Indians ne use doodh, cheeni, adrak, elaichi ke saath ubaal ke apni 'chai' bana li!\n\nSources: Indian Culture portal (Govt of India), ThePrint, Lafayette College, Stir Tea & Coffee.\n\nComment karo: din mein kitni chai? ☕👇",
 yt_title="100 Saal Pehle Indians Chai Peete Hi Nahi The! ☕ | Kya Baat Facts #Shorts",
 comment="Din mein kitni chai? 👇",
 tags=["#KyaBaatFacts", "#KhaaneKaItihaas", "#Chai", "#Tea", "#History", "#HindiFacts"],
 thumb={"frame": "3.0s", "hook": "100 SAAL PEHLE", "stamp": "CHAI? NAHI!", "line": "How chai became India's drink", "badge": "KHAANE KA ITIHAAS", "art_shift": 0},
 score_prompt="Cosy, bustling Indian street underscore: light tabla, shehnai-like melody and a kettle-whistle shimmer, a steam-train rhythm building through the campaign part, a warm joyful lift at the 'Indians got hooked' reveal around 30 seconds, friendly for the loop. No vocals.",
 hooks=[{"hi": "[amazed] करीब सौ साल पहले, ज़्यादातर इंडियन्स चाय पीते ही नहीं थे!", "en": "100 years ago most Indians didn't drink chai!", "card": ["100 SAAL PEHLE", "CHAI? NAHI!"]},
        {"hi": "[excited] इंडिया को चाय की लत... एक ऐड कैंपेन ने लगाई थी!", "en": "An ad campaign got India hooked on chai!", "card": ["CHAI KI LAT?", "AD CAMPAIGN SE!"]}])
