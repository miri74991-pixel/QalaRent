import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Data Notes | QalaRent", page_icon="📊", layout="wide")
st.title("📊 Data and Methodology Notes")

st.warning(
    "The current dataset is synthetic (fictional). It is included only to demonstrate "
    "how the application works. It must not be described as real Astana market data."
)

path = Path(__file__).resolve().parents[1] / "data" / "sample_apartments.csv"
df = pd.read_csv(path)

st.subheader("Sample dataset")
st.write(f"Rows: {len(df)}")
st.dataframe(df, use_container_width=True, hide_index=True)

st.subheader("Data required for a credible future model")
st.markdown("""
- Listing date and monthly asking rent.
- District and approximate geographic coordinates.
- Number of rooms and apartment area.
- Building year, floor, building type and condition.
- Furnishing and renovation information.
- Whether the listing is active, duplicated, or removed.
- A consistent source and permission to use the data.
- Infrastructure locations and pedestrian-network accessibility.
""")

st.subheader("Planned validation")
st.markdown("""
1. Check duplicates, missing values, and implausible records.
2. Separate asking prices from confirmed rental contract prices.
3. Compare a simple baseline with machine-learning models.
4. Test on later listings to assess performance on unseen time periods.
5. Report MAE and error ranges, including limitations by district and apartment type.
""")
