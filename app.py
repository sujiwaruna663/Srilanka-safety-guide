from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sri Lanka Safe Guide 2027</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #0f172a;
            color: #ffffff;
            margin: 0;
            padding: 20px;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        .header-bar {
            width: 100%;
            max-width: 500px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            background-color: #1e293b;
            padding: 12px 18px;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
            box-sizing: border-box;
            margin-bottom: 20px;
        }
        select {
            background-color: #334155;
            color: white;
            border: 1px solid #475569;
            padding: 8px 12px;
            border-radius: 8px;
            font-size: 15px;
            outline: none;
        }
        .battery-box {
            background-color: #334155;
            padding: 8px 14px;
            border-radius: 8px;
            font-size: 15px;
            font-weight: bold;
            color: #4ade80;
            display: flex;
            align-items: center;
            gap: 6px;
        }
        .main-card {
            width: 100%;
            max-width: 500px;
            background-color: #1e293b;
            padding: 25px;
            border-radius: 16px;
            text-align: center;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.3);
            box-sizing: border-box;
        }
        h1 { margin: 0 0 10px 0; font-size: 24px; color: #38bdf8; }
        p { color: #cbd5e1; font-size: 16px; line-height: 1.5; }
    </style>
</head>
<body>
    <div class="header-bar">
        <select id="language-select" onchange="changeLanguage()">
            <option value="en">🇬🇧 English</option>
            <option value="si">🇱🇰 සිංහල</option>
            <option value="ta">🇱🇰 தமிழ்</option>
            <option value="ru">🇷🇺 Русский</option>
            <option value="de">🇩🇪 Deutsch</option>
            <option value="fr">🇫🇷 Français</option>
        </select>
        <div class="battery-box">
            🔋 <span id="battery-level">--%</span>
        </div>
    </div>
    <div class="main-card">
        <h1 id="title-text">Sri Lanka Safe Guide 2027</h1>
        <p id="welcome-text">Termux Update Successful! Welcome to Sri Lanka Safe Guide.</p>
    </div>
    <script>
        const translations = {
            en: { title: "Sri Lanka Safe Guide 2027", welcome: "Termux Update Successful! Welcome to Sri Lanka Safe Guide." },
            si: { title: "ශ්‍රී ලංකා ආරක්ෂිත මාර්ගෝපදේශය 2027", welcome: "සාදරයෙන් පිළිගනිමු! ඔබේ නව මූලික පිටුව දැන් සූදානම්." },
            ta: { title: "இலங்கை பாதுகாப்பு வழிகாட்டி 2027", welcome: "நல்வரவு! உங்கள் புதிய அடிப்படை பக்கம் தயாராக உள்ளது." },
            ru: { title: "Безопасный гид по Шри-Ланке 2027", welcome: "Добро пожаловать! Ваша базовая страница готова." },
            de: { title: "Sri Lanka Sicherheitsführer 2027", welcome: "Willkommen! Ihre neue Basisseite ist bereit." },
            fr: { title: "Guide de sécurité du Sri Lanka 2027", welcome: "Bienvenue ! Votre nouvelle page de base est prête." }
        };
        function changeLanguage() {
            const lang = document.getElementById("language-select").value;
            document.getElementById("title-text").innerText = translations[lang].title;
            document.getElementById("welcome-text").innerText = translations[lang].welcome;
        }
        if ('getBattery' in navigator) {
            navigator.getBattery().then(function(battery) {
                function updateBattery() {
                    const level = Math.round(battery.level * 100);
                    const charging = battery.charging ? " ⚡" : "";
                    document.getElementById("battery-level").innerText = level + "%" + charging;
                }
                updateBattery();
                battery.addEventListener('levelchange', updateBattery);
                battery.addEventListener('chargingchange', updateBattery);
            });
        } else {
            document.getElementById("battery-level").innerText = "N/A";
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == '__main__':
    app.run(debug=True)
