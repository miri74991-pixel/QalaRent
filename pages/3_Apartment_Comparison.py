import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Apartment Comparison | QalaRent", page_icon="⚖️", layout="wide")
st.title("⚖️ Apartment Comparison")
st.write("Compare illustrative sample listings. These are fictional records for learning and testing.")

data_path = Path(__file__).resolve().parents[1] / "data" / "sample_apartments.csv"
df = pd.read_csv(data_path)

selected = st.multiselect(
    "Choose apartments to compare",
    options=df["listing_id"].tolist(),
    default=df["listing_id"].head(3).tolist(),
)
comparison = df[df["listing_id"].isin(selected)].copy()

if comparison.empty:
    st.info("Select at least one apartment.")
else:
    st.dataframe(comparison, use_container_width=True, hide_index=True)
    st.bar_chart(comparison.set_index("listing_id")["monthly_rent_kzt"])
    st.caption("All records and prices in this table are fictional demonstration data.")
