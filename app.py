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
    <link href="https://googleapis.com" rel="stylesheet">
<style>
  .super-card { background: linear-gradient(135deg, #0f172a, #1e293b); border: 1px solid #38bdf8; border-radius: 16px; padding: 16px; margin: 14px 0; color: #f8fafc; font-family: 'Poppins', sans-serif; }
  .digital-font { font-family: 'Orbitron', sans-serif; letter-spacing: 2px; }
  .sl-clock-box { background: linear-gradient(90deg, #0284c7, #2563eb); padding: 14px; border-radius: 12px; text-align: center; margin-bottom: 10px; }
  .world-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }
  .world-item { background: rgba(255,255,255,0.08); padding: 8px; border-radius: 10px; text-align: center; }
  .sos-danger-card { background: linear-gradient(135deg, #450a0a, #7f1d1d); border: 2px solid #ef4444; border-radius: 16px; padding: 16px; margin: 16px 0; color: #fff; box-shadow: 0 0 20px rgba(239,68,68,0.6); }
  .live-red-badge { display: inline-flex; align-items: center; gap: 8px; background: #dc2626; color: #fff; font-weight: 700; font-size: 12px; padding: 6px 12px; border-radius: 99px; animation: pulseRed 1.5s infinite; }
  .live-dot { width: 10px; height: 10px; background: #fff; border-radius: 50%; animation: blinkDot 0.8s infinite alternate; }
  @keyframes pulseRed { 0% { box-shadow: 0 0 0 0 rgba(239,68,68,0.8); } 70% { box-shadow: 0 0 0 12px rgba(239,68,68,0); } 100% { box-shadow: 0 0 0 0 rgba(239,68,68,0); } }
  @keyframes blinkDot { from { opacity: 1; } to { opacity: 0.2; } }
  .super-input { width: 100%; padding: 10px; border-radius: 8px; border: 1px solid #64748b; background: #0f172a; color: #fff; margin: 6px 0 10px 0; box-sizing: border-box; }
  .super-btn { width: 100%; padding: 12px; border: none; border-radius: 10px; font-weight: 700; cursor: pointer; }
  .btn-cyan { background: #0284c7; color: #fff; }
  .btn-amber { background: #d97706; color: #fff; }
  .btn-red { background: #dc2626; color: #fff; }
  .hosp-box { background: rgba(0,0,0,0.4); border-left: 4px solid #f87171; padding: 10px; border-radius: 8px; margin-top: 8px; }
</style>
<style>
  .super-box { background: rgba(15, 23, 42, 0.85); border: 1px solid rgba(56, 189, 248, 0.4); border-radius: 16px; padding: 15px; margin-top: 16px; color: #fff; text-align: left; }
  .dig-font { font-family: 'Orbitron', sans-serif; letter-spacing: 2px; }
  .sl-time-card { background: linear-gradient(90deg, #0284c7, #2563eb); padding: 12px; border-radius: 12px; text-align: center; margin: 8px 0; }
  .w-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }
  .w-cell { background: rgba(255,255,255,0.08); padding: 8px; border-radius: 10px; text-align: center; }
  .sos-red-box { background: linear-gradient(135deg, #450a0a, #7f1d1d); border: 2px solid #ef4444; border-radius: 16px; padding: 16px; margin-top: 18px; color: #fff; box-shadow: 0 0 20px rgba(239,68,68,0.6); text-align: left; }
  .live-badge { display: inline-flex; align-items: center; gap: 6px; background: #dc2626; color: #fff; font-weight: 700; font-size: 11px; padding: 5px 12px; border-radius: 99px; animation: pulseR 1.5s infinite; }
  .dot-live { width: 9px; height: 9px; background: #fff; border-radius: 50%; animation: blinkD 0.8s infinite alternate; }
  @keyframes pulseR { 0% { box-shadow: 0 0 0 0 rgba(239,68,68,0.8); } 70% { box-shadow: 0 0 0 10px rgba(239,68,68,0); } 100% { box-shadow: 0 0 0 0 rgba(239,68,68,0); } }
  @keyframes blinkD { from { opacity: 1; } to { opacity: 0.2; } }
  .s-inp { width: 100%; padding: 10px; border-radius: 8px; border: 1px solid #64748b; background: #0f172a; color: #fff; margin: 6px 0 10px 0; box-sizing: border-box; font-size: 14px; }
  .s-btn { width: 100%; padding: 11px; border: none; border-radius: 10px; font-weight: 700; cursor: pointer; font-size: 14px; }
  .h-card { background: rgba(0,0,0,0.4); border-left: 4px solid #f87171; padding: 10px; border-radius: 8px; margin-top: 8px; font-size: 13px; }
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

<!-- SUPER DIGITAL WORLD CLOCK -->
<div class="super-card">
  <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
    <span style="font-weight:700; color:#38bdf8;">🌍 SUPER WORLD CLOCK</span>
    <span style="font-size:11px; background:#0369a1; padding:3px 8px; border-radius:8px;">LIVE SYNC</span>
  </div>
  <div class="sl-clock-box">
    <div style="font-size:12px; opacity:0.9;">🇱🇰 SRI LANKA (LOCAL TIME)</div>
    <div id="clock-sl" class="digital-font" style="font-size:26px; font-weight:800; margin-top:4px;">--:--:--</div>
  </div>
  <div class="world-grid">
    <div class="world-item"><div style="font-size:11px; color:#94a3b8;">🇬🇧 LONDON (UK)</div><div id="clock-uk" class="digital-font" style="font-size:14px; color:#38bdf8;">--:--</div></div>
    <div class="world-item"><div style="font-size:11px; color:#94a3b8;">🇺🇸 NEW YORK (USA)</div><div id="clock-us" class="digital-font" style="font-size:14px; color:#38bdf8;">--:--</div></div>
    <div class="world-item"><div style="font-size:11px; color:#94a3b8;">🇩🇪 BERLIN (EU)</div><div id="clock-eu" class="digital-font" style="font-size:14px; color:#38bdf8;">--:--</div></div>
    <div class="world-item"><div style="font-size:11px; color:#94a3b8;">🇦🇺 SYDNEY (AUS)</div><div id="clock-au" class="digital-font" style="font-size:14px; color:#38bdf8;">--:--</div></div>
  </div>
</div>

<!-- LIVE CURRENCY CONVERTER -->
<div class="super-card">
  <h3 style="margin:0 0 10px 0; color:#34d399; font-size:17px;">💱 Smart Currency Converter (AI Voice)</h3>
  <div style="display:flex; gap:10px;">
    <input type="number" id="curr-amount" class="super-input" value="100" placeholder="Amount">
    <select id="curr-type" class="super-input" style="width:130px;">
      <option value="USD">🇺🇸 USD</option>
      <option value="EUR">🇪🇺 EUR</option>
      <option value="GBP">🇬🇧 GBP</option>
      <option value="AUD">🇦🇺 AUD</option>
      <option value="INR">🇮🇳 INR</option>
    </select>
  </div>
  <button onclick="convertCurrency()" class="super-btn btn-cyan">Convert to LKR & Speak 🔊</button>
  <div id="curr-result" class="digital-font" style="margin-top:12px; text-align:center; font-size:18px; color:#6ee7b7;"></div>
</div>

<!-- TUK-TUK / TAXI FAIR ESTIMATOR -->
<div class="super-card">
  <h3 style="margin:0 0 10px 0; color:#fbbf24; font-size:17px;">🛺 Tuk-Tuk & Taxi Fair Estimator</h3>
  <input type="number" id="trip-km" class="super-input" placeholder="Enter Distance in km (e.g. 5)">
  <select id="vehicle-type" class="super-input">
    <option value="tuktuk">🛺 Tuk-Tuk (Three-Wheeler)</option>
    <option value="car">🚗 Mini Car / Sedan</option>
    <option value="van">🚐 Tourist Van (KDH)</option>
  </select>
  <button onclick="calculateFare()" class="super-btn btn-amber">Calculate Fair Price 🔊</button>
  <div id="fare-result" style="margin-top:12px; text-align:center; font-weight:600; color:#fde68a;"></div>
</div>

<!-- SAFETY FIRST: RED LIVE SOS & NEARBY HOSPITALS -->
<div class="sos-danger-card">
  <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
    <span class="live-red-badge"><span class="live-dot"></span> SAFETY FIRST • LIVE SOS</span>
    <span id="gps-status-badge" style="font-size:11px; color:#fca5a5;">🛰️ Detecting GPS...</span>
  </div>
  <h3 style="margin:12px 0 6px 0; font-size:18px; color:#fecaca;">🆘 Lost or Need Help? Alert Friend / Hotel</h3>
  <p style="font-size:12px; color:#fee2e2; margin-bottom:10px;">Send your exact live GPS location directly to your friend or hotel via WhatsApp.</p>
  <input type="tel" id="sos-phone" class="super-input" placeholder="Friend / Hotel WhatsApp (e.g. +94771234567)">
  <button onclick="sendFriendSOS()" class="super-btn btn-red">🚨 SEND LIVE GPS SOS NOW</button>
  <hr style="border-color:rgba(255,255,255,0.2); margin:16px 0;">
  <h3 style="margin:0 0 8px 0; font-size:17px; color:#fecaca;">🏥 Nearest Government & Private Hospitals</h3>
  <div id="hospital-list" style="font-size:13px;">
    <div class="hosp-box">
      <b>🚑 National Ambulance (Suwa Seriya):</b> <a href="tel:1990" style="color:#fde047; font-weight:bold;">Call 1990 (Free)</a><br>
      <b>🚓 Tourist Police Emergency:</b> <a href="tel:1912" style="color:#fde047; font-weight:bold;">Call 1912</a>
    </div>
    <div id="dynamic-hospitals"></div>
  </div>
  <button onclick="openNearestHospitalMap()" class="super-btn" style="margin-top:12px; background:#fff; color:#991b1b;">📍 Open Nearest Hospitals on Map</button>
</div>


<script>
function updateSuperClocks() {
  const now = new Date();
  const opts = { hour: '2-digit', minute: '2-digit', second: '2-digit', hour12: true };
  const shortOpts = { hour: '2-digit', minute: '2-digit', hour12: true };
  const slEl = document.getElementById('clock-sl');
  if(slEl) {
    slEl.innerText = now.toLocaleTimeString('en-US', { ...opts, timeZone: 'Asia/Colombo' });
    document.getElementById('clock-uk').innerText = now.toLocaleTimeString('en-US', { ...shortOpts, timeZone: 'Europe/London' });
    document.getElementById('clock-us').innerText = now.toLocaleTimeString('en-US', { ...shortOpts, timeZone: 'America/New_York' });
    document.getElementById('clock-eu').innerText = now.toLocaleTimeString('en-US', { ...shortOpts, timeZone: 'Europe/Berlin' });
    document.getElementById('clock-au').innerText = now.toLocaleTimeString('en-US', { ...shortOpts, timeZone: 'Australia/Sydney' });
  }
}
setInterval(updateSuperClocks, 1000);
updateSuperClocks();

function aiSpeakText(text) {
  if ('speechSynthesis' in window) {
    window.speechSynthesis.cancel();
    const utter = new SpeechSynthesisUtterance(text);
    utter.rate = 0.95;
    utter.pitch = 1.05;
    window.speechSynthesis.speak(utter);
  }
}

const fxRates = { USD: 295, EUR: 320, GBP: 375, AUD: 195, INR: 3.5 };
function convertCurrency() {
  const amt = parseFloat(document.getElementById('curr-amount').value) || 0;
  const curr = document.getElementById('curr-type').value;
  const lkr = (amt * fxRates[curr]).toLocaleString();
  document.getElementById('curr-result').innerText = `${amt} ${curr} = Rs. ${lkr} LKR`;
  aiSpeakText(`${amt} ${curr} is approximately ${lkr} Sri Lankan Rupees.`);
}

function calculateFare() {
  const km = parseFloat(document.getElementById('trip-km').value) || 0;
  const type = document.getElementById('vehicle-type').value;
  if (km <= 0) return;
  let rate = type === 'tuktuk' ? 100 : (type === 'car' ? 160 : 250);
  let base = type === 'tuktuk' ? 120 : (type === 'car' ? 250 : 500);
  let total = Math.round(base + (km * rate));
  document.getElementById('fare-result').innerText = `Estimated Fair Price: Rs. ${total.toLocaleString()} LKR`;
  aiSpeakText(`Estimated fair price for ${km} kilometers is ${total} Sri Lankan Rupees.`);
}

let userLat = null, userLon = null;
const regionalHospitals = [
  { name: "Colombo National Hospital (Gov) / Asiri Surgical (Pvt)", lat: 6.918, lon: 79.869, govTel: "0112691111", pvtTel: "0114524400" },
  { name: "Kandy National Hospital (Gov) / Suwasewana Hospital (Pvt)", lat: 7.286, lon: 80.631, govTel: "0812222261", pvtTel: "0812222404" },
  { name: "Galle Karapitiya Teaching Hospital (Gov) / Ruhunu Hospital (Pvt)", lat: 6.067, lon: 80.226, govTel: "0912232267", pvtTel: "0912232929" },
  { name: "Badulla Provincial General Hospital (Gov) / Central Hospital (Pvt)", lat: 6.991, lon: 81.055, govTel: "0552222261", pvtTel: "0552223300" },
  { name: "Dambulla Base Hospital (Gov) / Sigiriya Medical Center (Pvt)", lat: 7.874, lon: 80.651, govTel: "0662284761", pvtTel: "0662285100" }
];

function getDistKm(lat1, lon1, lat2, lon2) {
  const R = 6371;
  const dLat = (lat2 - lat1) * Math.PI / 180;
  const dLon = (lon2 - lon1) * Math.PI / 180;
  const a = Math.sin(dLat/2)**2 + Math.cos(lat1*Math.PI/180)*Math.cos(lat2*Math.PI/180)*Math.sin(dLon/2)**2;
  return (R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a))).toFixed(1);
}

function initSafetyGPS() {
  if (navigator.geolocation) {
    navigator.geolocation.watchPosition(pos => {
      userLat = pos.coords.latitude;
      userLon = pos.coords.longitude;
      document.getElementById('gps-status-badge').innerText = `🟢 GPS LOCKED (${userLat.toFixed(3)}, ${userLon.toFixed(3)})`;
      let nearest = regionalHospitals[0];
      let minDist = 9999;
      regionalHospitals.forEach(h => {
        let d = parseFloat(getDistKm(userLat, userLon, h.lat, h.lon));
        if (d < minDist) { minDist = d; nearest = h; }
      });
      document.getElementById('dynamic-hospitals').innerHTML = `
        <div class="hosp-box">
          <div style="color:#fde047; font-weight:700;">📍 Nearest Medical Hub (~${minDist} km away)</div>
          <div style="margin-top:4px;">${nearest.name}</div>
          <div style="margin-top:6px;">
            🏛️ Gov Tel: <a href="tel:${nearest.govTel}" style="color:#fff; text-decoration:underline;">${nearest.govTel}</a> | 
            🏥 Pvt Tel: <a href="tel:${nearest.pvtTel}" style="color:#fff; text-decoration:underline;">${nearest.pvtTel}</a>
          </div>
        </div>
      `;
    }, err => {
      document.getElementById('gps-status-badge').innerText = "⚠️ Enable GPS for Auto-Distance";
    });
  }
}
initSafetyGPS();

function sendFriendSOS() {
  const phone = document.getElementById('sos-phone').value.replace(/[^0-9]/g, '');
  if (!phone) {
    alert("Please enter your friend's or hotel's WhatsApp number first!");
    aiSpeakText("Please enter your friend's or hotel's WhatsApp number first.");
    return;
  }
  const mapLink = userLat ? `https://google.com{userLat},${userLon}` : "GPS Location Unavailable";
  const msg = encodeURIComponent(`🚨 EMERGENCY SOS! I am a tourist in Sri Lanka and need help. My live location: ${mapLink}`);
  aiSpeakText("Opening WhatsApp to send your emergency live location.");
  window.open(`https://wa.me{phone}?text=${msg}`, '_blank');
}

function openNearestHospitalMap() {
  const query = userLat ? `https://google.com{userLat},${userLon},14z` : "https://google.com";
  window.open(query, '_blank');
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
