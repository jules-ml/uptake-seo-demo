import streamlit as st
import urllib.request
from urllib.parse import quote
from html import escape
import base64

st.set_page_config(page_title="Uptake Trading Co. | Shop Hawaiian-made goods",page_icon="🌿",layout="wide",initial_sidebar_state="collapsed")
st.markdown("""<style>
.stApp{background:#f7f4ed;color:#203b2c} [data-testid="stHeader"]{background:#f7f4ed} .block-container{max-width:1180px;padding-top:1.7rem;padding-bottom:3rem} h1,h2,h3{color:#203b2c!important;font-family:Georgia,serif!important;font-weight:600!important} p{line-height:1.55} .brand{font-family:Georgia,serif;font-size:42px;font-weight:bold;letter-spacing:-2px;color:#203b2c;line-height:1}.brand small{display:block;font:700 10px Arial;letter-spacing:4px;margin-top:6px}.eyebrow{font:700 11px Arial;letter-spacing:3px;color:#8b733c}.hero{position:relative;min-height:390px;border-radius:5px;overflow:hidden;display:flex;align-items:flex-end;background:#254a35 center/cover no-repeat;color:#fff;padding:clamp(25px,5vw,64px);margin:12px 0 0}.hero:before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#122d20e8,#122d2040)}.hero-copy{position:relative;max-width:640px}.hero h1{color:white!important;font-size:clamp(40px,6vw,76px);line-height:1.02;margin:12px 0}.hero p{color:#f5f1e4;font-size:18px;max-width:460px}.hero .eyebrow{color:#e6d6a5}.hero a,.buy{display:inline-block;background:#e7d6a4;color:#203b2c!important;padding:13px 22px;text-decoration:none!important;font-weight:800;border-radius:3px}.strip{background:#244b36;color:#f7f4ed;text-align:center;padding:12px;letter-spacing:1.8px;font:700 11px Arial;margin:10px 0 22px}.product-photo{height:clamp(210px,30vw,360px);background:#d9dfcb;border-radius:5px;overflow:hidden;position:relative}.product-photo img{width:100%;height:100%;object-fit:cover;display:block}.product-photo .fallback{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:linear-gradient(130deg,#2b533b,#a8ac80);color:#fff;font-family:Georgia;font-size:29px;text-align:center;padding:20px}.product-photo img{position:relative}.product-photo a{display:block;width:100%;height:100%;position:relative}.category{font:700 10px Arial;letter-spacing:2px;color:#8b733c;margin-top:14px}.product-name{font:600 26px Georgia;color:#203b2c;margin:5px 0}.price{font-size:19px;font-weight:700;color:#203b2c}.small{font-size:13px;color:#5d6e60}.stButton>button,.stLinkButton>a,.stFormSubmitButton>button{border-radius:3px!important;min-height:44px;font-weight:700!important}.stButton>button[kind="primary"]{background:#234b36!important;color:white!important;border:0!important}.stLinkButton>a{border-color:#234b36!important}.story{background:#e9e5d8;padding:30px;border-radius:5px}.footer{background:#203b2c;color:#f7f4ed;padding:30px;border-radius:5px;margin-top:20px}.footer a{color:#e7d6a4!important}.footer h3{color:white!important}.stRadio [role="radiogroup"]{gap:12px;flex-wrap:wrap}.stRadio label{font-weight:700}@media(max-width:640px){.block-container{padding:1rem}.hero{min-height:350px}.product-photo{height:260px}.brand{font-size:36px}}
</style>""",unsafe_allow_html=True)

BASE="https://static.wixstatic.com/media/"
# Source photos are the original Wix media identifiers published by Uptake.
IDS={"hero":"07bf40_1af3f90a987d42909bb0419090dd96bd~mv2.jpg","kiawe":"07bf40_8ebe0ea52dc14191aac31893bae8e81e~mv2.jpg","puck":"07bf40_0020ea5e52694d7fa7811781814def52~mv2.jpg","soil":"f640744f41e44f84acb6d3b3a5b3d842.jpg","pods":"07bf40_2f52b72ce1a34702b66fd65ff241624b~mv2.jpg","beds":"07bf40_c91f5523230e489584de90b733a20878~mv2.jpg","landscape":"07bf40_e5106a5014e24bae815c51fc7bdb8939~mv2.jpeg"}
@st.cache_data(ttl=3600,show_spinner=False)
def photo(key):
    raw=BASE+IDS[key]
    # Fetch on the Streamlit server so the browser need not access Wix.
    url=raw+"/v1/fit/w_1200,h_1000,q_82/"+IDS[key]
    for candidate in (url,raw):
        try:
            req=urllib.request.Request(candidate,headers={"User-Agent":"Mozilla/5.0"})
            with urllib.request.urlopen(req,timeout=3) as response:
                data=response.read(8_000_001)
                mime=response.headers.get_content_type()
                if mime.startswith("image/") and 1000<len(data)<=8_000_000:
                    return "data:"+mime+";base64,"+base64.b64encode(data).decode()
        except Exception:
            pass
    return raw

def media(key,name,url):
    src=photo(key)
    st.markdown(f'<div class="product-photo"><div class="fallback">{escape(name)}</div><a href="{escape(url,quote=True)}" target="_blank" rel="noopener"><img src="{escape(src,quote=True)}" alt="{escape(name,quote=True)}" onerror="this.style.display=\'none\'"></a></div>',unsafe_allow_html=True)

SITE="https://www.uptakeco.com"
SHOP=SITE+"/uptake-products-affiliates"
EMAIL="uptakeco@gmail.com"
def email(subject,body=""):
    return "mailto:"+EMAIL+"?subject="+quote(subject)+"&body="+quote(body)
products=[
 {"id":"kiawe","name":"Kila Kiawe","category":"Grill & smoke","desc":"Sweeter Hawaiian mesquite. Hand-selected and BBQ-ready.","price":45,"url":SITE+"/product-page/kila-kiawe"},
 {"id":"puck","name":"Kiawe Smoking Puck","category":"Grill & smoke","desc":"Bring island-grown smoke to cocktails, coffee and more.","price":30,"url":SITE+"/product-page/cocktails"},
 {"id":"soil","name":"Loyal Soil","category":"Garden & grow","desc":"Organic soil amendments. Ask about available sizes.","price":None,"url":SITE+"/products"},
 {"id":"pods","name":"Farm Pods","category":"Garden & grow","desc":"Ready-to-grow garden bags, approximately 40 lb and 3.5 ft.","price":None,"url":SITE+"/products"},
 {"id":"beds","name":"Custom Garden Beds","category":"Garden & grow","desc":"Built to order for your growing space.","price":None,"url":SITE+"/products"},
]
if "cart" not in st.session_state: st.session_state.cart={}
def add(pid):
    st.session_state.cart[pid]=st.session_state.cart.get(pid,0)+1
def remove(pid):
    if pid in st.session_state.cart:
        st.session_state.cart[pid]-=1
        if st.session_state.cart[pid]<=0: del st.session_state.cart[pid]
st.markdown('<div class="eyebrow">WAIMĀNALO · HAWAIʻI</div><div class="brand">uptake.<small>TRADING COMPANY</small></div>',unsafe_allow_html=True)
page=st.radio("Navigation",["Shop","Our story","Wholesale","Edible landscapes","Cart ("+str(sum(st.session_state.cart.values()))+")"],horizontal=True,label_visibility="collapsed",key="nav" if False else None)
if page=="Shop":
    hero=photo("hero")
    st.markdown(f'<div class="hero" style="background-image:url(&quot;{escape(hero,quote=True)}&quot;)"><div class="hero-copy"><div class="eyebrow">FROM THE LAND · FOR THE LAND</div><h1>Good things<br>grow here.</h1><p>Island-made goods for the grill, the garden and a better way to live.</p><a href="#collection">Shop the collection ↓</a></div></div>',unsafe_allow_html=True)
    st.markdown('<div class="strip">ISLAND MADE &nbsp; / &nbsp; RECLAIMED RESOURCES &nbsp; / &nbsp; ROOTED IN HAWAIʻI</div>',unsafe_allow_html=True)
    st.markdown('<div id="collection" class="eyebrow">THE UPTAKE COLLECTION</div>',unsafe_allow_html=True)
    st.header("Shop naturally.")
    category=st.radio("Filter collection",["All","Grill & smoke","Garden & grow"],horizontal=True,label_visibility="collapsed")
    visible=[p for p in products if category=="All" or p["category"]==category]
    for start in range(0,len(visible),2):
        cols=st.columns(2,gap="medium")
        for col,p in zip(cols,visible[start:start+2]):
            with col:
                media(p["id"],p["name"],p["url"])
                st.markdown(f'<div class="category">{p["category"].upper()}</div><div class="product-name">{p["name"]}</div><div class="small">{p["desc"]}</div><div class="price">{"$%.2f"%p["price"] if p["price"] is not None else "Request pricing"}</div>',unsafe_allow_html=True)
                if p["id"]=="kiawe": st.caption("Monthly subscription available · $40/month")
                if p["price"] is not None:
                    st.button("Add to demo bag",key="add"+p["id"],on_click=add,args=(p["id"],),type="primary",use_container_width=True)
                    st.link_button("Buy now · Uptake checkout",p["url"],use_container_width=True)
                else:
                    st.link_button("Request a quote",email("Uptake inquiry: "+p["name"]),use_container_width=True)
                    st.link_button("Product details",p["url"],use_container_width=True)
    st.divider()
    a,b=st.columns([1,1],gap="large")
    with a: media("landscape","Edible landscapes",SITE+"/foodforestabundance")
    with b:
        st.markdown('<div class="eyebrow">GROW A LITTLE GOOD</div>',unsafe_allow_html=True)
        st.header("Make your yard a food forest.")
        st.write("Discover edible landscape designs and gardens that bring abundance home.")
        st.link_button("Explore edible landscapes",SITE+"/foodforestabundance")
elif page.startswith("Cart"):
    st.header("Your shopping bag")
    if not st.session_state.cart: st.info("Your bag is empty. Explore the shop to add products.")
    total=0
    for p in products:
        qty=st.session_state.cart.get(p["id"],0)
        if not qty: continue
        total+=qty*p["price"]
        a,b=st.columns([3,1])
        a.write(f"**{p['name']}** · {qty} × ${p['price']:.2f}")
        b.button("Remove one",key="rm"+p["id"],on_click=remove,args=(p["id"],))
        st.link_button("Purchase on Uptake",p["url"])
    st.subheader(f"Demo subtotal: ${total:,.2f}")
    st.caption("This demo bag does not transfer items into Wix or collect payment. Use the product purchase links to place a real order.")
    if total: st.link_button("Continue to existing store",SHOP,type="primary",use_container_width=True)
elif page=="Our story":
    media("hero","Uptake Trading Company",SITE)
    st.header("Rooted in the islands.")
    st.write("Uptake transforms Hawaiian green waste into useful goods for cooking, growing and cultivating a more resilient local food system.")
    st.link_button("Discover Uptake",SITE)
elif page=="Wholesale":
    st.header("Wholesale & trade")
    st.write("Partner with Uptake for bulk soil, kiawe and garden products.")
    with st.form("wholesale"):
        product=st.selectbox("Product",[p["name"] for p in products])
        qty=st.text_input("Quantity / volume")
        island=st.text_input("Island / destination")
        fulfillment=st.selectbox("Fulfillment",["Pickup","Delivery"])
        submit=st.form_submit_button("Prepare inquiry",type="primary")
    if submit:
        st.link_button("Send inquiry by email",email("Wholesale inquiry",f"Product: {product}\nQuantity: {qty}\nDestination: {island}\nFulfillment: {fulfillment}"))
elif page=="Edible landscapes":
    media("landscape","Edible landscapes",SITE+"/foodforestabundance")
    st.header("Grow your own abundance.")
    st.write("Food forest designs for residential and community spaces.")
    st.link_button("Request a consultation",email("Edible landscape consultation"),type="primary")
    st.link_button("Explore the service",SITE+"/foodforestabundance")

st.markdown('<div class="footer"><h3>uptake.</h3><p>41-530 Waikupanaha St · Waimanalo, HI 96795<br><a href="tel:+18088594473">(808) 859-4473</a> · <a href="mailto:uptakeco@gmail.com">Email us</a></p><p><a href="https://www.uptakeco.com">Current store</a> · <a href="https://www.uptakeco.com/videos">Watch our videos</a></p></div>',unsafe_allow_html=True)
with st.expander("About this storefront concept · owner preview"):
    st.write("ClearTide storefront concept. Real retail prices link to existing Uptake checkout. Garden prices require a quote. Etsy/eBay channels, unified checkout, inventory sync and production SEO are not yet connected.")
    st.write("Production roadmap: unique product pages, structured product data, Google Merchant Center, local SEO, Search Console, approved marketplace listings and analytics. No ranking guarantees.")
