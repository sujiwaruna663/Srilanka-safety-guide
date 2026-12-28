from flask import Flask, render_template_string
app = Flask(__name__)
GUIDE_NAME = "Waruna"
WHATSAPP_NUMBER = "94767530693"
BANK_NAME = "Bank of Ceylon (BOC)"
BANK_ACCOUNT_NAME = "GWN Rathnayaka"
BANK_ACCOUNT_NO = "91260362"
BANK_BRANCH = "Teldeniya"
BANK_SWIFT = "BCEYLKLX"

HTML = '''<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sri Lanka Safe Guide 2027</title><style>
*{box-sizing:border-box}body{font-family:sans-serif;margin:0;background:#f1f5f9;color:#1e293b;padding-bottom:80px}
#ov{position:fixed;inset:0;background:linear-gradient(160deg,#451a03,#d97706);z-index:9999;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;text-align:center;padding:20px}
.lg{display:grid;grid-template-columns:1fr 1fr;gap:10px;width:100%;max-width:300px;margin-top:15px}
.lb{background:#fff;color:#78350f;border:none;padding:12px;border-radius:10px;font-weight:700;font-size:1rem}
header{background:linear-gradient(135deg,#78350f,#d97706);color:#fff;padding:14px;text-align:center}
.sb{display:flex;justify-content:space-between;background:#1e293b;color:#fff;padding:8px 12px;font-size:0.8rem}
.ct{max-width:600px;margin:12px auto;padding:0 12px}
.tc{display:none}.tc.act{display:block}
.cd{background:#fff;border-radius:14px;padding:15px;margin-bottom:12px;box-shadow:0 2px 6px rgba(0,0,0,0.1);border-left:5px solid #d97706}
.btn{display:block;width:100%;padding:12px;border:none;border-radius:10px;font-size:0.95rem;font-weight:bold;text-align:center;text-decoration:none;margin-top:8px}
.bw{background:#25D366;color:#fff}.bm{background:#3b82f6;color:#fff}.bs{background:#dc2626;color:#fff}.bd{background:#ef4444;color:#fff;padding:10px}
.bc{background:#f59e0b;color:#451a03;padding:6px 10px;border:none;border-radius:6px;font-weight:bold}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:8px}
input,select{width:100%;padding:10px;margin:6px 0;border:1px solid #cbd5e1;border-radius:8px}
.rb{background:#fef3c7;padding:10px;border-radius:8px;font-weight:bold;text-align:center;margin-top:8px;color:#92400e}
.br{display:flex;justify-content:space-between;align-items:center;background:#f8fafc;padding:10px;border-radius:8px;border:1px solid #e2e8f0;margin-bottom:8px}
.nav{position:fixed;bottom:0;left:0;right:0;background:#fff;display:flex;justify-content:space-around;padding:8px 0;box-shadow:0 -2px 8px rgba(0,0,0,0.1);z-index:1000}
.ni{background:none;border:none;color:#64748b;font-size:0.75rem;font-weight:600;display:flex;flex-direction:column;align-items:center}
.ni.act{color:#d97706}
</style></head><body><div id="ov"><div style="font-size:4rem">🙏</div><h2>Ayubowan!</h2><p>Sri Lanka Safe Guide 2027 - Waruna</p>
<div class="lg"><button class="lb" onclick="go('en')">🇬🇧 English</button><button class="lb" onclick="go('si')">🇱🇰 සිංහල</button></div></div>
<header><h1>🦁 Sri Lanka Safe Guide 2027</h1><p>Guide: {{ guide_name }}</p></header>
<div class="sb"><span id="gps">📍 GPS: Ready</span><span id="bat">🔋 Battery: --%</span></div>
<div class="ct">
<div id="t-home" class="tc act">
<div class="cd"><h2>👋 Ayubowan! Welcome</h2><p>I am <b>{{ guide_name }}</b>. Need safe transport, safari bookings, or emergency help?</p>
<a href="https://wa.me{{ whatsapp }}?text=Ayubowan%20Waruna!" class="btn bw" target="_blank">💬 Chat on WhatsApp</a></div>
<div class="cd" style="border-left-color:#10b981"><h2>🪵 Rathnayaka Wood Carving Showroom</h2><p>Sigiriya Road, Inamaluwa / Sigiriya</p>
<div class="g2"><a href="https://google.com" class="btn bm" target="_blank">🗺️ Maps</a>
<a href="https://wa.me{{ whatsapp }}?text=Visit%20Wood%20Carving" class="btn bw" target="_blank">🚗 Free Visit</a></div></div>
<div class="cd" style="border-left-color:#dc2626"><h2>🆘 Live GPS SOS</h2><button class="btn bs" onclick="sos()">🚨 Send SOS on WhatsApp</button></div>
</div>
<div id="t-places" class="tc">
<div class="cd"><h2>🏰 Sigiriya Lion Rock</h2><p>Best Time: 6:30 AM • Ticket: ~$35</p><a href="https://google.com" class="btn bm" target="_blank">📍 Google Maps</a></div>
<div class="cd"><h2>🐘 Minneriya Safari</h2><a href="https://wa.me{{ whatsapp }}?text=Book%20Safari%20Jeep" class="btn bw" target="_blank">🚙 Book Safari Jeep</a></div>
</div>
<div id="t-pay" class="tc">
<div class="cd" style="border-left-color:#0284c7"><h2>🏦 Direct Bank / Wise Payment</h2>
<div class="br"><div><small>Bank</small><br><b>{{ bank_name }}</b></div></div>
<div class="br"><div><small>Account Name</small><br><b id="cn">{{ bank_acc_name }}</b></div><button class="bc" onclick="cp('cn',this)">📋 Copy</button></div>
<div class="br"><div><small>Account Number</small><br><b id="ca">{{ bank_acc_no }}</b></div><button class="bc" onclick="cp('ca',this)">📋 Copy</button></div>
<div class="br"><div><small>Branch</small><br><b>{{ bank_branch }}</b></div></div>
<div class="br"><div><small>SWIFT Code</small><br><b id="cs">{{ bank_swift }}</b></div><button class="bc" onclick="cp('cs',this)">📋 Copy</button></div></div>
<div class="cd" style="border-left-color:#10b981"><h2>✅ Send Payment Receipt</h2>
<input type="text" id="pn" placeholder="Your Full Name"><input type="text" id="ps" placeholder="Service / Amount (e.g. Safari - $50)">
<button class="btn bw" onclick="payWa()">📲 Send Receipt via WhatsApp</button></div>
</div>
<div id="t-tools" class="tc">
<div class="cd"><h2>🛺 Tuk-Tuk Fare</h2><input type="number" id="km" placeholder="Distance (km)" oninput="tk()"><div class="rb" id="tkr">LKR 0</div></div>
<div class="cd"><h2>💱 USD to LKR</h2><input type="number" id="amt" placeholder="USD Amount" oninput="cc()"><div class="rb" id="ccr">LKR 0</div></div>
</div>
<div id="t-safety" class="tc"><div class="cd" style="border-left-color:#ef4444"><h2>🚨 Emergency Hotlines</h2>
<div class="g2"><a href="tel:1912" class="btn bd">👮 Tourist Police 1912</a><a href="tel:1990" class="btn bd">🚑 Ambulance 1990</a></div></div></div>
</div>
<nav class="nav">
<button class="ni act" onclick="tab('home',this)">🏠<br>Home</button>
<button class="ni" onclick="tab('places',this)">🗺️<br>Places</button>
<button class="ni" onclick="tab('pay',this)">💳<br>Pay</button>
<button class="ni" onclick="tab('tools',this)">🧮<br>Tools</button>
<button class="ni" onclick="tab('safety',this)">🚨<br>Safety</button>
</nav>
<script>
let lat=null,lon=null;
function go(l){document.getElementById("ov").style.display="none";}
function tab(n,e){document.querySelectorAll(".tc").forEach(x=>x.classList.remove("act"));document.querySelectorAll(".ni").forEach(x=>x.classList.remove("act"));document.getElementById("t-"+n).classList.add("act");e.classList.add("act");}
if("getBattery" in navigator){navigator.getBattery().then(b=>{document.getElementById("bat").innerText="🔋 "+Math.round(b.level*100)+"%";});}
if("geolocation" in navigator){navigator.geolocation.watchPosition(p=>{lat=p.coords.latitude.toFixed(5);lon=p.coords.longitude.toFixed(5);document.getElementById("gps").innerText="📍 "+lat+","+lon;});}
function sos(){let l=lat?"https://google.com"+lat+","+lon:"No GPS";window.open("https://wa.me{{ whatsapp }}?text="+encodeURIComponent("🚨 SOS HELP! GPS: "+l),"_blank");}
function tk(){let k=parseFloat(document.getElementById("km").value)||0;document.getElementById("tkr").innerText=k>0?"LKR "+Math.round(100+k*90):"LKR 0";}
function cc(){let a=parseFloat(document.getElementById("amt").value)||0;document.getElementById("ccr").innerText="LKR "+Math.round(a*300).toLocaleString();}
function cp(id,b){navigator.clipboard.writeText(document.getElementById(id).innerText).then(()=>{b.innerText="✅ Copied!";setTimeout(()=>b.innerText="📋 Copy",2000);});}
function payWa(){let n=document.getElementById("pn").value||"Guest";let s=document.getElementById("ps").value||"Booking";window.open("https://wa.me{{ whatsapp }}?text="+encodeURIComponent("✅ PAYMENT RECEIPT
To BOC (91260362)
Name: "+n+"
Details: "+s),"_blank");}
</script></body></html>'''
@app.route("/")
def home():
    return render_template_string(HTML, guide_name=GUIDE_NAME, whatsapp=WHATSAPP_NUMBER, bank_name=BANK_NAME, bank_acc_name=BANK_ACCOUNT_NAME, bank_acc_no=BANK_ACCOUNT_NO, bank_branch=BANK_BRANCH, bank_swift=BANK_SWIFT)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
