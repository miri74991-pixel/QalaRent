import streamlit as st

st.set_page_config(page_title="Housing Affordability | QalaRent", page_icon="💰", layout="wide")
st.title("💰 Housing Affordability")
st.write("Estimate the share of monthly income used for housing-related costs.")

income = st.number_input("Monthly household income (KZT)", min_value=0, value=450000, step=10000)
rent = st.number_input("Monthly rent (KZT)", min_value=0, value=200000, step=5000)
utilities = st.number_input("Utilities (KZT)", min_value=0, value=25000, step=1000)
internet = st.number_input("Internet and other fixed housing costs (KZT)", min_value=0, value=7000, step=1000)
transport = st.number_input("Monthly transport budget (KZT)", min_value=0, value=15000, step=1000)

if st.button("Calculate affordability", type="primary"):
    total = rent + utilities + internet + transport
    st.divider()
    if income <= 0:
        st.error("Please enter a monthly income greater than zero.")
    else:
        share = total / income * 100
        remaining = income - total
        c1, c2, c3 = st.columns(3)
        c1.metric("Housing and transport costs", f"{total:,.0f} KZT")
        c2.metric("Share of income", f"{share:.1f}%")
        c3.metric("Income remaining", f"{remaining:,.0f} KZT")
        st.progress(min(share / 100, 1.0))
        if share <= 30:
            st.success("Lower cost burden under this prototype's illustrative thresholds.")
        elif share <= 50:
            st.warning("Moderate to high cost burden under this prototype's illustrative thresholds.")
        else:
            st.error("High cost burden under this prototype's illustrative thresholds.")
        st.caption(
            "The thresholds are illustrative, not an official affordability standard. "
            "This simple calculation does not include food, healthcare, debt, childcare, "
            "or other household expenses."
        )
