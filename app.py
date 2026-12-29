from flask import Flask, render_template_string

app = Flask(__name__)

GUIDE_NAME = "Waruna"
WHATSAPP_NUMBER = "94767530693"
BANK_NAME = "Bank of Ceylon (BOC)"
BANK_ACCOUNT_NAME = "GWN Rathnayaka"
BANK_ACCOUNT_NO = "91260362"
BANK_BRANCH = "Teldeniya"
BANK_SWIFT = "BCEYLKLX"

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head><link href="https://googleapis.com" rel="stylesheet">
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sri Lanka Safe Guide 2027 - Waruna</title>
    <style>
        :root { --primary: #d97706; --secondary: #1e293b; --accent: #10b981; --danger: #ef4444; --bg: #f1f5f9; }
        * { box-sizing: border-box; }
        * { font-family: "Poppins", "Noto Sans Sinhala", sans-serif !important; } body { font-family: 'Segoe UI', system-ui, sans-serif; margin: 0; padding: 0; background-color: var(--bg); color: #1e293b; padding-bottom: 75px; }
        #welcome-overlay { position: fixed; inset: 0; background: linear-gradient(160deg, #451a03 0%, #92400e 50%, #d97706 100%); z-index: 9999; display: flex; flex-direction: column; align-items: center; justify-content: center; color: white; text-align: center; padding: 20px; transition: opacity 0.5s, visibility 0.5s; }
        #welcome-overlay.hidden { opacity: 0; visibility: hidden; pointer-events: none; }
        .ai-avatar-box { position: relative; width: 165px; height: 165px; border-radius: 50%; padding: 5px; background: linear-gradient(45deg, #fbbf24, #ffffff, #f59e0b); box-shadow: 0 15px 35px rgba(0,0,0,0.4); margin-bottom: 12px; animation: ayubowanGreet 3s ease-in-out infinite; }
        .ai-avatar-box img { width: 100%; height: 100%; object-fit: cover; border-radius: 50%; display: block; }
        .namaste-badge { position: absolute; bottom: -5px; right: 5px; background: #fff; color: #92400e; font-size: 1.6rem; width: 46px; height: 46px; border-radius: 50%; display: flex; align-items: center; justify-content: center; box-shadow: 0 4px 12px rgba(0,0,0,0.3); animation: handsPulse 2s ease-in-out infinite; }
        @keyframes ayubowanGreet { 0%, 100% { transform: translateY(0) scale(1); } 50% { transform: translateY(-7px) scale(1.03); } }
        @keyframes handsPulse { 0%, 100% { transform: scale(1) rotate(0deg); } 50% { transform: scale(1.15) rotate(-6deg); } }
        .welcome-title { font-size: 1.8rem; font-weight: 800; margin: 4px 0; }
        .welcome-sub { font-size: 0.95rem; opacity: 0.95; max-width: 340px; margin: 0 auto 14px; line-height: 1.4; }
        .city-select-splash { width: 100%; max-width: 340px; padding: 11px; border-radius: 10px; border: 2px solid #fbbf24; font-size: 1rem; font-weight: bold; color: #78350f; background: white; margin-bottom: 14px; text-align: center; }
        .lang-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; width: 100%; max-width: 340px; }
        .lang-btn { background: rgba(255, 255, 255, 0.95); color: #78350f; border: none; padding: 12px 10px; border-radius: 12px; font-size: 0.95rem; font-weight: 700; cursor: pointer; box-shadow: 0 4px 10px rgba(0,0,0,0.2); }
        header { background: linear-gradient(135deg, #78350f, #d97706); color: white; padding: 15px; text-align: center; position: relative; }
        header h1 { margin: 0; font-size: 1.45rem; }
        header p { margin: 4px 0 0; font-size: 0.85rem; }
        .reopen-lang { position: absolute; top: 14px; right: 12px; background: rgba(255,255,255,0.2); border: 1px solid rgba(255,255,255,0.4); color: white; padding: 4px 8px; border-radius: 6px; font-size: 0.75rem; cursor: pointer; }
        .status-bar { display: flex; justify-content: space-between; background: #1e293b; color: #f8fafc; padding: 8px 12px; font-size: 0.8rem; font-weight: 600; }
        .city-bar { background: #fef3c7; padding: 8px 12px; display: flex; align-items: center; justify-content: center; gap: 8px; border-bottom: 1px solid #fde68a; }
        .city-bar select { width: auto; padding: 5px 10px; margin: 0; border-radius: 6px; border: 1px solid #d97706; font-weight: bold; color: #92400e; background: white; }
        .container { max-width: 600px; margin: 12px auto; padding: 0 12px; }
        .tab-content { display: none; }
        .tab-content.active { display: block; }
        .card { background: white; border-radius: 14px; padding: 16px; margin-bottom: 14px; box-shadow: 0 2px 8px rgba(0,0,0,0.05); border-left: 5px solid var(--primary); }
        .card h2 { margin: 0 0 10px 0; font-size: 1.15rem; color: var(--secondary); }
        .card p { margin: 6px 0; font-size: 0.92rem; line-height: 1.5; color: #475569; }
        .btn { display: block; width: 100%; padding: 12px; border: none; border-radius: 10px; font-size: 0.95rem; font-weight: bold; text-align: center; text-decoration: none; cursor: pointer; margin-top: 10px; }
        .btn-whatsapp { background-color: #25D366; color: white; }
        .btn-voice { background-color: var(--secondary); color: white; }
        .btn-map { background-color: #3b82f6; color: white; }
        .btn-sos { background-color: #dc2626; color: white; }
        .btn-danger { background-color: var(--danger); color: white; margin-bottom: 6px; padding: 10px; font-size: 0.85rem; }
        .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
        input, select { width: 100%; padding: 10px; margin: 6px 0; border: 1px solid #cbd5e1; border-radius: 8px; font-size: 0.95rem; }
        .result-box { background: #fef3c7; padding: 12px; border-radius: 8px; font-weight: bold; text-align: center; margin-top: 8px; color: #92400e; }
        .badge { display: inline-block; background: #fef3c7; color: #b45309; padding: 3px 8px; border-radius: 6px; font-size: 0.75rem; font-weight: bold; margin-bottom: 6px; }
        .phrase-item { display: flex; justify-content: space-between; align-items: center; padding: 10px 0; border-bottom: 1px solid #e2e8f0; }
        .speak-btn { background: #e2e8f0; border: none; padding: 6px 12px; border-radius: 6px; cursor: pointer; font-weight: bold; }
        .bottom-nav { position: fixed; bottom: 0; left: 0; right: 0; background: white; display: flex; justify-content: space-around; padding: 8px 0; box-shadow: 0 -2px 10px rgba(0,0,0,0.1); z-index: 1000; }
        .nav-item { background: none; border: none; color: #64748b; font-size: 0.75rem; font-weight: 600; display: flex; flex-direction: column; align-items: center; gap: 3px; cursor: pointer; }
        .nav-item.active { color: var(--primary); }
        .nav-icon { font-size: 1.3rem; }
    </style>
</head>
<body>
<div id="welcome-overlay">
    <div class="ai-avatar-box">
        <img src="https://unsplash.com" alt="Ayubowan Greeting">
        <div class="namaste-badge">🙏</div>
    </div>
    <div class="welcome-title" id="splash-title">🙏 Ayubowan!</div>
    <p class="welcome-sub" id="splash-sub">ආයුබෝවන්! සීගිරිය සංචාරක මාර්ගෝපදේශක 2027 වෙත සාදරයෙන් පිළිගනිමු.</p>
    <select id="splash-city" class="city-select-splash" onchange="syncCity(this.value)">
        <option value="Sigiriya">📍 Area: Sigiriya (සීගිරිය)</option>
        <option value="Kandy">📍 Area: Kandy / Digana (මහනුවර)</option>
        <option value="Dambulla">📍 Area: Dambulla (දඹුල්ල)</option>
        <option value="Polonnaruwa">📍 Area: Polonnaruwa (පොළොන්නරුව)</option>
        <option value="Ella">📍 Area: Ella (ඇල්ල)</option>
        <option value="Galle">📍 Area: Galle (ගාල්ල)</option>
    </select>
    <div class="lang-grid">
        <button class="lang-btn" onclick="startApp('en')">🇬🇧 English</button>
        <button class="lang-btn" onclick="startApp('si')">🇱🇰 සිංහල</button>
        <button class="lang-btn" onclick="startApp('fr')">🇫🇷 Français</button>
        <button class="lang-btn" onclick="startApp('de')">🇩🇪 Deutsch</button>
    </div>
</div>
<header>
    <h1>🦁 Sri Lanka Safe Guide 2027</h1>
    <p>Guide: {{ guide_name }} • <span id="header-city">Sigiriya</span></p>
    <button class="reopen-lang" onclick="document.getElementById('welcome-overlay').classList.remove('hidden')">🌐 Lang</button>
</header>
<div class="status-bar">
    <span id="gps-status">📍 GPS: Locating...</span>
    <span id="battery-status">🔋 Battery: --%</span>
</div>
<div class="city-bar">
    <span style="font-size:0.85rem; font-weight:bold; color:#78350f;">🗺️ Area:</span>
    <select id="main-city" onchange="syncCity(this.value)">
        <option value="Sigiriya">Sigiriya</option>
        <option value="Kandy">Kandy / Digana</option>
        <option value="Dambulla">Dambulla</option>
        <option value="Polonnaruwa">Polonnaruwa</option>
        <option value="Ella">Ella</option>
        <option value="Galle">Galle</option>
    </select>
</div>
<div class="container">
    <div id="tab-home" class="tab-content active">
        <div class="card">
            <span class="badge">VERIFIED LOCAL GUIDE 2027</span>
            <h2 id="txt-welcome-head">👋 Ayubowan! Welcome to Sigiriya</h2>
            <p id="txt-welcome-desc">I'm <strong>{{ guide_name }}</strong>. Whether you need safe transport, safari bookings, or emergency assistance in Sigiriya, I'm just one tap away.</p>
            <div id="city-tip-box" style="background:#fffbeb; border:1px solid #fcd34d; padding:10px; border-radius:8px; font-size:0.85rem; color:#92400e; margin-top:8px;">
                💡 <strong>Local Tip:</strong> Climb Sigiriya Lion Rock early at 6:30 AM to avoid heat and crowds.
            </div>
            <button class="btn btn-voice" onclick="playWelcome()">🔊 Listen to Audio Welcome</button>
            <a id="wa-main-link" href="https://wa.me/{{ whatsapp }}?text=Ayubowan%20{{ guide_name }}!%20I%20need%20help%20in%20Sri%20Lanka." class="btn btn-whatsapp" target="_blank">
                <span id="txt-wa-btn">💬 Chat with {{ guide_name }} on WhatsApp</span>
            </a>
        </div>
        <div class="card" style="border-left-color: #10b981;">
            <span class="badge" style="background:#d1fae5; color:#065f46;">FEATURED ART & CRAFT</span>
            <h2>🪵 Rathnayaka Wood Carving Showroom</h2>
            <p>Experience authentic Sri Lankan craftsmanship! Explore traditional masks, ebony elephants, and handcrafted souvenirs.</p>
            <p><strong>📍 Location:</strong> Sigiriya Road, Inamaluwa / Sigiriya</p>
            <div class="grid-2">
                <a href="https://google.com" class="btn btn-map" target="_blank">🗺️ Google Maps</a>
                <a href="https://wa.me/{{ whatsapp }}?text=Hi%20{{ guide_name }},%20I%20want%20to%20visit%20Rathnayaka%20Wood%20Carving%20Showroom." class="btn btn-whatsapp" target="_blank">🚗 Free Visit</a>
            </div>
        </div>
        <div class="card" style="border-left-color: #dc2626;">
            <h2>🆘 Live GPS SOS Alert</h2>
            <p>Lost or in trouble? Send your exact live GPS coordinates directly to {{ guide_name }} via WhatsApp.</p>
            <button class="btn btn-sos" onclick="sendSOS()">🚨 Send Live Location SOS on WhatsApp</button>
        </div>
    </div>
    <div id="tab-places" class="tab-content">
        <div class="card" style="border-left-color: #3b82f6;">
            <h2>🗺️ Explore Sri Lanka (All Regions)</h2>
            <input type="text" id="place-search" placeholder="🔍 Search Sigiriya, Ella, Yala, Galle..." onkeyup="filterPlaces()">
        </div>
        <div class="place-item card">
            <span class="badge">CULTURAL TRIANGLE</span>
            <h2>🏰 Sigiriya Lion Rock Fortress</h2>
            <p><strong>Best Time:</strong> 6:30 AM • <strong>Ticket:</strong> ~$35 USD (SAARC ~$15)</p>
            <a href="https://google.com" class="btn btn-map" target="_blank">📍 Open in Google Maps</a>
        </div>
        <div class="place-item card">
            <span class="badge">CULTURAL TRIANGLE</span>
            <h2>⛰️ Pidurangala Rock</h2>
            <p><strong>Best Time:</strong> 5:30 AM (Sunrise) • <strong>Ticket:</strong> ~LKR 1,000</p>
            <a href="https://google.com" class="btn btn-map" target="_blank">📍 Open in Google Maps</a>
        </div>
        <div class="place-item card">
            <span class="badge">CULTURAL TRIANGLE</span>
            <h2>🛕 Dambulla Golden Cave Temple</h2>
            <p><strong>Best Time:</strong> 7:30 AM • <strong>Ticket:</strong> ~LKR 2,000</p>
            <a href="https://google.com" class="btn btn-map" target="_blank">📍 Open in Google Maps</a>
        </div>
        <div class="place-item card">
            <span class="badge">ANCIENT CITIES</span>
            <h2>🏛️ Anuradhapura & Polonnaruwa</h2>
            <p><strong>Tip:</strong> Rent a bicycle or tuk-tuk to explore ancient stupas and ruins.</p>
            <a href="https://google.com" class="btn btn-map" target="_blank">📍 Open in Google Maps</a>
        </div>
        <div class="place-item card">
            <span class="badge">HILL COUNTRY</span>
            <h2>🛕 Temple of the Sacred Tooth (Kandy)</h2>
            <p><strong>Note:</strong> Cover shoulders & knees, remove shoes before entering.</p>
            <a href="https://google.com" class="btn btn-map" target="_blank">📍 Open in Google Maps</a>
        </div>
        <div class="place-item card">
            <span class="badge">HILL COUNTRY</span>
            <h2>🚂 Nine Arches Bridge & Little Adam's Peak (Ella)</h2>
            <p><strong>Best Time:</strong> 9:00 AM for train crossing • Scenic tea plantations.</p>
            <a href="https://google.com" class="btn btn-map" target="_blank">📍 Open in Google Maps</a>
        </div>
        <div class="place-item card">
            <span class="badge">HILL COUNTRY</span>
            <h2>🍃 Nuwara Eliya & Horton Plains</h2>
            <p><strong>Best Time:</strong> 6:00 AM for World's End • Carry a warm jacket.</p>
            <a href="https://google.com" class="btn btn-map" target="_blank">📍 Open in Google Maps</a>
        </div>
        <div class="place-item card">
            <span class="badge">WILDLIFE SAFARI</span>
            <h2>🐘 Minneriya / Kaudulla Elephant Safari</h2>
            <p><strong>Best Time:</strong> 2:30 PM – 6:00 PM • Famous for the Elephant Gathering.</p>
            <a href="https://wa.me{{ whatsapp }}?text=Hi%20{{ guide_name }},%20I%20want%20to%20book%20a%20Minneriya%20Safari%20jeep." class="btn btn-whatsapp" target="_blank">🚙 Book Safari Jeep</a>
        </div>
        <div class="place-item card">
            <span class="badge">WILDLIFE SAFARI</span>
            <h2>🐆 Yala & Udawalawe National Parks</h2>
            <p><strong>Best Time:</strong> 5:30 AM Morning Safari • Leopards & wild elephants.</p>
            <a href="https://wa.me{{ whatsapp }}?text=Hi%20{{ guide_name }},%20I%20want%20info%20about%20Yala%20or%20Udawalawe%20Safari." class="btn btn-whatsapp" target="_blank">🚙 Book Southern Safari</a>
        </div>
        <div class="place-item card">
            <span class="badge">SOUTH & EAST COAST</span>
            <h2>🏰 Galle Dutch Fort & Mirissa Beach</h2>
            <p><strong>Highlights:</strong> Sunset ramparts walk, whale watching & surfing.</p>
            <a href="https://google.com" class="btn btn-map" target="_blank">📍 Open in Google Maps</a>
        </div>
        <div class="place-item card">
            <span class="badge">EAST COAST</span>
            <h2>🏖️ Trincomalee & Arugam Bay</h2>
            <p><strong>Best Season:</strong> May to September • Snorkeling at Pigeon Island.</p>
            <a href="https://google.com" class="btn btn-map" target="_blank">📍 Open in Google Maps</a>
        </div>
        <div class="card" style="border-left-color: #10b981;">
            <h2>🚐 Custom Island-Wide Tour</h2>
            <p>Want to visit any other city in Sri Lanka? Message {{ guide_name }} for a safe, custom transport plan.</p>
            <a href="https://wa.me{{ whatsapp }}?text=Hi%20{{ guide_name }},%20I%20need%20a%20custom%20Sri%20Lanka%20tour%20plan." class="btn btn-whatsapp" target="_blank">💬 Plan My Custom Tour</a>
        </div>
    </div>
    <div id="tab-pay" class="tab-content">
<div class="card" style="border-left-color: #0284c7;">
<span class="badge" style="background:#e0f2fe; color:#0369a1;">OFFICIAL BANK TRANSFER</span>
<h2>🏦 Direct Bank / Wise Payment</h2>
<p>Transfer directly to my official Sri Lankan bank account:</p>
<div style="background:#f8fafc;padding:10px;border-radius:8px;border:1px solid #e2e8f0;margin-bottom:8px"><small>Bank Name</small><br><b>{{ bank_name }}</b></div>
<div style="display:flex;justify-content:space-between;align-items:center;background:#f8fafc;padding:10px;border-radius:8px;border:1px solid #e2e8f0;margin-bottom:8px"><div><small>Account Name</small><br><b id="cn">{{ bank_acc_name }}</b></div><button onclick="cp('cn',this)" style="background:#f59e0b;border:none;padding:6px 10px;border-radius:6px;font-weight:bold">📋 Copy</button></div>
<div style="display:flex;justify-content:space-between;align-items:center;background:#f8fafc;padding:10px;border-radius:8px;border:1px solid #e2e8f0;margin-bottom:8px"><div><small>Account Number</small><br><b id="ca">{{ bank_acc_no }}</b></div><button onclick="cp('ca',this)" style="background:#f59e0b;border:none;padding:6px 10px;border-radius:6px;font-weight:bold">📋 Copy</button></div>
<div style="background:#f8fafc;padding:10px;border-radius:8px;border:1px solid #e2e8f0;margin-bottom:8px"><small>Branch</small><br><b>{{ bank_branch }}</b></div>
<div style="display:flex;justify-content:space-between;align-items:center;background:#f8fafc;padding:10px;border-radius:8px;border:1px solid #e2e8f0;margin-bottom:8px"><div><small>SWIFT Code (Wise / International)</small><br><b id="cs">{{ bank_swift }}</b></div><button onclick="cp('cs',this)" style="background:#f59e0b;border:none;padding:6px 10px;border-radius:6px;font-weight:bold">📋 Copy</button></div>
</div>
<div class="card" style="border-left-color: #10b981;">
<h2>✅ Send Payment Receipt</h2>
<input type="text" id="pn" placeholder="Your Full Name">
<input type="text" id="ps" placeholder="Service / Amount (e.g. Safari - $50)">
<button class="btn btn-whatsapp" onclick="payWa()">📲 Send Receipt via WhatsApp</button>
</div></div>
<div id="tab-tools" class="tab-content">
        <div class="card">
            <h2>🛺 Tuk-Tuk Fair Fare Estimator</h2>
            <input type="number" id="km-input" placeholder="Distance in km (e.g., 5)" oninput="calcTukTuk()">
            <div class="result-box" id="tuktuk-result">Estimated Fare: LKR 0</div>
        </div>
        <div class="card">
            <h2>💱 Currency Converter to LKR</h2>
            <select id="currency-type" onchange="calcCurrency()">
                <option value="300">🇺🇸 USD ($1 ≈ 300 LKR)</option>
                <option value="325">🇪🇺 EUR (€1 ≈ 325 LKR)</option>
                <option value="380">🇬🇧 GBP (£1 ≈ 380 LKR)</option>
                <option value="195">🇦🇺 AUD ($1 ≈ 195 LKR)</option>
            </select>
            <input type="number" id="amount-input" placeholder="Enter amount" oninput="calcCurrency()">
            <div class="result-box" id="currency-result">Approx: LKR 0</div>
        </div>
        <div class="card">
            <h2>🗣️ Useful Sinhala Phrases</h2>
            <div class="phrase-item"><div><strong>Ayubowan</strong><br><small>Hello / May you live long</small></div><button class="speak-btn" onclick="speakText('Ayubowan')">🔊</button></div>
            <div class="phrase-item"><div><strong>Bohoma Isthuthi</strong><br><small>Thank you very much</small></div><button class="speak-btn" onclick="speakText('Bohoma Isthuthi')">🔊</button></div>
            <div class="phrase-item"><div><strong>Meeka Keeyada?</strong><br><small>How much is this?</small></div><button class="speak-btn" onclick="speakText('Meeka Keeyada')">🔊</button></div>
        </div>
    </div>
    <div id="tab-safety" class="tab-content">
        <div class="card" style="border-left-color: var(--danger);">
            <h2>🚨 Sri Lanka Emergency Hotlines</h2>
            <div class="grid-2">
                <a href="tel:1912" class="btn btn-danger">👮 Tourist Police (1912)</a>
                <a href="tel:1990" class="btn btn-danger">🚑 Ambulance (1990)</a>
                <a href="tel:119" class="btn btn-danger">🚓 Police (119)</a>
                <a href="tel:110" class="btn btn-danger">🔥 Fire & Rescue (110)</a>
            </div>
        </div>
        <div class="card">
            <h2>🛡️ Traveler Safety Tips</h2>
            <p>• <strong>Temple Dress:</strong> Cover shoulders & knees, remove shoes.<br>
            • <strong>Wild Elephants:</strong> Avoid walking alone on dark roads after 6:30 PM.<br>
            • <strong>Hydration:</strong> Always carry water when climbing rocks.</p>
        </div>
    </div>
</div>
<nav class="bottom-nav">
    <button class="nav-item active" onclick="switchTab('home', this)"><span class="nav-icon">🏠</span>Home</button>
    <button class="nav-item" onclick="switchTab('places', this)"><span class="nav-icon">🗺️</span>Places</button>
    <button class="nav-item" onclick="switchTab('pay', this)"><span class="nav-icon">💳</span>Pay</button>
<button class="nav-item" onclick="switchTab('tools', this)"><span class="nav-icon">🧮</span>Tools</button>
    <button class="nav-item" onclick="switchTab('safety', this)"><span class="nav-icon">🚨</span>Safety</button>
</nav>
<script>
    let selectedLang = 'en';
    let selectedCity = 'Sigiriya';
    let currentLat = null, currentLon = null;
    const cityData = {
        Sigiriya: { siName: "සීගිරිය", tip: "Climb Sigiriya Lion Rock early at 6:30 AM to avoid heat and crowds." },
        Kandy: { siName: "මහනුවර / දිගන", tip: "In Kandy & Digana, dress modestly when visiting the Temple of the Tooth." },
        Dambulla: { siName: "දඹුල්ල", tip: "Keep your shoes at the official rack at Dambulla Cave Temple." },
        Polonnaruwa: { siName: "පොළොන්නරුව", tip: "Renting a bicycle is the best way to explore Polonnaruwa ruins." },
        Ella: { siName: "ඇල්ල", tip: "Check train timings early for Nine Arches Bridge." },
        Galle: { siName: "ගාල්ල", tip: "Walk along Galle Fort ramparts during sunset." }
    };
    function syncCity(city) {
        selectedCity = city;
        document.getElementById('splash-city').value = city;
        document.getElementById('main-city').value = city;
        document.getElementById('header-city').innerText = city;
        const info = cityData[city] || cityData['Sigiriya'];
        document.getElementById('splash-title').innerText = `🙏 Ayubowan! (${city})`;
        document.getElementById('splash-sub').innerHTML = `ආයුබෝවන්! ${info.siName} සංචාරක මාර්ගෝපදේශක 2027 වෙත සාදරයෙන් පිළිගනිමු.`;
        document.getElementById('city-tip-box').innerHTML = `💡 <strong>${city} Local Tip:</strong> ${info.tip}`;
        updateTexts();
    }
    function updateTexts() {
        const city = selectedCity;
        const info = cityData[city] || cityData['Sigiriya'];
        const translations = {
            en: { head: `👋 Ayubowan! Welcome to ${city}`, desc: `I'm <strong>{{ guide_name }}</strong>. Need safe transport or emergency assistance in <strong>${city}</strong>? I'm just one tap away.`, wa: `💬 Chat with {{ guide_name }} (${city})`, voice: `Ayubowan! Welcome to ${city}, Sri Lanka. I am {{ guide_name }}, your local guide.` },
            si: { head: `🙏 ආයුබෝවන්! ${info.siName} වෙත සාදරයෙන් පිළිගනිමු`, desc: `මම <strong>{{ guide_name }}</strong>. <strong>${info.siName}</strong> ප්‍රදේශයේ ඕනෑම උදව්වකට පහත බොත්තම ඔබන්න.`, wa: `💬 {{ guide_name }} සමඟ WhatsApp කතා කරන්න`, voice: `Ayubowan! Welcome to ${city}, Sri Lanka.` },
            fr: { head: `👋 Ayubowan! Bienvenue à ${city}`, desc: `Je suis <strong>{{ guide_name }}</strong>. Besoin d'assistance à <strong>${city}</strong> ? Contactez-moi.`, wa: `💬 Discuter avec {{ guide_name }}`, voice: `Ayubowan! Bienvenue à ${city}.` },
            de: { head: `👋 Ayubowan! Willkommen in ${city}`, desc: `Ich bin <strong>{{ guide_name }}</strong>. Brauchen Sie Hilfe in <strong>${city}</strong>? Kontaktieren Sie mich.`, wa: `💬 Mit {{ guide_name }} chatten`, voice: `Ayubowan! Willkommen in ${city}.` }
        };
        const t = translations[selectedLang];
        document.getElementById('txt-welcome-head').innerHTML = t.head;
        document.getElementById('txt-welcome-desc').innerHTML = t.desc;
        document.getElementById('txt-wa-btn').innerText = t.wa;
        document.getElementById('wa-main-link').href = `https://wa.me/{{ whatsapp }}?text=${encodeURIComponent(`Ayubowan {{ guide_name }}! I am in ${city} and need assistance.`)}`;
        return t.voice;
    }
    function startApp(lang) { selectedLang = lang; const v = updateTexts(); document.getElementById('welcome-overlay').classList.add('hidden'); speakText(v); }
    function switchTab(tabName, el) { document.querySelectorAll('.tab-content').forEach(t => t.classList.remove('active')); document.querySelectorAll('.nav-item').forEach(n => n.classList.remove('active')); document.getElementById('tab-' + tabName).classList.add('active'); el.classList.add('active'); }
    function playWelcome() { speakText(updateTexts()); }
    function speakText(text) { if ('speechSynthesis' in window) { window.speechSynthesis.cancel(); const m = new SpeechSynthesisUtterance(text); m.lang = selectedLang === 'fr' ? 'fr-FR' : (selectedLang === 'de' ? 'de-DE' : 'en-US'); window.speechSynthesis.speak(m); } }
    if ('getBattery' in navigator) { navigator.getBattery().then(b => { const u = () => document.getElementById('battery-status').innerText = "🔋 Battery: " + Math.round(b.level * 100) + "%"; u(); b.addEventListener('levelchange', u); }); }
    function detectNearestCity(lat, lon) {
        const cities = [ { name: "Sigiriya", lat: 7.9570, lon: 80.7603 }, { name: "Kandy", lat: 7.2906, lon: 80.6337 }, { name: "Dambulla", lat: 7.8742, lon: 80.6511 }, { name: "Polonnaruwa", lat: 7.9403, lon: 81.0188 }, { name: "Ella", lat: 6.8667, lon: 81.0466 }, { name: "Galle", lat: 6.0535, lon: 80.2210 } ];
        let closest = "Sigiriya", minDist = 9999;
        cities.forEach(c => { const d = Math.hypot(lat - c.lat, lon - c.lon); if (d < minDist) { minDist = d; closest = c.name; } });
        if (minDist < 0.6) syncCity(closest);
    }
    let autoDetected = false;
    if ("geolocation" in navigator) { navigator.geolocation.watchPosition(p => { currentLat = p.coords.latitude.toFixed(5); currentLon = p.coords.longitude.toFixed(5); document.getElementById('gps-status').innerText = `📍 GPS: ${currentLat}, ${currentLon}`; if (!autoDetected) { detectNearestCity(p.coords.latitude, p.coords.longitude); autoDetected = true; } }, () => { document.getElementById('gps-status').innerText = "📍 GPS: Enable Location"; }); }
    function sendSOS() { let loc = currentLat ? `https://google.com{currentLat},${currentLon}` : "Location not enabled"; window.open(`https://wa.me/{{ whatsapp }}?text=${encodeURIComponent(`🚨 SOS HELP NEEDED! Hi {{ guide_name }}, I need help near ${selectedCity}. GPS: ${loc}`)}`, '_blank'); }
    function cp(id,b){navigator.clipboard.writeText(document.getElementById(id).innerText).then(()=>{b.innerText="✅ Copied!";setTimeout(()=>b.innerText="📋 Copy",2000);});}
function payWa(){const n=document.getElementById("pn").value||"Guest";const sv=document.getElementById("ps").value||"Booking";const m="✅ PAYMENT RECEIPT | To BOC (91260362) | Name: "+n+" | Details: "+sv;window.open("https://wa.me/{{ whatsapp }}?text="+encodeURIComponent(m),"_blank");}
function calcTukTuk() { const km = parseFloat(document.getElementById('km-input').value) || 0; const min = km > 0 ? Math.round(100 + (km * 90)) : 0; document.getElementById('tuktuk-result').innerText = km > 0 ? `Fair Price: LKR ${min} - ${min + 100}` : "Estimated Fare: LKR 0"; }
    function calcCurrency() { const r = parseFloat(document.getElementById('currency-type').value); const a = parseFloat(document.getElementById('amount-input').value) || 0; document.getElementById('currency-result').innerText = `Approx: LKR ${Math.round(a * r).toLocaleString()}`; }
function filterPlaces() { let q = document.getElementById('place-search').value.toLowerCase(); document.querySelectorAll('.place-item').forEach(el => { el.style.display = el.innerText.toLowerCase().includes(q) ? 'block' : 'none'; }); }
</script>

<div style="text-align: center; margin: 25px auto; padding: 15px; border: 1px solid #ddd; border-radius: 12px; max-width: 260px; background: #ffffff; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
  <h4 style="margin-top: 0; margin-bottom: 10px; color: #333; font-family: sans-serif;">Share this Guide</h4>
  <img id="page-qr" src="" alt="Page QR Code" style="width: 180px; height: 180px; border-radius: 8px;" />
  <p style="font-size: 12px; color: #666; margin: 8px 0 12px; font-family: sans-serif;">Scan to open on another phone</p>
  <a id="download-qr" href="" download="Sigiriya-Safe-Guide-QR.png" 
     style="display: inline-block; padding: 8px 16px; background: #25D366; color: white; text-decoration: none; border-radius: 6px; font-size: 14px; font-weight: bold; font-family: sans-serif;">
     Download QR
  </a>
</div>
<script>
  const currentUrl = encodeURIComponent(window.location.href);
  const qrApiUrl = "https://qrserver.com" + currentUrl;
  document.getElementById("page-qr").src = qrApiUrl;
  document.getElementById("download-qr").href = qrApiUrl;
</script>


<div style="text-align: center; margin: 25px auto 80px auto; padding: 15px; border: 1px solid #ddd; border-radius: 12px; max-width: 260px; background: #ffffff; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
  <h4 style="margin-top: 0; margin-bottom: 10px; color: #333; font-family: sans-serif;">Share this Guide</h4>
  <img src="https://qrserver.com" alt="Page QR Code" style="width: 180px; height: 180px; border-radius: 8px;" />
  <p style="font-size: 12px; color: #666; margin: 8px 0 12px; font-family: sans-serif;">Scan to open on another phone</p>
  <a href="https://qrserver.com" download="Sigiriya-Safe-Guide-QR.png" target="_blank"
     style="display: inline-block; padding: 8px 16px; background: #25D366; color: white; text-decoration: none; border-radius: 6px; font-size: 14px; font-weight: bold; font-family: sans-serif;">
     Download QR
  </a>
</div>

<div style="max-width: 600px; margin: 20px auto; padding: 0 15px; font-family: sans-serif;">

  <!-- 1. LIVE WEATHER -->
  <div style="background: linear-gradient(135deg, #0284c7, #0369a1); color: white; padding: 18px; border-radius: 14px; margin-bottom: 20px;">
    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
      <h3 style="margin: 0; font-size: 18px;">🌦️ Live Weather</h3>
      <select id="weather-city" onchange="fetchWeather()" style="padding: 6px 10px; border-radius: 8px; border: none; font-weight: bold; color: #0f172a;">
        <option value="7.9570,80.7603">Sigiriya</option>
        <option value="7.2906,80.6337">Kandy / Digana</option>
        <option value="7.8742,80.6511">Dambulla</option>
        <option value="6.8667,81.0466">Ella</option>
        <option value="6.0535,80.2210">Galle</option>
      </select>
    </div>
    <div id="weather-display" style="font-size: 15px; background: rgba(255,255,255,0.15); padding: 12px; border-radius: 10px;">Loading weather...</div>
  </div>

  <!-- 2. TOUR PACKAGES -->
  <div style="background: #ffffff; border: 1px solid #e2e8f0; padding: 18px; border-radius: 14px; margin-bottom: 20px;">
    <h3 style="margin-top: 0; color: #0f172a; font-size: 18px;">🚐 Popular Tour Packages</h3>
    <div style="border-bottom: 1px solid #f1f5f9; padding-bottom: 10px; margin-bottom: 10px;">
      <div style="font-weight: bold; color: #1e293b;">🏰 Sigiriya & Polonnaruwa Day Tour</div>
      <div style="font-size: 13px; color: #64748b; margin: 4px 0;">Private A/C Car or Tuk-Tuk • Sunrise Climb + Ruins</div>
      <button onclick="bookPackage('Sigiriya & Polonnaruwa Day Tour')" style="background: #16a34a; color: white; border: none; padding: 7px 14px; border-radius: 6px; font-size: 13px; font-weight: bold;">💬 Book via WhatsApp</button>
    </div>
    <div style="border-bottom: 1px solid #f1f5f9; padding-bottom: 10px; margin-bottom: 10px;">
      <div style="font-weight: bold; color: #1e293b;">✈️ Airport Pickup / Drop (BIA)</div>
      <div style="font-size: 13px; color: #64748b; margin: 4px 0;">Safe direct transfer to Sigiriya, Kandy, or anywhere</div>
      <button onclick="bookPackage('Airport Pickup / Drop Transfer')" style="background: #16a34a; color: white; border: none; padding: 7px 14px; border-radius: 6px; font-size: 13px; font-weight: bold;">💬 Book via WhatsApp</button>
    </div>
    <div>
      <div style="font-weight: bold; color: #1e293b;">🚂 Kandy to Ella Train + Luggage Transfer</div>
      <div style="font-size: 13px; color: #64748b; margin: 4px 0;">Enjoy the train while your bags travel safely by car</div>
      <button onclick="bookPackage('Kandy to Ella Luggage Transfer')" style="background: #16a34a; color: white; border: none; padding: 7px 14px; border-radius: 6px; font-size: 13px; font-weight: bold;">💬 Book via WhatsApp</button>
    </div>
  </div>

  <!-- 3. TRIP PLANNER -->
  <div style="background: #f8fafc; border: 1px solid #cbd5e1; padding: 18px; border-radius: 14px; margin-bottom: 20px;">
    <h3 style="margin-top: 0; color: #0f172a; font-size: 18px;">🗓️ Quick Trip Planner</h3>
    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-bottom: 10px;">
      <div>
        <label style="font-size: 12px; color: #475569; font-weight: bold;">Days:</label>
        <input type="number" id="plan-days" value="5" min="1" style="width: 100%; padding: 8px; border: 1px solid #cbd5e1; border-radius: 6px; box-sizing: border-box;">
      </div>
      <div>
        <label style="font-size: 12px; color: #475569; font-weight: bold;">People:</label>
        <input type="number" id="plan-people" value="2" min="1" style="width: 100%; padding: 8px; border: 1px solid #cbd5e1; border-radius: 6px; box-sizing: border-box;">
      </div>
    </div>
    <input type="text" id="plan-places" placeholder="Places (e.g. Sigiriya, Safari, Kandy, Ella)" style="width: 100%; padding: 8px; margin-bottom: 10px; border: 1px solid #cbd5e1; border-radius: 6px; box-sizing: border-box;">
    <button onclick="sendTripPlan()" style="width: 100%; background: #0f172a; color: white; border: none; padding: 10px; border-radius: 8px; font-weight: bold;">🚀 Send Plan on WhatsApp</button>
  </div>

  <!-- 4. GUEST REVIEWS -->
  <div style="background: #ffffff; border: 1px solid #e2e8f0; padding: 18px; border-radius: 14px; margin-bottom: 20px;">
    <h3 style="margin-top: 0; color: #0f172a; font-size: 18px;">⭐ Traveler Reviews</h3>
    <div id="reviews-list" style="margin-bottom: 12px;">
      <div style="background: #f8fafc; padding: 10px; border-radius: 8px; margin-bottom: 8px;">
        <div style="font-weight: bold; font-size: 14px;">⭐⭐⭐⭐⭐ Sarah & Tom (UK)</div>
        <div style="font-size: 13px; color: #475569;">"Waruna was the best guide in Sigiriya! Very safe driving and fair prices."</div>
      </div>
      <div style="background: #f8fafc; padding: 10px; border-radius: 8px;">
        <div style="font-weight: bold; font-size: 14px;">⭐⭐⭐⭐⭐ Lukas M. (Germany)</div>
        <div style="font-size: 13px; color: #475569;">"Super helpful guide! Used this web app during our whole trip in Sri Lanka."</div>
      </div>
    </div>
    <input type="text" id="rev-name" placeholder="Your Name & Country" style="width: 100%; padding: 8px; margin-bottom: 8px; border: 1px solid #cbd5e1; border-radius: 6px; box-sizing: border-box;">
    <textarea id="rev-text" rows="2" placeholder="Write your review..." style="width: 100%; padding: 8px; margin-bottom: 8px; border: 1px solid #cbd5e1; border-radius: 6px; box-sizing: border-box;"></textarea>
    <button onclick="addReview()" style="background: #2563eb; color: white; border: none; padding: 8px 14px; border-radius: 6px; font-size: 13px; font-weight: bold;">Post Review</button>
  </div>
</div>
<script>
async function fetchWeather() {
  const sel = document.getElementById("weather-city");
  const d = document.getElementById("weather-display");
  if (!sel || !d) return;
  const c = sel.value.split(",");
  try {
    const r = await fetch(`https://open-meteo.com{c[0]}&longitude=${c[1]}&current_weather=true`);
    const data = await r.json();
    const t = data.current_weather.temperature;
    const w = data.current_weather.windspeed;
    d.innerHTML = `<div style="font-size:20px;font-weight:bold;">☀️ ${t}°C</div><div style="font-size:13px;">💨 Wind: ${w} km/h • Live Update</div>`;
  } catch (e) { d.innerHTML = "⚠️ Weather unavailable"; }
}

function startAllIslandAutoLocation() {
  if ("geolocation" in navigator) {
    navigator.geolocation.watchPosition(async (pos) => {
      const lat = pos.coords.latitude.toFixed(4);
      const lon = pos.coords.longitude.toFixed(4);
      const sel = document.getElementById("weather-city");
      if (!sel) return;
      
      let placeName = "Current Location";
      try {
        const geoRes = await fetch(`https://bigdatacloud.net{lat}&longitude=${lon}&localityLanguage=en`);
        const geo = await geoRes.json();
        placeName = geo.locality || geo.city || geo.principalSubdivision || "Sri Lanka";
      } catch (e) {}

      let autoOpt = document.getElementById("auto-gps-opt");
      if (!autoOpt) {
        autoOpt = document.createElement("option");
        autoOpt.id = "auto-gps-opt";
        sel.insertBefore(autoOpt, sel.firstChild);
      }
      autoOpt.value = `${lat},${lon}`;
      autoOpt.text = `📍 ${placeName} (Auto Live)`;
      
      if (!sel.dataset.manualOverride) {
        sel.value = autoOpt.value;
        fetchWeather();
      }
    }, (err) => {
      console.log("GPS permission denied or unavailable");
    }, { enableHighAccuracy: true, maximumAge: 10000, timeout: 15000 });
  }
}

document.addEventListener("DOMContentLoaded", () => {
  const sel = document.getElementById("weather-city");
  if (sel) {
    sel.addEventListener("change", (e) => {
      if (e.target.selectedOptions[0].id !== "auto-gps-opt") {
        sel.dataset.manualOverride = "true";
      } else {
        delete sel.dataset.manualOverride;
      }
      fetchWeather();
    });
  }
  fetchWeather();
  startAllIslandAutoLocation();
});

function getWa() {
  const l = document.querySelector("a[href*='wa.me/']");
  if (l) { const m = l.href.match(/wa\.me\/(\d+)/); if (m) return `https://wa.me{m[1]}?text=`; }
  return "https://wa.me";
}
function bookPackage(p) {
  window.open(getWa() + encodeURIComponent("Ayubowan Waruna! I want to book: " + p), "_blank");
}
function sendTripPlan() {
  const d = document.getElementById("plan-days").value;
  const p = document.getElementById("plan-people").value;
  const pl = document.getElementById("plan-places").value || "Flexible";
  window.open(getWa() + encodeURIComponent(`Ayubowan Waruna! Trip Plan: ${d} Days, ${p} People, Places: ${pl}`), "_blank");
}
function addReview() {
  const n = document.getElementById("rev-name").value.trim();
  const t = document.getElementById("rev-text").value.trim();
  if (!n || !t) return alert("Please enter name and review");
  const div = document.createElement("div");
  div.style = "background:#f0fdf4;border:1px solid #bbf7d0;padding:10px;border-radius:8px;margin-bottom:8px;";
  div.innerHTML = `<div style="font-weight:bold;font-size:14px;">⭐⭐⭐⭐⭐ ${n}</div><div style="font-size:13px;">"${t}"</div>`;
  document.getElementById("reviews-list").prepend(div);
  document.getElementById("rev-name").value = "";
  document.getElementById("rev-text").value = "";
}
</script>


<!-- All-Island Live Auto-Location & Weather -->
<div id="live-tracker-box" style="background:#1e293b; color:#f8fafc; padding:15px; border-radius:12px; margin:15px 0; border-left:5px solid #10b981; font-family:sans-serif;">
  <div style="font-size:13px; color:#94a3b8;">📍 ඔබ දැන් සිටින ස්ථානය (Live Auto-Location):</div>
  <div id="live-place" style="font-size:18px; font-weight:bold; margin:4px 0; color:#34d399;">ස්ථානය සොයමින් පවතී...</div>
  <div id="live-weather" style="font-size:14px; color:#e2e8f0;">🌡️ කාලගුණය පරීක්ෂා කරමින්...</div>
</div>

<script>
if ("geolocation" in navigator) {
  navigator.geolocation.watchPosition(async (pos) => {
    const lat = pos.coords.latitude;
    const lon = pos.coords.longitude;
    try {
      const geoRes = await fetch(`https://bigdatacloud.net{lat}&longitude=${lon}&localityLanguage=en`);
      const geo = await geoRes.json();
      const city = geo.locality || geo.city || "Sri Lanka";
      const region = geo.principalSubdivision || "";
      document.getElementById("live-place").innerText = region ? `${city}, ${region}` : city;

      const wRes = await fetch(`https://open-meteo.com{lat}&longitude=${lon}&current_weather=true`);
      const wData = await wRes.json();
      if (wData.current_weather) {
        document.getElementById("live-weather").innerText = `🌡️ උෂ්ණත්වය: ${wData.current_weather.temperature}°C | 💨 සුළඟ: ${wData.current_weather.windspeed} km/h`;
      }
    } catch (e) {
      document.getElementById("live-place").innerText = `GPS: ${lat.toFixed(4)}, ${lon.toFixed(4)}`;
    }
  }, (err) => {
    document.getElementById("live-place").innerText = "කරුණාකර දුරකථනයේ Location (GPS) On කරන්න";
  }, { enableHighAccuracy: true, maximumAge: 5000, timeout: 15000 });
}
</script>


<!-- All-Island Auto-Location for Main Area -->
<script>
(function() {
  const sriLankaHubs = [
    { id: "Sigiriya", name: "Sigiriya", lat: 7.9570, lon: 80.7603 },
    { id: "Kandy", name: "Kandy / Digana", lat: 7.2906, lon: 80.6337 },
    { id: "Dambulla", name: "Dambulla", lat: 7.8742, lon: 80.6511 },
    { id: "Polonnaruwa", name: "Polonnaruwa", lat: 7.9403, lon: 81.0188 },
    { id: "Ella", name: "Ella", lat: 6.8667, lon: 81.0466 },
    { id: "Galle", name: "Galle", lat: 6.0535, lon: 80.2210 }
  ];

  function getDist(lat1, lon1, lat2, lon2) {
    const R = 6371;
    const dLat = (lat2 - lat1) * Math.PI / 180;
    const dLon = (lon2 - lon1) * Math.PI / 180;
    const a = Math.sin(dLat/2) * Math.sin(dLat/2) +
              Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) *
              Math.sin(dLon/2) * Math.sin(dLon/2);
    return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
  }

  let manualSelected = false;

  document.addEventListener("DOMContentLoaded", () => {
    const mainSel = document.getElementById("main-city");
    if (!mainSel) return;

    mainSel.addEventListener("change", () => {
      manualSelected = true;
    });

    if ("geolocation" in navigator) {
      navigator.geolocation.watchPosition(async (pos) => {
        if (manualSelected) return;
        const lat = pos.coords.latitude;
        const lon = pos.coords.longitude;

        // ආසන්නතම ප්‍රධාන නගරය සෙවීම
        let nearest = sriLankaHubs[0];
        let minD = Infinity;
        for (const h of sriLankaHubs) {
          const d = getDist(lat, lon, h.lat, h.lon);
          if (d < minD) { minD = d; nearest = h; }
        }

        // සැබෑ නගරයේ නම (Reverse Geocode) ලබා ගැනීම
        let realPlace = nearest.name;
        try {
          const res = await fetch(`https://bigdatacloud.net{lat}&longitude=${lon}&localityLanguage=en`);
          const geo = await res.json();
          if (geo.locality || geo.city) {
            realPlace = geo.locality || geo.city;
          }
        } catch (e) {}

        // Main Area Dropdown එක යාවත්කාලීන කිරීම
        if (mainSel.value !== nearest.id) {
          mainSel.value = nearest.id;
          if (typeof syncCity === "function") {
            syncCity(nearest.id);
          }
        }

        // තෝරාගත් Option එකේ නමට සජීවී ස්ථානය පෙන්වීම
        const activeOpt = mainSel.querySelector(`option[value="${nearest.id}"]`);
        if (activeOpt) {
          activeOpt.text = `📍 ${realPlace} (${nearest.name}) • Auto`;
        }

        // Weather City Dropdown එකත් ඇත්නම් එයද සජීවී GPS අගයට මාරු කිරීම
        const wSel = document.getElementById("weather-city");
        if (wSel) {
          let wAuto = document.getElementById("w-live-opt");
          if (!wAuto) {
            wAuto = document.createElement("option");
            wAuto.id = "w-live-opt";
            wSel.insertBefore(wAuto, wSel.firstChild);
          }
          wAuto.value = `${lat.toFixed(4)},${lon.toFixed(4)}`;
          wAuto.text = `📍 ${realPlace} (Live)`;
          wSel.value = wAuto.value;
          if (typeof fetchWeather === "function") {
            fetchWeather();
          }
        }
      }, (err) => {
        console.log("GPS inactive:", err.message);
      }, { enableHighAccuracy: true, maximumAge: 10000, timeout: 15000 });
    }
  });
})();
</script>

</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE, guide_name=GUIDE_NAME, whatsapp=WHATSAPP_NUMBER, bank_name=BANK_NAME, bank_acc_name=BANK_ACCOUNT_NAME, bank_acc_no=BANK_ACCOUNT_NO, bank_branch=BANK_BRANCH, bank_swift=BANK_SWIFT)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
