import streamlit as st
import pandas as pd
from utils.crud import run_query, run_action

st.title("🏪 Providers Management")

tab1, tab2, tab3, tab4 = st.tabs(["📄 View", "➕ Add", "✏️ Update", "🗑️ Delete"])

with tab1:
    df = run_query("SELECT * FROM providers")
    st.dataframe(df)

with tab2:
    with st.form("add_provider"):
        name = st.text_input("Name")
        type_ = st.text_input("Type")
        address = st.text_input("Address")
        city = st.text_input("City")
        contact = st.text_input("Contact")
        submitted = st.form_submit_button("Add")
        if submitted:
            run_action(
                "INSERT INTO providers (name, type, address, city, contact) VALUES (%s, %s, %s, %s, %s)",
                (name, type_, address, city, contact)
            )
            st.success("Provider added.")

# Similar tabs for Update and Delete using ID
