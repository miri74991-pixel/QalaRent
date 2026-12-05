import streamlit as st

st.set_page_config(
    page_title="Neighborhood Analysis | QalaRent",
    page_icon="🏙️",
    layout="wide"
)

st.title("🏙️ Neighborhood Analysis")
st.write(
    "Explore how accessible essential urban services are "
    "from a selected apartment location."
)

st.info(
    "This is an experimental accessibility assessment. "
    "Enter approximate distances manually. The score is "
    "illustrative and is not an official district ranking."
)

# Distance scoring

def accessibility_score(distance):
    if distance <= 0.5:
        return 100
    elif distance <= 1:
        return 85
    elif distance <= 2:
        return 65
    elif distance <= 5:
        return 35
    else:
        return 10


def score_label(score):
    if score >= 85:
        return "Very accessible"
    elif score >= 65:
        return "Accessible"
    elif score >= 35:
        return "Moderate accessibility"
    else:
        return "Limited accessibility"


st.subheader("Apartment location")

district = st.selectbox(
    "Select district",
    [
        "Yesil",
        "Almaty",
        "Saryarka",
        "Baikonyr",
        "Nura",
        "Other / Not sure"
    ]
)

st.write("Enter the approximate distance to each facility.")

with st.form("neighborhood_form"):

    col1, col2 = st.columns(2)

    with col1:
        school_distance = st.number_input(
            "🏫 Nearest school or kindergarten (km)",
            min_value=0.0,
            max_value=20.0,
            value=1.0,
            step=0.5
        )

        hospital_distance = st.number_input(
            "🏥 Nearest hospital or clinic (km)",
            min_value=0.0,
            max_value=20.0,
            value=1.5,
            step=0.5
        )

        transport_distance = st.number_input(
            "🚌 Nearest public transport stop (km)",
            min_value=0.0,
            max_value=20.0,
            value=0.5,
            step=0.5
        )

    with col2:
        park_distance = st.number_input(
            "🌳 Nearest park or green space (km)",
            min_value=0.0,
            max_value=20.0,
            value=1.0,
            step=0.5
        )

        shopping_distance = st.number_input(
            "🛒 Nearest grocery store (km)",
            min_value=0.0,
            max_value=20.0,
            value=0.5,
            step=0.5
        )

    submitted = st.form_submit_button(
        "Analyze neighborhood",
        type="primary",
        use_container_width=True
    )


if submitted:

    scores = {
        "Education": accessibility_score(school_distance),
        "Healthcare": accessibility_score(hospital_distance),
        "Public transport": accessibility_score(transport_distance),
        "Green spaces": accessibility_score(park_distance),
        "Shopping": accessibility_score(shopping_distance)
    }

    # Equal weights for the first prototype
    overall_score = round(
        sum(scores.values()) / len(scores)
    )

    st.divider()

    st.subheader("Neighborhood accessibility results")

    st.metric(
        "Illustrative accessibility score",
        f"{overall_score}/100"
    )

    st.write(
        f"**Selected district:** {district}"
    )

    st.write(
        f"**Overall assessment:** {score_label(overall_score)}"
    )

    st.subheader("Infrastructure indicators")

    for category, score in scores.items():

        col1, col2 = st.columns([3, 1])

        with col1:
            st.write(f"**{category}**")
            st.progress(score / 100)

        with col2:
            st.metric("Score", f"{score}/100")

    st.subheader("Accessibility insights")

    best_category = max(scores, key=scores.get)
    weakest_category = min(scores, key=scores.get)

    st.success(
        f"Strongest indicator: {best_category}."
    )

    st.warning(
        f"Area to investigate further: {weakest_category}."
    )

    st.caption(
        "The score uses manually entered distances and equal weights. "
        "It does not account for walking routes, road crossings, "
        "facility capacity, service quality, opening hours or actual "
        "public transport schedules. Results are illustrative only."
    )