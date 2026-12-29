"""Historical reporting explorer. Run with streamlit run app.py."""
from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Monthly reporting", layout="wide")
st.title("Reported cases by region")
st.caption("Historical WHO classroom snapshot. Partial months and reporting corrections are retained.")
data = pd.read_csv(Path(__file__).with_name("monthly.csv"))
wide = data.pivot(index="month", columns="region", values="cases").sort_index()
regions = st.multiselect("WHO regions", list(wide), default=list(wide))
period = st.select_slider("Reporting months", options=list(wide.index),
                          value=(wide.index[0], wide.index[-1]))
if not regions:
    st.info("Select at least one region.")
else:
    view = wide.loc[period[0]:period[1], regions]
    st.metric("Reported cases", f"{int(view.sum().sum()):,}")
    st.line_chart(view)
    st.dataframe(view)
    st.download_button("Export filtered CSV", view.to_csv(), "monthly.csv", "text/csv")
