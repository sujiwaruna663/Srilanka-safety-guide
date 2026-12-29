from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sri Lanka Safe Guide 2027 - WARUNA</title>
    <style>
        :root { --primary: #00f2fe; --accent: #f59e0b; --glass: rgba(255, 255, 255, 0.06); --border: rgba(255, 255, 255, 0.14); }
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: system-ui, -apple-system, sans-serif; }
        body { background: radial-gradient(circle at top right, #1e1b4b, #0f172a 50%, #090d16 100%); color: #f8fafc; min-height: 100vh; padding: 16px; display: flex; justify-content: center; }
        .container { width: 100%; max-width: 480px; }
        .top-bar { display: flex; justify-content: space-between; align-items: center; background: var(--glass); backdrop-filter: blur(12px); border: 1px solid var(--border); padding: 12px 16px; border-radius: 16px; margin-bottom: 18px; }
        select { background: #0f172a; color: #fff; border: 1px solid var(--primary); padding: 8px 14px; border-radius: 10px; font-size: 14px; font-weight: 600; outline: none; }
        .battery-pill { background: rgba(16, 185, 129, 0.15); border: 1px solid rgba(16, 185, 129, 0.4); color: #34d399; padding: 6px 12px; border-radius: 20px; font-size: 13px; font-weight: 700; }
        .hero-card { background: var(--glass); backdrop-filter: blur(16px); border: 1px solid var(--border); border-radius: 22px; padding: 24px 20px; text-align: center; box-shadow: 0 12px 40px rgba(0, 0, 0, 0.4); }
        .ai-badge { display: inline-block; background: linear-gradient(90deg, #00f2fe, #4facfe); color: #090d16; font-size: 11px; font-weight: 800; padding: 4px 12px; border-radius: 20px; text-transform: uppercase; margin-bottom: 10px; }
        h1 { font-size: 26px; font-weight: 800; background: linear-gradient(90deg, #ffffff, #38bdf8, #818cf8); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 6px; }
        .subtitle { color: #94a3b8; font-size: 14px; margin-bottom: 20px; }
        .welcome-panel { background: rgba(15, 23, 42, 0.65); border-left: 4px solid var(--accent); border-radius: 14px; padding: 16px; text-align: left; margin-bottom: 18px; }
        .welcome-title { color: #fbbf24; font-size: 17px; font-weight: 700; margin-bottom: 8px; }
        .welcome-desc { color: #e2e8f0; font-size: 14.5px; line-height: 1.6; }
        .btn-ai { width: 100%; background: linear-gradient(135deg, #0284c7, #2563eb, #7c3aed); color: white; border: none; padding: 14px; border-radius: 14px; font-size: 15px; font-weight: 700; cursor: pointer; margin-bottom: 12px; }
        .btn-gps { width: 100%; background: rgba(255, 255, 255, 0.08); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.4); padding: 12px; border-radius: 14px; font-size: 14px; font-weight: 600; cursor: pointer; }
        .status-box { margin-top: 12px; font-size: 13px; color: #34d399; min-height: 20px; }
        .footer-tag { margin-top: 14px; font-size: 12px; color: #94a3b8; font-weight: 600; }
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
        <div class="footer-tag">🛡️ Verified Guide: WARUNA • Sri Lanka 2027</div>
    </div>
</div>
<script>
    const content = {
        en: { code: "en-US", sub: "Your Trusted Local Guide: WARUNA", title: "🙏 Ayubowan! I am WARUNA", desc: "Welcome to Sri Lanka, the Pearl of the Indian Ocean! I am WARUNA, your dedicated local travel and safety guide. With our AI-powered platform, I am here to ensure your journey is safe, smooth, and unforgettable.", speakBtn: "🔊 Listen to WARUNA AI Welcome", gpsBtn: "📍 AI Smart Location Check", voice: "Ayubowan! Welcome to Sri Lanka. I am Waruna, your trusted local safety guide for 2027. Have a safe journey!", loc: "AI scanning GPS...", found: "AI Verified Location: " },
        si: { code: "si-LK", sub: "ඔබේ විශ්වාසවන්ත මාර්ගෝපදේශක: WARUNA", title: "🙏 ආයුබෝවන්! මම WARUNA", desc: "ඉන්දියන් සාගරයේ මුතු ඇටය වන ශ්‍රී ලංකාවට ඔබව සාදරයෙන් පිළිගනිමු! මම ඔබේ සංචාරක සහ ආරක්ෂක මාර්ගෝපදේශක WARUNA. ඔබගේ සංචාරය ආරක්ෂිතව සහ පහසුවෙන් සිදු කර ගැනීමට මම සැමවිටම සූදානම්.", speakBtn: "🔊 WARUNA AI පිළිගැනීමට සවන් දෙන්න", gpsBtn: "📍 AI ස්ථාන පරීක්ෂාව", voice: "ආයුබෝවන්! ශ්‍රී ලංකාවට සාදරයෙන් පිළිගනිමු. මම ඔබේ සංචාරක මාර්ගෝපදේශක වරුණ.", loc: "AI මගින් ස්ථානය පරීක්ෂා කරයි...", found: "AI තහවුරු කළ ස්ථානය: " },
        de: { code: "de-DE", sub: "Ihr vertrauenswürdiger Guide: WARUNA", title: "🙏 Ayubowan! Ich bin WARUNA", desc: "Willkommen auf Sri Lanka! Ich bin WARUNA, Ihr persönlicher Reise- und Sicherheitsbegleiter für 2027.", speakBtn: "🔊 WARUNA KI-Begrüßung", gpsBtn: "📍 KI-Standortprüfung", voice: "Ayubowan! Willkommen in Sri Lanka. Ich bin Waruna.", loc: "KI prüft Standort...", found: "KI-Standort: " },
        fr: { code: "fr-FR", sub: "Votre guide local de confiance : WARUNA", title: "🙏 Ayubowan ! Je suis WARUNA", desc: "Bienvenue au Sri Lanka ! Je suis WARUNA, votre guide local de voyage et de sécurité pour 2027.", speakBtn: "🔊 Bienvenue IA de WARUNA", gpsBtn: "📍 Position IA", voice: "Ayubowan ! Bienvenue au Sri Lanka. Je suis Waruna.", loc: "Analyse GPS IA...", found: "Position IA : " },
        ru: { code: "ru-RU", sub: "Ваш надежный гид: WARUNA", title: "🙏 Аюбован! Я WARUNA", desc: "Добро пожаловать на Шри-Ланку! Я WARUNA, ваш личный гид по путешествиям и безопасности на 2027 год.", speakBtn: "🔊 ИИ-приветствие WARUNA", gpsBtn: "📍 ИИ-проверка места", voice: "Аюбован! Добро пожаловать на Шри-Ланку. Я Варуна.", loc: "ИИ ищет координаты...", found: "Координаты ИИ: " }
    };
    function updateUI() {
        const c = content[document.getElementById("langSelect").value] || content.en;
        document.getElementById("subText").innerText = c.sub;
        document.getElementById("wTitle").innerText = c.title;
        document.getElementById("wDesc").innerText = c.desc;
        document.getElementById("btnSpeak").innerText = c.speakBtn;
        document.getElementById("btnGps").innerText = c.gpsBtn;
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
