import streamlit as st

st.set_page_config(
    page_title="QalaRent | Smart Housing",
    page_icon="🏠",
    layout="wide",
)

st.markdown("""
<style>
    .main-title {font-size: 2.8rem; font-weight: 800; letter-spacing: -1px;}
    .subtle {color: #64748b;}
    div[data-testid="stMetric"] {
        background: #f8fafc; border: 1px solid #e2e8f0;
        padding: 16px; border-radius: 14px;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🏠 QalaRent</div>', unsafe_allow_html=True)
st.markdown("### Smart Housing. Accessible City.")
st.write(
    "Understand rental prices, explore neighborhood accessibility, "
    "and plan your housing budget in Astana."
)

st.info(
    "**Welcome to the QalaRent MVP.** This is an early prototype. "
    "Its sample apartment data and initial estimates are illustrative, "
    "not verified market prices."
)

st.subheader("What would you like to do?")
c1, c2 = st.columns(2)
with c1:
    st.markdown("#### 🧮 Rental Price Estimator")
    st.write("Explore an indicative rent estimate based on apartment characteristics.")
    st.page_link("pages/1_Rental_Estimator.py", label="Open rental estimator")
with c2:
    st.markdown("#### 💰 Housing Affordability")
    st.write("Understand how rent and essential costs compare with monthly income.")
    st.page_link("pages/2_Housing_Affordability.py", label="Open affordability calculator")

c3, c4 = st.columns(2)
with c3:
    st.markdown("#### ⚖️ Apartment Comparison")
    st.write("Compare sample apartment options side by side.")
    st.page_link("pages/3_Apartment_Comparison.py", label="Compare apartments")
with c4:
    st.markdown("#### 📊 About the Data")
    st.write("Learn what the current sample dataset contains and what needs validation.")
    st.page_link("pages/4_Data_Notes.py", label="View data notes")

st.divider()
st.subheader("The idea behind QalaRent")
st.write(
    "QalaRent aims to make housing decisions more transparent by combining "
    "rental-price analysis, household affordability, and access to essential "
    "urban services. The long-term goal is to support both Astana residents "
    "and people moving to the capital."
)
st.caption("QalaRent MVP · Version 0.1 · English interface")
