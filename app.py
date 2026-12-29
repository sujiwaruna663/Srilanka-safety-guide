from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Sri Lanka Safe Guide 2027 - WARUNA</title>
<style>
:root { --primary: #00f2fe; --accent: #f59e0b; --glass: rgba(255, 255, 255, 0.06); --border: rgba(255, 255, 255, 0.14); }
* { box-sizing: border-box; margin: 0; padding: 0; font-family: system-ui, sans-serif; }
body { background: radial-gradient(circle at top right, #1e1b4b, #0f172a 50%, #090d16 100%); color: #f8fafc; min-height: 100vh; padding: 16px; display: flex; justify-content: center; }
.container { width: 100%; max-width: 480px; }
.top-bar { display: flex; justify-content: space-between; align-items: center; background: var(--glass); border: 1px solid var(--border); padding: 12px 16px; border-radius: 16px; margin-bottom: 18px; }
select { background: #0f172a; color: #fff; border: 1px solid var(--primary); padding: 8px 14px; border-radius: 10px; font-size: 14px; font-weight: 600; outline: none; }
.battery-pill { background: rgba(16, 185, 129, 0.15); border: 1px solid rgba(16, 185, 129, 0.4); color: #34d399; padding: 6px 12px; border-radius: 20px; font-size: 13px; font-weight: 700; }
.hero-card { background: var(--glass); border: 1px solid var(--border); border-radius: 22px; padding: 24px 20px; text-align: center; box-shadow: 0 12px 40px rgba(0,0,0,0.4); }
.ai-badge { display: inline-block; background: linear-gradient(90deg, #00f2fe, #4facfe); color: #090d16; font-size: 11px; font-weight: 800; padding: 4px 12px; border-radius: 20px; margin-bottom: 10px; }
h1 { font-size: 25px; font-weight: 800; background: linear-gradient(90deg, #fff, #38bdf8, #818cf8); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 6px; }
.subtitle { color: #94a3b8; font-size: 14px; margin-bottom: 20px; }
.welcome-panel { background: rgba(15, 23, 42, 0.65); border-left: 4px solid var(--accent); border-radius: 14px; padding: 16px; text-align: left; margin-bottom: 18px; }
.welcome-title { color: #fbbf24; font-size: 17px; font-weight: 700; margin-bottom: 8px; }
.welcome-desc { color: #e2e8f0; font-size: 14px; line-height: 1.6; }
.btn-ai { width: 100%; background: linear-gradient(135deg, #0284c7, #2563eb, #7c3aed); color: #fff; border: none; padding: 14px; border-radius: 14px; font-size: 15px; font-weight: 700; cursor: pointer; margin-bottom: 12px; }
.btn-gps { width: 100%; background: rgba(255,255,255,0.08); color: #38bdf8; border: 1px solid rgba(56,189,248,0.4); padding: 12px; border-radius: 14px; font-size: 14px; font-weight: 600; cursor: pointer; }
.status-box { margin-top: 12px; font-size: 13px; color: #34d399; min-height: 20px; }
.section-box { background: rgba(15, 23, 42, 0.75); border: 1px solid var(--border); border-radius: 16px; padding: 16px; margin-top: 18px; text-align: left; }
.section-title { color: #00f2fe; font-size: 16px; font-weight: 700; margin-bottom: 10px; }
.sl-intro { font-size: 13.5px; color: #cbd5e1; line-height: 1.5; margin-bottom: 12px; }
.facts-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; font-size: 12.5px; }
.fact-item { background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.08); padding: 10px; border-radius: 10px; color: #e2e8f0; }
.fact-item strong { color: #38bdf8; display: block; margin-bottom: 2px; font-size: 11.5px; }
.fact-full { grid-column: span 2; }
.map-frame { width: 100%; height: 260px; border: 0; border-radius: 12px; }
.video-player { width: 100%; border-radius: 12px; display: block; }
.footer-tag { margin-top: 18px; font-size: 12px; color: #94a3b8; font-weight: 600; }
</style>
</head>
<body>
<div class="container">
<div class="top-bar">
<select id="langSelect" onchange="updateUI()">
<option value="en">🇬🇧 English</option>
<option value="si">🇱🇰 සිංහල</option>
<option value="de">🇩🇪 Deutsch</option>
<option value="fr">🇫🇷 Français</option>
<option value="ru">🇷🇺 Русский</option>
</select>
<div class="battery-pill" id="batteryStatus">🔋 --%</div>
</div>
<div class="hero-card">
<span class="ai-badge">✨ AI Powered Safe Guide</span>
<h1>Sri Lanka Safe Guide 2027</h1>
<p class="subtitle" id="subText">Your Trusted Local Guide: WARUNA</p>
<div class="welcome-panel">
<div class="welcome-title" id="wTitle">🙏 Ayubowan! I am WARUNA</div>
<p class="welcome-desc" id="wDesc">Welcome to Sri Lanka, the Pearl of the Indian Ocean! I am WARUNA, your dedicated local travel and safety guide. With our AI-powered platform, I am here to ensure your journey is safe, smooth, and unforgettable.</p>
</div>
<button class="btn-ai" onclick="speakWelcome()" id="btnSpeak">🔊 Listen to WARUNA AI Welcome</button>
<button class="btn-gps" onclick="detectLocationAI()" id="btnGps">📍 AI Smart Location Check</button>
<div class="status-box" id="aiStatus"></div>
<div class="section-box">
<div class="section-title" id="slTitle">🇱🇰 About Sri Lanka</div>
<p class="sl-intro" id="slIntro">Known as the Pearl of the Indian Ocean, Sri Lanka is a tropical island famous for its ancient heritage, lush mountains, wildlife, and golden beaches.</p>
<div class="facts-grid">
<div class="fact-item"><strong id="lblPop">👥 Population</strong><span id="valPop">~22 Million</span></div>
<div class="fact-item"><strong id="lblCode">📞 Country Code</strong><span>+94</span></div>
<div class="fact-item"><strong id="lblCurr">💰 Currency</strong><span id="valCurr">Sri Lankan Rupee (LKR)</span></div>
<div class="fact-item"><strong id="lblAdmin">🗺️ Admin Divisions</strong><span id="valAdmin">9 Provinces • 25 Districts</span></div>
<div class="fact-item fact-full"><strong id="lblRel">🕌 Major Religions</strong><span id="valRel">Buddhism, Hinduism, Islam, Christianity</span></div>
</div>
</div>
<div class="section-box">
<div class="section-title" id="mapTitle">🛰️ 3D AI Satellite Map - Sri Lanka</div>
<iframe class="map-frame" src="https://maps.google.com/maps?q=Sri%20Lanka&t=k&z=7&ie=UTF8&iwloc=&output=embed" allowfullscreen loading="lazy"></iframe>
</div>
<div class="section-box">
<div class="section-title" id="vidTitle">🎥 Explore Sri Lanka</div>
<video class="video-player" controls autoplay muted loop playsinline>
<source src="/static/srilanka.mp4" type="video/mp4">
</video>
</div>
<div class="footer-tag">🛡️ Verified Guide: WARUNA • Sri Lanka 2027</div>
</div>
</div>
<script>
const content = {
en: { code: "en-US", sub: "Your Trusted Local Guide: WARUNA", title: "🙏 Ayubowan! I am WARUNA", desc: "Welcome to Sri Lanka, the Pearl of the Indian Ocean! I am WARUNA, your dedicated local travel and safety guide. With our AI-powered platform, I am here to ensure your journey is safe, smooth, and unforgettable.", speakBtn: "🔊 Listen to WARUNA AI Welcome", gpsBtn: "📍 AI Smart Location Check", voice: "Ayubowan! Welcome to Sri Lanka. I am Waruna, your trusted local safety guide for 2027.", loc: "AI scanning GPS...", found: "AI Verified Location: ", slTitle: "🇱🇰 About Sri Lanka", slIntro: "Known as the Pearl of the Indian Ocean, Sri Lanka is a tropical island famous for its ancient heritage, lush mountains, wildlife, and golden beaches.", lblPop: "👥 Population", valPop: "~22 Million", lblCode: "📞 Country Code", lblCurr: "💰 Currency", valCurr: "Sri Lankan Rupee (LKR)", lblAdmin: "🗺️ Admin Divisions", valAdmin: "9 Provinces • 25 Districts", lblRel: "🕌 Major Religions", valRel: "Buddhism, Hinduism, Islam, Christianity", mapTitle: "🛰️ 3D AI Satellite Map - Sri Lanka", vidTitle: "🎥 Explore Sri Lanka" },
si: { code: "si-LK", sub: "ඔබේ විශ්වාසවන්ත මාර්ගෝපදේශක: WARUNA", title: "🙏 ආයුබෝවන්! මම WARUNA", desc: "ඉන්දියන් සාගරයේ මුතු ඇටය වන ශ්‍රී ලංකාවට ඔබව සාදරයෙන් පිළිගනිමු! මම ඔබේ සංචාරක සහ ආරක්ෂක මාර්ගෝපදේශක WARUNA. ඔබගේ සංචාරය ආරක්ෂිතව සහ පහසුවෙන් සිදු කර ගැනීමට මම සැමවිටම සූදානම්.", speakBtn: "🔊 WARUNA AI පිළිගැනීමට සවන් දෙන්න", gpsBtn: "📍 AI ස්ථාන පරීක්ෂාව", voice: "ආයුබෝවන්! ශ්‍රී ලංකාවට සාදරයෙන් පිළිගනිමු. මම ඔබේ සංචාරක මාර්ගෝපදේශක වරුණ.", loc: "AI මගින් ස්ථානය පරීක්ෂා කරයි...", found: "AI තහවුරු කළ ස්ථානය: ", slTitle: "🇱🇰 ශ්‍රී ලංකාව පිළිබඳ කෙටි හැඳින්වීම", slIntro: "ඉන්දියන් සාගරයේ මුතු ඇටය ලෙස හැඳින්වෙන ශ්‍රී ලංකාව, ඓතිහාසික උරුමයන්, සුන්දර කඳුකරය, වනජීවීන් සහ වෙරළ තීරයන්ගෙන් පිරි දිවයිනකි.", lblPop: "👥 ජනගහනය", valPop: "~ මිලියන 22", lblCode: "📞 දුරකථන කේතය", lblCurr: "💰 මුදල් ඒකකය", valCurr: "ශ්‍රී ලංකා රුපියල (LKR)", lblAdmin: "🗺️ පරිපාලන බෙදීම්", valAdmin: "පළාත් 9 • දිස්ත්‍රික්ක 25", lblRel: "🕌 ප්‍රධාන ආගම්", valRel: "බුද්ධාගම, හින්දු, ඉස්ලාම්, ක්‍රිස්තියානි", mapTitle: "🛰️ 3D AI චන්ද්‍රිකා සිතියම - ශ්‍රී ලංකාව", vidTitle: "🎥 ශ්‍රී ලංකාවේ සුන්දරත්වය" },
de: { code: "de-DE", sub: "Ihr vertrauenswürdiger Guide: WARUNA", title: "🙏 Ayubowan! Ich bin WARUNA", desc: "Willkommen auf Sri Lanka! Ich bin WARUNA, Ihr persönlicher Reise- und Sicherheitsbegleiter für 2027.", speakBtn: "🔊 WARUNA KI-Begrüßung", gpsBtn: "📍 KI-Standortprüfung", voice: "Ayubowan! Willkommen in Sri Lanka. Ich bin Waruna.", loc: "KI prüft Standort...", found: "KI-Standort: ", slTitle: "🇱🇰 Über Sri Lanka", slIntro: "Sri Lanka, die Perle des Indischen Ozeans, ist berühmt für ihr Kulturerbe, grüne Berge und goldene Strände.", lblPop: "👥 Bevölkerung", valPop: "~22 Millionen", lblCode: "📞 Vorwahl", lblCurr: "💰 Währung", valCurr: "Sri-Lanka-Rupie (LKR)", lblAdmin: "🗺️ Verwaltung", valAdmin: "9 Provinzen • 25 Bezirke", lblRel: "🕌 Religionen", valRel: "Buddhismus, Hinduismus, Islam, Christentum", mapTitle: "🛰️ 3D Satellitenkarte - Sri Lanka", vidTitle: "🎥 Sri Lanka entdecken" },
fr: { code: "fr-FR", sub: "Votre guide local de confiance : WARUNA", title: "🙏 Ayubowan ! Je suis WARUNA", desc: "Bienvenue au Sri Lanka ! Je suis WARUNA, votre guide local de voyage et de sécurité pour 2027.", speakBtn: "🔊 Bienvenue IA de WARUNA", gpsBtn: "📍 Position IA", voice: "Ayubowan ! Bienvenue au Sri Lanka. Je suis Waruna.", loc: "Analyse GPS IA...", found: "Position IA : ", slTitle: "🇱🇰 À propos du Sri Lanka", slIntro: "Surnommé la perle de l'océan Indien, le Sri Lanka est célèbre pour son patrimoine, ses montagnes et ses plages.", lblPop: "👥 Population", valPop: "~22 Millions", lblCode: "📞 Indicatif", lblCurr: "💰 Devise", valCurr: "Roupie srilankaise (LKR)", lblAdmin: "🗺️ Divisions", valAdmin: "9 Provinces • 25 Districts", lblRel: "🕌 Religions", valRel: "Bouddhisme, Hindouisme, Islam, Christianisme", mapTitle: "🛰️ Carte Satellite 3D - Sri Lanka", vidTitle: "🎥 Découvrir le Sri Lanka" },
ru: { code: "ru-RU", sub: "Ваш надежный гид: WARUNA", title: "🙏 Аюбован! Я WARUNA", desc: "Добро пожаловать на Шри-Ланку! Я WARUNA, ваш личный гид по путешествиям и безопасности на 2027 год.", speakBtn: "🔊 ИИ-приветствие WARUNA", gpsBtn: " 📍 ИИ-проверка места", voice: "Аюбован! Добро пожаловать на Шри-Ланку. Я Варуна.", loc: "ИИ ищет координаты...", found: "Координаты ИИ: ", slTitle: "🇱🇰 О Шри-Ланке", slIntro: "Шри-Ланка, жемчужина Индийского океана, славится древним наследием, горами и золотыми пляжами.", lblPop: "👥 Население", valPop: "~22 миллиона", lblCode: "📞 Код страны", lblCurr: "💰 Валюта", valCurr: "Шри-ланкийская рупия (LKR)", lblAdmin: "🗺️ Деление", valAdmin: "9 провинций • 25 округов", lblRel: "🕌 Религии", valRel: "Буддизм, Индуизм, Ислам, Христианство", mapTitle: "🛰️ 3D спутниковая карта - Шри-Ланка", vidTitle: "🎥 Откройте Шри-Ланку" }
};
function updateUI() {
const c = content[document.getElementById("langSelect").value] || content.en;
document.getElementById("subText").innerText = c.sub;
document.getElementById("wTitle").innerText = c.title;
document.getElementById("wDesc").innerText = c.desc;
document.getElementById("btnSpeak").innerText = c.speakBtn;
document.getElementById("btnGps").innerText = c.gpsBtn;
document.getElementById("slTitle").innerText = c.slTitle;
document.getElementById("slIntro").innerText = c.slIntro;
document.getElementById("lblPop").innerText = c.lblPop;
document.getElementById("valPop").innerText = c.valPop;
document.getElementById("lblCode").innerText = c.lblCode;
document.getElementById("lblCurr").innerText = c.lblCurr;
document.getElementById("valCurr").innerText = c.valCurr;
document.getElementById("lblAdmin").innerText = c.lblAdmin;
document.getElementById("valAdmin").innerText = c.valAdmin;
document.getElementById("lblRel").innerText = c.lblRel;
document.getElementById("valRel").innerText = c.valRel;
document.getElementById("mapTitle").innerText = c.mapTitle;
document.getElementById("vidTitle").innerText = c.vidTitle;
document.getElementById("aiStatus").innerText = "";
}
function speakText(text, langCode) {
if ("speechSynthesis" in window) {
window.speechSynthesis.cancel();
const u = new SpeechSynthesisUtterance(text);
u.lang = langCode; u.rate = 0.95;
window.speechSynthesis.speak(u);
}
}
function speakWelcome() {
const c = content[document.getElementById("langSelect").value] || content.en;
document.getElementById("aiStatus").innerText = "🤖 WARUNA AI Voice Active...";
speakText(c.voice, c.code);
}
function detectLocationAI() {
const c = content[document.getElementById("langSelect").value] || content.en;
const s = document.getElementById("aiStatus");
s.innerText = c.loc;
if ("geolocation" in navigator) {
navigator.geolocation.getCurrentPosition(p => {
const msg = c.found + p.coords.latitude.toFixed(4) + ", " + p.coords.longitude.toFixed(4);
s.innerText = "✅ " + msg;
speakText(msg, c.code);
}, () => { s.innerText = "⚠️ Enable GPS permission."; });
}
}
if ("getBattery" in navigator) {
navigator.getBattery().then(b => {
const u = () => document.getElementById("batteryStatus").innerText = "🔋 " + Math.round(b.level * 100) + "%";
u(); b.addEventListener("levelchange", u);
});
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == "__main__":
    app.run(debug=True)
