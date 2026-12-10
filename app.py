import streamlit as st
from google import genai

st.set_page_config(
    page_title="Ella's Divine Bridal Studio",
    page_icon="💄",
    layout="wide"
)

client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)


st.markdown("""
<style>
/* PREMIUM ELLA'S DIVINE THEME */

.stApp {
    background: #fbf7f2;
    color: #38252a;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* HEADINGS */
h1, h2, h3 {
    color: #64172f !important;
    font-family: Georgia, serif !important;
    letter-spacing: 0.3px;
}

h1 {
    font-size: 2.8rem !important;
}

h2 {
    border-bottom: 2px solid #c5a15b;
    padding-bottom: 10px;
}

/* NORMAL TEXT */
p, label, .stMarkdown {
    color: #49383b;
}

/* GOOGLE REVIEW BUTTON */
div[data-testid="stLinkButton"] a {
    background-color: #64172f !important;
    color: #ffffff !important;
    border: 2px solid #c5a15b !important;
}

div[data-testid="stLinkButton"] a span {
    color: #ffffff !important;
}
/* BUTTONS */
.stButton button {
    background: #741b37;
    color: #ffffff;
    border: 1px solid #c5a15b;
    border-radius: 25px;
    padding: 10px 24px;
    font-weight: 600;
}

.stButton button:hover {
    background: #4f1025;
    color: #ffffff;
    border: 1px solid #d8b76e;
}

/* WHATSAPP LINKS */
.stLinkButton a {
    background: #741b37 !important;
    color: white !important;
    border: 1px solid #c5a15b !important;
    border-radius: 25px !important;
    font-weight: bold !important;
}

/* INPUT FIELDS */
.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 10px;
    border-color: #c5a15b;
}

/* DIVIDERS */
hr {
    border-color: #d8c39c;
}

/* CAPTIONS */
.stCaption {
    color: #80646a;
}

/* PREMIUM HERO SECTION */

.premium-hero {
    background: linear-gradient(135deg, #4f1025, #811f3d, #3b1021);
    color: #fff8ed;
    padding: 65px 30px;
    border: 2px solid #c5a15b;
    border-radius: 18px;
    text-align: center;
    margin: 20px 0;
    box-shadow: 0 8px 25px rgba(60, 15, 30, 0.18);
}

.premium-hero .hero-eyebrow {
    color: #e3c98e;
    letter-spacing: 4px;
    font-size: 13px;
    font-weight: bold;
}

.premium-hero .hero-title {
    color: #f5dfad !important;
    font-size: 55px !important;
    margin: 20px 0 5px;
}

.premium-hero .hero-subtitle {
    color: #fff8ed;
    letter-spacing: 3px;
    font-size: 16px;
}

.premium-hero .hero-line {
    width: 100px;
    height: 2px;
    background: #d8b76e;
    margin: 25px auto;
}

.premium-hero .hero-tagline {
    color: #f5dfad !important;
    border: none;
    font-size: 25px;
}

.premium-hero .hero-description {
    color: #fff8ed;
    font-size: 16px;
    line-height: 1.8;
}

.premium-hero .hero-location {
    color: #e3c98e;
    letter-spacing: 3px;
    margin-top: 25px;
    font-size: 13px;
}

/* TOP HORIZONTAL NAVIGATION */
.top-nav {
    position: sticky;
    top: 0;
    z-index: 999;
    background: #4f1025;
    border: 1px solid #c5a15b;
    border-radius: 10px;
    padding: 14px 10px;
    margin: 10px 0 20px 0;
    display: flex;
    justify-content: center;
    gap: 22px;
    flex-wrap: wrap;
}

.top-nav a {
    color: #f5dfad !important;
    text-decoration: none !important;
    font-size: 13px;
    font-weight: bold;
    white-space: nowrap;
}

.top-nav a:hover {
    color: white !important;
    text-decoration: underline !important;
}
</style>
""", unsafe_allow_html=True)

# BRAND BANNER
st.markdown("""
<div class="top-nav">
    <a href="/">HOME</a>
    <a href="#reviews">⭐ REVIEWS</a>
    <a href="#gallery">GALLERY</a>
    <a href="#bridal-packages">BRIDAL PACKAGES</a>
    <a href="#muhurtham">MUHURTHAM</a>
    <a href="#guest-services">SERVICES</a>
    <a href="#booking">BOOKING</a>
    <a href="#ai-assistant">AI ASSISTANT</a>
    <a href="#contact">CONTACT</a>
</div>
""", unsafe_allow_html=True)
# PREMIUM HOMEPAGE HERO
st.markdown('<div id="home"></div>', unsafe_allow_html=True)

st.markdown("""
<div class="premium-hero">
<div class="hero-eyebrow">BEAUTY • BRIDAL • ACADEMY</div>
<h1 class="hero-title">ELLA'S DIVINE</h1>
<div class="hero-subtitle">BEAUTY & BRIDAL STUDIO | ACADEMY</div>
<div class="hero-line"></div>
<h2 class="hero-tagline">Your Beauty. Our Art. Your Special Moment.</h2>
<p class="hero-description">
Experience elegant bridal makeup, professional beauty
services and practical beauty training at Ella's Divine.
</p>
<div class="hero-location">VAITHISWARANKOVIL • TAMIL NADU</div>
</div>
""", unsafe_allow_html=True)


hero_col1, hero_col2 = st.columns(2)

with hero_col1:
    st.link_button(
        "💬 BOOK APPOINTMENT",
        "https://wa.me/918428909415?text=Hello%20Ella%27s%20Divine,%20I%20want%20to%20book%20an%20appointment.",
        use_container_width=True
    )

with hero_col2:
    st.link_button(
        "📍 VISIT OUR STUDIO",
        "https://share.google/9JXUSVzi2tXfncoiO",
        use_container_width=True
    )

st.divider()
# BRIDAL GALLERY
st.markdown('<div id="gallery"></div>', unsafe_allow_html=True)
from pathlib import Path

st.divider()
st.header("✨ Our Bridal Gallery")
st.caption("Beautiful bridal looks by Ella's Divine")

gallery_images = sorted(
    p for p in Path(".").iterdir()
    if p.is_file() and p.suffix.lower() in [".jpg", ".jpeg", ".png", ".webp"]
)

gallery_cols = st.columns(3)

for i, photo in enumerate(gallery_images):
    with gallery_cols[i % 3]:
        st.image(str(photo), use_container_width=True)

st.divider()

# BRIDAL PACKAGES
st.markdown('<div id="bridal-packages"></div>', unsafe_allow_html=True)
st.header("💄 Signature Bridal Packages")

st.image(
    "WhatsApp Image 2026-10-30 at 11.24.32 PM.jpeg",
    use_container_width=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("BASIC")
    st.title("₹6,000")

with col2:
    st.subheader("HD")
    st.title("₹8,000")

with col3:
    st.subheader("GLOSSY")
    st.title("₹10,000")

st.caption("All packages include Face Makeup, Eye Makeup, Hair Styling, Saree Draping and Saree Pre-Pleating.")

st.divider()
st.link_button(
    "💬 Book Now on WhatsApp",
    "https://wa.me/918428909415?text=Hello%20Ella%27s%20Divine,%20I%20want%20to%20book%20an%20appointment."
)

# MUHURTHAM PACKAGES
st.markdown('<div id="muhurtham"></div>', unsafe_allow_html=True)
st.header("👑 Muhurtham / Reception / Engagement")

st.image(
    "WhatsApp Image 2026-10-30 at 11.24.31 PM.jpeg",
    use_container_width=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("BASIC LEVEL")
    st.title("₹10,000")
    st.write("Very light & age-appropriate makeup")
    st.link_button(
    "💬 Book Now on WhatsApp",
    "https://wa.me/918428909415?text=Hello%20Ella%27s%20Divine,%20I%20want%20to%20book%20an%20appointment."
)

with col2:
    st.subheader("ADVANCED HD")
    st.title("₹15,000")
    st.write("Camera-friendly HD finish")

with col3:
    st.subheader("PREMIUM")
    st.title("₹20,000")
    st.write("Luxury glowing finish")

st.caption("Prices are per session.")

st.divider()

# GUEST SERVICES
st.markdown('<div id="guest-services"></div>', unsafe_allow_html=True)
st.header("🌸 Guest Packages")

guest_services = {
    "Face Makeup Only": "₹2,000",
    "Hair Styling Only": "₹1,500",
    "Saree Draping Only": "₹800",
    "Saree Pre-Pleating Only": "₹500",
    "Pre-Pleat with Fluffy Pleats": "₹700",
    "Face Makeup + Saree Draping": "₹3,500"
}

for service, price in guest_services.items():
    st.write(f"**{service}** — {price}")

st.divider()

# CUSTOMER REVIEWS
st.header("⭐ Customer Love & Reviews", anchor="reviews")
st.caption("Real experiences shared by our happy customers.")

reviews = [
    {
        "name": "Lakshmipriya",
        "review": "Thank you for making my day so special. Your hairdo was my favorite one, and the saree draping was beautiful."
    },
    {
        "name": "Bala Bala",
        "review": "The bridal makeup done for my sister was absolutely beautiful and elegant. We loved the final look."
    },
    {
        "name": "Aarthi Aarthi",
        "review": "Makeup is super, thanks sis!"
    },
    {
        "name": "Ezhil G",
        "review": "Absolutely loved the makeup. The look was elegant, flawless and beautifully done."
    },
    {
        "name": "Deepika Prabhas",
        "review": "Loved the hairdo and saree draping. Both were done beautifully and perfectly."
    },
    {
        "name": "Reshma",
        "review": "I had a wonderful experience. The result was more than expected."
    },
    {
        "name": "Gayathri Shankar",
        "review": "Took saree drape, makeup and hairdo service. Very neat work, friendly approach and on time."
    },
    {
        "name": "Anisha Inbaraj",
        "review": "She listens carefully to my preferences and works with great patience."
    }
]

review_cols = st.columns(2)

for i, item in enumerate(reviews):
    with review_cols[i % 2]:
        with st.container(border=True):
            st.subheader(item["name"])
            st.markdown("⭐ ⭐ ⭐ ⭐ ⭐")
            st.write(item["review"])

st.link_button(
    "⭐ Read All Google Reviews",
    "https://share.google/12RZ8zwUtzKq4JjDH",
    use_container_width=True
)

st.divider()

# BOOKING
st.header("📅 Book Your Appointment", anchor="booking")
st.link_button(
    "💬 Book Now on WhatsApp",
    "https://wa.me/918428909415?text=Hello%20Ella%27s%20Divine,%20I%20want%20to%20book%20an%20appointment."
)

name = st.text_input("Your Name")
phone = st.text_input("Your Phone Number")

service = st.selectbox(
    "Select Your Package",
    [
        "Basic Bridal - ₹6,000",
        "HD Bridal - ₹8,000",
        "Glossy Bridal - ₹10,000",
        "Muhurtham Basic - ₹10,000",
        "Muhurtham Advanced HD - ₹15,000",
        "Muhurtham Premium - ₹20,000",
        "Guest Services"
    ]
)

if st.button("Submit Booking Enquiry"):
    if name and phone:
        message = f"Hello Ella's Divine! My name is {name}. Phone: {phone}. I am interested in {service}."
        import urllib.parse
        whatsapp_url = "https://wa.me/918428909415?text=" + urllib.parse.quote(message)
        st.success("Your enquiry is ready!")
        st.link_button("Send Enquiry on WhatsApp", whatsapp_url)
    else:
        st.warning("Please enter your name and phone number.")

st.divider()
st.markdown('<div id="contact"></div>', unsafe_allow_html=True)
st.markdown("### 💗 Ella's Divine Beauty & Bridal Studio")
st.write("📍 Vaithiswarankovil")
st.write("📞 WhatsApp: +91 8428909415")
st.link_button(
    "📍 Find Our Studio – Google Maps",
    "https://share.google/9JXUSVzi2tXfncoiO"
)
st.write("📸 Instagram: @ellas_divine_bridal_studio")
st.subheader("⭐ Customer Reviews")

st.write("See what our customers say about Ella's Divine.")

st.link_button(
    "⭐ Read Our Google Reviews",
    "https://business.google.com/reviews",
    use_container_width=True
)

# ELLA'S DIVINE CHAT ASSISTANT

st.divider()
st.header("🤖 Ella's Divine AI Assistant", anchor="ai-assistant")
st.write("Ask me about Bridal Makeup, Packages, Prices and Booking!")
st.caption("தமிழ் அல்லது English-ல் கேள்வி கேட்கலாம்.")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for role, message in st.session_state.chat_history:
    with st.chat_message(role):
        st.write(message)

with st.form("ai_chat_form", clear_on_submit=True):
    user_question = st.text_input("Ask Ella's Divine...")
    send_question = st.form_submit_button("Send")

if send_question and user_question:
    st.session_state.chat_history.append(
        ("user", user_question)
    )

    try:
        conversation = "\n".join(
            [
                f"{role}: {message}"
                for role, message in st.session_state.chat_history[-10:]
            ]
        )

        prompt = f"""
You are the official AI assistant of Ella's Divine
Beauty & Bridal Studio & Academy in Vaithiswarankovil.

BUSINESS DETAILS:

Location: Vaithiswarankovil, Tamil Nadu
WhatsApp: +91 8428909415



BRIDAL PACKAGES:
Basic Bridal: ₹6,000
HD Bridal: ₹8,000
Glossy Bridal: ₹10,000

MUHURTHAM / RECEPTION / ENGAGEMENT:
Basic: ₹10,000
Advanced HD: ₹15,000
Premium: ₹20,000

GUEST SERVICES:
Face Makeup: ₹2,000
Hair Styling: ₹1,500
Saree Draping: ₹800
Saree Pre-Pleating: ₹500
Pre-Pleat with Fluffy Pleats: ₹700
Face Makeup + Saree Draping: ₹3,500

ACADEMY COURSES:

- Professional Makeup Classes
- Personal Grooming
- Skin Care
- Hair Care
- Side Draping
- Saree Draping
- Saree Box Folding
- Saree Pre-Pleating

SPECIAL FEATURES:
- Live Practical Demonstrations
- Portfolio Creation for Students

INSTRUCTIONS:
1. Reply in Tamil or English based on the customer's language.
2. Be friendly, polite and professional.
3. Answer questions about services and prices.
4. Never invent prices or booking availability.
5. For appointments, direct customers to WhatsApp.
6. Keep replies simple and helpful.

CONVERSATION:
{conversation}

Answer the latest customer question.
"""

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        answer = response.text or "Please contact us on WhatsApp."

    except Exception as e:
        answer = f"AI Assistant Error: {e}"

    st.session_state.chat_history.append(
        ("assistant", answer)
    )

    st.rerun()
    
# CUSTOMER BOOKING FORM

st.divider()
st.header("💍 Bridal Booking Enquiry")

with st.form("bridal_booking_form"):
    customer_name = st.text_input("Customer Name")
    customer_phone = st.text_input("WhatsApp Number")
    wedding_date = st.date_input("Wedding Date")

    makeup_package = st.selectbox(
        "Select Makeup Package",
        [
            "Basic - ₹6,000",
            "HD - ₹8,000",
            "Glossy - ₹10,000",
            "Muhurtham Basic - ₹10,000",
            "Muhurtham Advanced HD - ₹15,000",
            "Muhurtham Premium - ₹20,000"
        ]
    )

    submit_booking = st.form_submit_button("Submit Booking Enquiry")

    
    if submit_booking:
        if customer_name and customer_phone:

            import json
            import urllib.request
            import urllib.parse

            booking_data = {
                "name": customer_name,
                "phone": customer_phone,
                "date": str(wedding_date),
                "package": makeup_package
            }

            script_url = "https://script.google.com/macros/s/AKfycbxxwDkpqDUu4Rr4kSz4CIAxwfBuKLYA9KukR-irPAqpTHrQB8i7VAPRyVnIMu4Pc_G97w/exec"

            try:
                data = json.dumps(booking_data).encode("utf-8")

                request = urllib.request.Request(
                    script_url,
                    data=data,
                    headers={"Content-Type": "application/json"},
                    method="POST"
                )

                with urllib.request.urlopen(request, timeout=30) as response:
                    result = json.loads(response.read().decode("utf-8"))

                if result.get("status") == "success":
                    st.success("Booking saved successfully!")

                    message = (
                        f"Hello Ella's Divine! "
                        f"Name: {customer_name}, "
                        f"Phone: {customer_phone}, "
                        f"Date: {wedding_date}, "
                        f"Package: {makeup_package}"
                    )

                    whatsapp_url = (
                        "https://wa.me/918428909415?text="
                        + urllib.parse.quote(message)
                    )

                    st.link_button(
                        "Send Booking on WhatsApp",
                        whatsapp_url
                    )
                else:
                    st.error("Booking could not be saved.")

            except Exception as e:
                st.error(f"Database Error: {e}")

        else:
            st.warning("Please enter your name and phone number.")



