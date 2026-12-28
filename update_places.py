with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

start = code.find('<div id="tab-places"')
end = code.find('<div id="tab-pay"')

new_places = """<div id="tab-places" class="tab-content">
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
    """

js_func = """function filterPlaces() { let q = document.getElementById('place-search').value.toLowerCase(); document.querySelectorAll('.place-item').forEach(el => { el.style.display = el.innerText.toLowerCase().includes(q) ? 'block' : 'none'; }); }
</script>"""

if start != -1 and end != -1:
    code = code[:start] + new_places + code[end:]
    code = code.replace("</script>", js_func)
    with open("app.py", "w", encoding="utf-8") as f:
        f.write(code)
    print("✅ All Sri Lanka Places Added!")
else:
    print("❌ Error finding tags")
