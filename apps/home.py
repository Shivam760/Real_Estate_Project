"""Homepage for the Gurgaon Real Estate application.
Place this file at apps/home.py and launch: streamlit run apps/home.py
"""
from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Home | Gurgaon Property Insights", page_icon="🏡", layout="wide", initial_sidebar_state="expanded")

# One shared theme preference for the entire multipage application.
if "site_dark_mode" not in st.session_state:
    st.session_state.site_dark_mode = True

is_dark = st.session_state.site_dark_mode
BG = "#101A16" if is_dark else "#F6F8F6"
PANEL = "#1B2922" if is_dark else "#FFFFFF"
TEXT = "#EDF5F0" if is_dark else "#173D32"
MUTED = "#ACBFB3" if is_dark else "#5D7065"
BORDER = "#34473B" if is_dark else "#DDE8DF"
ACCENT = "#75D7AA" if is_dark else "#267653"
SOFT = "#24392D" if is_dark else "#E9F4EC"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"], [data-testid="stApp"] {{font-family:'DM Sans',sans-serif;}}
[data-testid="stApp"], [data-testid="stMain"] {{background:{BG}; color:{TEXT};}}
[data-testid="stMainBlockContainer"] {{max-width:1160px; padding-top:2.4rem; padding-bottom:4rem;}}
[data-testid="stSidebar"] {{background:{PANEL}; border-right:1px solid {BORDER};}}
h1,h2,h3,p,[data-testid="stMarkdownContainer"] {{color:{TEXT};}}
[data-testid="stWidgetLabel"] p {{color:{TEXT}!important;}}
[data-testid="stHorizontalBlock"] {{align-items:stretch;}}
[data-testid="stButton"] button {{border-radius:12px; min-height:47px; font-weight:700; border:1px solid {BORDER};}}
[data-testid="stButton"] button[kind="primary"] {{background:#267653!important; color:#fff!important; border-color:#267653!important;}}
[data-testid="stButton"] button[kind="secondary"] {{background:{PANEL}!important; color:{TEXT}!important;}}
.hero {{border:1px solid {BORDER}; border-radius:25px; background:linear-gradient(120deg,{PANEL} 0%,{SOFT} 170%); padding:clamp(28px,5vw,60px); margin:18px 0 24px;}}
.eyebrow {{color:{ACCENT}; text-transform:uppercase; font-size:12px; font-weight:800; letter-spacing:2px; margin-bottom:18px;}}
.hero-title {{font-size:clamp(38px,5.3vw,67px); font-weight:800; line-height:1.08; letter-spacing:-2px; color:{TEXT}; max-width:850px; margin:0 0 18px;}}
.hero-title span {{color:{ACCENT};}}
.hero-copy {{color:{MUTED}; font-size:17px; line-height:1.75; max-width:730px; margin:0;}}
.section-kicker {{color:{ACCENT}; font-size:12px; font-weight:800; text-transform:uppercase; letter-spacing:1.7px; margin-top:38px;}}
.section-title {{color:{TEXT}; font-size:30px; font-weight:800; letter-spacing:-.8px; margin:7px 0 8px;}}
.section-desc {{color:{MUTED}; line-height:1.7; margin-bottom:18px;}}
.feature-card {{border:1px solid {BORDER}; background:{PANEL}; border-radius:18px; padding:25px 22px; min-height:213px; margin-bottom:12px;}}
.feature-icon {{font-size:29px; margin-bottom:14px;}}
.feature-title {{font-size:20px; font-weight:800; color:{TEXT}; margin-bottom:9px;}}
.feature-text {{color:{MUTED}; font-size:14px; line-height:1.7;}}
.process {{background:{PANEL}; border:1px solid {BORDER}; border-radius:17px; padding:20px 22px; margin-bottom:12px; min-height:150px;}}
.process-num {{color:{ACCENT}; font-size:13px; font-weight:800; letter-spacing:1px; margin-bottom:9px;}}
.process-title {{color:{TEXT}; font-size:16px; font-weight:800; margin-bottom:7px;}}
.process-copy {{color:{MUTED}; font-size:13px; line-height:1.6;}}
.footer-note {{color:{MUTED}; font-size:13px; margin-top:30px; border-top:1px solid {BORDER}; padding-top:20px;}}
@media(max-width:640px) {{.hero {{padding:28px 23px;}} .hero-title {{letter-spacing:-1px;}}}}
</style>
""", unsafe_allow_html=True)

# The global theme control sits below Streamlit's page navigation in the sidebar.
st.sidebar.divider()
st.sidebar.markdown("**Appearance**")
st.sidebar.toggle("🌙 Dark mode", key="site_dark_mode")

st.caption("🏡  GURGAON PROPERTY INSIGHTS")

st.markdown("""<div class="hero">
<div class="eyebrow">Real estate · Gurgaon</div>
<div class="hero-title">A smarter way to <span>explore real estate.</span></div>
<p class="hero-copy">Explore Gurgaon’s property market through data. Estimate property prices, uncover neighbourhood trends, and discover apartments that match what matters to you — all in one place.</p>
</div>""", unsafe_allow_html=True)

st.markdown('<div class="section-kicker">Explore the platform</div><div class="section-title">Everything you need to get started</div><p class="section-desc">Choose a tool below to turn property data into useful insights.</p>', unsafe_allow_html=True)

features = [
    ("📈", "Price predictor", "Estimate a property’s price using its location, area, rooms, furnishing, and other relevant characteristics.", "pages/price_predictor.py", "Open price predictor"),
    ("📊", "Market analytics", "Explore prices across sectors, compare property characteristics, and see market patterns through interactive charts and maps.", "pages/analysis_app.py", "Explore analytics"),
    ("📍", "Apartment recommendations", "Discover similar apartments and search around familiar landmarks using location, facilities, and property information.", "pages/recommend_appartments.py", "Find apartments"),
]

cols = st.columns(3, gap="medium")
for col, (icon, title, description, page, button_text) in zip(cols, features):
    with col:
        st.markdown(f'<div class="feature-card"><div class="feature-icon">{icon}</div><div class="feature-title">{title}</div><div class="feature-text">{description}</div></div>', unsafe_allow_html=True)
        if st.button(button_text, key=page, use_container_width=True, type="primary"):
            try:
                st.switch_page(page)
            except Exception:
                st.error(f"Could not open {page}. Make sure this homepage is saved as apps/home.py and the page file exists in apps/pages/.")

st.markdown('<div class="section-kicker">Behind the insights</div><div class="section-title">Built on real property data</div><p class="section-desc">The application brings together data preparation, machine learning, and interactive exploration to make property information easier to understand.</p>', unsafe_allow_html=True)

steps = [
    ("01 / COLLECT", "Property data", "Property listings gathered from real-estate sources, including 99acres."),
    ("02 / PREPARE", "Clean & enrich", "Data cleaning, missing-value handling, feature engineering, and property consolidation."),
    ("03 / MODEL", "Predict & recommend", "Regression models for price estimates and similarity-based apartment recommendations."),
    ("04 / EXPLORE", "Interactive insights", "Maps, charts, neighbourhood comparisons, and user-friendly Streamlit tools."),
]
step_cols = st.columns(4, gap="medium")
for col, (number, title, description) in zip(step_cols, steps):
    with col:
        st.markdown(f'<div class="process"><div class="process-num">{number}</div><div class="process-title">{title}</div><div class="process-copy">{description}</div></div>', unsafe_allow_html=True)

st.markdown('<div class="section-kicker">Why this platform?</div><div class="section-title">From listings to decisions</div>', unsafe_allow_html=True)
st.markdown("Instead of browsing raw listings alone, you can **compare market trends**, **estimate prices based on property features**, and **explore relevant apartment options** from a single interface. The goal is to support more informed exploration of Gurgaon’s housing market.")
st.info("Price estimates and recommendations are data-driven aids, not professional property valuations or guarantees. Verify current listings, prices, and availability independently.", icon="ℹ️")
st.markdown('<div class="footer-note">Gurgaon Property Insights · Built with Python, machine learning, and Streamlit</div>', unsafe_allow_html=True)
