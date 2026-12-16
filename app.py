import streamlit as st
st.set_page_config(page_title="Uptake | Hawaiian-made. Closed-loop. Premium.",page_icon="🌱",layout="wide")
st.markdown("""<style>
.stApp{background:#f6f1e7;color:#173c30} [data-testid="stHeader"]{background:transparent} .block-container{max-width:1100px;padding-top:2rem} h1,h2,h3{color:#173c30!important} .hero{background:linear-gradient(120deg,#123a2b,#32634a);color:#fff;padding:clamp(24px,6vw,70px);border-radius:24px;margin:12px 0 24px} .hero h1{color:#fff!important;font-size:clamp(36px,7vw,76px);line-height:1.02;margin:12px 0} .hero p{color:#e3ebd9;font-size:19px;max-width:600px} .eyebrow{font-weight:800;letter-spacing:3px;color:#d0ed8a} .product{background:#fff;border-radius:18px;padding:20px;box-shadow:0 8px 24px #173c3010;min-height:190px;border:1px solid #e5ddce} .product .art{font-size:44px} .product h3{margin:6px 0} .stButton>button,.stFormSubmitButton>button{border-radius:12px;background:#20553d;color:white;border:0;font-weight:700;min-height:44px} .stTabs [data-baseweb="tab-list"]{gap:8px;flex-wrap:wrap} .stTabs [data-baseweb="tab"]{font-weight:700} @media(max-width:600px){.block-container{padding:1rem}.hero{padding:24px}.product{min-height:0}}
</style>""",unsafe_allow_html=True)
st.markdown("**UPTAKE / TRADING COMPANY**  ·  WAIMĀNALO, HAWAIʻI")
st.markdown('<div class="hero"><div class="eyebrow">ROOTED IN HAWAIʻI · BUILT FOR TOMORROW</div><h1>Hawaiian-made.<br>Closed-loop.<br>Premium.</h1><p>Green waste in. Rich soil, real kiawe flavor and thriving gardens out. Discover the value of keeping resources on island.</p></div>',unsafe_allow_html=True)
st.caption("Interactive concept by ClearTide • Demonstration only. No payments or requests are transmitted.")
shop, wholesale, landscape, seo = st.tabs(["Shop","Wholesale","Edible Landscapes","SEO Growth Plan"])
products=[("Loyal Soil","Organic soil amendments","Bag • demo size",24,"🌱"),("Kila Kiawe","Sweeter Hawaiian mesquite for grilling and smoking","Pack • demo size",45,"🔥"),("Farm Pods","Ready-to-go garden bags","Approx. 40 lb / 3.5 ft",49,"🌿"),("Garden Beds","Custom beds for productive spaces","Starter configuration • demo",149,"🪴")]
with shop:
    st.header("Shop the island collection")
    st.write("Choose your products, build a basket and experience the proposed purchase flow.")
    search=st.text_input("Find a product",placeholder="Search soil, kiawe, garden…")
    total=0
    selected=[]
    for i,(name,desc,size,price,art) in enumerate(products):
        if search and search.lower() not in (name+" "+desc).lower(): continue
        st.markdown(f'<div class="product"><div class="art">{art}</div><h3>{name}</h3><p>{desc}</p><small>{size}</small><h3>From ${price} <small>· demo pricing</small></h3></div>',unsafe_allow_html=True)
        qty=st.number_input("Quantity",min_value=0,max_value=100,value=0,key=f"qty{i}")
        if qty: selected.append((name,qty,price*qty))
    total=sum(x[2] for x in selected)
    st.subheader("Your basket")
    for name,qty,subtotal in selected: st.write(f"{qty} × {name} — ${subtotal:,.2f}")
    st.metric("Demo subtotal",f"${total:,.2f}")
    if st.button("Checkout · demo",disabled=not selected,use_container_width=True): st.success(f"Demo checkout ready: ${total:,.2f}. No payment collected.")
    st.link_button("Visit existing Uptake website","https://uptakeco.com",use_container_width=True)
    st.subheader("Marketplace expansion")
    st.write("Etsy and eBay listing concepts: kiawe grilling packs, gift bundles and repeat-purchase supplies. Seller approval, eligibility, shipping and inventory integration required.")
with wholesale:
    st.header("Built for businesses")
    st.write("Bulk supply for landscapers, growers, retailers and hospitality teams.")
    with st.form("bulk"):
        p=st.selectbox("Product",[x[0] for x in products])
        q=st.number_input("Requested quantity",min_value=1,value=10)
        island=st.selectbox("Island",["Oʻahu","Maui","Hawaiʻi","Kauaʻi","Other"])
        delivery=st.radio("Fulfillment",["Pickup","Delivery"])
        contact=st.text_input("Contact (use example details)")
        send=st.form_submit_button("Preview wholesale quote request")
    if send: st.success(f"Demo request: {q} × {p} · {island} · {delivery}. No message sent.")
with landscape:
    st.header("Grow food where you live")
    st.write("Edible landscaping and food-forest installations for Oʻahu. Turn outdoor space into a productive garden.")
    with st.form("consult"):
        space=st.selectbox("Space",["Residential yard","Commercial property","Community garden"])
        goals=st.text_area("What would you like to grow? (demo details)")
        contact2=st.text_input("Contact (example only)")
        submit=st.form_submit_button("Preview consultation request")
    if submit: st.success(f"Demo consultation prepared for {space}. No message sent.")
with seo:
    st.header("A storefront that can be found")
    st.caption("Proposed audit and strategy, not a measured performance audit. No ranking guarantees.")
    st.table({"Area":["Titles & descriptions","Local keywords","Pricing & purchase","Wholesale","Mobile speed","Google Business Profile","Reviews"],"Current site / audit focus":["Review Wix metadata","Check location targeting","Verify product purchase paths","Improve discoverability","Benchmark on mobile","Verify profile","Audit review coverage"],"Proposed rebuild":["Unique product metadata","Oʻahu & Hawaiʻi landing pages","Visible price and checkout","Dedicated quote funnel","Optimize assets and measure","Complete and maintain profile","Request authentic reviews"]})
    st.subheader("Keyword opportunity")
    st.caption("Synthetic monthly search volumes, illustrative only; not measured demand.")
    for kw,v in [("kiawe wood Hawaii",320),("organic soil Oahu",260),("edible landscaping Oahu",180),("garden beds Honolulu",140),("wholesale soil Hawaii",90)]:
        st.write(f"**{kw}** · {v} (demo)")
        st.progress(v/320)
    st.subheader("90-day roadmap")
    for title,body in [("Month 1 · Foundation","Rebuild, Google Business Profile, Search Console and measurement."),("Month 2 · Discovery","Product and local landing pages, review workflow and content."),("Month 3 · Expansion","Wholesale content, relevant links and marketplace listing pilots.")]:
        st.markdown(f"**{title}**")
        st.write(body)
    st.info("Production SEO requires a crawlable storefront on the main domain, not this Streamlit concept. Results depend on competition, execution and demand.")
st.divider()
st.markdown("**Uptake Trading Company** · 41-530 Waikupanaha St, Waimanalo, HI 96795 · [(808) 859-4473](tel:+18088594473)")
st.caption("Biosocks Hawaii • Hawaiian Hydroseed • Concept by ClearTide")
