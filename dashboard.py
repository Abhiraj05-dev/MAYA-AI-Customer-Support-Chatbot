import streamlit as st
import pandas as pd

st.title("📊 MAYA Technologies Dashboard")

try:
    tickets = pd.read_csv("tickets.csv")

    st.metric(
        "Total Support Tickets",
        len(tickets)
    )

    st.dataframe(tickets)

except:
    st.warning("No tickets generated yet.")