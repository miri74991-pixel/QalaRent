import streamlit as st
import pandas as pd
from utils.estimator import estimate_monthly_rent

st.set_page_config(page_title="Rental Estimator | QalaRent", page_icon="🧮", layout="wide")
st.title("🧮 Rental Price Estimator")
st.write("Enter apartment details to receive an illustrative monthly rent estimate.")

with st.form("rental_estimator"):
    left, right = st.columns(2)
    with left:
        district = st.selectbox(
            "District",
            ["Yesil", "Almaty", "Saryarka", "Baikonyr", "Nura", "Other / Not sure"],
        )
        rooms = st.selectbox("Number of rooms", [1, 2, 3, 4])
        area = st.slider("Apartment area (m²)", 20, 160, 50, 5)
        year = st.number_input("Building year", min_value=1950, max_value=2026, value=2018)
    with right:
        building_class = st.selectbox("Building class", ["Economy", "Comfort", "Business", "Premium"])
        renovation = st.selectbox("Renovation", ["Basic", "Good", "Designer"])
        furnished = st.checkbox("Furnished apartment")
        near_transport = st.checkbox("Public transport nearby", value=True)
        near_school = st.checkbox("School or kindergarten nearby")
        near_healthcare = st.checkbox("Clinic or hospital nearby")

    submitted = st.form_submit_button("Estimate rent", type="primary")

if submitted:
    estimate, low, high, explanation = estimate_monthly_rent(
        district=district,
        rooms=rooms,
        area=area,
        year=year,
        building_class=building_class,
        renovation=renovation,
        furnished=furnished,
        near_transport=near_transport,
        near_school=near_school,
        near_healthcare=near_healthcare,
    )
    st.divider()
    st.subheader("Your indicative result")
    a, b, c = st.columns(3)
    a.metric("Estimated monthly rent", f"{estimate:,.0f} KZT")
    b.metric("Lower illustrative bound", f"{low:,.0f} KZT")
    c.metric("Upper illustrative bound", f"{high:,.0f} KZT")
    st.markdown("#### What influenced this estimate?")
    st.write(explanation)
    st.warning(
        "Prototype limitation: these coefficients are manually chosen examples, "
        "not learned from verified rental transactions or a representative listing dataset. "
        "Do not use this estimate to make a real rental or financial decision."
    )
