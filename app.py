import streamlit as st
from chatbot1 import get_response
import pandas as pd
import random
import os

st.set_page_config(
    page_title="MAYA AI Support",
    page_icon="🤖"
)

st.title("🤖 MAYA AI Customer Support")
st.write("Welcome! Ask any question related to our services.")

user_input = st.text_input("Enter your question:")

if st.button("Send"):

    if user_input.strip() == "":
        st.warning("Please enter a question.")

    else:

        escalation_keywords = [
            "human",
            "agent",
            "executive",
            "manager",
            "complaint",
            "refund"
        ]

        if any(word in user_input.lower() for word in escalation_keywords):

            ticket_id = random.randint(1000, 9999)

            ticket = pd.DataFrame({
                "Name": ["Customer"],
                "Query": [user_input],
                "Ticket_ID": [ticket_id]
            })

            if os.path.exists("tickets.csv"):
                ticket.to_csv(
                    "tickets.csv",
                    mode="a",
                    header=False,
                    index=False
                )
            else:
                ticket.to_csv(
                    "tickets.csv",
                    index=False
                )

            st.error(
                f"Your request has been escalated to a human support executive.\n\nTicket ID: {ticket_id}"
            )

        else:

            response = get_response(user_input)
            st.success(response)