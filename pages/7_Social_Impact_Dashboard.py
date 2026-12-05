import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Social Impact | QalaRent",
    page_icon="🏘️",
    layout="wide"
)

st.title("🏘️ Social Impact Dashboard")
st.caption(
    "An illustrative tool for exploring rental affordability "
    "in Astana, Kazakhstan."
)

st.info(
    "This page uses example values. It does not represent official "
    "statistics or verified rental-market data. You can experiment "
    "with fictional numbers instead of entering personal information."
)

# Introduction
st.subheader("Why rental affordability matters")

st.write(
    "Rent affordability is important for students, young professionals, "
    "families and people moving to Astana. This dashboard explores how "
    "monthly housing costs can affect different household budgets."
)

# User inputs
st.divider()
st.subheader("1. Explore a household budget")

col1, col2 = st.columns(2)

with col1:
    household_type = st.selectbox(
        "Household group",
        [
            "Student",
            "Young professional",
            "Family",
            "Newcomer to Astana",
            "Other"
        ]
    )

    monthly_income = st.number_input(
        "Monthly household income (KZT)",
        min_value=0,
        max_value=100000000,
        value=250000,
        step=10000
    )

with col2:
    monthly_rent = st.number_input(
        "Monthly rent (KZT)",
        min_value=0,
        max_value=100000000,
        value=120000,
        step=10000
    )

    monthly_utilities = st.number_input(
        "Utilities and other housing costs (KZT)",
        min_value=0,
        max_value=10000000,
        value=20000,
        step=5000
    )

monthly_housing_cost = monthly_rent + monthly_utilities

st.divider()
st.subheader("2. Affordability results")

if monthly_income > 0:
    rent_share = monthly_rent / monthly_income * 100
    total_share = monthly_housing_cost / monthly_income * 100
    remaining_income = monthly_income - monthly_housing_cost

    metric1, metric2, metric3 = st.columns(3)

    metric1.metric(
        "Rent / income",
        f"{rent_share:.1f}%"
    )

    metric2.metric(
        "Total housing costs / income",
        f"{total_share:.1f}%"
    )

    metric3.metric(
        "Income remaining",
        f"{remaining_income:,.0f} KZT"
    )

    st.write("### Illustrative affordability indicator")

    if total_share <= 30:
        st.success(
            "Lower housing-cost burden in this example "
            "(30% or less of income)."
        )
    elif total_share <= 40:
        st.warning(
            "Moderate housing-cost burden in this example "
            "(more than 30%, up to 40%)."
        )
    else:
        st.error(
            "High housing-cost burden in this example "
            "(more than 40% of income)."
        )

    st.progress(min(total_share / 100, 1.0))

    st.caption(
        "The 30% and 40% bands are simplified demonstration thresholds, "
        "not official Kazakhstan standards or financial advice."
    )

    if remaining_income < 0:
        st.write(
            "In this example, housing costs are higher than the "
            "monthly household income."
        )

else:
    st.warning(
        "Enter a monthly income greater than zero to calculate affordability."
    )

# Household group examples
st.divider()
st.subheader("3. Example household scenarios")

scenario_data = pd.DataFrame({
    "Household group": [
        "Student",
        "Young professional",
        "Family",
        "Newcomer to Astana"
    ],
    "Example income (KZT)": [
        180000,
        300000,
        500000,
        250000
    ],
    "Example rent (KZT)": [
        90000,
        130000,
        200000,
        120000
    ]
})

scenario_data["Rent share (%)"] = (
    scenario_data["Example rent (KZT)"]
    / scenario_data["Example income (KZT)"] * 100
).round(1)

st.dataframe(
    scenario_data,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "All scenario values are fictional and are included only "
    "to demonstrate how the calculator works."
)

st.bar_chart(
    scenario_data.set_index("Household group")["Rent share (%)"]
)

# Methodology
st.divider()
st.subheader("4. Methodology")

st.write(
    "**Rent share** = Monthly rent ÷ Monthly household income × 100"
)

st.write(
    "**Total housing-cost share** = "
    "(Monthly rent + Utilities and other housing costs) "
    "÷ Monthly household income × 100"
)

st.write(
    "**Remaining income** = Monthly household income − "
    "Total monthly housing costs"
)

st.markdown("""
**How QalaRent can create social value:**

- Help residents understand the relationship between rent and income.
- Support students and newcomers when exploring housing options.
- Make housing-cost comparisons easier to understand.
- Highlight why location, transport and nearby services matter.
- Provide a foundation for future research using verified local data.
""")

st.info(
    "Future development: connect this dashboard to verified rental "
    "listings and reliable household-income statistics for Astana."
)