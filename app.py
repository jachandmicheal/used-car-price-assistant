import io
import os
from datetime import date

import pandas as pd
import streamlit as st

from data_utils import load_and_validate
from price_logic import find_comparables, median_price
from verdict_logic import get_verdict
from ai_helper import build_prompt, ask_groq

st.set_page_config(page_title="Used Car Price Insight Assistant", page_icon="🚗")
st.title("Used Car Price Insight Assistant")
st.caption("Check whether a used car's asking price is fair compared with similar cars.")
st.warning("This is an estimate, not a valuation. The data does not show the car's condition.")


def get_api_key():
    """Read the Groq key from Streamlit secrets (online) or .env / environment (laptop)."""
    try:
        return st.secrets["GROQ_API_KEY"]
    except Exception:
        return os.getenv("GROQ_API_KEY")


# ---------- 1. Load the data ----------
st.header("1. Load the car data")
uploaded = st.file_uploader("Upload a CSV file", type=["csv"])
use_sample = st.checkbox("Use the sample dataset (data/used_cars.csv)", value=True)

source = None
if uploaded is not None:
    source = io.BytesIO(uploaded.getvalue())
elif use_sample:
    source = "data/used_cars.csv"

if source is None:
    st.info("Upload a CSV file, or tick the sample checkbox, to begin.")
    st.stop()

df, error = load_and_validate(source)
if error:
    st.error(error)
    st.stop()

st.subheader("Data preview")
st.dataframe(df)

# ---------- 2. Pick a car ----------
st.header("2. Pick a car")
labels = [
    f"{row.car_id} - {row.brand} {row.model} ({row.year}, {row.km_driven} km)"
    for row in df.itertuples()
]
choice = st.selectbox("Car to check", labels)
car_id = choice.split(" - ")[0]
car = df[df["car_id"] == car_id].iloc[0]
asking_price = float(car["price_lakhs"])

# ---------- 3. Price check (pandas only) ----------
st.header("3. Price check")
comparables = find_comparables(df, car_id)
median = median_price(comparables)
verdict, percent = get_verdict(asking_price, comparables)

st.subheader("Comparable cars")
if comparables.empty:
    st.info("No comparable cars were found for this car.")
else:
    st.dataframe(comparables)

st.subheader("Verdict")
if verdict == "Not enough data":
    st.info(
        f"Not enough data: only {len(comparables)} comparable car(s) found. "
        "At least 3 are needed, so no verdict is given."
    )
else:
    summary = (
        f"**{verdict}**: asking price {asking_price} lakhs, "
        f"median of comparables {median} lakhs ({percent:+.1f}%)."
    )
    if verdict == "Fair":
        st.success(summary)
    elif verdict == "High":
        st.error(summary)
    else:
        st.info(summary)

st.subheader("Price position chart")
if not comparables.empty:
    chart_data = comparables[["car_id", "price_lakhs"]]
    selected_row = pd.DataFrame([{"car_id": car_id, "price_lakhs": asking_price}])
    chart_data = pd.concat([chart_data, selected_row]).sort_values("price_lakhs")
    st.bar_chart(chart_data.set_index("car_id"))
    st.caption(f"Bars show asking prices in lakhs. The selected car is {car_id}.")

# ---------- 4. AI explanation (Groq only explains, never calculates) ----------
st.header("4. AI explanation and checklist")
if verdict == "Not enough data":
    st.info("The AI explanation is skipped because there is not enough data.")
elif st.button("Get AI explanation"):
    api_key = get_api_key()
    if not api_key:
        st.error(
            "No Groq API key found. Add GROQ_API_KEY to .streamlit/secrets.toml "
            "on your laptop, or to App Secrets on Streamlit Cloud."
        )
    else:
        age = date.today().year - int(car["year"])
        prompt = build_prompt(verdict, asking_price, median, car["fuel"], age, comparables)
        with st.spinner("Asking the AI..."):
            text, ai_error = ask_groq(api_key, prompt)
        if ai_error:
            st.warning(ai_error)
        else:
            st.markdown(text)

st.caption(
    "Responsible AI: the verdict is calculated with pandas rules, and the AI only explains it. "
    "This is an estimate, not a valuation, and the data does not show the car's condition."
)