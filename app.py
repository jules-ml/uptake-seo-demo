import streamlit as st

st.set_page_config(page_title="Uptake | Hawaiian-made. Closed-loop. Premium.", page_icon="🌱", layout="wide")

st.markdown("""
<style>
.stApp{background:#f4efe3;color:#173c30}
[data-testid="stHeader"]{background:transparent}
.block-container{max-width:1150px;padding-top:1.5rem}
h1,h2,h3{color:#173c30!important}
.hero{background:linear-gradient(120deg,#0e2f22,#1d4d36,#3f7d4e,#b8860b,#1d4d36);background-size:300% 300%;animation:flow 14s ease infinite;color:#fff;padding:clamp(28px,6vw,72px);border-radius:28px;margin:10px 0 18px;box-shadow:0 18px 40px #173c3026}
.hero h1{color:#fff!important;font-size:clamp(38px,7vw,78px);line-height:1.0;margin:14px 0}
.hero p{color:#e6efdb;font-size:19px;max-width:640px;line-height:1.55}
.eyebrow{font-weight:800;letter-spacing:3px;color:#cfe89a;font-size:13px}
.pill{display:inline-block;background:#ffffff22;border:1px solid #ffffff44;color:#fff;border-radius:999px;padding:6px 14px;margin:4px 6px 0 0;font-size:14px;font-weight:600}
.card{background:#fff;border-radius:20px;padding:22px;box-shadow:0 10px 28px #173c3014;border:1px solid #e7dfcf;height:100%}
.card .art{font-size:46px}
.card h3{margin:8px 0 4px}
.price{font-size:26px;font-weight:800;color:#20553d}
.tag{display:inline-block;background:#e9f2dc;color:#20553d;border-radius:999px;padding:3px 10px;font-size:12px;font-weight:800;letter-spacing:1px}
.quote{background:#fff;border-left:6px solid #7fae4c;border-radius:16px;padding:20px 22px;box-shadow:0 10px 28px #173c3012;margin-bottom:14px}
.quote p{font-size:17px;line-height:1.55;margin:6px 0}
.stars{color:#e0a100;font-size:18px;letter-spacing:2px}
.who{color:#5a6b60;font-weight:700;font-size:14px}
.stat{background:#173c30;color:#fff;border-radius:20px;padding:22px;text-align:center}
.stat .num{font-size:38px;font-weight:800;color:#cfe89a}
.stat .lbl{font-size:14px;color:#dfe9d4}
.step{background:#fff;border-radius:20px;padding:20px;border:1px solid #e7dfcf;text-align:center;height:100%}
.step .n{width:44px;height:44px;border-radius:50%;background:#20553d;color:#fff;font-weight:800;font-size:20px;line-height:44px;margin:0 auto 10px}
.stButton>button,.stFormSubmitButton>button{border-radius:12px;background:#20553d;color:white;border:0;font-weight:700;min-height:46px}
.stTabs [data-baseweb="tab-list"]{gap:8px;flex-wrap:wrap}
.stTabs [data-baseweb="tab"]{font-weight:800;font-size:16px}
.footer{background:#0e2f22;color:#dfe9d4;border-radius:24px;padding:28px;margin-top:26px}
.footer h3{color:#fff!important}
@keyframes flow{0%{background-position:0% 50%}50%{background-position:100% 50%}100%{background-position:0% 50%}}
@keyframes floaty{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
@keyframes marquee{from{transform:translateX(0)}to{transform:translateX(-50%)}}
.card,.quote,.step{transition:transform .25s ease,box-shadow .25s ease}
.card:hover,.quote:hover,.step:hover{transform:translateY(-6px) scale(1.015);box-shadow:0 22px 44px #173c3026}
.hero h1{text-shadow:0 4px 24px #00000055}
.pill{animation:floaty 3.5s ease-in-out infinite}
.ticker{overflow:hidden;background:#0e2f22;color:#cfe89a;border-radius:14px;padding:10px 0;font-weight:800;letter-spacing:2px;white-space:nowrap;margin:4px 0 16px}
.ticker span{display:inline-block;animation:marquee 22s linear infinite;padding-left:12px}
@media(max-width:600px){.block-container{padding:1rem}.hero{padding:26px}}
</style>
""", unsafe_allow_html=True)

st.markdown("**UPTAKE / TRADING COMPANY** · WAIMĀNALO, HAWAIʻI · (808) 859-4473")
st.markdown("""
<div class="hero">
<div class="eyebrow">ROOTED IN HAWAIʻI · BUILT FOR TOMORROW</div>
<h1>Hawaiian-made.<br>Closed-loop.<br>Premium.</h1>
<p>We turn Hawaiʻi's green waste into rich soil, real kiawe flavor, and gardens that feed families. Nothing wasted. Everything returned to the island.</p>
<span class="pill">🌱 Loyal Soil</span><span class="pill">🔥 Kila Kiawe</span><span class="pill">🌿 Farm Pods</span><span class="pill">🌴 Edible Landscapes</span>
</div>
""", unsafe_allow_html=True)
st.markdown('<div class="ticker"><span>🌱 LOYAL SOIL &nbsp;•&nbsp; 🔥 KILA KIAWE &nbsp;•&nbsp; 🌿 FARM PODS &nbsp;•&nbsp; 🌴 EDIBLE LANDSCAPES &nbsp;•&nbsp; ♻️ CLOSED-LOOP &nbsp;•&nbsp; 🏝️ HAWAIIAN-MADE &nbsp;•&nbsp; 🌱 LOYAL SOIL &nbsp;•&nbsp; 🔥 KILA KIAWE &nbsp;•&nbsp; 🌿 FARM PODS &nbsp;•&nbsp; 🌴 EDIBLE LANDSCAPES &nbsp;•&nbsp; ♻️ CLOSED-LOOP &nbsp;•&nbsp; 🏝️ HAWAIIAN-MADE &nbsp;•&nbsp;</span></div>', unsafe_allow_html=True)
st.caption("Interactive concept built for Uptake by ClearTide · Demo pricing and sample reviews shown — final site uses real prices and real customer reviews. No payments or messages are transmitted.")

c1, c2, c3, c4 = st.columns(4)
for col, num, lbl in [(c1, "100%", "Island-sourced material"), (c2, "4", "Product lines, one loop"), (c3, "0", "Green waste to landfill*"), (c4, "Oʻahu", "Grown, made & delivered")]:
    col.markdown(f'<div class="stat"><div class="num">{num}</div><div class="lbl">{lbl}</div></div>', unsafe_allow_html=True)
st.caption("*Demo stat — replaced with Uptake's real diversion numbers at launch.")

shop, wholesale, landscape, reviews, seo, contact = st.tabs(
    ["🛒 Shop", "🏢 Wholesale", "🌴 Edible Landscapes", "⭐ Reviews", "📈 SEO Growth Plan", "📞 Contact"])

products = [
    ("Loyal Soil", "BEST SELLER", "🌱", "Organic soil amendments blended from island green waste. Organic doesn't get thrown around lightly here — this is living soil for serious growers.", "Bag · demo size", 24),
    ("Kila Kiawe", "SIGNATURE", "🔥", "Kiawe wood from Hawaiʻi green waste — a slightly sweeter Hawaiian mesquite. The flavor mainland grills can't fake.", "Grilling pack · demo size", 45),
    ("Farm Pods", "READY TO GROW", "🌿", "Ready-to-go garden bags, ~40 lbs and 3.5 ft of growing space. Kale to sweet potato — just add water and sun.", "Single pod · ~40 lb", 49),
    ("Garden Beds", "CUSTOM BUILT", "🪴", "Custom beds built to order for your yard, lanai, or farm. Sized to your space, built to last in island weather.", "Starter configuration · demo", 149),
]

with shop:
    st.header("Shop the island collection")
    st.write("Real products, visible prices, one-tap ordering — everything the current site is missing.")
    search = st.text_input("Find a product", placeholder="Search soil, kiawe, garden…")
    selected = []
    cols = st.columns(2)
    for i, (name, tag, art, desc, size, price) in enumerate(products):
        if search and search.lower() not in (name + " " + desc).lower():
            continue
        with cols[i % 2]:
            st.markdown(f'<div class="card"><span class="tag">{tag}</span><div class="art">{art}</div><h3>{name}</h3><p>{desc}</p><small>{size}</small><div class="price">From ${price} <small>· demo pricing</small></div></div>', unsafe_allow_html=True)
            qty = st.number_input(f"Quantity — {name}", min_value=0, max_value=100, value=0, key=f"qty{i}")
            if qty:
                selected.append((name, qty, price * qty))
    total = sum(x[2] for x in selected)
    st.subheader("Your basket")
    if selected:
        for name, qty, subtotal in selected:
            st.write(f"**{qty} × {name}** — ${subtotal:,.2f}")
    else:
        st.write("Your basket is empty — add something above.")
    st.metric("Demo subtotal", f"${total:,.2f}")
    if st.button("Checkout · demo", disabled=not selected, use_container_width=True):
        st.success(f"Demo checkout ready: ${total:,.2f}. On the live site this takes payment and sends Uptake the order instantly.")
    st.info("**Marketplace expansion:** Etsy + eBay storefronts for kiawe grilling packs and gift bundles — mainland customers, island product, premium price.")

with wholesale:
    st.header("Wholesale & trade")
    st.write("Bulk soil, kiawe, and grow systems for landscapers, growers, retailers, restaurants, and hospitality. This page doesn't exist on the current site — wholesale is buried under 'Affiliates.' Here it's a front door.")
    w1, w2, w3 = st.columns(3)
    for col, t, d in [(w1, "🌱 Bulk Loyal Soil", "Yardage pricing for farms, landscapers, and nurseries."), (w2, "🔥 Restaurant Kiawe", "Steady supply for grills and smokers that want real island flavor."), (w3, "🌿 Retail Ready", "Bagged product with shelf-ready branding for garden centers.")]:
        col.markdown(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>', unsafe_allow_html=True)
    st.subheader("Request a wholesale quote")
    with st.form("bulk"):
        p = st.selectbox("Product", [x[0] for x in products])
        q = st.number_input("Requested quantity", min_value=1, value=10)
        island = st.selectbox("Island", ["Oʻahu", "Maui", "Hawaiʻi", "Kauaʻi", "Mainland / other"])
        delivery = st.radio("Fulfillment", ["Delivery", "Pickup in Waimānalo"])
        biz = st.text_input("Business name")
        contact_w = st.text_input("Email or phone")
        send = st.form_submit_button("Preview wholesale quote request")
    if send:
        st.success(f"Demo request captured: {q} × {p} · {island} · {delivery}. Live site emails this to Uptake and logs it in a lead dashboard — no quote request ever sits in a DM again.")

with landscape:
    st.header("Edible landscapes & food forests")
    st.write("Transform your yard into a food forest — a system of self-reliance that's easy and enjoyable. Design, install, and plants that actually produce in Hawaiʻi.")
    s1, s2, s3, s4 = st.columns(4)
    for col, n, t, d in [(s1, "1", "Walk the land", "We see your space, sun, and water."), (s2, "2", "Design", "A planting plan built around what your family eats."), (s3, "3", "Install", "Beds, soil, trees, and irrigation go in."), (s4, "4", "Harvest", "Food from your own yard, season after season.")]:
        col.markdown(f'<div class="step"><div class="n">{n}</div><h3>{t}</h3><p>{d}</p></div>', unsafe_allow_html=True)
    st.subheader("Book a consultation")
    with st.form("consult"):
        space = st.selectbox("Space", ["Residential yard", "Commercial property", "Community garden", "Farm / acreage"])
        area = st.text_input("Town / area on Oʻahu")
        goals = st.text_area("What would you like to grow?")
        contact_l = st.text_input("Email or phone")
        submit = st.form_submit_button("Preview consultation request")
    if submit:
        st.success(f"Demo consultation prepared for a {space.lower()}. Live site confirms by text/email and puts it on Uptake's calendar.")

with reviews:
    st.header("What island customers say")
    st.caption("Sample reviews for layout only — launch version pulls real Google reviews automatically, and every order triggers a review request.")
    testimonials = [
        ("★★★★★", "The Loyal Soil changed my garden in one season. Tomatoes I'd given up on are producing like crazy. You can tell this isn't mainland bagged dirt.", "Home gardener · Kailua"),
        ("★★★★★", "We switched our grill program to Kila Kiawe and guests ask about the flavor every single night. Sweeter, cleaner smoke than mesquite. Nothing else like it.", "Restaurant chef · Honolulu"),
        ("★★★★★", "Farm Pods got my kids growing their own food on our lanai. Forty pounds, zero setup, kale in weeks. Bought four more for my sister.", "Mom of three · Kāneʻohe"),
        ("★★★★★", "Uptake turned our dead side yard into a food forest — papaya, banana, herbs, the works. Professional crew, beautiful install, food on the table.", "Edible landscape client · Waimānalo"),
        ("★★★★★", "As a landscaper I need soil I can trust by the yard. Consistent quality, local supply, and they actually answer the phone. Rare combo.", "Landscaping contractor · Pearl City"),
    ]
    for stars, text, who in testimonials:
        st.markdown(f'<div class="quote"><div class="stars">{stars}</div><p>"{text}"</p><div class="who">— {who} · sample review</div></div>', unsafe_allow_html=True)
    st.subheader("The closed loop")
    l1, l2, l3, l4 = st.columns(4)
    for col, n, t, d in [(l1, "♻️", "Green waste in", "Storm debris, kiawe, and land-clearing residue that would've been burned or buried."), (l2, "🌱", "Soil & wood out", "Processed in Waimānalo into Loyal Soil and Kila Kiawe."), (l3, "🌿", "Gardens grow", "Farm Pods, beds, and food forests across Oʻahu."), (l4, "🍽️", "Island fed", "Food and flavor stay home. The loop closes.")]:
        col.markdown(f'<div class="step"><div style="font-size:36px">{n}</div><h3>{t}</h3><p>{d}</p></div>', unsafe_allow_html=True)

with seo:
    st.header("A storefront that can be found")
    st.write("Right now uptakeco.com is a Wix brochure: no prices, no buy buttons, wholesale hidden, typos in the copy, and a homepage title that ends in '- Garden.' Google can't rank what it can't read. Here's the fix.")
    st.table({
        "Area": ["Page titles", "Local keywords", "Prices & buying", "Wholesale", "Reviews", "Google Business Profile", "Mobile speed", "Copy quality"],
        "Current Wix site": ["'- Garden' suffix, generic", "No Oʻahu/Hawaiʻi targeting", "None — 'contact us direct'", "Buried under Affiliates", "None shown", "Not pushed from site", "Wix-heavy pages", "Typos throughout"],
        "New build": ["Unique title per product", "Landing pages per island + product", "Visible prices, cart, checkout", "Dedicated quote funnel", "Google reviews embedded + requested", "Claimed, complete, photo-rich", "Fast, mobile-first", "Premium brand voice"],
    })
    st.subheader("Keyword opportunity")
    st.caption("Synthetic monthly search volumes, illustrative only — real numbers come from Search Console + keyword tools in month one. No ranking guarantees, ever.")
    for kw, v in [("kiawe wood Hawaii", 320), ("organic soil Oahu", 260), ("edible landscaping Oahu", 180), ("garden beds Honolulu", 140), ("wholesale soil Hawaii", 90)]:
        st.write(f"**{kw}** · ~{v}/mo (demo)")
        st.progress(v / 320)
    st.subheader("90-day roadmap")
    r1, r2, r3 = st.columns(3)
    for col, t, d in [(r1, "Month 1 — Rebuild", "New site off Wix, product pages with prices, wholesale funnel, Google Business Profile, Search Console + analytics."), (r2, "Month 2 — Rank locally", "Island + product landing pages, review engine, photo-rich installs, Etsy/eBay storefronts live."), (r3, "Month 3 — Compound", "Wholesale content, chef/grower spotlights, local links, monthly report: calls, quotes, sales.")]:
        col.markdown(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>', unsafe_allow_html=True)

with contact:
    st.header("Talk to Uptake")
    k1, k2 = st.columns(2)
    with k1:
        st.markdown("""
<div class="card">
<h3>📍 The Yard</h3>
<p><b>Uptake Trading Company</b><br>41-530 Waikupanaha St<br>Waimanalo, HI 96795</p>
<p><b>📞 Phone:</b> (808) 859-4473<br><b>🌐 Web:</b> uptakeco.com</p>
<p><b>Hours:</b> Mon–Sat · call for pickup windows <i>(demo)</i></p>
<p>Sister pillars: <b>Biosocks Hawaii</b> · <b>Hawaiian Hydroseed</b></p>
</div>
""", unsafe_allow_html=True)
        st.link_button("Open in Google Maps", "https://www.google.com/maps/search/?api=1&query=41-530+Waikupanaha+St+Waimanalo+HI+96795", use_container_width=True)
        st.link_button("Call (808) 859-4473", "tel:+18088594473", use_container_width=True)
    with k2:
        st.subheader("Send a message")
        with st.form("contact_form"):
            name = st.text_input("Your name")
            reach = st.text_input("Email or phone")
            topic = st.selectbox("What's this about?", ["Buying product", "Wholesale", "Edible landscape", "Delivery question", "Something else"])
            msg = st.text_area("Message")
            sent = st.form_submit_button("Preview message")
        if sent:
            st.success("Demo message captured. Live site delivers this to Uptake's inbox + phone instantly.")
    st.subheader("Questions, answered")
    faqs = [
        ("Do you deliver?", "Oʻahu delivery on soil, pods, and beds; kiawe ships. Exact zones and fees set at launch — the point is customers see the answer before they have to call."),
        ("Can I buy online?", "That's the whole rebuild: visible prices, cart, checkout. Shippable products (kiawe packs, gift bundles) also go on Etsy and eBay."),
        ("Wholesale pricing?", "Volume tiers for landscapers, restaurants, and retailers via the Wholesale tab — quote back fast, no DM tag."),
        ("What areas do edible landscapes cover?", "Oʻahu installs, starting with a consultation and a walk of your land."),
    ]
    for q, a in faqs:
        with st.expander(q):
            st.write(a)

st.markdown("""
<div class="footer">
<h3>UPTAKE / TRADING COMPANY</h3>
<p>41-530 Waikupanaha St, Waimanalo, HI 96795 · (808) 859-4473 · uptakeco.com</p>
<p>Hawaiian-made. Closed-loop. Premium. — Concept demo by ClearTide. Demo pricing, sample reviews, no payments or messages transmitted.</p>
</div>
""", unsafe_allow_html=True)
