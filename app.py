import streamlit as st
from datetime import date, timedelta
from pathlib import Path

st.set_page_config(page_title="RentToys & Rent", page_icon="🧸", layout="wide")
ASSET = Path(__file__).parent / "assets"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'Poppins', sans-serif; }
.stApp { background: #f7f9fc; }
.hero { background: linear-gradient(110deg,#10284fdd,#174f8ddd), url(''); color:white;
        padding: 2.2rem 2.5rem; border-radius: 22px; }
.hero h1 { font-size: clamp(2rem,4vw,3.5rem); line-height:1.1; margin:0; }
.hero p { font-size:1.05rem; opacity:.94; }
.pill { display:inline-block; background:#fff2df; color:#b75a00; padding:5px 12px;
        border-radius:99px; font-size:.8rem; font-weight:700; }
.price { color:#1257b7; font-size:1.15rem; font-weight:800; }
.small-muted { color:#64748b; font-size:.85rem; }
div[data-testid="stMetric"] { background:white; border:1px solid #e7edf5; padding:14px; border-radius:14px; }
div.stButton > button { border-radius:12px; font-weight:700; }
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

PRODUCTS = [
    {"id":"toyset","name":"Premium Kids Toy Set","category":"Toys","rate":49,"image":"product_toy_set.jpg","rating":"4.9","desc":"Creative building blocks and pretend-play fun."},
    {"id":"stroller","name":"Baby Stroller","category":"Baby Gear","rate":99,"image":"product_stroller.jpg","rating":"4.7","desc":"Comfortable, foldable stroller for outings."},
    {"id":"bike","name":"Mountain Bike","category":"Bikes","rate":199,"image":"product_bike.jpg","rating":"4.8","desc":"Explore your neighbourhood on two wheels."},
    {"id":"camera","name":"DSLR Camera","category":"Electronics","rate":149,"image":"product_camera.jpg","rating":"4.8","desc":"Capture celebrations and special moments."},
    {"id":"speaker","name":"Bluetooth Speaker","category":"Electronics","rate":79,"image":"product_speaker.jpg","rating":"4.7","desc":"Portable sound for home and parties."},
    {"id":"boardgame","name":"Family Board Game","category":"Games","rate":69,"image":"product_boardgame.jpg","rating":"4.6","desc":"Screen-free fun for family game night."},
    {"id":"teddy","name":"Giant Teddy Bear","category":"Toys","rate":59,"image":"category_toys.jpg","rating":"4.8","desc":"A cuddly companion for a special day."},
    {"id":"party","name":"Party Decor Kit","category":"Party Supplies","rate":99,"image":"category_party.jpg","rating":"4.6","desc":"Make birthdays and celebrations colourful."},
    {"id":"basketball","name":"Basketball Kit","category":"Sports Gear","rate":79,"image":"category_sports.jpg","rating":"4.5","desc":"A fun pick-up game with friends."},
    {"id":"drill","name":"Cordless Drill","category":"Tools","rate":129,"image":"category_tools.jpg","rating":"4.7","desc":"A handy tool for small home projects."},
]
CATEGORIES = ["All","Toys","Baby Gear","Bikes","Electronics","Party Supplies","Sports Gear","Tools","Games"]
CATEGORY_IMAGES = {
    "Toys":"category_toys.jpg","Baby Gear":"category_baby_gear.jpg","Bikes":"category_bikes.jpg",
    "Electronics":"category_electronics.jpg","Party Supplies":"category_party.jpg",
    "Sports Gear":"category_sports.jpg","Tools":"category_tools.jpg","Games":"category_games.jpg"
}

if "cart" not in st.session_state: st.session_state.cart = {}
if "category" not in st.session_state: st.session_state.category = "All"

with st.sidebar:
    st.markdown("## 🧸 RentToys **& Rent**")
    st.caption("Rent smart. Live better.")
    st.markdown("---")
    st.markdown("### Find your rental")
    search = st.text_input("Search items", placeholder="Try camera, toys, bike...")
    st.session_state.category = st.selectbox("Category", CATEGORIES, index=CATEGORIES.index(st.session_state.category))
    days = st.number_input("Rental duration (days)", min_value=1, max_value=30, value=3)
    start_date = st.date_input("Start date", value=date.today() + timedelta(days=1), min_value=date.today())
    st.markdown("---")
    st.metric("Items in cart", sum(st.session_state.cart.values()))
    st.caption("Illustrative rental prices in INR. Final availability and delivery fees should be confirmed by the business.")

st.markdown('<div class="hero"><span class="pill">SMART RENTALS • LESS CLUTTER</span><h1>Rent Toys & More.<br><span style="color:#ffb44d">Online, Anytime!</span></h1><p>From toys to bikes, gadgets to party essentials — rent it, enjoy it, return it.</p><b>⚡ Quick booking　 🔒 Secure payments　 🚚 Doorstep delivery</b></div>', unsafe_allow_html=True)
st.write("")
m1,m2,m3 = st.columns(3)
m1.metric("Flexible rentals","1–30 days","Pick what suits you")
m2.metric("Starting from","₹49/day","Budget-friendly fun")
m3.metric("Convenience","Doorstep","Delivery & pickup options")

st.markdown("## ⭐ Explore rental categories")
cat_cols = st.columns(4)
for i, cat in enumerate(CATEGORIES[1:]):
    with cat_cols[i%4]:
        st.image(str(ASSET / CATEGORY_IMAGES[cat]), use_container_width=True)
        if st.button(cat, key=f"cat_{cat}", use_container_width=True):
            st.session_state.category = cat
            st.rerun()

st.markdown("## 🔥 Popular rentals")
filtered = PRODUCTS
if st.session_state.category != "All":
    filtered = [p for p in filtered if p["category"] == st.session_state.category]
if search:
    filtered = [p for p in filtered if search.lower() in (p["name"]+" "+p["category"]+" "+p["desc"]).lower()]
if not filtered:
    st.info("No matching rentals. Try another search or category.")
else:
    cols = st.columns(3)
    for i, p in enumerate(filtered):
        with cols[i%3]:
            with st.container(border=True):
                st.image(str(ASSET / p["image"]), use_container_width=True)
                st.markdown(f"**{p['name']}**")
                st.caption(f"{p['category']}  •  ⭐ {p['rating']}")
                st.markdown(f'<div class="price">₹{p["rate"]} / day</div>', unsafe_allow_html=True)
                st.caption(p["desc"])
                st.caption(f"Estimated {days}-day rental: **₹{p['rate']*days:,}**")
                if st.button("＋ Add to cart", key=f"add_{p['id']}", use_container_width=True):
                    st.session_state.cart[p["id"]] = st.session_state.cart.get(p["id"],0)+1
                    st.toast(f"{p['name']} added to cart")
                    st.rerun()

st.markdown("---")
st.markdown("## 🛒 Your rental cart")
if not st.session_state.cart:
    st.info("Your cart is empty — add something fun above!")
else:
    total = 0
    for pid, qty in list(st.session_state.cart.items()):
        p = next(x for x in PRODUCTS if x["id"] == pid)
        line = p["rate"] * days * qty
        total += line
        c1,c2,c3 = st.columns([5,1,2])
        c1.write(f"**{p['name']}**  ·  ₹{p['rate']}/day × {days} days")
        c2.write(f"× {qty}")
        c3.write(f"₹{line:,}")
        if st.button("Remove", key=f"remove_{pid}"):
            del st.session_state.cart[pid]
            st.rerun()
    st.markdown(f"### Estimated rental total: ₹{total:,}")
    st.caption("Taxes, refundable deposits, delivery and pickup charges (if applicable) are not included.")
    with st.form("booking_form"):
        st.markdown("### Request a booking")
        name = st.text_input("Your name")
        phone = st.text_input("Phone number")
        address = st.text_area("Delivery address")
        submitted = st.form_submit_button("Submit booking request", type="primary")
        if submitted:
            if not name.strip() or not phone.strip() or not address.strip():
                st.error("Please complete your name, phone number and delivery address.")
            else:
                st.success("Request captured in this demo. Connect a database / WhatsApp / payment gateway to receive real bookings.")
                st.write({"customer":name,"phone":phone,"address":address,"start_date":str(start_date),"days":int(days),"items":st.session_state.cart,"estimated_total_inr":total})

st.markdown("---")
st.markdown("## How it works")
steps = st.columns(4)
for col, num, title, desc in zip(steps, ["1","2","3","4"], ["Search","Choose dates","Get it delivered","Enjoy & return"], ["Find what you need","Select your rental period","We bring it to your doorstep","Return when you're done"]):
    with col:
        st.markdown(f"### {num}. {title}")
        st.caption(desc)

st.markdown("---")
a,b = st.columns([2,1])
with a:
    st.markdown("### Rent more. Waste less.")
    st.write("A flexible rental marketplace for toys, baby gear, electronics, sports equipment and celebration essentials. Try before you buy, save storage space, and make every occasion easier.")
with b:
    st.markdown("### Contact")
    st.write("📧 hello@renttoys.example")
    st.write("📞 +91 90000 00000")
    st.caption("Replace demo contact details before publishing.")

st.caption("© 2026 RentToys & Rent · Demo concept. Product rates, ratings and policies are sample values, not verified live offers.")
