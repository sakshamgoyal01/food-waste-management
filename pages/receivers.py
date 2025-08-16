import streamlit as st
from utils.crud import run_query, run_action

st.title("🤝 Receivers Management")

tab1, tab2, tab3, tab4 = st.tabs(["📄 View", "➕ Add", "✏️ Update", "🗑️ Delete"])

with tab1:
    df = run_query("SELECT * FROM receivers ORDER BY receiver_id")
    st.dataframe(df, use_container_width=True)

with tab2:
    with st.form("add_receiver"):
        name = st.text_input("Name")
        type_ = st.text_input("Type (NGO, Individual, Community Center)")
        city = st.text_input("City")
        contact = st.text_input("Contact")
        submit = st.form_submit_button("Add")
        if submit:
            run_action("""
                INSERT INTO receivers (name, type, city, contact)
                VALUES (%s, %s, %s, %s)
            """, (name, type_, city, contact))
            st.success("Receiver Added!")

with tab3:
    rid = st.number_input("Receiver ID to Update", min_value=1)
    column = st.selectbox("Column to Update", ["name", "type", "city", "contact"])
    new_val = st.text_input("New Value")
    if st.button("Update"):
        run_action(f"UPDATE receivers SET {column}=%s WHERE receiver_id=%s", (new_val, rid))
        st.success("Updated Successfully!")

with tab4:
    rid2 = st.number_input("Receiver ID to Delete", min_value=1)
    if st.button("Delete"):
        run_action("DELETE FROM receivers WHERE receiver_id=%s", (rid2,))
        st.success("Deleted Successfully!")
