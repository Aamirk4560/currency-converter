import os

import streamlit as st
from dotenv import load_dotenv

from rates import RatesError, convert, fetch_rates

load_dotenv()

st.set_page_config(page_title="Currency Converter", page_icon="💱")
st.title("💱 Currency Converter")
st.write("Convert between currencies using current exchange rates.")

api_key = os.getenv("EXCHANGE_RATE_API_KEY")
if not api_key:
    st.error("EXCHANGE_RATE_API_KEY is not set. See the README for how to add it.")
    st.stop()


@st.cache_data(ttl=3600, show_spinner="Fetching exchange rates...")
def load_rates() -> dict[str, float]:
    return fetch_rates(api_key)


try:
    rates = load_rates()
except RatesError as error:
    st.error(str(error))
    st.stop()

currencies = sorted(rates)
amount = st.number_input("Amount", min_value=0.0, value=1.0, format="%.2f")
left, right = st.columns(2)
source = left.selectbox("From", currencies, index=currencies.index("USD"))
target = right.selectbox("To", currencies, index=currencies.index("EUR"))

result = convert(amount, source, target, rates)
st.metric(f"{amount:,.2f} {source} equals", f"{result:,.2f} {target}")
st.caption(f"1 {source} = {convert(1, source, target, rates):,.6g} {target}. Rates are cached for one hour.")
