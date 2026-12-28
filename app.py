from flask import Flask, render_template_string
app = Flask(__name__)
GUIDE_NAME = "Waruna"
WHATSAPP_NUMBER = "94767530693"
BANK_NAME = "Bank of Ceylon (BOC)"
BANK_ACCOUNT_NAME = "GWN Rathnayaka"
BANK_ACCOUNT_NO = "91260362"
BANK_BRANCH = "Teldeniya"
BANK_SWIFT = "BCEYLKLX"
HTML = """<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sri Lanka Safe Guide 2027 - {{ guide_name }}</title><style>
:root{--p:#d97706;--s:#1e293b;--a:#10b981;--d:#ef4444;--bg:#f1f5f9}
*{box-sizing:border-box}body{font-family:system-ui,sans-serif;margin:0;background:var(--bg);color:#1e293b;padding-bottom:75px}
#ov{position:fixed;inset:0;background:linear-gradient(160deg,#451a03,#92400e,#d97706);z-index:9999;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;text-align:center;padding:20px}
#ov.hide{display:none}
.av{width:130px;height:130px;border-radius:50%;border:4px solid #fbbf24;overflow:hidden;margin-bottom:10px;background:#fff;display:flex;align-items:center;justify-content:center;font-size:4rem}
.sel{width:100%;max-width:320px;padding:10px;border-radius:10px;border:2px solid #fbbf24;font-weight:bold;color:#78350f;margin-bottom:12px}
.lg{display:grid;grid-template-columns:1fr 1fr;gap:10px;width:100%;max-width:320px}
.lb{background:#fff;color:#78350f;border:none;padding:12px;border-radius:10px;font-weight:700;cursor:pointer}
header{background:linear-gradient(135deg,#78350f,#d97706);color:#fff;padding:14px;text-align:center;position:relative}
header h1{margin:0;font-size:1.35rem}header p{margin:4px 0 0;font-size:0.85rem}
.rl{position:absolute;top:12px;right:10px;background:rgba(255,255,255,0.2);border:1px solid #fff;color:#fff;padding:4px 8px;border-radius:6px;font-size:0.75rem}
.sb{display:flex;justify-content:space-between;background:#1e293b;color:#fff;padding:8px 12px;font-size:0.8rem}
.cb{background:#fef3c7;padding:8px;text-align:center;border-bottom:1px solid #fde68a}
.cb select{width:auto;padding:4px 8px;border-radius:6px;border:1px solid #d97706;font-weight:bold;color:#92400e}
.ct{max-width:600px;margin:12px auto;padding:0 12px}
.tc{display:none}.tc.act{display:block}
.cd{background:#fff;border-radius:14px;padding:15px;margin-bottom:12px;box-shadow:0 2px 6px rgba(0,0,0,0.06);border-left:5px solid var(--p)}
.cd h2{margin:0 0 8px;font-size:1.1rem;color:var(--s)}.cd p{margin:6px 0;font-size:0.9rem;line-height:1.4;color:#475569}
.btn{display:block;width:100%;padding:12px;border:none;border-radius:10px;font-size:0.95rem;font-weight:bold;text-align:center;text-decoration:none;cursor:pointer;margin-top:8px}
.bw{background:#25D366;color:#fff}.bv{background:var(--s);color:#fff}.bm{background:#3b82f6;color:#fff}.bs{background:#dc2626;color:#fff}
.bd{background:var(--d);color:#fff;padding:10px;font-size:0.85rem;margin-top:0}
.bc{background:#f59e0b;color:#451a03;padding:6px 10px;border:none;border-radius:6px;font-weight:bold;font-size:0.8rem}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:8px}
input,select{width:100%;padding:10px;margin:6px 0;border:1px solid #cbd5e1;border-radius:8px;font-size:0.95rem}
.rb{background:#fef3c7;padding:10px;border-radius:8px;font-weight:bold;text-align:center;margin-top:8px;color:#92400e}
.br{display:flex;justify-content:space-between;align-items:center;background:#f8fafc;padding:10px;border-radius:8px;border:1px solid #e2e8f0;margin-bottom:8px}
.bl{font-size:0.75rem;color:#64748b;display:block}.bval{font-size:0.95rem;font-weight:bold;color:#0f172a}
.bg{display:inline-block;background:#fef3c7;color:#b45309;padding:3px 8px;border-radius:6px;font-size:0.72rem;font-weight:bold;margin-bottom:6px}
.pi{display:flex;justify-content:space-between;align-items:center;padding:8px 0;border-bottom:1px solid #e2e8f0}
.nav{position:fixed;bottom:0;left:0;right:0;background:#fff;display:flex;justify-content:space-around;padding:8px 0;box-shadow:0 -2px 8px rgba(0,0,0,0.1);z-index:1000}
.ni{background:none;border:none;color:#64748b;font-size:0.72rem;font-weight:600;display:flex;flex-direction:column;align-items:center;gap:2px}
.ni.act{color:var(--p)}.nic{font-size:1.2rem}
</style></head><body>
<div id="ov"><div class="av">🙏</div><h2 id="st">Ayubowan!</h2>
<p id="ss">ආයුබෝවන්! සීගිරිය සංචාරක මාර්ගෝපදේශක 2027 වෙත සාදරයෙන් පිළිගනිමු.</p>
<select id="sc" class="sel" onchange="sync(this.value)">
<option value="Sigiriya">📍 Area: Sigiriya (සීගිරිය)</option>
<option value="Kandy">📍 Area: Kandy / Digana (මහනුවර)</option>
<option value="Dambulla">📍 Area: Dambulla (දඹුල්ල)</option>
<option value="Polonnaruwa">📍 Area: Polonnaruwa (පොළොන්නරුව)</option>
<option value="Ella">📍 Area: Ella (ඇල්ල)</option>
<option value="Galle">📍 Area: Galle (ගාල්ල)</option></select>
<div class="lg">
<button class="lb" onclick="this.parentElement.parentElement.style.display='none'">🇬🇧 English</button>
<button class="lb" onclick="this.parentElement.parentElement.style.display='none'">🇱🇰 සිංහල</button>
<button class="lb" onclick="this.parentElement.parentElement.style.display='none'">🇫🇷 Français</button>
<button class="lb" onclick="this.parentElement.parentElement.style.display='none'">🇩🇪 Deutsch</button></div></div>
<header><h1>🦁 Sri Lanka Safe Guide 2027</h1><p>Guide: {{ guide_name }} • <span id="hc">Sigiriya</span></p>
<button class="rl" onclick="document.getElementById('ov').classList.remove('hide')">🌐 Lang</button></header>
<div class="sb"><span id="gps">📍 GPS: Locating...</span><span id="bat">🔋 Battery: --%</span></div>
<div class="cb"><b>🗺️ Area:</b> <select id="mc" onchange="sync(this.value)">
<option value="Sigiriya">Sigiriya</option><option value="Kandy">Kandy / Digana</option>
<option value="Dambulla">Dambulla</option><option value="Polonnaruwa">Polonnaruwa</option>
<option value="Ella">Ella</option><option value="Galle">Galle</option></select></div>
<div class="ct"><div id="t-home" class="tc act"><div class="cd"><span class="bg">VERIFIED LOCAL GUIDE 2027</span>
<h2 id="wh">👋 Ayubowan! Welcome to Sigiriya</h2>
<p id="wd">I am <b>{{ guide_name }}</b>. Need safe transport, safari bookings, or emergency help? I am one tap away.</p>
<div id="tip" style="background:#fffbeb;border:1px solid #fcd34d;padding:8px;border-radius:8px;font-size:0.85rem;color:#92400e">💡 <b>Local Tip:</b> Climb Sigiriya Lion Rock early at 6:30 AM.</div>
<button class="btn bv" onclick="playW()">🔊 Listen to Audio Welcome</button>
<a id="wal" href="https://wa.me{{ whatsapp }}?text=Ayubowan%20{{ guide_name }}!" class="btn bw" target="_blank"><span id="wab">💬 Chat with {{ guide_name }} on WhatsApp</span></a></div>
<div class="cd" style="border-left-color:#10b981"><span class="bg" style="background:#d1fae5;color:#065f46">FEATURED ART & CRAFT</span>
<h2>🪵 Rathnayaka Wood Carving Showroom</h2><p>Authentic Sri Lankan masks, ebony elephants & handcrafted souvenirs.</p>
<p><b>📍 Location:</b> Sigiriya Road, Inamaluwa / Sigiriya</p><div class="g2">
<a href="https://google.com" class="btn bm" target="_blank">🗺️ Google Maps</a>
<a href="https://wa.me{{ whatsapp }}?text=Hi%20{{ guide_name }},%20visit%20Wood%20Carving" class="btn bw" target="_blank">🚗 Free Visit</a></div></div>
<div class="cd" style="border-left-color:#dc2626"><h2>🆘 Live GPS SOS Alert</h2><p>Send your exact live GPS coordinates to {{ guide_name }} via WhatsApp.</p>
<button class="btn bs" onclick="sos()">🚨 Send Live Location SOS</button></div></div>
<div id="t-places" class="tc">
<div class="cd"><h2>🏰 Sigiriya Lion Rock</h2><p><b>Best Time:</b> 6:30 AM • <b>Ticket:</b> ~$35 USD</p><a href="https://google.com" class="btn bm" target="_blank">📍 Google Maps</a></div>
<div class="cd"><h2>⛰️ Pidurangala Rock</h2><p><b>Best Time:</b> 5:30 AM • <b>Ticket:</b> ~LKR 1,000</p><a href="https://google.com" class="btn bm" target="_blank">📍 Google Maps</a></div>
<div class="cd"><h2>🛕 Temple of the Tooth (Kandy)</h2><p>Cover shoulders & knees, remove shoes.</p><a href="https://google.com" class="btn bm" target="_blank">📍 Google Maps</a></div>
<div class="cd"><h2>🐘 Minneriya Safari</h2><p><b>Best Time:</b> 2:30 PM – 6:00 PM</p><a href="https://wa.me{{ whatsapp }}?text=Book%20Safari%20Jeep" class="btn bw" target="_blank">🚙 Book Safari Jeep</a></div></div>
<div id="t-pay" class="tc"><div class="cd" style="border-left-color:#0284c7"><span class="bg" style="background:#e0f2fe;color:#0369a1">OFFICIAL BANK TRANSFER</span>
<h2>🏦 Direct Bank / Wise Payment</h2><p>Transfer directly to my official Sri Lankan bank account:</p>
<div class="br"><div><span class="bl">Bank Name</span><span class="bval">{{ bank_name }}</span></div></div>
<div class="br"><div><span class="bl">Account Holder Name</span><span class="bval" id="cn">{{ bank_acc_name }}</span></div><button class="bc" onclick="cp('cn',this)">📋 Copy</button></div>
<div class="br"><div><span class="bl">Account Number</span><span class="bval" id="ca">{{ bank_acc_no }}</span></div><button class="bc" onclick="cp('ca',this)">📋 Copy</button></div>
<div class="br"><div><span class="bl">Branch</span><span class="bval">{{ bank_branch }}</span></div></div>
<div class="br"><div><span class="bl">SWIFT Code (International / Wise)</span><span class="bval" id="cs">{{ bank_swift }}</span></div><button class="bc" onclick="cp('cs',this)">📋 Copy</button></div></div>
<div class="cd" style="border-left-color:#10b981"><h2>✅ Send Payment Receipt</h2><p>Enter details below and send receipt screenshot on WhatsApp:</p>
<input type="text" id="pn" placeholder="Your Full Name"><input type="text" id="ps" placeholder="Service / Amount (e.g. Safari - $50)">
<button class="btn bw" onclick="payWa()">📲 Send Receipt via WhatsApp</button></div></div>
<div id="t-tools" class="tc"><div class="cd"><h2>🛺 Tuk-Tuk Fare Estimator</h2><input type="number" id="km" placeholder="Distance in km" oninput="tk()"><div class="rb" id="tkr">Estimated Fare: LKR 0</div></div>
<div class="cd"><h2>💱 Currency Converter to LKR</h2><select id="cty" onchange="cc()"><option value="300">🇺🇸 USD ($1 ≈ 300 LKR)</option><option value="325">🇪🇺 EUR (€1 ≈ 325 LKR)</option><option value="380">🇬🇧 GBP (£1 ≈ 380 LKR)</option></select>
<input type="number" id="amt" placeholder="Enter amount" oninput="cc()"><div class="rb" id="ccr">Approx: LKR 0</div></div>
<div class="cd"><h2>🗣️ Sinhala Phrases</h2>
<div class="pi"><div><b>Ayubowan</b><br><small>Hello</small></div><button onclick="spk('Ayubowan')">🔊</button></div>
<div class="pi"><div><b>Bohoma Isthuthi</b><br><small>Thank you</small></div><button onclick="spk('Bohoma Isthuthi')">🔊</button></div></div></div>
<div id="t-safety" class="tc"><div class="cd" style="border-left-color:var(--d)"><h2>🚨 Emergency Hotlines</h2><div class="g2">
<a href="tel:1912" class="btn bd">👮 Tourist Police (1912)</a><a href="tel:1990" class="btn bd">🚑 Ambulance (1990)</a>
<a href="tel:119" class="btn bd">🚓 Police (119)</a><a href="tel:110" class="btn bd">🔥 Fire (110)</a></div></div></div></div>
<nav class="nav">
<button class="ni act" onclick="tab('home',this)"><span class="nic">🏠</span>Home</button>
<button class="ni" onclick="tab('places',this)"><span class="nic">🗺️</span>Places</button>
<button class="ni" onclick="tab('pay',this)"><span class="nic">💳</span>Pay</button>
<button class="ni" onclick="tab('tools',this)"><span class="nic">🧮</span>Tools</button>
<button class="ni" onclick="tab('safety',this)"><span class="nic">🚨</span>Safety</button></nav>
<script>
let lang="en",city="Sigiriya",lat=null,lon=null;
const cd={Sigiriya:{s:"සීගිරිය",t:"Climb Sigiriya early at 6:30 AM."},Kandy:{s:"මහනුවර",t:"Dress modestly at Temple of the Tooth."},Dambulla:{s:"දඹුල්ල",t:"Visit Cave Temple early."},Polonnaruwa:{s:"පොළොන්නරුව",t:"Rent a bicycle."},Ella:{s:"ඇල්ල",t:"Check train times."},Galle:{s:"ගාල්ල",t:"Walk Galle Fort at sunset."}};
function sync(c){city=c;document.getElementById("sc").value=c;document.getElementById("mc").value=c;document.getElementById("hc").innerText=c;const i=cd[c]||cd.Sigiriya;document.getElementById("st").innerText="🙏 Ayubowan! ("+c+")";document.getElementById("tip").innerHTML="💡 <b>"+c+" Tip:</b> "+i.t;upd();}
function upd(){document.getElementById("wh").innerText="👋 Ayubowan! Welcome to "+city;document.getElementById("wal").href="https://wa.me{{ whatsapp }}?text="+encodeURIComponent("Ayubowan {{ guide_name }}! I am in "+city);return "Ayubowan! Welcome to "+city+", Sri Lanka.";}
function go(l){lang=l;const v=upd();document.getElementById("ov").style.display="none";spk(v);}
function tab(n,e){document.querySelectorAll(".tc").forEach(x=>x.classList.remove("act"));document.querySelectorAll(".ni").forEach(x=>x.classList.remove("act"));document.getElementById("t-"+n).classList.add("act");e.classList.add("act");}
function playW(){spk(upd());}
function spk(t){if("speechSynthesis" in window){window.speechSynthesis.cancel();window.speechSynthesis.speak(new SpeechSynthesisUtterance(t));}}
if("getBattery" in navigator){navigator.getBattery().then(b=>{const u=()=>document.getElementById("bat").innerText="🔋 "+Math.round(b.level*100)+"%";u();b.addEventListener("levelchange",u);});}
if("geolocation" in navigator){navigator.geolocation.watchPosition(p=>{lat=p.coords.latitude.toFixed(5);lon=p.coords.longitude.toFixed(5);document.getElementById("gps").innerText="📍 "+lat+","+lon;});}
function sos(){let l=lat?"https://google.com"+lat+","+lon:"No GPS";window.open("https://wa.me{{ whatsapp }}?text="+encodeURIComponent("🚨 SOS HELP! Area: "+city+" GPS: "+l),"_blank");}
function tk(){const k=parseFloat(document.getElementById("km").value)||0;const m=k>0?Math.round(100+k*90):0;document.getElementById("tkr").innerText=k>0?"Fair Price: LKR "+m+" - "+(m+100):"Estimated Fare: LKR 0";}
function cc(){const r=parseFloat(document.getElementById("cty").value);const a=parseFloat(document.getElementById("amt").value)||0;document.getElementById("ccr").innerText="Approx: LKR "+Math.round(a*r).toLocaleString();}
function cp(id,b){navigator.clipboard.writeText(document.getElementById(id).innerText).then(()=>{const o=b.innerText;b.innerText="✅ Copied!";setTimeout(()=>b.innerText=o,2000);});}
function payWa(){const n=document.getElementById("pn").value||"Guest";const s=document.getElementById("ps").value||"Booking";const m="✅ PAYMENT RECEIPT\nHi {{ guide_name }},\nTransferred to BOC (91260362).\nName: "+n+"\nDetails: "+s+"\nArea: "+city;window.open("https://wa.me{{ whatsapp }}?text="+encodeURIComponent(m),"_blank");}
</script></body></html>"""

@app.route("/")
def home():
    return render_template_string(HTML, guide_name=GUIDE_NAME, whatsapp=WHATSAPP_NUMBER, bank_name=BANK_NAME, bank_acc_name=BANK_ACCOUNT_NAME, bank_acc_no=BANK_ACCOUNT_NO, bank_branch=BANK_BRANCH, bank_swift=BANK_SWIFT)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
